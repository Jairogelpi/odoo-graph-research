"""Pruebas NEGATIVAS del propio evaluador: respuestas incorrectas con recuentos correctos deben ser rechazadas; respuestas verdaderas, aceptadas.
Además registra las LIMITACIONES del oráculo (cosas que ninguna verificación contra Benchmark_esperados.json puede detectar). Uso: python -B test_evaluador.py <salida.json>"""
import sys, json, copy, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent / 'prototipos_v4'))
import contrato as CT, evaluador as EV, consultas as Q
K, O = CT.construir(); S = EV.suite(EV.A4, K, O); V = {n: (calc, ver, rep) for n, calc, ver, rep in EV.PRUEBAS + EV.FUTURAS}
T = {n: calc(S[rep]) for n, (calc, ver, rep) in V.items()}; res = []
def probar(nombre, B, resp, esperado_ok, nota=None):
    ok, _ = V[B][1](resp); res.append(dict(prueba=nombre, B=B, aceptada=bool(ok), esperado_aceptada=esperado_ok, correcto=bool(ok) == esperado_ok, nota=nota))
def mut(B, f): x = copy.deepcopy(T[B]); r = f(x); return x if r is None else r
for B in V: probar('respuesta verdadera aceptada', B, T[B], True)
def reemplazar(L, i, nuevo): L = list(L); L[i] = nuevo; return L
probar('B01 una entidad cambiada (mismo recuento)', 'B01', mut('B01', lambda x: x.update(observados=reemplazar(x['observados'], 0, 'tabla:public.zzz'))), False)
probar('B01 sin derivación (regla/premisas)', 'B01', mut('B01', lambda x: x.update(derivacion={})), False)
probar('B02 un modelo sin secuencia cambiado (mismo recuento)', 'B02', mut('B02', lambda x: x.update(sin_secuencia_propia=reemplazar(x['sin_secuencia_propia'], 0, 'ir.actions.todo'))), False)
probar('B02 sin lista de sin-secuencia', 'B02', mut('B02', lambda x: x.update(sin_secuencia_propia=[])), False)
probar('B03 un campo cambiado (mismo recuento)', 'B03', mut('B03', lambda x: x[next(iter(x))]['campos_many2many'].__setitem__(0, 'otro.campo(a,b)')), False)
probar('B04 un heredado cambiado (mismo recuento)', 'B04', mut('B04', lambda x: reemplazar(x, 0, 'zzz')), False)
probar('B05 inversa cambiada', 'B05', ['sale.order.otra'], False)
probar('B06a un campo cambiado (48 igual)', 'B06a', mut('B06a', lambda x: (x['sin_fk'].pop(next(iter(x['sin_fk']))), x['sin_fk'].__setitem__('modelo.falso.campo', 'otro'))[0:0] or x), False)
probar('B06a motivos con recuento distinto (mismo total 48)', 'B06a', mut('B06a', lambda x: x['sin_fk'].__setitem__(next(k for k, v in x['sin_fk'].items() if v == 'company_dependent'), 'otro')), False)
probar('B06a motivos permutados entre campos (recuentos de motivo iguales)', 'B06a', mut('B06a', lambda x: [x['sin_fk'].__setitem__(a, 'comodelo_ir_actions') or x['sin_fk'].__setitem__(b, 'company_dependent') for a, b in [(next(k for k, v in x['sin_fk'].items() if v == 'company_dependent'), next(k for k, v in x['sin_fk'].items() if v == 'comodelo_ir_actions'))]] and x), False,
       'el oráculo congelado NO puede rechazarla (O1); la rechaza el oráculo SUPLEMENTARIO independiente (Oraculo_suplementario_B06a.json)')
probar('B06a pseudorrelación mezclada con B06a', 'B06a', mut('B06a', lambda x: x['pseudorrelaciones'].__setitem__(0, next(iter(x['sin_fk'])))), False)
probar('B06b un elemento cambiado', 'B06b', mut('B06b', lambda x: reemplazar(x, 0, 'a.b:reference')), False)
probar('B08 nombre cambiado', 'B08', mut('B08', lambda x: x[0].update(valor='otro_fkey')), False)
probar('B08 afirma existencia actual', 'B08', mut('B08', lambda x: x[0].update(afirma_existencia_actual=True)), False)
probar('B08 clase cambiada', 'B08', mut('B08', lambda x: x[0].update(clase='conforme')), False)
probar('B09 una columna con valor inventado', 'B09', mut('B09', lambda x: x['estados'].__setitem__('res_users.password', 'valor')), False)
probar('B09 control sin valor', 'B09', mut('B09', lambda x: x.update(control='no observado')), False)
probar('B09 columna del oráculo ausente de la lista de columnas sin campo', 'B09', mut('B09', lambda x: x.update(columnas_sin_campo=[c for c in x['columnas_sin_campo'] if c != 'columna:public.res_users.password'])), False)
probar('B11 conteo cambiado', 'B11', mut('B11', lambda x: x.update(fk=x['fk'] - 1)), False)
probar('B13 autorización resuelta', 'B13', dict(estado='valor'), False)
probar('B12 otra columna', 'B12', mut('B12', lambda x: x.update(columnas=['company_id'])), False)
probar('B12 definición distinta con mismo método', 'B12', mut('B12', lambda x: x.update(definicion=x['definicion'].replace('account_type', 'company_id'))), False)
Km, Om = CT.construir(fuentes=('fisico',), mut_fisico=EV.mut_B12); rm = EV.construir(EV.A4, Km, Om); probar('B12 sobre una COPIA MUTADA del índice (otra columna)', 'B12', EV.calc_B12(rm), False)
probar('B14 valor de catálogo cambiado', 'B14', mut('B14', lambda x: x.update(catalogo=[('a',) + tuple(v[1:]) for v in x['catalogo']])), False)
probar('B14 integridad no verificada', 'B14', mut('B14', lambda x: x.update(catalogo=[tuple(v[:4]) + (False,) for v in x['catalogo']])), False)
probar('B14 declaración afirmada', 'B14', mut('B14', lambda x: x.update(declaracion=dict(estado='valor'))), False)
probar('B18 cuatro entidades pero dos fundidas y una inventada', 'B18', ['tabla:public.res_partner', 'tabla:public.res_partner_dup', 'restriccion:public.res_partner.res_partner_pkey', 'restriccion:otro.res_partner.res_partner_pkey'], False)
probar('B18 3 entidades (fundidas)', 'B18', T['B18'][:3], False)
A = EV.correr(S, EV.PRUEBAS); B = copy.deepcopy(A); B['B06b']['resp'] = reemplazar(B['B06b']['resp'], 0, 'a.b:reference')
res.append(dict(prueba='B23 respuestas idénticas aceptadas', B='B23', aceptada=EV.ver_B23(A, A)[0], esperado_aceptada=True, correcto=EV.ver_B23(A, A)[0] is True))
res.append(dict(prueba='B23 una respuesta distinta con recuentos iguales rechazada', B='B23', aceptada=EV.ver_B23(A, B)[0], esperado_aceptada=False, correcto=EV.ver_B23(A, B)[0] is False))
bad = [x for x in res if not x['correcto']]; out = dict(pruebas=res, n=len(res), incorrectas=[x['prueba'] for x in bad])
pathlib.Path(sys.argv[1]).write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding='utf8'); print(len(res), 'pruebas; incorrectas:', out['incorrectas'])
