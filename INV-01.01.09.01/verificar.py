"""Verifica INV-01.01.09.01: enlaces relativos, recuentos de la matriz de observabilidad, y reproducción de artefactos. Uso: python -B verificar.py"""
import re, pathlib, subprocess, sys, collections
P = pathlib.Path; f = []
for md in P('.').glob('*.md'):
    for m in re.finditer(r'\]\(([^)#\s]+)\)', md.read_text(encoding='utf8')):
        t = m.group(1)
        if not t.startswith('http') and not (md.parent / t).exists(): f.append('enlace roto %s -> %s' % (md.name, t))
rows = [l.split('|')[1:-1] for l in P('Matriz_observabilidad.md').read_text(encoding='utf8').splitlines() if re.match(r'\|OB\d\d\|', l)]
if len(rows) != 35: f.append('filas de matriz %d' % len(rows))
for r in rows:
    if not set(re.findall(r'[DCSOEXN]', r[2].split('(')[0])) or not re.match(r'(obs|ded|sin|parcial|—)', r[5].strip()): f.append('fila mal formada ' + r[0])
est = collections.Counter(r[2].strip().split()[0][0] for r in rows); print('modo principal', dict(est))
if dict(est) != {'D': 13, 'C': 12, 'S': 4, 'O': 3, 'E': 1, 'X': 1, 'N': 1}: f.append('recuento de modos distinto al del informe')
a = P('Artefactos_laboratorio.json').read_bytes(); subprocess.run([sys.executable, '-B', 'artefactos.py'], stdout=subprocess.DEVNULL, check=True)
if P('Artefactos_laboratorio.json').read_bytes() != a: f.append('artefactos no reproducibles')
print('fallos:', len(f)); [print('FALLO', x) for x in f]; sys.exit(1 if f else 0)
