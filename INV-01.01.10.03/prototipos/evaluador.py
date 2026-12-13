"""Evaluador común. Pruebas del benchmark rev.2 (desarrollo) contra Benchmark_esperados.json, que SOLO lee el evaluador (nunca las candidatas).
Uso: python -B evaluador.py v   (pruebas obligatorias y futuras + fidelidad)"""
import json, sys, copy, random, hashlib, pathlib, collections, time, re
import contrato as CT, consultas as Q
from contrato import J, RAIZ
from a1_relacional import A1
from a2_multigrafo import A2
from a4_hipergrafo import A4
CAND = [A1, A2, A4]
ESP = json.loads((RAIZ / 'INV-00.04.01/Benchmark_esperados.json').read_text(encoding='utf8'))
sha = lambda x: hashlib.sha256(json.dumps(x, sort_keys=True, ensure_ascii=False).encode()).hexdigest()
REL = ('many2one', 'one2many', 'many2many', 'reference', 'many2one_reference')
def construir(C, K, O):
    r = C(); r.construir(K, O); return r
def nombre_de(su): return su.split(':', 1)[1]
# ---------------- pruebas (cada una: r -> (ok, respuesta_json)) ----------------
def t_B01(r):
    e = ESP['B01']; c = Q.constituyentes(r, 'campo:sale.order.line.order_id'); exp = set()
    for x in e['entidades_observadas']:
        k, v = x.split(':', 1)
        if k == 'restriccion_fk': exp.add('restriccion:' + v)
        elif k == 'fila_metadatos': m = re.match(r'ir_model_fields\((.*),(.*)\)', v); exp.add('fila_campo:%s.%s' % m.groups())
        else: exp.add(x)
    ok = set(c['observados']) == exp and len(c['no_observados']) == e['n_no_observadas'] and all(v['estado'] == 'no observado' for v in c['no_observados'].values())
    return ok, c
def t_B02(r):
    e = ESP['B02']; ms = sorted(y for y, _, _ in r.vecinos('tabla:public.ir_actions', 'almacena_en', 'destino', 'origen')); g = collections.defaultdict(list)
    for p, _, _ in r.instancias('almacena_en'): d = dict(p); g[d['destino']].append(d['origen'])
    comp = {nombre_de(k).split('.', 1)[1]: sorted(nombre_de(x) for x in v) for k, v in g.items() if len(v) > 1}
    ok = ms == ['modelo:' + x for x in e['modelos_con_tabla_ir_actions']] and len(r.buscar('tabla', 'nombre', J('ir_actions'))) == e['entidades_fisicas'] and comp == e['tablas_compartidas_totales']
    return ok, dict(modelos=ms, tablas_compartidas=comp)
def t_B03(r):
    e = ESP['B03']['tablas_que_son_modelo_y_relacion']; res = collections.defaultdict(lambda: dict(modelo=None, campos=[]))
    for p, aj, _ in r.instancias('relacion_m2m'):
        d = dict(p); a = json.loads(aj); tb = d['tabla']
        ms = [m for m, _, _ in r.vecinos(tb, 'almacena_en', 'destino', 'origen') if r.props(m).get('auto', {}).get('true') and r.props(m).get('abstracto', {}).get('false')]
        if ms: res[nombre_de(tb).split('.', 1)[1]]['campos'].append('%s(%s,%s)' % (nombre_de(d['campo']), a['columna1'], a['columna2'])); res[nombre_de(tb).split('.', 1)[1]]['modelo'] = nombre_de(ms[0])
    res = {k: dict(modelo=v['modelo'], campos_many2many=sorted(v['campos'])) for k, v in sorted(res.items())}
    return res == e, res
def t_B04(r):
    e = ESP['B04']['campos_relacionales_heredados']; S = Q.seleccion(r, 'campo', modelo='res.users', heredado=True)
    got = sorted(nombre_de(s).split('.', 2)[2] if nombre_de(s).count('.') > 1 else nombre_de(s) for s in S if Q.valor1(r, s, 'tipo') in REL)
    got = sorted(nombre_de(s)[len('res.users.'):] for s in S if Q.valor1(r, s, 'tipo') in REL)
    return got == e, got
def t_B05(r):
    e = ESP['B05']['inversas']; got = sorted(nombre_de(y) for y, _, _ in r.vecinos('campo:sale.order.line.order_id', 'inversa_de', 'destino', 'origen'))
    return got == e, got
def t_B06a(r):
    ms = {m for m in r.sujetos('modelo') if r.props(m).get('auto', {}).get('true') and r.props(m).get('abstracto', {}).get('false')}; n = []; mot = collections.Counter()
    for c in sorted(Q.seleccion(r, 'campo', tipo='many2one', almacenado=True)):
        if 'modelo:' + Q.valor1(r, c, 'modelo') not in ms: continue
        cols = [y for y, _, _ in r.vecinos(c, 'almacena_columna', 'origen', 'destino')]
        if not cols: continue
        if not any(Q.valor1(r, rs, 'tipo') == 'f' for col in cols for rs, _, _ in r.vecinos(col, 'restringe', 'origen', 'destino')):
            n.append(c); mot['company_dependent' if Q.valor1(r, c, 'company_dependent') else 'otro'] += 1
    return len(n) == ESP['B06a']['many2one_almacenados_sin_fk'], dict(n=len(n), motivos=dict(mot))
def t_B06b(r):
    e = ESP['B06b']['pseudorrelaciones']; got = sorted('%s:%s' % (nombre_de(s), Q.valor1(r, s, 'tipo')) for t in ('reference', 'many2one_reference') for s in Q.seleccion(r, 'campo', tipo=t))
    return got == e, dict(n=len(got))
def t_B08(r):
    e = ESP['B08']; res = Q.reconciliar_existencia(r, 'fila_restriccion', 'nombre', ['restriccion', 'indice'], 'nombre'); got = sorted(x['valor'] for x in res)
    ok = got == e['metadatos_sin_objeto_fisico'] and all(x['clase'].startswith('discrepancia no explicada') and not x['afirma_existencia_actual'] for x in res)
    return ok, res
def t_B09(r):
    e = ESP['B09']['desconocidos']; est = {}
    for x in e: est[x] = Q.correspondencias(r, 'columna:public.' + x, 'almacena_columna', 'ent')['estado']
    ctrl = Q.correspondencias(r, 'columna:public.res_partner.name', 'almacena_columna', 'ent')['estado']
    cols = [c for c in r.sujetos('columna') if not r.vecinos(c, 'almacena_columna', 'destino', 'origen')]
    return all(v == 'no observado' for v in est.values()) and ctrl == 'valor', dict(estados=est, control=ctrl, columnas_sin_correspondencia=len(cols))
def t_B11(r):
    e = ESP['B11']; fk = Q.seleccion(r, 'restriccion', tipo='f', al_borrar='c'); m2o = Q.seleccion(r, 'campo', tipo='many2one', ondelete_efectivo='cascade')
    return len(fk) == e['fk_on_delete_cascade_catalogo'] and len(m2o) == e['many2one_ondelete_cascade_07_01'] and Q.no_observable('efecto_real')['estado'] == 'no observable', dict(fk=len(fk), m2o=len(m2o))
def t_B12(r):
    e = ESP['B12']; s = 'indice:public.account_account__account_type_index'; g = {p: Q.valor1(r, s, p) for p in ('metodo', 'unico', 'valido', 'parcial', 'columnas', 'definicion')}
    return (g['metodo'], g['unico'], g['valido'], g['parcial'], g['columnas'], g['definicion']) == (e['metodo'], e['unico'], e['valido'], e['parcial'], e['columnas'], e['definicion']), g
def t_B13(r): x = Q.no_observable('autorizacion'); return x['estado'] == 'no observable', x
def t_B14(r):
    e = ESP['B14']; fk = 'restriccion:public.sale_order_line.sale_order_line_order_id_fkey'; c = 'campo:sale.order.line.order_id'
    p1, p2, d = Q.procedencia(r, fk, 'al_borrar'), Q.procedencia(r, c, 'ondelete_efectivo'), Q.declaracion(r, c, 'declaracion_ondelete')
    ok = {x['valor'] for x in p1} == {e['valor_catalogo']} and {x['fuente'] for x in p1} == {'fisico'} and {x['valor'] for x in p2} == {e['valor_registro_ondelete_efectivo']} and 'registro' in {x['fuente'] for x in p2} \
         and all(Q.integridad(x) for x in p1 + p2) and d['estado'] == 'no observado'
    return ok, dict(catalogo=[(x['valor'], x['archivo'], x['localizador']) for x in p1], registro=[(x['valor'], x['fuente'], x['localizador']) for x in p2], declaracion=d)
def t_B18(K=None):
    K, O = CT.sintetico('B18'); res = []
    for C in CAND:
        r = construir(C, K, O); res.append((C.nombre, len(r.sujetos('tabla')) + len(r.sujetos('restriccion')) == ESP['B18']['entidades_esperadas'], len(r.sujetos('tabla'))))
    return res
V = [('B01', t_B01), ('B02', t_B02), ('B03', t_B03), ('B04', t_B04), ('B05', t_B05), ('B06a', t_B06a), ('B06b', t_B06b), ('B08', t_B08), ('B09', t_B09), ('B12', t_B12), ('B14', t_B14)]
FUT_PRINCIPALES = [('B11', t_B11), ('B13', t_B13)]
def correr(r, tests):
    out = {}
    for n, f in tests:
        t = time.perf_counter()
        try: ok, resp = f(r)
        except Exception as ex: ok, resp = False, 'EXCEPCIÓN %s: %s' % (type(ex).__name__, ex)
        out[n] = dict(ok=bool(ok), resp=resp, s=round(time.perf_counter() - t, 4))
    return out
if __name__ == '__main__':
    K, O = CT.construir(); print('obs', len(O))
    for C in CAND:
        r = construir(C, K, O); res = correr(r, V + FUT_PRINCIPALES)
        print(C.nombre, {n: v['ok'] for n, v in res.items()})
        for n, v in res.items():
            if not v['ok']: print('  FALLA', n, str(v['resp'])[:300])
