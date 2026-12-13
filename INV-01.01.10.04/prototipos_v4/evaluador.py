"""Evaluador común v3 (estricto). Cada prueba tiene DOS partes: calc_Bxx(r) = consulta general sobre la candidata (única parte cuya latencia se mide) y ver_Bxx(resp) = verificación COMPLETA de la
respuesta contra Benchmark_esperados.json rev.2 (congelado, no modificado). Solo el evaluador lee el oráculo; las candidatas nunca.
Uso: python -B evaluador.py"""
import json, sys, copy, random, hashlib, pathlib, collections, time, re
import contrato as CT, consultas as Q
from contrato import J, RAIZ
from a1_relacional import A1
from a2_multigrafo import A2
from a4_hipergrafo import A4
from base import ext
CAND = [A1, A2, A4]
ESP = json.loads((RAIZ / 'INV-00.04.01/Benchmark_esperados.json').read_text(encoding='utf8'))
sha = lambda x: hashlib.sha256(json.dumps(x, sort_keys=True, ensure_ascii=False).encode()).hexdigest()
REL = ('many2one', 'one2many', 'many2many', 'reference', 'many2one_reference')
def construir(C, K, O):
    r = C(); r.construir(K, O); return r
nombre_de = lambda su: ext(su).split(':', 1)[1]
MODALIDAD = dict(B01='dirigida', B02='mixta (tabla dada; modelos y sin-secuencia descubiertos)', B03='descubrimiento', B04='dirigida (modelo dado)', B05='dirigida', B06a='descubrimiento', B06b='descubrimiento', B08='descubrimiento', B09='dirigida (7 columnas dadas) + descubrimiento (todas las columnas sin campo)',
                 B12='dirigida', B14='dirigida', B18='dirigida', B11='descubrimiento (conteos)', B13='dirigida')
def tablas_modelo(r): return sorted({y for m in r.sujetos('modelo') for y, _, _ in r.vecinos(m, 'almacena_en', 'origen', 'destino')})
# ---------------- B01 ----------------
def calc_B01(r): return Q.constituyentes(r, 'campo:sale.order.line.order_id')
def ver_B01(c):
    e = ESP['B01']; exp = set()
    for x in e['entidades_observadas']:
        k, v = x.split(':', 1)
        if k == 'restriccion_fk': exp.add('restriccion:' + v)
        elif k == 'fila_metadatos': m = re.match(r'ir_model_fields\((.*),(.*)\)', v); exp.add('fila_campo:%s.%s' % m.groups())
        else: exp.add(x)
    alias = {'clase_python': 'clase_python', 'fichero_y_linea_fuente': 'fuente_declaracion'}; nno = {alias[x.split(' ')[0]] for x in e['entidades_no_observadas']}
    obs = {ext(x) for x in c['observados']}; der = {ext(k): v for k, v in c['derivacion'].items()}
    ok = obs == exp and len(exp) == len(c['observados']) and set(c['no_observados']) == nno and all(v['estado'] == 'no observado' for v in c['no_observados'].values()) \
        and set(der) == exp - {'campo:sale.order.line.order_id'} and all(d['regla'] and d['version'] and d['premisas'] for d in der.values())
    return ok, None if ok else 'observados/no observados/derivación distintos del oráculo'
# ---------------- B02 ----------------
def calc_B02(r):
    ms = sorted(y for y, _, _ in r.vecinos('tabla:public.ir_actions', 'almacena_en', 'destino', 'origen')); g = collections.defaultdict(list)
    for p, _, _ in r.instancias('almacena_en'): d = dict(p); g[d['destino']].append(d['origen'])
    comp = {nombre_de(k).split('.', 1)[1]: sorted(nombre_de(x) for x in v) for k, v in g.items() if len(v) > 1}
    sin = sorted(nombre_de(m) for m in r.sujetos('modelo') if m.startswith('modelo:ir.actions.') and (ts := Q.tablas_de_modelo(r, nombre_de(m))) and all(not Q.secuencias_propias(r, nombre_de(t).split('.', 1)[1]) for t in ts))
    return dict(modelos=[nombre_de(m) for m in ms], entidades_fisicas=len(r.buscar('tabla', 'nombre', J('ir_actions'))), tablas_compartidas=comp, sin_secuencia_propia=sin)
def ver_B02(x):
    e = ESP['B02']; ok = x['modelos'] == e['modelos_con_tabla_ir_actions'] and x['entidades_fisicas'] == e['entidades_fisicas'] and x['tablas_compartidas'] == e['tablas_compartidas_totales'] and x['sin_secuencia_propia'] == e['modelos_sin_secuencia_propia_en_id']
    return ok, None if ok else 'modelos, tablas compartidas o lista de 5 sin secuencia distintas'
# ---------------- B03 ----------------
def calc_B03(r):
    res = collections.defaultdict(lambda: dict(modelo=None, campos=[]))
    for p, aj, _ in r.instancias('relacion_m2m'):
        d = dict(p); a = json.loads(aj); tb = d['tabla']
        ms = [m for m, _, _ in r.vecinos(tb, 'almacena_en', 'destino', 'origen') if r.props(m).get('auto', {}).get('true') and r.props(m).get('abstracto', {}).get('false')]
        if ms: res[nombre_de(tb).split('.', 1)[1]]['campos'].append('%s(%s,%s)' % (nombre_de(d['campo']), a['columna1'], a['columna2'])); res[nombre_de(tb).split('.', 1)[1]]['modelo'] = nombre_de(ms[0])
    return {k: dict(modelo=v['modelo'], campos_many2many=sorted(v['campos'])) for k, v in sorted(res.items())}
def ver_B03(x): ok = x == ESP['B03']['tablas_que_son_modelo_y_relacion']; return ok, None if ok else 'tablas modelo+relación distintas'
# ---------------- B04 / B05 ----------------
def calc_B04(r): S = Q.seleccion(r, 'campo', modelo='res.users', heredado=True); return sorted(nombre_de(s)[len('res.users.'):] for s in S if Q.valor1(r, s, 'tipo') in REL)
def ver_B04(x): ok = x == ESP['B04']['campos_relacionales_heredados']; return ok, None if ok else 'lista de heredados distinta'
def calc_B05(r): return sorted(nombre_de(y) for y, _, _ in r.vecinos('campo:sale.order.line.order_id', 'inversa_de', 'destino', 'origen'))
def ver_B05(x): ok = x == ESP['B05']['inversas']; return ok, None if ok else 'inversas distintas'
# ---------------- B06a / B06b ----------------
def calc_B06a(r):
    ms = {m for m in r.sujetos('modelo') if r.props(m).get('auto', {}).get('true') and r.props(m).get('abstracto', {}).get('false')}; n = {}
    for c in sorted(Q.seleccion(r, 'campo', tipo='many2one', almacenado=True)):
        if r._k('modelo:' + Q.valor1(r, c, 'modelo')) not in ms: continue
        cols = [y for y, _, _ in r.vecinos(c, 'almacena_columna', 'origen', 'destino')]
        if cols and not any(Q.valor1(r, rs, 'tipo') == 'f' for col in cols for rs, _, _ in r.vecinos(col, 'restringe', 'origen', 'destino')):
            n[nombre_de(c)] = 'company_dependent' if Q.valor1(r, c, 'company_dependent') is True else ('comodelo_ir_actions' if Q.valor1(r, c, 'comodelo') == 'ir.actions.actions' else 'otro')
    return dict(sin_fk=n, pseudorrelaciones=sorted(nombre_de(s) for t in ('reference', 'many2one_reference') for s in Q.seleccion(r, 'campo', tipo=t)))
SUPL = pathlib.Path(__file__).resolve().parents[1] / 'Oraculo_suplementario_B06a.json'
def ver_B06a(x):
    e = ESP['B06a']; sup = json.loads(SUPL.read_text(encoding='utf8'))['sin_fk'] if SUPL.exists() else None; n = x['sin_fk']; ok = len(n) == e['many2one_almacenados_sin_fk'] and set(e['muestra']) <= set(n) and collections.Counter(n.values()) == collections.Counter(company_dependent=40, comodelo_ir_actions=8) and not (set(n) & set(x['pseudorrelaciones'])) and sup is not None and n == sup
    return ok, None if ok else 'conjunto de 48, muestra, motivos exactos (40+8), motivo por campo (oráculo suplementario independiente) o disyunción con B06b incumplidos'
def calc_B06b(r): return sorted('%s:%s' % (nombre_de(s), Q.valor1(r, s, 'tipo')) for t in ('reference', 'many2one_reference') for s in Q.seleccion(r, 'campo', tipo=t))
def ver_B06b(x): ok = x == ESP['B06b']['pseudorrelaciones']; return ok, None if ok else 'pseudorrelaciones distintas'
# ---------------- B08 ----------------
def calc_B08(r): return Q.reconciliar_restricciones(r)
def ver_B08(res):
    e = ESP['B08']; ok = sorted(x['valor'] for x in res) == e['metadatos_sin_objeto_fisico'] and all(x['clase'] == e['clase_esperada'] and x['afirma_existencia_actual'] is False for x in res)
    return ok, None if ok else 'filas o clase distintas de las esperadas / afirma existencia actual'
# ---------------- B09 ----------------
def calc_B09(r):
    est = {x: Q.correspondencias(r, 'columna:public.' + x, 'almacena_columna', 'ent') for x in ESP['B09']['desconocidos']}; sin = Q.columnas_sin_campo(r, tablas_modelo(r))
    return dict(estados={k: v['estado'] for k, v in est.items()}, motivos={k: v['motivo'] for k, v in est.items()}, control=Q.correspondencias(r, 'columna:public.res_partner.name', 'almacena_columna', 'ent')['estado'], columnas_sin_campo=[ext(c) for c in sin])
def ver_B09(x):
    e = ESP['B09']['desconocidos']; esp = {'columna:public.' + c for c in e}; ok = all(x['estados'][c] == 'no observado' for c in e) and x['control'] == 'valor' and esp <= set(x['columnas_sin_campo'])
    return ok, None if ok else 'las 7 columnas no devuelven «no observado» o el control no devuelve valor'
# ---------------- B11 / B13 ----------------
def calc_B11(r): return dict(fk=len(Q.seleccion(r, 'restriccion', tipo='f', al_borrar='c')), m2o=len(Q.seleccion(r, 'campo', tipo='many2one', ondelete_efectivo='cascade')), efecto=Q.no_observable('efecto_real'))
def ver_B11(x): e = ESP['B11']; ok = x['fk'] == e['fk_on_delete_cascade_catalogo'] and x['m2o'] == e['many2one_ondelete_cascade_07_01'] and x['efecto']['estado'] == 'no observable'; return ok, None if ok else 'conteos o estado de efecto real'
def calc_B13(r): return Q.no_observable('autorizacion')
def ver_B13(x): ok = x['estado'] == 'no observable'; return ok, None if ok else 'autorización no marcada como no observable'
# ---------------- B12 ----------------
def calc_B12(r): s = 'indice:public.account_account__account_type_index'; return {p: Q.valor1(r, s, p) for p in ('metodo', 'unico', 'valido', 'parcial', 'columnas', 'definicion')}
def ver_B12(g):
    e = ESP['B12']; ok = all(g[k] == e[k] for k in ('metodo', 'unico', 'valido', 'parcial', 'columnas', 'definicion')); return ok, None if ok else 'definición de índice distinta'
def mut_B12(C):   # copia del índice con OTRA columna (mismo nombre): el evaluador debe rechazarla
    for x in C['indices']:
        if x[3] == 'account_account__account_type_index': x[11] = ['company_id']; x[9] = x[9].replace('(account_type)', '(company_id)')
    return C
# ---------------- B14 ----------------
def calc_B14(r):
    fk = 'restriccion:public.sale_order_line.sale_order_line_order_id_fkey'; c = 'campo:sale.order.line.order_id'; p1, p2, d = Q.procedencia(r, fk, 'al_borrar'), Q.procedencia(r, c, 'ondelete_efectivo'), Q.declaracion(r, c, 'declaracion_ondelete')
    return dict(catalogo=[(x['valor'], x['fuente'], x['archivo'], x['localizador'], x['sha256']) for x in p1], registro=[(x['valor'], x['fuente'], x['archivo'], x['localizador'], x['sha256']) for x in p2], declaracion=d)
def ver_B14(x):   # incluye la verificación de evidencia (re-hash de los archivos): NO entra en la latencia de consulta
    e = ESP['B14']; ok = {v[0] for v in x['catalogo']} == {e['valor_catalogo']} and {v[1] for v in x['catalogo']} == {'fisico'} and e['fuente_catalogo'].split(':')[0] == pathlib.Path(x['catalogo'][0][2]).name and x['catalogo'][0][3].startswith(e['fuente_catalogo'].split(':')[1]) \
         and {v[0] for v in x['registro']} == {e['valor_registro_ondelete_efectivo']} and 'registro' in {v[1] for v in x['registro']} and all(Q.integridad(dict(archivo=v[2], sha256=v[4])) for v in x['catalogo'] + x['registro'])   and x['declaracion']['estado'] == 'no observado'
    return ok, None if ok else 'procedencia, localizador, integridad o declaración no observada'
# ---------------- B18 (sintético, representación propia) ----------------
def calc_B18(r): return sorted(ext(x) for x in r.sujetos('tabla') + r.sujetos('restriccion'))
def ver_B18(x):
    e = ESP['B18']; ok = x == sorted(['tabla:public.res_partner', 'tabla:otro.res_partner', 'restriccion:public.res_partner.res_partner_pkey', 'restriccion:otro.res_partner.res_partner_pkey']) and len(x) == e['entidades_esperadas']
    return ok, None if ok else 'las 4 identidades (esquema incluido) no son las esperadas'
PRUEBAS = [('B01', calc_B01, ver_B01, 'main'), ('B02', calc_B02, ver_B02, 'main'), ('B03', calc_B03, ver_B03, 'main'), ('B04', calc_B04, ver_B04, 'main'), ('B05', calc_B05, ver_B05, 'main'), ('B06a', calc_B06a, ver_B06a, 'main'),
           ('B06b', calc_B06b, ver_B06b, 'main'), ('B08', calc_B08, ver_B08, 'main'), ('B09', calc_B09, ver_B09, 'main'), ('B12', calc_B12, ver_B12, 'main'), ('B14', calc_B14, ver_B14, 'main'), ('B18', calc_B18, ver_B18, 'b18')]
FUTURAS = [('B11', calc_B11, ver_B11, 'main'), ('B13', calc_B13, ver_B13, 'main')]
def suite(C, K, O):
    K18, O18 = CT.sintetico('B18'); return dict(main=construir(C, K, O), b18=construir(C, K18, O18))
def correr(S, tests=PRUEBAS):
    """Latencia = solo calc_Bxx (consulta). La verificación contra el oráculo se mide aparte y NO entra en la latencia."""
    out = {}
    for n, calc, ver, rep in tests:
        t = time.perf_counter()
        try: resp = calc(S[rep]); tc = time.perf_counter() - t; t = time.perf_counter(); ok, mot = ver(resp); tv = time.perf_counter() - t
        except Exception as ex: resp = 'EXCEPCIÓN %s: %s' % (type(ex).__name__, ex); ok, mot = False, 'excepción'; tc = time.perf_counter() - t; tv = 0.0
        out[n] = dict(ok=bool(ok), motivo=mot, modalidad=MODALIDAD.get(n), resp=resp, s_consulta=tc, s_verificacion=tv)
    return out
if __name__ == '__main__':
    K, O = CT.construir(); print('obs', len(O))
    for C in CAND:
        res = correr(suite(C, K, O), PRUEBAS + FUTURAS); print(C.nombre, {n: v['ok'] for n, v in res.items()})
        for n, v in res.items():
            if not v['ok']: print('  FALLA', n, v['motivo'], str(v['resp'])[:400])
def resp_canon(res): return J({n: dict(ok=v['ok'], resp=v['resp']) for n, v in res.items()})
def ver_B23(antes, despues):
    """Respuestas COMPLETAS (no recuentos) idénticas antes y después de serializar→deserializar."""
    ok = bool(antes) and resp_canon(antes) == resp_canon(despues); return ok, None if ok else 'alguna respuesta difiere'
