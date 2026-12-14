"""Verificador determinista de la revisión rev.1: cobertura M1–M11, consistencia interna, evidencia y documentos sellados intactos.
Uso: python -B verificar_rev1.py [--producto RUTA_REPO_PRODUCTO]   Sin acceso al producto, las comprobaciones de evidencia se marcan NO_COMPROBADO (no OK)."""
import re, sys, subprocess, hashlib, pathlib
AQUI = pathlib.Path(__file__).resolve().parent; RAIZ = AQUI.parent; PROD = pathlib.Path(sys.argv[sys.argv.index('--producto') + 1]) if '--producto' in sys.argv else pathlib.Path(r'C:\Users\User\Desktop\odoo-graph-core')
spec = (AQUI / 'Especificacion_Core_v0.1_rev1.md').read_text(encoding='utf8'); traz = (AQUI / 'Trazabilidad_M1_M11.md').read_text(encoding='utf8'); res = []
def reg(est, msg): res.append((est, msg))
def git(*a, cwd=RAIZ): return subprocess.run(['git', *a], cwd=cwd, capture_output=True, text=True, encoding='utf8')
# 1 sellados intactos
d = git('diff', '--name-only', '114e9e0807261f2784505e97806ceab6f65e7a7f', 'HEAD', '--', 'INV-01.01.10.05').stdout.split()
reg('OK' if not d else 'FALLO', 'documentos de 10.05 sin cambios desde 114e9e0' + ('' if not d else ': %s' % d))
mal = []
for l in (RAIZ / 'INV-01.01.10.05' / 'Manifiesto.sha256').read_text(encoding='utf8').splitlines():
    p = l.split(None, 1)
    if len(p) == 2 and (RAIZ / 'INV-01.01.10.05' / p[1].strip().lstrip('*')).exists() and hashlib.sha256((RAIZ / 'INV-01.01.10.05' / p[1].strip().lstrip('*')).read_bytes()).hexdigest() != p[0]: mal.append(p[1])
reg('OK' if not mal else 'FALLO', 'manifiesto sellado de 10.05 coincide con los archivos' + ('' if not mal else ': %s' % mal))
# 2 ids definidos en la especificación
defs = set(re.findall(r'\*\*\[((?:N|D|R|H)-[A-Z0-9-]+)\]\*\*', spec)) | set(re.findall(r'^\|\s*(I-[A-Z]+)\s*\|', spec, re.M)) | set(re.findall(r'\*\*(A\d|P\d)\*\*', spec)) | set(re.findall(r'\*\*(INCOMP-\d)\*\*', spec))
dup = [x for x in re.findall(r'\*\*\[((?:N|D|R|H)-[A-Z0-9-]+)\]\*\*', spec) if re.findall(r'\*\*\[((?:N|D|R|H)-[A-Z0-9-]+)\]\*\*', spec).count(x) > 1]
reg('OK' if not dup else 'FALLO', 'identificadores [N/D/R/H] únicos' + ('' if not dup else ': %s' % sorted(set(dup))))
# 3 cobertura M1–M11
filas = {m.group(1): l for l in traz.splitlines() if (m := re.match(r'\|\s*(M\d+)\s*\|', l))}
faltan = [m for m in ['M%d' % i for i in range(1, 12)] if m not in filas]; reg('OK' if not faltan and len(filas) == 11 else 'FALLO', 'M1–M11 presentes en la trazabilidad (una fila cada una)' + ('' if not faltan else ': faltan %s' % faltan))
sin_ref = []; no_res = []
for m, l in filas.items():
    celdas = [c.strip() for c in l.strip().strip('|').split('|')]; refs = set(re.findall(r'\b((?:N|D|R|H)-[A-Z0-9-]+|I-[A-Z]+|A\d)\b', celdas[1]))
    if not refs: sin_ref.append(m)
    no_res += [(m, r) for r in refs if r not in defs]
reg('OK' if not sin_ref and not no_res else 'FALLO', 'cada M cita requisitos rev.1 que existen' + ('' if not (sin_ref or no_res) else ': %s %s' % (sin_ref, no_res)))
cit = set(re.findall(r'\b((?:N|D|R|H)-[A-Z0-9-]+)\b', spec)) - set(); huer = sorted(c for c in cit if c not in defs and re.match(r'^(N|D|R|H)-', c) and not re.search(r'\[%s\]' % re.escape(c), spec))
reg('OK' if not huer else 'AVISO', 'identificadores citados sin definición' + ('' if not huer else ': %s' % huer))
sinev = [l[:60] for l in spec.splitlines() if re.search(r'\*\*\[R-\d+\]\*\*', l) and 'EV-' not in l and '§5.1' not in l]; reg('OK' if not sinev else 'FALLO', 'todo resultado [R-n] cita su evidencia (EV-n o §5.1)' + ('' if not sinev else ': %s' % sinev))
reg('OK' if '@@' not in spec else 'FALLO', 'sin marcadores pendientes en la especificación')
reg('OK' if (AQUI / 'Resultados_M10.md').exists() and 'Resultados_M10.md' in filas.get('M10', '') else 'FALLO', 'M10 enlaza con Resultados_M10.md')
secs = set(re.findall(r'§(\d+(?:\.\d+)?)', spec)); hs = set(re.findall(r'^#+\s*(\d+(?:\.\d+)?)\.?\s', spec, re.M)); rot = sorted(s for s in secs if s not in hs); reg('OK' if not rot else 'FALLO', 'referencias §n resuelven' + ('' if not rot else ': %s' % rot))
# 4 evidencia (producto)
if (PROD / '.git').exists() and git('cat-file', '-t', '186af37', cwd=PROD).stdout.strip() == 'commit':
    malh = []
    for m in re.finditer(r'\|\s*EV-\w+\s*\|\s*`([^`]+)`\s*\|\s*`([0-9a-f]{64})`', traz):
        b = subprocess.run(['git', 'show', '186af37:' + m.group(1)], cwd=PROD, capture_output=True).stdout
        if hashlib.sha256(b).hexdigest() != m.group(2): malh.append(m.group(1))
    reg('OK' if not malh else 'FALLO', 'hashes de evidencia coinciden con 186af37' + ('' if not malh else ': %s' % malh))
    tests = sorted(set(re.findall(r'`(test_[A-Za-z0-9_]+)(?![\w.])', traz))); src = ''.join(git('show', '186af37:tests/' + f, cwd=PROD).stdout for f in ('test_ingesta.py', 'test_valores_identidad.py', 'test_seguridad_restricciones.py', 'test_adaptadas_investigacion.py'))
    falt = [t for t in tests if not re.search(r'def %s\b' % re.escape(t), src)]; reg('OK' if not falt else 'FALLO', 'pruebas citadas (%d) existen en 186af37' % len(tests) + ('' if not falt else ': %s' % falt))
else: reg('NO_COMPROBADO', 'evidencia del producto (repositorio privado no disponible en esta máquina)')
for e, m in res: print('%-13s %s' % (e, m))
f = sum(e == 'FALLO' for e, _ in res); print('FALLOS:', f, '· NO_COMPROBADO:', sum(e == 'NO_COMPROBADO' for e, _ in res)); sys.exit(1 if f else 0)
