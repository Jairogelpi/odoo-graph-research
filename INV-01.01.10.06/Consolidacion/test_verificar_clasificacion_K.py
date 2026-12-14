"""Prueba con defectos inyectados del verificador de la Fase 0. Uso: python -B test_verificar_clasificacion_K.py  (rc 0 = el verificador detecta los 3 defectos y el CSV limpio pasa). Restaura el CSV siempre."""
import subprocess, sys, pathlib
AQUI = pathlib.Path(__file__).resolve().parent; c = AQUI / 'Clasificacion_K.csv'; orig = c.read_text(encoding='utf8'); L = orig.splitlines()
def rc(): return subprocess.run([sys.executable, '-B', str(AQUI / 'verificar_clasificacion_K.py')], capture_output=True).returncode
casos = {'K duplicado': '\n'.join(L + [L[5]]) + '\n', 'K faltante': '\n'.join(L[:5] + L[6:]) + '\n', 'clase alterada': orig.replace('K01;3;B parcial (nivel 3)', 'K01;3;A demostrada en su alcance (nivel 4)', 1)}
try:
    res = {}
    for n, t in casos.items(): c.write_text(t, encoding='utf8', newline=''); res[n] = rc()
finally: c.write_text(orig, encoding='utf8', newline='')
limpio = rc(); print(res, 'limpio rc =', limpio); sys.exit(0 if all(v == 1 for v in res.values()) and limpio == 0 else 1)
