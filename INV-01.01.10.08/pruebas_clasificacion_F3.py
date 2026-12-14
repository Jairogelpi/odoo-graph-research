"""Pruebas complementarias de la clasificación NO_COMPROBADO_PÚBLICO (adenda de la Fase 3). Uso: python -B pruebas_clasificacion_F3.py [--solo-v1]
Parte 1: reproduce el defecto con la regla v1 (copia literal de la lógica en línea de `82cab77`: coincidencia por subcadena).
Parte 2: comprueba la regla v2 (`verificacion_publica.clasificar`: rutas normalizadas y dependencias declaradas)."""
import sys, os, re, json, shutil, subprocess, tempfile, pathlib
AQUI = pathlib.Path(__file__).resolve().parent; RAIZ = AQUI.parent; sys.path.insert(0, str(AQUI))
import generar_manifiesto_publico as G
TAB = json.loads((AQUI / 'Dependencias_privadas.json').read_text(encoding='utf-8'))['verificadores']; TR = set(G.versionados())
V = 'INV-01.01.06.07.03/verificar_referencias.py'; GEN = 'INV-01.01.06.05.05.04/verificar_general.py'
FNF = lambda p: "FileNotFoundError: [Errno 2] No such file or directory: '%s'" % p
def v1(v, ev, tokens_extra=()):   # regla de 82cab77, literal: todas las evidencias mencionan algún token (subcadena) de la tabla
    d = TAB.get(v); return 'NCP' if d and ev and all(any(t in l for t in tokens_extra + tuple(d['lineas_consecuencia'])) for l in ev) else 'FALLO'
V1TOK = {V: ('Fuentes',), GEN: ('Piloto', 'Fuentes', 'Confidencial', 'odoo-enterprise-docker', 'rebind')}
ESC = []   # (nombre, verificador, evidencias, pub_bad, esperado, tracked_extra)
pub13 = sorted(p for p in TR if 'Fuentes' in p)
ESC += [('S1 Fuentes.sha256 público ausente', V, [FNF('INV-01.01.06.07.03/Fuentes.sha256')], {'INV-01.01.06.07.03/Fuentes.sha256'}, 'FALLO', ())]
ESC += [('S2 archivo público con «Piloto» en el nombre ausente', GEN, [FNF('INV-01.01.10.08/Notas_Piloto.md')], {'INV-01.01.10.08/Notas_Piloto.md'}, 'FALLO', ('INV-01.01.10.08/Notas_Piloto.md',))]
ESC += [('S3 dependencia privada legítima ausente', V, [FNF('INV-01.01.06.07.03/Fuentes/orm_fields_relational.py')], set(), 'NCP', ())]
ESC += [('S4 pública y privada ausentes a la vez', V, [FNF('INV-01.01.06.07.03/Fuentes/orm_fields_relational.py'), FNF('INV-01.01.06.07.03/Fuentes.sha256')], {'INV-01.01.06.07.03/Fuentes.sha256'}, 'FALLO', ())]
ESC += [('S5 dependencia desconocida no declarada', V, [FNF('INV-01.01.06.07.03/datos_nuevos/x.json')], set(), 'FALLO', ())]
ESC += [('S7[%02d] %s ausente' % (i, p), V, [FNF(p)], {p}, 'FALLO', ()) for i, p in enumerate(pub13, 1)]
ESC += [('S8 enlace desde archivo público presente a ruta privada (modo interno)', GEN, ['FALLO enlace KNOWLEDGE_REGISTER.md -> rebind/README.md', 'FALLO manifiesto INV-01.01.06.06.03/Piloto/Bloques.sha256'], set(), 'NCP', ())]
res = []
def t(n, ok, d=''): res.append(ok); print('OK   ' if ok else 'FALLO', n, d)
print('== Parte 1: regla v1 (82cab77): reproducción del defecto')
malos = 0
for n, v, ev, pb, esp, extra in ESC:
    got = v1(v, ev, V1TOK[v]); mal = got != esp; malos += mal
    if mal or n.startswith(('S1', 'S2', 'S4')): print('  v1 %-62s obtenido %-5s esperado %-5s %s' % (n[:62], got, esp, 'DEFECTO' if mal else ''))
print('  v1: %d de %d escenarios clasificados de forma errónea (de ellos %d de las 13 rutas públicas)' % (malos, len(ESC), sum(1 for n, *_ in ESC if n.startswith('S7') and v1(V, ESC[[x[0] for x in ESC].index(n)][2], V1TOK[V]) != 'FALLO')))
if '--solo-v1' in sys.argv: sys.exit(0)
import verificacion_publica as VP
print('== Parte 2: regla v2')
for n, v, ev, pb, esp, extra in ESC:
    est, det = VP.clasificar(v, ev, TAB.get(v), TR | set(extra), pb, lambda p: False)   # lo privado y lo ausente no existen; lo público presente se declara fuera de pub_bad
    t('%s → %s' % (n, esp), (est == 'NO_COMPROBADO_PÚBLICO') == (esp == 'NCP') and (est == 'FALLO') == (esp == 'FALLO'), det[:80])
# S6: conservación del comportamiento de los seis verificadores históricos (salidas reales en un clon)
tmp = pathlib.Path(tempfile.mkdtemp(prefix='f3c_'))
try:
    subprocess.run(['git', 'clone', '-q', '--no-hardlinks', str(RAIZ), str(tmp / 'c')], check=True); c = tmp / 'c'; ok6 = []
    for v, d in TAB.items():
        r = subprocess.run([sys.executable, '-B', pathlib.Path(v).name], cwd=c / pathlib.Path(v).parent, capture_output=True, text=True, encoding='utf-8', errors='replace', env=dict(os.environ, PYTHONIOENCODING='utf-8', PYTHONHASHSEED='0'))
        ev = [l for l in (r.stdout + r.stderr).splitlines() if l.startswith(('FALLO', 'ERROR')) or re.search(r'FileNotFoundError|No such file|no puede encontrar', l)]
        est, det = VP.clasificar(v, ev, d, TR, set(), lambda p, c=c: (c / p).exists(), str(c)); ok6.append(est == 'NO_COMPROBADO_PÚBLICO'); print('  ', v, '→', est, '(%d evidencias)' % len(ev))
    t('S6 los 6 verificadores con dependencias privadas siguen en NO_COMPROBADO_PÚBLICO con sus salidas reales', all(ok6) and len(ok6) == 6)
finally: shutil.rmtree(tmp, ignore_errors=True)
print('COMPLEMENTARIAS %d/%d' % (sum(res), len(res))); sys.exit(0 if all(res) else 1)
