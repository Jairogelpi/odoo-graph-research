"""Pruebas negativas del analizador congelado de 08.02 sobre COPIAS de las capturas (directorio temporal). No cambia veredictos históricos.
Uso: python -B pruebas_negativas_analizador.py   → Pruebas_negativas_analizador.json
Criterio: «detectada» si Resultados.json difiere del de la línea base en conteos de no_explicada/diferencia_esperada o en algún veredicto."""
import json, shutil, subprocess, sys, tempfile, os, re, copy
from pathlib import Path
R = Path(__file__).resolve().parents[1] / 'INV-01.01.08.02'; T = Path(tempfile.mkdtemp(prefix='inv0004_an_'))
for n in ('analizar.py',): shutil.copy2(R / n, T / n)
ORIG = {f'Extraccion_{i}_{k}': json.loads((R / f'Extraccion_{i}_{k}.json').read_text(encoding='utf8')) for i in (1, 2) for k in ('registro', 'metadatos', 'fisico')}
env = dict(os.environ, PYTHONIOENCODING='utf-8', PYTHONHASHSEED='0')
def correr(D):
    for k, v in D.items(): (T / (k + '.json')).write_text(json.dumps(v, ensure_ascii=False), encoding='utf8')
    r = subprocess.run([sys.executable, '-B', 'analizar.py', 'Extraccion_1', 'Extraccion_2'], cwd=T, capture_output=True, text=True, env=env, timeout=600)
    if r.returncode: return None
    return json.loads((T / 'Resultados.json').read_text(encoding='utf8'))
def firma(res): return res['veredictos'], {k: {c: n for c, n in v.items() if c in ('no_explicada', 'diferencia_esperada')} for k, v in res['conteos'].items()}
BASE = firma(correr(copy.deepcopy(ORIG)))
def ambos(D, tabla, f):  # aplica la mutación a las dos extracciones (F12 igual)
    for i in (1, 2): f(D[f'Extraccion_{i}_fisico'][tabla])
OUT = []
def caso(id_, desc, f, esperado='detectada', check=None):
    D = copy.deepcopy(ORIG); f(D); res = correr(D)
    if res is None: ob = 'ERROR_DE_EJECUCION'; dif = []
    else:
        s = firma(res); dif = sorted({k for k in set(s[1]) | set(BASE[1]) if s[1].get(k) != BASE[1].get(k)} | {k for k in s[0] if s[0][k] != BASE[0][k]}); ob = ('detectada' if check(res) else 'NO_DETECTADA') if check else ('detectada' if dif else 'NO_DETECTADA')
    OUT.append(dict(id=id_, mutacion=desc, esperado=esperado, obtenido=ob, comprobaciones_afectadas=dif)); print(id_, desc[:70], '->', ob, dif)
idx_campo = lambda L: next(k for k in L if re.search(r'__\w+_index$', k[3]) and len(k[11]) == 1 and k[1] == 'public')
def mut_idx(f):
    def g(D):
        def h(L):
            k = idx_campo(L); f(k)
        ambos(D, 'indices', h)
    return g
caso('A01', 'índice de campo: mismo nombre, otra columna (columnas e indexdef)', mut_idx(lambda k: (k.__setitem__(11, ['company_id']), k.__setitem__(9, k[9].replace(k[9].split('(')[-1], 'company_id)')))))
caso('A02', 'índice de campo: mismo nombre, método hash', mut_idx(lambda k: (k.__setitem__(4, 'hash'), k.__setitem__(9, k[9].replace('btree', 'hash')))))
caso('A03', 'índice de campo inválido (indisvalid=false)', mut_idx(lambda k: k.__setitem__(7, False)))
caso('A04', 'índice de campo parcial (WHERE)', mut_idx(lambda k: (k.__setitem__(8, True), k.__setitem__(9, k[9] + ' WHERE (id > 0)'))))
def fk_uno(L): return next(k for k in L if k[4] == 'f' and k[1] == 'public')
def mut_fk(f):
    def g(D): ambos(D, 'restricciones', lambda L: f(fk_uno(L)))
    return g
caso('B01', 'FK: ON DELETE cascade→set null', mut_fk(lambda k: k.__setitem__(9, 'n' if k[9] != 'n' else 'c')))
caso('B02', 'FK: apunta a otra tabla destino', mut_fk(lambda k: k.__setitem__(7, 'res_users' if k[7] != 'res_users' else 'res_partner')))
caso('B03', 'FK: no validada', mut_fk(lambda k: k.__setitem__(14, False)))
caso('B04', 'FK: diferible', mut_fk(lambda k: k.__setitem__(12, True)))
caso('B05', 'FK: ON UPDATE cascade', mut_fk(lambda k: k.__setitem__(10, 'c')))
def b06(D): ambos(D, 'restricciones', lambda L: L.append(['9' * 6 and 99999991, 'public', 'res_partner', 'zz_fk_extra', 'f', ['id'], 'public', 'res_users', ['id'], 'a', 'a', 's', False, False, True, 'FOREIGN KEY (id) REFERENCES res_users(id)', None]))
caso('B06', 'FK añadida sin contraparte en el ORM', b06)
def b07(D): ambos(D, 'restricciones', lambda L: fk_uno(L).__setitem__(5, fk_uno(L)[5] * 2))
caso('B07', 'FK con columna de origen duplicada (compuesta aparente)', b07)
def c01(D):  # definición física distinta, comentario intacto
    def h(L):
        k = next(x for x in L if x[4] == 'u' and x[16]); k[15] = 'UNIQUE (id)'
    ambos(D, 'restricciones', h)
caso('C01', 'UNIQUE declarado: definición física distinta, comentario intacto', c01)
def c02(D):
    def h(L): next(x for x in L if x[4] == 'c' and x[16])[15] = 'CHECK (true)'
    ambos(D, 'restricciones', h)
caso('C02', 'CHECK declarado: definición física distinta, comentario intacto', c02)
def d01(D):
    def h(L): next(c for c in L if c[1] == 'res_partner' and c[2] == 'name')[2] = 'zz_x'
    ambos(D, 'columnas', h)
caso('D01', 'columna física renombrada (falta la esperada)', d01)
def d02(D):
    def h(L): next(c for c in L if c[2] == 'name' and c[3].startswith('character varying'))[3] = 'integer'
    ambos(D, 'columnas', h)
caso('D02', 'tipo físico cambiado (varchar→integer)', d02)
def d03(D):
    A = D['Extraccion_1_registro']; m = next(x for x in A['modelos'] if x['nombre'] == 'sale.order.line')
    col = next(f['nombre'] for f in A['campos'] if f['modelo'] == 'sale.order.line' and f['requerido'] and f['almacenado'] and f['nombre'] != 'id')
    def h(L): next(c for c in L if c[1] == m['tabla'] and c[2] == col)[4] = False
    ambos(D, 'columnas', h)
caso('D03', 'NOT NULL retirado de una columna `required` almacenada', d03)
def e01(D):
    def h(L): L.append([99999992, 'otro', 'res_partner', 'r', 'p', False, None, None])
    ambos(D, 'relaciones', h)
caso('E01', 'tabla homónima en otro esquema (colisión de nombre)', e01)
def e02(D):
    def h(L): L.append([99999993, 'public', 'zz_tabla_sin_modelo', 'r', 'p', False, None, None])
    ambos(D, 'relaciones', h)
caso('E02', 'tabla física sin modelo (debe clasificarse en F11)', e02, check=lambda r: 'zz_tabla_sin_modelo' in r['F11']['otras_tablas'])
def f01(D):  # F9: falta la FK en su tabla, pero el nombre existe en otra tabla
    def h(L):
        k = next(x for x in L if x[4] == 'f' and x[1] == 'public'); n = k[3]; L.remove(k); L.append([99999994, 'public', 'zz_otra', n, 'f', ['id'], 'public', 'res_users', ['id'], 'a', 'a', 's', False, False, True, '', None])
    ambos(D, 'restricciones', h)
caso('F01', 'F9: FK reflejada ausente en su tabla pero con el mismo nombre en otra tabla', f01)
A1 = copy.deepcopy(ORIG['Extraccion_1_registro']); A2 = copy.deepcopy(ORIG['Extraccion_1_registro']); A1['campos'][0]['nombre'] = 'campo_0xa1'; A2['campos'][0]['nombre'] = 'campo_0xb2'
norm = lambda x: re.sub(r'0x[0-9a-f]+', '0xADDR', json.dumps(x, sort_keys=True))
oc = norm(A1) == norm(A2); OUT.append(dict(id='G01', mutacion='F12 post hoc: dos registros que difieren en un nombre con forma hexadecimal (0xa1 / 0xb2)', esperado='detectada', obtenido='OCULTADA por la normalización post hoc' if oc else 'detectada', comprobaciones_afectadas=['posthoc.norm'])); print('G01', OUT[-1]['obtenido'])
shutil.rmtree(T, ignore_errors=True)
(Path(__file__).parent / 'Pruebas_negativas_analizador.json').write_text(json.dumps(dict(linea_base=BASE[0], casos=OUT), ensure_ascii=False, indent=1), encoding='utf8')
nd = [o['id'] for o in OUT if o['obtenido'] != o['esperado'] and o['obtenido'] != 'detectada']; print('no detectadas:', nd, 'de', len(OUT))
