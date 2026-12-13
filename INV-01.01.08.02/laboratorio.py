"""Lanzador. Laboratorio efímero de INV-01.01.08.02 (basado en el de INV-01.01.06.05.04.03). Ejecutar desde esta carpeta.
Uso: python laboratorio.py <prefijo> [--piloto]. El piloto escribe en Piloto/ y no es evidencia."""
import subprocess as sp, json, time, uuid, datetime, hashlib, pathlib, sys
P = pathlib.Path
db = 'inv0802'
if not __debug__: raise RuntimeError('No ejecutar con -O')
PILOTO = '--piloto' in sys.argv
PFX = sys.argv[1]  # prefijo de la extracción, p. ej. Extraccion_1 (escribe <prefijo>_registro/_metadatos/_fisico.json)
SCRIPTS = (('registro', 'extraer_registro.py'), ('metadatos', 'extraer_metadatos.py'), ('fisico', 'extraer_fisico.py'))
OUT = P('Piloto') if PILOTO else P('.')
EXTR = PFX + '_registro.json'
OUT.mkdir(exist_ok=True)
lab = 'inv0802-' + uuid.uuid4().hex[:12]
app = lab + '-python'
logfile = OUT / 'Ejecucion.log'
def log(*args):
    line = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds') + ' ' + ' '.join(map(str, args))
    print(line, flush=True)
    with logfile.open('a', encoding='utf8') as f: print(line, file=f)
def run(*a, stdin=None):
    r = sp.run(['docker', *a], input=stdin, stdout=sp.PIPE, stderr=sp.PIPE)
    if r.returncode:
        raise RuntimeError((a[0], r.returncode, r.stderr.decode(errors='replace')[-600:] if a[0] != 'exec' else 'fallo en docker exec'))
    return r.stdout.decode().strip()
def info(name): return json.loads(run('inspect', name))[0]
def sql(q, base=db): return run('exec', lab, 'psql', '-XAtq', '-v', 'ON_ERROR_STOP=1', '-U', 'postgres', '-d', base, '-c', q)
def digest(b): return hashlib.sha256(b).hexdigest()
def main():
    assert not (OUT / EXTR).exists()
    if not PILOTO:
        frozen = dict(l.split()[::-1] for l in P('Congelado.sha256').read_text().splitlines() if l.strip())
        for f in ('Protocolo.md', 'extraer_registro.py', 'extraer_metadatos.py', 'extraer_fisico.py', 'analizar.py'):
            assert digest(P(f).read_bytes()) == frozen[f], 'Protocolo o código modificados tras congelar: ' + f
        log('Protocolo y código coinciden con Congelado.sha256')
    for line in P('../INV-01.01.08.01/Fuentes.sha256').read_text().splitlines():
        h, f = line.split()[0], line.split()[-1].lstrip('*')
        path = f.replace('addons_base_models_', 'addons/base/models/', 1) if f.startswith('addons_base_models_') else f.replace('orm_', 'orm/', 1) if f.startswith('orm_') else f.replace('tools_', 'tools/', 1)
        assert run('exec', 'odoo20_app', 'sha256sum', '/opt/odoo/odoo/' + path).split()[0] == h, f
    log('Fuentes verificadas')
    source = info('odoo20_app'); pg = info('odoo20_db')['Image']; image = source['Image']
    mounts = {x['Destination']: x for x in source['Mounts']}
    assert mounts['/opt/odoo']['Name'] == 'odoo20_src' and not mounts['/opt/odoo']['RW']
    extra = mounts['/mnt/extra-addons']['Source']
    assert extra.lower().endswith(r'odoo20\extra-addons')
    log('Inicio', lab, 'PG', pg, 'Odoo', image, 'piloto' if PILOTO else 'serie')
    run('run', '-d', '--rm', '--pull=never', '--name', lab, '--network', 'none',
        '--tmpfs', '/var/lib/postgresql/data:rw,size=2300m', '--memory=2900m',
        '-e', 'POSTGRES_HOST_AUTH_METHOD=trust', '-e', 'POSTGRES_DB=' + db,
        '-e', 'POSTGRES_INITDB_ARGS=--lc-collate=C --lc-ctype=en_US.utf8',
        pg, 'postgres', '-c', 'listen_addresses=127.0.0.1', '-c', 'max_worker_processes=0', '-c', 'autovacuum=off')
    try:
        for i in range(60):
            if sp.run(['docker', 'exec', lab, 'pg_isready', '-h', '127.0.0.1', '-U', 'postgres', '-d', db], capture_output=True).returncode == 0: break
            time.sleep(1)
        assert info(lab)['HostConfig']['NetworkMode'] == 'none'
        log('PostgreSQL aislado', sql('SHOW server_version'), sql('SHOW listen_addresses'), db)
        run('exec', '-u', 'postgres', lab, 'sh', '-ec',
            """printf 'local all all trust\\nhost postgres copias,ensayo 127.0.0.1/32 trust\\nhost inv0802 ensayo,lector 127.0.0.1/32 trust\\nhost all all 0.0.0.0/0 reject\\n' > "$PGDATA/pg_hba.conf"; pg_ctl reload -D "$PGDATA" >/dev/null""")
        with sp.Popen(['docker', 'exec', 'odoo20_db', 'sh', '-ec',
                       'PGOPTIONS="-c default_transaction_read_only=on" pg_dump -U "$POSTGRES_USER" --lock-wait-timeout=5s -Fc -Z0 --no-owner --no-acl inv00_lab'],
                      stdout=sp.PIPE, stderr=sp.DEVNULL) as dump:
            restore = sp.run(['docker', 'exec', '-i', lab, 'pg_restore', '-U', 'postgres', '-d', db, '--no-owner', '--no-acl', '--exit-on-error'], stdin=dump.stdout, stderr=sp.PIPE)
            dump.stdout.close()
            if restore.returncode or dump.wait() != 0: raise RuntimeError('Fallo al copiar; datos excluidos del registro')
        log('Copia lógica completada sin archivo intermedio ni filestore')
        sql("""CREATE ROLE copias LOGIN NOSUPERUSER CREATEDB NOCREATEROLE;
        ALTER DATABASE inv0802 OWNER TO copias;
        CREATE ROLE ensayo LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE;
        GRANT USAGE, CREATE ON SCHEMA public TO ensayo;  -- crear una compañía crea secuencias (DDL); solo en la copia desechable
        GRANT SELECT, INSERT, UPDATE, DELETE ON ALL TABLES IN SCHEMA public TO ensayo;
        GRANT SELECT, USAGE, UPDATE ON ALL SEQUENCES IN SCHEMA public TO ensayo;
        CREATE ROLE lector LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE;
        GRANT USAGE ON SCHEMA public TO lector;
        GRANT SELECT ON ALL TABLES IN SCHEMA public TO lector;
        ALTER ROLE lector SET default_transaction_read_only=on;""")
        modules = "SELECT name,state,latest_version FROM ir_module_module ORDER BY name"
        before = sql(modules)
        assert digest(before.encode()) == 'd37081a7c9aedce378bb12afc93ba2900dc3f309a4c46d86006176020dee0545', 'Revisar el inventario de módulos'
        assert sql("SELECT count(*) FROM ir_module_module WHERE state IN ('to install','to remove','to upgrade')") == '0'
        log('Módulos iguales al laboratorio revisado', digest(before.encode()))
        run('create', '--pull=never', '--name', app, '--network', 'container:' + lab, '--read-only',
            '--cap-drop=ALL', '--security-opt=no-new-privileges', '--user', '100:101',
            '--tmpfs', '/tmp:rw,size=192m,mode=1777', '--tmpfs', '/var/lib/odoo:rw,size=128m,uid=100,gid=101',
            '--mount', 'type=volume,source=odoo20_src,target=/opt/odoo,readonly',
            '--mount', 'type=bind,source=' + extra + ',target=/mnt/extra-addons,readonly',
            '-e', 'HOME=/tmp', '-e', 'PYTHONHASHSEED=6607', '-e', 'EXP_PILOT=' + ('1' if PILOTO else '0'),
            '--entrypoint', '/usr/bin/python3', '-i', image, '-s', '-B', '-')
        cfg = info(app)
        assert cfg['HostConfig']['ReadonlyRootfs'] and cfg['HostConfig']['NetworkMode'].startswith('container:')
        assert all(not m['RW'] for m in cfg['Mounts'] if m['Type'] in ('bind', 'volume'))
        log('Cliente sin red exterior, sistema de archivos RO')
        log('Huella del código', *[digest(P(s).read_bytes()) for _, s in SCRIPTS], digest(P('laboratorio.py').read_bytes()))
        log('Herramientas: docker', run('version', '--format', '{{.Server.Version}}'), '· imagen PG', info(lab)['Image'][:19], '· imagen Odoo/cliente', source['Image'])
        for part, script in SCRIPTS:
            with (OUT / (PFX + '_' + part + '.json')).open('xb') as out:
                proc = sp.run(['docker', 'start', '-ai', app], input=P(script).read_bytes(), stdout=out, stderr=sp.PIPE, timeout=3000)
            log(part, 'código de salida', proc.returncode, digest((OUT / (PFX + '_' + part + '.json')).read_bytes()), (OUT / (PFX + '_' + part + '.json')).stat().st_size)
            for line in proc.stderr.decode(errors='replace').splitlines():
                if line.startswith(('CONTROL ', 'Traceback', '  File ', 'psycopg2.', 'AssertionError', 'KeyError', 'TypeError', 'ValueError', 'AttributeError', 'RuntimeError', 'OSError', 'odoo.')):
                    log(line[:300])
            if proc.returncode:
                for line in proc.stderr.decode(errors='replace').splitlines()[-12:]: log('fallo', line[:260])
                raise RuntimeError('Medición interrumpida')
        same = before == sql(modules)
        log('Módulos iguales al cierre', same)
        assert same
    finally:
        for n in (app, lab):
            if sp.run(['docker', 'container', 'inspect', n], capture_output=True).returncode == 0:
                run('rm', '-f', '-v', n); log('Eliminado contenedor temporal', n)
if __name__ == '__main__': main()
