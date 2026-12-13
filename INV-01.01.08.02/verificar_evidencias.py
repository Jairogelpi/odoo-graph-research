"""Verifica la evidencia de INV-01.01.08.02. Uso: python verificar_evidencias.py (desde esta carpeta)."""
import hashlib, pathlib, subprocess, sys, os, json
P = pathlib.Path; fallos = []
def h(b): return hashlib.sha256(b).hexdigest()
def ok(c, m):
    if not c: fallos.append(m)
for l in P('Congelado.sha256').read_text().splitlines():
    x, f = l.split()[0], l.split()[-1].lstrip('*'); ok(h(P(f).read_bytes()) == x, 'congelado modificado: ' + f)
for part in ('registro', 'metadatos', 'fisico'):
    for n in (1, 2): ok(P('Extraccion_%d_%s.json' % (n, part)).exists(), 'falta Extraccion_%d_%s' % (n, part))
ok(P('Extraccion_1_fisico.json').read_bytes() == P('Extraccion_2_fisico.json').read_bytes(), 'catálogo físico distinto')
ok(P('Extraccion_1_metadatos.json').read_bytes() == P('Extraccion_2_metadatos.json').read_bytes(), 'metadatos distintos')
log = P('Ejecucion.log').read_text(encoding='utf8')
for n in (1, 2):
    for part in ('registro', 'metadatos', 'fisico'): ok(h(P('Extraccion_%d_%s.json' % (n, part)).read_bytes()) in log, 'hash ausente del registro: %d %s' % (n, part))
ok(log.count('Módulos iguales al cierre True') == 2 and log.count('Fuentes verificadas') == 2 and log.count('Herramientas: docker') == 2, 'registro de ejecución incompleto')
ok(json.loads(P('Extraccion_1_fisico.json').read_text(encoding='utf8'))['permisos']['sonda_escritura'] == 'ReadOnlySqlTransaction', 'sonda de escritura no falló')
e = dict(os.environ, PYTHONHASHSEED='0', PYTHONIOENCODING='utf-8')
outs = ['Resultados.json', 'Inventario_fisico_normalizado.json', 'Discrepancias.json', 'Reconciliacion.json', 'Posthoc.json', 'Matriz_predicciones.md', 'Matriz_correspondencias_fisicas.md', 'Catalogo_discrepancias.md']
before = {f: P(f).read_bytes() for f in outs}
subprocess.run([sys.executable, '-B', 'analizar.py', 'Extraccion_1', 'Extraccion_2'], stdout=subprocess.DEVNULL, check=True, env=e)
subprocess.run([sys.executable, '-B', 'posthoc.py'], stdout=subprocess.DEVNULL, check=True, env=e)
subprocess.run([sys.executable, '-B', 'matrices.py'], stdout=subprocess.DEVNULL, check=True, env=e)
for f in outs: ok(P(f).read_bytes() == before[f], 'no se reproduce: ' + f)
print('fallos:', len(fallos))
for f in fallos: print('FALLO', f)
sys.exit(1 if fallos else 0)
