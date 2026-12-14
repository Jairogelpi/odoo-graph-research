"""M10 · orquestador. Uso: python -B orquestador.py DIR_DATOS RESULTADOS.jsonl [--humo]. Reanudable (omite corridas ya registradas). Orden aleatorio con semilla fija; 1 corrida de calentamiento descartada."""
import sys, os, json, random, subprocess, time, uuid, pathlib, platform, threading
AQUI = pathlib.Path(__file__).resolve().parent; REPO = pathlib.Path(os.environ.get('OGC_REPO', r'C:\Users\User\Desktop\odoo-graph-core')); sys.path[:0] = [str(REPO), str(AQUI)]
import psycopg
import memoria as M
from odoo_graph_core.storage import bootstrap
from odoo_graph_core.storage.migrar import migrar
from odoo_graph_core.storage.config import dsn
SEMILLA = 20261214; REPS = 5; MIN_LIBRE = 1.5 * 2**30
datos = pathlib.Path(sys.argv[1]); salida = pathlib.Path(sys.argv[2]); humo = '--humo' in sys.argv
NMAX = int(json.loads((datos / 'resumen.json').read_text())['observaciones'])
def plan():
    if humo: return [('actual', 2000, 0, 1), ('trozos', 2000, 500, 1)]
    t = [('actual', n, 0) for n in (10000, 25000, 50000, 100000, NMAX)] + [('trozos', n, 10000) for n in (25000, 50000, 100000, NMAX)] + [('trozos', n, 50000) for n in (100000, NMAX)]
    corridas = [(v, n, tr, r) for v, n, tr in t for r in range(1, REPS + 1)]; random.Random(SEMILLA).shuffle(corridas); return [('calentamiento', 10000, 0, 0), ('calentamiento_trozos', 10000, 5000, 0)] + corridas
def docker_stats(parar, lista):
    while not parar.is_set():
        r = subprocess.run(['docker', 'stats', '--no-stream', '--format', '{{.MemUsage}}', 'ogc_dev_db'], capture_output=True, text=True)
        lista.append(r.stdout.strip().split('/')[0].strip())
def main():
    ya = set()
    if salida.exists(): ya = {json.loads(l)['id'] for l in salida.open(encoding='utf8')}
    subprocess.run(['docker', 'compose', 'up', '-d', '--wait'], cwd=REPO, check=True, capture_output=True)
    libre, total = M.fisica_libre()
    entorno = dict(python=platform.python_version(), so=platform.platform(), psycopg=__import__('psycopg').__version__, pydantic=__import__('pydantic').VERSION, ram_total_gb=round(total / 2**30, 2), ram_libre_inicio_gb=round(libre / 2**30, 2), semilla=SEMILLA, repeticiones=REPS, nmax=NMAX,
                   postgres=subprocess.run(['docker', 'exec', 'ogc_dev_db', 'postgres', '--version'], capture_output=True, text=True).stdout.strip(), imagen=subprocess.run(['docker', 'inspect', '-f', '{{.Image}}', 'ogc_dev_db'], capture_output=True, text=True).stdout.strip(),
                   commit_producto=subprocess.run(['git', 'rev-parse', 'HEAD'], cwd=REPO, capture_output=True, text=True).stdout.strip())
    (salida.parent / (salida.stem + '_entorno.json')).write_text(json.dumps(entorno, indent=1), encoding='utf8'); print(entorno, flush=True)
    plantilla = 'ogc_m10_plantilla'; bootstrap.crear_base(plantilla, recrear=True); migrar(plantilla)
    for v, n, tr, r in plan():
        rid = '%s|%d|%d|%d' % (v, n, tr, r)
        if rid in ya: continue
        libre, _ = M.fisica_libre()
        if libre < MIN_LIBRE: print('OMITIDA por memoria libre < 1,5 GB:', rid, flush=True); salida.open('a', encoding='utf8').write(json.dumps(dict(id=rid, omitida='memoria_libre_insuficiente', libre=libre)) + '\n'); continue
        db = 'ogc_m10_' + uuid.uuid4().hex[:8]
        with psycopg.connect(dsn('admin', 'postgres'), autocommit=True) as c: c.execute('SELECT pg_terminate_backend(pid) FROM pg_stat_activity WHERE datname=%s', (plantilla,)); c.execute('CREATE DATABASE "%s" TEMPLATE "%s" OWNER ogc_migrator' % (db, plantilla))
        bootstrap.fijar_acl(db)
        var = 'actual' if v.startswith('calent') and tr == 0 else 'trozos' if v.startswith('calent') else v
        params = dict(variante=var, n=n, trozo=tr or None, db=db, jsonl=str(datos / 'obs_capmayor.jsonl'), captura=str(datos / 'captura_mayor.json'), huellas=(r == 1))
        parar = threading.Event(); dk = []; th = threading.Thread(target=docker_stats, args=(parar, dk), daemon=True); th.start()
        t0 = time.perf_counter(); p = subprocess.run([sys.executable, '-B', str(AQUI / 'corrida.py'), json.dumps(params)], capture_output=True, text=True, encoding='utf8', env=dict(os.environ, PYTHONIOENCODING='utf-8', OGC_REPO=str(REPO)))
        parar.set(); th.join(); pared = time.perf_counter() - t0
        linea = [l for l in p.stdout.splitlines() if l.startswith('RESULTADO ')]
        reg = json.loads(linea[0][10:]) if linea else dict(error=p.stderr[-800:], rc=p.returncode)
        reg.update(id=rid, calentamiento=v.startswith('calent'), pared_s=pared, docker_mem_muestras=dk)
        salida.open('a', encoding='utf8').write(json.dumps(reg, ensure_ascii=False) + '\n'); print(rid, 'rc', p.returncode, 'pared %.1f s' % pared, flush=True)
        bootstrap.borrar_base(db)
    bootstrap.borrar_base(plantilla); print('FIN')
if __name__ == '__main__': main()
