"""M10 · una corrida (proceso hijo, aislado). Uso: python -B corrida.py JSON_PARAMS  → imprime un JSON con las métricas.
params: variante ('actual'|'trozos'), n, trozo, db, jsonl, captura, huellas(bool)"""
import sys, os, json, time, gc, pathlib, itertools
REPO = pathlib.Path(os.environ.get('OGC_REPO', r'C:\Users\User\Desktop\odoo-graph-core')); sys.path[:0] = [str(REPO), str(pathlib.Path(__file__).resolve().parent)]
import psycopg
from pydantic import TypeAdapter
import memoria as M
from odoo_graph_core.storage.config import dsn
from odoo_graph_core.contracts.models import CapturaIn, Obs
from odoo_graph_core.observation.ingesta import ingerir
from odoo_graph_core.observation import exportar as X
import ingesta_trozos as T
P = json.loads(sys.argv[1]); res = dict(params=P); gc.collect()
res['rss_inicial'] = M.rss(); res['pico_proceso_inicial'] = M.pico_proceso()
cap = CapturaIn.model_validate(json.loads(pathlib.Path(P['captura']).read_text(encoding='utf8'))); ta = TypeAdapter(Obs); n = P['n']
cap = cap.model_copy(update=dict(captura_key='m10-%s-%d-%d' % (P['variante'], n, P.get('trozo') or 0)))
def lineas():
    with open(P['jsonl'], encoding='utf8') as f:
        for l in itertools.islice(f, n): yield l
bytes_leidos = sum(len(l.encode('utf8')) for l in lineas()); res['bytes_entrada'] = bytes_leidos
conn = psycopg.connect(dsn('ingest', P['db'])); rd = psycopg.connect(dsn('reader', P['db']), autocommit=True)
tam0 = rd.execute('SELECT pg_database_size(current_database())').fetchone()[0]
if P['variante'] == 'actual':
    t0 = time.perf_counter(); obs = [ta.validate_json(l) for l in lineas()]; res['t_entrada_s'] = time.perf_counter() - t0; gc.collect(); res['rss_tras_entrada'] = M.rss()
    with M.Muestreador() as ms: t0 = time.perf_counter(); r = ingerir(conn, cap, obs); res['t_ingesta_s'] = time.perf_counter() - t0
    del obs
else:
    res['t_entrada_s'] = 0.0; res['rss_tras_entrada'] = M.rss()
    with M.Muestreador() as ms: t0 = time.perf_counter(); r = T.ingerir_por_trozos(conn, cap, (ta.validate_json(l) for l in lineas()), P['trozo']); res['t_ingesta_s'] = time.perf_counter() - t0
res['pico_ventana_ingesta'] = ms.max; res['muestras_rss'] = ms.n; res['pico_proceso_final'] = M.pico_proceso(); conn.close(); gc.collect(); res['rss_final'] = M.rss()
res['recibo'] = r.a_dict(); res['bytes_bd_incremento'] = rd.execute('SELECT pg_database_size(current_database())').fetchone()[0] - tam0
if P.get('huellas'):   # equivalencia entre variantes: independiente de la clave de captura (que difiere por corrida)
    import hashlib; rd.close(); rd = psycopg.connect(dsn('reader', P['db']))   # el cursor del exportador exige conexión no autocommit (hallazgo H-M10-2)
    hs = [x[0] for x in rd.execute('SELECT obs_hash FROM ogc.observacion WHERE inst=%s ORDER BY obs_hash COLLATE "C"', (cap.inst,))]
    res['equivalencia'] = dict(hash_obs=hashlib.sha256(''.join(h + '\n' for h in hs).encode()).hexdigest(), n_obs=len(hs), **{t: rd.execute('SELECT count(*) FROM ogc.%s WHERE inst=%%s' % t, (cap.inst,)).fetchone()[0] for t in ('entidad', 'relacion', 'participante', 'obs_propiedad', 'obs_relacion', 'obs_existencia')})
    res['verificacion_integridad'] = len(X.huellas(rd, cap.inst)['divergencias'])
print('RESULTADO ' + json.dumps(res))
