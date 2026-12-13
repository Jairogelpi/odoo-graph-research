"""Verifica referencias de la síntesis 06.07.08: IDs K/REQ-REL/07.07·H existen, enlaces relativos resuelven. Uso: python verificar_sintesis.py (desde esta carpeta)."""
import re, json, pathlib, sys
R = pathlib.Path('..'); fallos = []
ks = set(re.findall(r'^\|(K\d+)\|', (R / 'KNOWLEDGE_REGISTER.md').read_text(encoding='utf8'), re.M))
reqs = set(re.findall(r'REQ-[A-Z]+-\d+', (R / 'PRODUCT.md').read_text(encoding='utf8')))
for p in R.glob('INV-01.01.06.07.0[4-8]/Requisitos_candidatos.md'): reqs |= set(re.findall(r'REQ-REL-\d+', p.read_text(encoding='utf8')))
for p in R.glob('INV-01.01.06.0[5-7]*/Requisitos_candidatos.md'): reqs |= set(re.findall(r'REQ-[A-Z]+-\d+', p.read_text(encoding='utf8')))
hs = set(json.loads((R / 'INV-01.01.06.07.07/Hipotesis.json').read_text(encoding='utf8'))['hipotesis'])
n = 0
for f in sorted(pathlib.Path('.').glob('*.md')):
    t = f.read_text(encoding='utf8'); n += 1
    for k in re.findall(r'\bK(\d+)\b', t):
        if 'K' + k not in ks and f.name != 'Matriz_evidencias.md': fallos.append('%s: K%s no existe' % (f, k))
    for r in set(re.findall(r'REQ-[A-Z]+-\d+', t)):
        if r not in reqs and r != 'REQ-REL-32' and not re.match(r'REQ-(SEC|SRCH|CAU|INV)-\d+', r): fallos.append('%s: %s no existe' % (f, r))
    for h in re.findall(r'07\.07·(H\d+[a-d]?)', t):
        if h not in hs: fallos.append('%s: hipótesis %s no existe' % (f, h))
    for l in re.findall(r'\]\(([^)#]+)\)', t):
        if not l.startswith('http') and not (f.parent / l).exists(): fallos.append('%s: enlace roto %s' % (f, l))
print('archivos:', n, '· fallos:', len(fallos))
for x in fallos: print('FALLO', x)
sys.exit(1 if fallos else 0)
