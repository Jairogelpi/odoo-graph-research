"""Laboratorio efímero específico para inv00_lab. Ejecutar desde esta carpeta."""
import subprocess as sp, json, time, uuid, datetime, hashlib, pathlib, sys
P = pathlib.Path
db = 'inv65301'
if not __debug__: raise RuntimeError('No ejecutar con -O')
lab = 'inv65301-' + uuid.uuid4().hex[:12]
app = lab + '-python'
logfile = P('Ejecucion.log')
def log(*args):
    line = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds')+' '+' '.join(map(str,args))
    print(line,flush=True)
    with logfile.open('a',encoding='utf8') as f: print(line,file=f)
def run(*a,stdin=None):
    r=sp.run(['docker',*a],input=stdin,stdout=sp.PIPE,stderr=sp.PIPE)
    if r.returncode:
        # No registrar datos del volcado ni mensajes que puedan incluir filas.
        raise RuntimeError((a[0],r.returncode,r.stderr.decode(errors='replace')[-600:] if a[0]!='exec' else 'fallo en docker exec'))
    return r.stdout.decode().strip()
def info(name):
    return json.loads(run('inspect',name))[0]
def sql(q,base=db):
    return run('exec',lab,'psql','-XAtq','-v','ON_ERROR_STOP=1','-U','postgres','-d',base,'-c',q)
def digest(b): return hashlib.sha256(b).hexdigest()
def counters():
    return {x:sql("SELECT tup_inserted,tup_updated,tup_deleted FROM pg_stat_database WHERE datname=current_database()",x) for x in (db,)}
def main():
    assert not P('Observaciones.json').exists()
    assert digest(P('Predicciones.json').read_bytes())=='be6f7413d89073148f8f099e73207765ff52379b36b80f833b5546f08754ba09'
    source=info('odoo20_app')
    pg=info('odoo20_db')['Image']
    image=source['Image']
    mounts={x['Destination']:x for x in source['Mounts']}
    assert mounts['/opt/odoo']['Name']=='odoo20_src' and not mounts['/opt/odoo']['RW']
    extra=mounts['/mnt/extra-addons']['Source']
    assert extra.lower().endswith(r'odoo20\extra-addons')
    log('Predicciones previas SHA256',digest(P('Predicciones.json').read_bytes()))
    log('Inicio',lab,'PG',pg,'Odoo',image)
    run('run','-d','--rm','--pull=never','--name',lab,'--network','none',
        '--tmpfs','/var/lib/postgresql/data:rw,size=1152m','--memory=1700m',
        '-e','POSTGRES_HOST_AUTH_METHOD=trust','-e','POSTGRES_DB='+db,
        '-e','POSTGRES_INITDB_ARGS=--lc-collate=C --lc-ctype=en_US.utf8',
        pg,'postgres','-c','listen_addresses=127.0.0.1','-c','max_worker_processes=0','-c','autovacuum=off')
    try:
        for i in range(60):
            if sp.run(['docker','exec',lab,'pg_isready','-h','127.0.0.1','-U','postgres','-d',db],capture_output=True).returncode==0:break
            time.sleep(1)
        assert info(lab)['HostConfig']['NetworkMode']=='none'
        log('PostgreSQL aislado',sql('SHOW server_version'),sql('SHOW listen_addresses'),db)
        # Solo ensayo o lector podrá acceder por TCP desde el otro contenedor.
        run('exec','-u','postgres',lab,'sh','-ec',
            """printf 'local all all trust\\nhost inv65301 ensayo,lector 127.0.0.1/32 trust\\nhost all all 0.0.0.0/0 reject\\n' > "$PGDATA/pg_hba.conf"; pg_ctl reload -D "$PGDATA" """)
        with sp.Popen(['docker','exec','odoo20_db','sh','-ec',
            'PGOPTIONS="-c default_transaction_read_only=on" pg_dump -U "$POSTGRES_USER" --lock-wait-timeout=5s -Fc -Z0 --no-owner --no-acl inv00_lab'],stdout=sp.PIPE,stderr=sp.DEVNULL) as dump:
            restore=sp.run(['docker','exec','-i',lab,'pg_restore','-U','postgres','-d',db,'--no-owner','--no-acl','--exit-on-error'],stdin=dump.stdout,stderr=sp.PIPE)
            dump.stdout.close()
            if restore.returncode or dump.wait()!=0: raise RuntimeError('Fallo al copiar; datos excluidos del registro')
        log('Copia lógica completada sin archivo intermedio ni filestore')
        sql("""CREATE ROLE ensayo LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE;
        GRANT USAGE ON SCHEMA public TO ensayo;
        GRANT SELECT, INSERT, UPDATE, DELETE ON ALL TABLES IN SCHEMA public TO ensayo;
        GRANT SELECT, USAGE, UPDATE ON ALL SEQUENCES IN SCHEMA public TO ensayo;
        CREATE ROLE lector LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE;
        REVOKE CREATE ON SCHEMA public FROM PUBLIC;
        GRANT USAGE ON SCHEMA public TO lector;
        GRANT SELECT ON ALL TABLES IN SCHEMA public TO lector;
        GRANT SELECT ON ALL SEQUENCES IN SCHEMA public TO lector;
        ALTER ROLE lector SET default_transaction_read_only=on;""")
        modules="SELECT name,state,latest_version FROM ir_module_module ORDER BY name"
        before=sql(modules)
        assert digest(before.encode())=='d37081a7c9aedce378bb12afc93ba2900dc3f309a4c46d86006176020dee0545', 'Revisar de nuevo el inventario de módulos del laboratorio'
        log('Módulos iguales respecto al laboratorio revisado')
        pending=sql("SELECT count(*) FROM ir_module_module WHERE state IN ('to install','to remove','to upgrade')")
        assert pending=='0' and sql("SELECT state FROM ir_module_module WHERE name='base'")=='installed'
        assert sql("SELECT count(*) FROM pg_hba_file_rules WHERE error IS NOT NULL")=='0'
        time.sleep(1)
        stats=counters()
        log('Estados pendientes',pending,'SHA256 listado módulos',digest(before.encode()),'contadores I/U/D antes',stats)
        run('create','--pull=never','--name',app,'--network','container:'+lab,'--read-only',
            '--cap-drop=ALL','--security-opt=no-new-privileges','--user','100:101',
            '--tmpfs','/tmp:rw,size=192m,mode=1777','--tmpfs','/var/lib/odoo:rw,size=128m,uid=100,gid=101',
            '--mount','type=volume,source=odoo20_src,target=/opt/odoo,readonly',
            '--mount','type=bind,source='+extra+',target=/mnt/extra-addons,readonly',
            '-e','HOME=/tmp','--entrypoint','/usr/bin/python3','-i',image,'-I','-B','-')
        cfg=info(app)
        assert cfg['HostConfig']['ReadonlyRootfs'] and cfg['HostConfig']['NetworkMode'].startswith('container:')
        assert all(not m['RW'] for m in cfg['Mounts'] if m['Type'] in ('bind','volume'))
        log('Cliente sin red exterior, sistema de archivos RO, tmpfs, sin configuración ni volúmenes de datos de referencia')
        proc=sp.run(['docker','start','-ai',app],input=P('experimento.py').read_bytes(),capture_output=True,timeout=300)
        for line in proc.stderr.decode(errors='replace').splitlines():
            if line.startswith(('CONTROL ','ERROR ','Traceback','  File ','psycopg2.', 'PermissionError','ModuleNotFoundError','ImportError','AssertionError','KeyError','TypeError','ValueError','AttributeError','RuntimeError','OSError')):
                log(line[:250])
        time.sleep(1)
        after=counters()
        same=before==sql(modules)
        log('Salida',info(app)['State']['ExitCode'],'contadores I/U/D después',after,'módulos idénticos',same)
        if proc.returncode:
            for line in proc.stderr.decode(errors='replace').splitlines()[-8:]:
                log('Fallo',line[:250])
        if proc.returncode or info(app)['State']['ExitCode'] or not same:raise RuntimeError('Inspección detenida')
        result=json.loads(proc.stdout)
        result['predicciones_sha256']=digest(P('Predicciones.json').read_bytes())
        result['control']={'id':lab,'imagen_app':image,'imagen_pg':pg,'modulos_sha256':digest(before.encode()),'antes':stats,'despues':after,'modulos_sin_cambios':same}
        P('Observaciones.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
        log('Observaciones guardadas',digest(P('Observaciones.json').read_bytes()))
    finally:
        for n in (app,lab):
            if sp.run(['docker','container','inspect',n],capture_output=True).returncode==0:
                run('rm','-f','-v',n)
                log('Eliminado contenedor temporal',n)
if __name__=='__main__':main()

