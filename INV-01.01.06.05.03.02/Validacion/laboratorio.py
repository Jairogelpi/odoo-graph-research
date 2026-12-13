"""Laboratorio efímero específico para inv00_lab. Ejecutar desde esta carpeta."""
import subprocess as sp, json, time, uuid, datetime, hashlib, pathlib, sys
P = pathlib.Path
db = 'inv5302'
if not __debug__: raise RuntimeError('No ejecutar con -O')
lab = 'inv5302-' + uuid.uuid4().hex[:12]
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
    assert not P('Observaciones.jsonl').exists()
    assert digest(P('Protocolo.md').read_bytes())=='6c4f9b828963500612f7991920ed085143ed7b57d80e146c1b7eb7b68f2f127b'
    assert digest(P('../Diseno.md').read_bytes())=='5e73a7bfeeaeeabc2d09499dbbe8577240f92d5cf5af82ba3419c3e65a3a17a7'
    source=info('odoo20_app')
    pg=info('odoo20_db')['Image']
    image=source['Image']
    mounts={x['Destination']:x for x in source['Mounts']}
    assert mounts['/opt/odoo']['Name']=='odoo20_src' and not mounts['/opt/odoo']['RW']
    extra=mounts['/mnt/extra-addons']['Source']
    assert extra.lower().endswith(r'odoo20\extra-addons')
    log('Predicciones previas SHA256',digest(P('Protocolo.md').read_bytes()))
    log('Inicio',lab,'PG',pg,'Odoo',image)
    run('run','-d','--rm','--pull=never','--name',lab,'--network','none',
        '--tmpfs','/var/lib/postgresql/data:rw,size=2300m','--memory=2900m',
        '-e','POSTGRES_HOST_AUTH_METHOD=trust','-e','POSTGRES_DB='+db,
        '-e','POSTGRES_INITDB_ARGS=--lc-collate=C --lc-ctype=en_US.utf8',
        pg,'postgres','-c','listen_addresses=127.0.0.1','-c','max_worker_processes=0','-c','autovacuum=off','-c','logging_collector=on','-c','log_destination=csvlog','-c','log_filename=exp.log','-c','log_rotation_size=0','-c','log_rotation_age=0')
    try:
        for i in range(60):
            if sp.run(['docker','exec',lab,'pg_isready','-h','127.0.0.1','-U','postgres','-d',db],capture_output=True).returncode==0:break
            time.sleep(1)
        assert info(lab)['HostConfig']['NetworkMode']=='none'
        log('PostgreSQL aislado',sql('SHOW server_version'),sql('SHOW listen_addresses'),db)
        # Solo ensayo o lector podrá acceder por TCP desde el otro contenedor.
        run('exec','-u','postgres',lab,'sh','-ec',
            """printf 'local all all trust\\nhost postgres copias 127.0.0.1/32 trust\\nhost inv5302 ensayo,lector 127.0.0.1/32 trust\\nhost all all 0.0.0.0/0 reject\\n' > "$PGDATA/pg_hba.conf"; pg_ctl reload -D "$PGDATA" """)
        with sp.Popen(['docker','exec','odoo20_db','sh','-ec',
            'PGOPTIONS="-c default_transaction_read_only=on" pg_dump -U "$POSTGRES_USER" --lock-wait-timeout=5s -Fc -Z0 --no-owner --no-acl inv00_lab'],stdout=sp.PIPE,stderr=sp.DEVNULL) as dump:
            restore=sp.run(['docker','exec','-i',lab,'pg_restore','-U','postgres','-d',db,'--no-owner','--no-acl','--exit-on-error'],stdin=dump.stdout,stderr=sp.PIPE)
            dump.stdout.close()
            if restore.returncode or dump.wait()!=0: raise RuntimeError('Fallo al copiar; datos excluidos del registro')
        log('Copia lógica completada sin archivo intermedio ni filestore')
        sql("""CREATE ROLE copias LOGIN NOSUPERUSER CREATEDB NOCREATEROLE;
        ALTER DATABASE inv5302 OWNER TO copias;
        CREATE ROLE ensayo LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE;
        GRANT SET ON PARAMETER log_statement TO ensayo;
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
            '-e','HOME=/tmp','-e','PYTHONHASHSEED=5302','--entrypoint','/usr/bin/python3','-i',image,'-s','-B','-')
        cfg=info(app)
        assert cfg['HostConfig']['ReadonlyRootfs'] and cfg['HostConfig']['NetworkMode'].startswith('container:')
        assert all(not m['RW'] for m in cfg['Mounts'] if m['Type'] in ('bind','volume'))
        log('Cliente sin red exterior, sistema de archivos RO, tmpfs, sin configuración ni volúmenes de datos de referencia')
        log("Huella del código",digest(P("experimento.py").read_bytes()),digest(P("laboratorio.py").read_bytes()))
        proc=sp.run(['docker','start','-ai',app],input=P('experimento.py').read_bytes(),capture_output=True,timeout=2100)
        import csv,io,re
        for line in proc.stderr.decode(errors='replace').splitlines():
            if line.startswith(('CONTROL ','Traceback','  File ','psycopg2.', 'PermissionError','ModuleNotFoundError','ImportError','AssertionError','KeyError','TypeError','ValueError','AttributeError','RuntimeError','OSError')):
                log(line[:280])
        if proc.returncode:
            for line in proc.stderr.decode(errors='replace').splitlines()[-9:]:log("fallo",line[:220])
            raise RuntimeError("Medición interrumpida")
        time.sleep(1)
        raw=run('exec',lab,'sh','-ec','cat "$PGDATA"/log/*.csv')
        updates=[]
        for row in csv.reader(io.StringIO(raw)):
            if len(row)>22 and row[1]=='ensayo' and row[2]==db:
                q=row[13].partition('statement: ')[2]
                if re.match(r'^\s*UPDATE\s+"sale_order(_line)?"\s',q):
                    updates.append(dict(pid=int(row[3]),hora=row[0],xid=row[10],sql=q))
        log("UPDATE de ventas registrados por PostgreSQL",len(updates))
        P('Servidor.json').write_text(json.dumps(updates,ensure_ascii=False,indent=2),encoding='utf8')
        same=before==sql(modules)
        log("Módulos iguales al cierre",same)
        assert same
        data=proc.stdout.decode().splitlines()
        assert len(data)==121,len(data)
        P("Preparacion.json").write_text(data[0],encoding="utf8")
        P("Observaciones.jsonl").write_text("\n".join(data[1:])+"\n",encoding="utf8")
        for a in ('Observaciones.jsonl','Preparacion.json','Servidor.json'):
            log(a,digest(P(a).read_bytes()))
    finally:
        for n in (app,lab):
            if sp.run(['docker','container','inspect',n],capture_output=True).returncode==0:
                run('rm','-f','-v',n)
                log('Eliminado contenedor temporal',n)
if __name__=='__main__':main()

