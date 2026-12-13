"""Verifica la integridad de la evidencia de INV-01.01.06.07.07. Uso: python verificar_evidencias.py (desde esta carpeta)."""
import hashlib, json, pathlib, subprocess, sys, csv
P = pathlib.Path; fallos = []
def h(b): return hashlib.sha256(b).hexdigest()
def ok(c, m):
    if not c: fallos.append(m)
for l in P('Congelado.sha256').read_text().splitlines():
    x, f = l.split()[0], l.split()[-1].lstrip('*'); ok(h(P(f).read_bytes()) == x, 'congelado modificado: ' + f)
orig = P('Original.jsonl').read_text(encoding='utf8').splitlines()
ok(P('Observaciones.jsonl').read_text(encoding='utf8').splitlines() == orig[1:], 'Observaciones != Original')
ok(P('Preparacion.json').read_text(encoding='utf8') == orig[0], 'Preparacion != Original')
prep = json.loads(orig[0]); ok([json.loads(x)['clave'] for x in orig[1:]] == prep['orden'], 'orden distinto')
tot = []
for l in P('Bloques.sha256').read_text().splitlines()[:-1]:
    x, k = l.split(None, 1); tot.append((x, k))
ok(len(tot) == len(orig) - 1 and all(h(o.encode()) == x and json.loads(o)['clave'] == k for (x, k), o in zip(tot, orig[1:])), 'Bloques.sha256 no coincide')
ok(P('Bloques.sha256').read_text().splitlines()[-1].split()[0] == h(('\n'.join(orig[1:]) + '\n').encode()), 'total Bloques')
a = P('Resultados.csv').read_bytes(); hj = P('Hipotesis.json').read_bytes()
import os; subprocess.run([sys.executable, '-B', 'analisis.py'], stdout=subprocess.DEVNULL, check=True, env=dict(os.environ, PYTHONHASHSEED='0', PYTHONIOENCODING='utf-8'))  # PYTHONHASHSEED fijo: el orden de un conjunto en Hipotesis.json depende de él
ok(P('Resultados.csv').read_bytes() == a and P('Hipotesis.json').read_bytes() == hj, 'el análisis no se reproduce')
ok(all(json.loads(o)['rep'] in (1, 2, 3) and not json.loads(o).get('piloto') for o in orig[1:]), 'ejecución inesperada')
ok(json.loads(orig[0])['piloto'] is False, 'la serie figura como piloto')
for d in P('Pilotos').iterdir(): ok(d.is_dir() and (d / 'Observaciones.jsonl').exists() and json.loads((d / 'Preparacion.json').read_text(encoding='utf8'))['piloto'] is True, 'piloto mal formado: ' + d.name)
src = dict(l.split()[::-1] for l in P('../INV-01.01.06.07.06/Fuentes.sha256').read_text().splitlines())
for l in P('Fuentes.sha256').read_text().splitlines():
    x, f = l.split()[0], l.split()[-1].lstrip('*'); ok(h(P('Fuentes', f).read_bytes()) == x, 'fuente alterada: ' + f)
print('ejecuciones:', len(orig) - 1, '· fallos:', len(fallos))
for f in fallos: print('FALLO', f)
sys.exit(1 if fallos else 0)
