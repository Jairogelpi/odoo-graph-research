"""Verifica la evidencia de INV-01.01.07.01. Uso: python verificar_evidencias.py (desde esta carpeta)."""
import hashlib, pathlib, subprocess, sys, os
P = pathlib.Path; fallos = []
def h(b): return hashlib.sha256(b).hexdigest()
def ok(c, m):
    if not c: fallos.append(m)
for d in ('.', 'Revision1'):
    for l in P(d, 'Congelado.sha256').read_text().splitlines():
        x, f = l.split()[0], l.split()[-1].lstrip('*')
        if d == 'Revision1' and f.endswith('.md'): f += '.txt'  # copia .txt para que los verificadores de enlaces no la lean
        if P(d, f).exists() or d == '.': ok(h(P(d, f).read_bytes()) == x, 'congelado modificado: %s/%s' % (d, f))
a, b = P('Extraccion_1.json').read_bytes(), P('Extraccion_2.json').read_bytes()
ok(a == b, 'las dos extracciones difieren')
log = P('Ejecucion.log').read_text(encoding='utf8')
ok(h(a) in log and h(b) in log, 'hash de extracción ausente del registro')
ok('Módulos iguales al cierre True' in log, 'no consta la comprobación de módulos')
e = dict(os.environ, PYTHONHASHSEED='0', PYTHONIOENCODING='utf-8')
r0, p0, a0 = P('Resultados.json').read_bytes(), P('Posthoc.json').read_bytes(), P('Adicional.json').read_bytes()
subprocess.run([sys.executable, '-B', 'analizar.py', 'Extraccion_1.json', 'Extraccion_2.json'], stdout=subprocess.DEVNULL, check=True, env=e)
subprocess.run([sys.executable, '-B', 'posthoc.py', 'Extraccion_1.json'], stdout=subprocess.DEVNULL, check=True, env=e)
subprocess.run([sys.executable, '-B', 'analisis_adicional.py', 'Extraccion_1.json'], stdout=subprocess.DEVNULL, check=True, env=e)
ok(P('Adicional.json').read_bytes() == a0, 'Adicional no se reproduce')
ok(P('Resultados.json').read_bytes() == r0 and P('Posthoc.json').read_bytes() == p0, 'el análisis no se reproduce')
print('fallos:', len(fallos))
for f in fallos: print('FALLO', f)
sys.exit(1 if fallos else 0)
