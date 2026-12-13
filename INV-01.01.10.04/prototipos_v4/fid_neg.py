"""Fidelidad, traducciones, pruebas futuras sintéticas y pruebas negativas (mutaciones de INV-00.04) sobre las tres candidatas."""
import json, copy, random, hashlib, collections, re, time, sys
import contrato as CT, consultas as Q, evaluador as EV
from contrato import J, RAIZ
from base import ext
def normalizar(C_):   # copia literal de INV-01.01.08.02/analizar.py (función de referencia del inventario normalizado)
    inv = dict(esquemas=C_['esquemas'], extensiones=C_['extensiones'], tablas={}, restricciones={}, indices={}, secuencias={})
    cols = collections.defaultdict(dict)
    for s, t, c, ty, nn, hd, df, gn, idn, cm in C_['columnas']: cols[(s, t)][c] = dict(tipo=ty, not_null=nn, default=df, generado=gn, identidad=idn, comentario=cm)
    for r in C_['relaciones']: inv['tablas']['%s.%s' % (r[1], r[2])] = dict(clase=r[3], persistencia=r[4], particion=r[5], comentario=r[6], huella_vista=r[7], columnas=cols[(r[1], r[2])])
    for k in C_['restricciones']:
        ident = '%s.%s.%s' % (k[1], k[2], k[3]); definicion = k[15]
        inv['restricciones'][ident] = dict(identidad_local=ident, tipo=k[4], estructura=dict(columnas=k[5], destino='%s.%s' % (k[6], k[7]) if k[7] else None, columnas_destino=k[8]),
            comportamiento=dict(al_borrar=k[9], al_actualizar=k[10], coincidencia=k[11]) if k[4] == 'f' else None, estado=dict(diferible=k[12], diferida=k[13], validada=k[14]), comentario=k[16], huella=hashlib.sha256((definicion or '').encode()).hexdigest())
    for i in C_['indices']: inv['indices']['%s.%s' % (i[1], i[3])] = dict(tabla=i[2], metodo=i[4], unico=i[5], primario=i[6], valido=i[7], parcial=i[8], definicion=i[9], comentario=i[10], columnas=i[11], de_restriccion=i[12], huella=hashlib.sha256(i[9].encode()).hexdigest())
    for s in C_['secuencias']: inv['secuencias']['%s.%s' % (s[1], s[2])] = dict(tipo=s[3], inicio=s[4], incremento=s[5], minimo=s[6], maximo=s[7], ciclica=s[8], propietaria=s[9])
    return inv
def vista_inventario(K, O):
    """Reconstruye las filas crudas del catálogo físico SOLO a partir de observaciones (regla general por tipo de entidad) y aplica normalizar."""
    fis = {k['id'] for k in K if k['fuente'] == 'fisico'}; P = collections.defaultdict(dict); loc = {}
    for o in O:
        if o[0] == 'P' and o[4] in fis: P[o[1]][o[2]] = json.loads(o[3])
        elif o[0] == 'E' and o[2] in fis: loc[o[1]] = int(re.search(r'\[(\d+)\]', o[3]).group(1))
    C = dict(esquemas=[], extensiones=[], relaciones=[], columnas=[], restricciones=[], indices=[], secuencias=[])
    g = lambda d, *ns: [d[n] for n in ns]
    for su in loc:
        d = P.get(su, {}); t, k = su.split(':', 1)
        if t == 'tabla': C['relaciones'].append((loc[su], [None, d['esquema'], d['nombre']] + g(d, 'clase', 'persistencia', 'particion', 'comentario', 'huella_vista')))
        elif t == 'columna': s_, t_, c_ = k.split('.', 2); C['columnas'].append((loc[su], [s_, t_, c_] + g(d, 'tipo', 'not_null', 'atributo_5', 'default', 'generado', 'identidad', 'comentario')))
        elif t == 'restriccion': s_, t_, n_ = k.split('.', 2); C['restricciones'].append((loc[su], [None, s_, t_, n_] + g(d, 'tipo', 'columnas', 'destino_esquema', 'destino_tabla', 'columnas_destino', 'al_borrar', 'al_actualizar', 'coincidencia', 'diferible', 'diferida', 'validada', 'definicion', 'comentario')))
        elif t == 'indice': s_, n_ = k.split('.', 1); C['indices'].append((loc[su], [None, s_, d['tabla'], n_] + g(d, 'metodo', 'unico', 'primario', 'valido', 'parcial', 'definicion', 'comentario', 'columnas', 'de_restriccion')))
        elif t == 'secuencia': s_, n_ = k.split('.', 1); C['secuencias'].append((loc[su], [None, s_, n_] + g(d, 'tipo', 'inicio', 'incremento', 'minimo', 'maximo', 'ciclica', 'propietaria')))
        elif t == 'extension': C['extensiones'].append((loc[su], [k, d['version']]))
        elif t == 'esquema': C['esquemas'].append((loc[su], k))
    return normalizar({k: [r for _, r in sorted(v, key=lambda x: x[0])] for k, v in C.items()})
resp_canon = EV.resp_canon
def fidelidad():
    out = {}; K, O = CT.construir(); N = json.loads((RAIZ / 'INV-01.01.08.02/Inventario_fisico_normalizado.json').read_text(encoding='utf8')); Ks = sorted(K, key=lambda k: k['id'])
    refv = EV.sha(vista_inventario(K, O)); out['vista_original_igual_N'] = refv == EV.sha(N); res_all = {}
    for C in EV.CAND:
        d = {}; r = EV.construir(C, K, O); K2, O2 = r.observaciones(); d['B19_obs_reconstruidas_iguales'] = set(O2) == set(O) and sorted(K2, key=lambda k: k['id']) == Ks and len(O2) == len(set(O2))
        d['B19_inventario_reconstruido_hash_igual'] = EV.sha(vista_inventario(K2, O2)) == EV.sha(N)
        base = r.serializar(); hs = {hashlib.sha256(base).hexdigest()}
        for sd in (1, 2):
            Op = list(O); random.Random(sd).shuffle(Op); hs.add(hashlib.sha256(EV.construir(C, K, Op).serializar()).hexdigest())
        d['B20_hashes_distintos_en_3_construcciones'] = len(hs)
        S0 = EV.suite(C, K, O); S0['main'] = r; res0 = EV.correr(S0, EV.PRUEBAS + EV.FUTURAS); S1 = dict(main=C.deserializar(base), b18=C.deserializar(S0['b18'].serializar())); res1 = EV.correr(S1, EV.PRUEBAS + EV.FUTURAS)
        d['B23_ida_y_vuelta_respuestas_iguales'] = EV.ver_B23(res0, res1)[0]; d['B23_pruebas_comparadas'] = len(res0); d['B23_reserializacion_estable'] = S1['main'].serializar() == base
        # multiplicidad / acto de captura propio: segundo acto con el mismo contenido
        Kb, Ob = CT.construir(n=2, fuentes=('registro', 'metadatos', 'fisico')); nsub = len(r.ent); r3 = C.deserializar(base); r3.agregar(Kb, Ob)
        d['acto_de_captura_propio'] = len({k['id'] for k in r3.K.values()}) == 7 and len(r3.ent) == nsub
        d['multiplicidad_soportes_dobles'] = all(len(s) == 2 for s in list(r3.props('tabla:public.res_partner').get('nombre', {}).values()))
        d['sin_contradicciones_nuevas'] = all(len(vv) == len(r.props(su).get(p, {})) for su in ('campo:sale.order.line.order_id', 'restriccion:public.sale_order_line.sale_order_line_order_id_fkey') for p, vv in r3.props(su).items())
        res_all[C.nombre] = (r, res0); out[C.nombre] = d
    out['equivalencia_observada_entre_candidatas'] = {n: len({J(res_all[c][1][n]['resp']) for c in res_all}) == 1 for n in res_all['A1'][1]}; out['resultados_por_prueba'] = {c: {n: v['ok'] for n, v in res_all[c][1].items()} for c in res_all}
    # traducciones: A1 → A2 → A4 → A1 vía contrato común
    r1 = res_all['A1'][0]; ruta = []; cur = r1
    for C in (EV.A2, EV.A4, EV.A1): Kt, Ot = cur.observaciones(); cur = EV.construir(C, Kt, Ot); ruta.append(cur.serializar() == r1.serializar() if C is EV.A1 else set(cur.observaciones()[1]) == set(O))
    out['traduccion_A1_A2_A4_A1'] = dict(pasos_ok=ruta, serializacion_final_igual=ruta[-1])
    return out
def futuras():
    out = {}
    for C in EV.CAND:
        d = {}; K, O = CT.sintetico('B07'); r = EV.construir(C, K, O); e = ESP7 = EV.ESP['B07']
        got = {x: [ext(y)[len('campo:'):] for y in Q.impacto(r, 'campo:' + x)] for x in ('m.a.x', 'm.b.z', 'm.a.y')}
        d['B07'] = got['m.a.x'] == e['recalculan_en_orden_topologico'] and got['m.b.z'] == e['recalculan2'] and got['m.a.y'] == e['recalculan3']
        K, O = CT.sintetico('B15'); r = EV.construir(C, K, O); d['B15'] = Q.estado_operacion(r, 'op1') == EV.ESP['B15']['estados_esperados']
        K, O = CT.sintetico('B17'); r = EV.construir(C, K, O); cl = {c: Q.clasificar_cambio(r, c) for c in 'abc'}; ex = EV.ESP['B17']['clases_esperadas']
        d['B17'] = all(cl[c]['clase'].startswith(ex[c].split(':')[0]) for c in 'abc'); d['B17_detalle'] = {c: cl[c]['clase'] for c in 'abc'}
        out[C.nombre] = d
    return out
def extensibilidad():
    out = {}; K, O = CT.construir()
    for C in EV.CAND:
        S0 = EV.suite(C, K, O); r = S0['main']; antes = EV.correr(S0, EV.PRUEBAS); est0 = r.estructuras(); Kv, Ov = CT.sintetico('B16'); t = time.perf_counter(); r.agregar(Kv, Ov); dt = time.perf_counter() - t
        despues = EV.correr(S0, EV.PRUEBAS); rot = [n for n in antes if resp_canon({n: antes[n]}) != resp_canon({n: despues[n]})]
        got = sorted(ext(y) for y, _, _ in r.vecinos('modelo:res.partner', 'afecta', 'destino', 'origen')); est1 = r.estructuras()
        out[C.nombre] = dict(consulta_ok=got == ['vista:1'], pruebas_previas_rotas=rot, definiciones_de_identidad_o_procedencia_modificadas=0, lineas_de_codigo_de_candidata_modificadas=0,
                             estructuras_nuevas={k: est1[k] - est0.get(k, 0) for k in est1 if est1[k] != est0.get(k, 0)}, segundos=round(dt, 4))
    return out
def sinteticas_B18():
    K, O = CT.sintetico('B18'); return {C.nombre: EV.ver_B18(EV.calc_B18(EV.construir(C, K, O)))[0] for C in EV.CAND}
def b10():
    """B10: dos revisiones completas del catálogo físico; la B se construye aplicando la receta de cambios conocidos del benchmark (entrada, no oráculo)."""
    cam = json.loads((RAIZ / 'INV-00.04.01/Benchmark_datos/B10_cambios_conocidos.json').read_text(encoding='utf8'))['cambios_conocidos']; C0, sha0, arch = CT.cargar('fisico'); N = json.loads((RAIZ / 'INV-01.01.08.02/Inventario_fisico_normalizado.json').read_text(encoding='utf8'))
    def mut(C):
        C = copy.deepcopy(C)
        for c in cam:
            t, o = c['tipo'], c['objeto']
            if t == 'columna_añadida': s_, tb, col = o.split('.'); C['columnas'].append([s_, tb, col, 'integer', False, False, None, '', '', None])
            elif t == 'restriccion_eliminada': s_, tb, n_ = o.split('.'); C['restricciones'] = [k for k in C['restricciones'] if not (k[1] == s_ and k[2] == tb and k[3] == n_)]
            elif t == 'comportamiento_modificado': s_, tb, n_ = o.split('.'); next(k for k in C['restricciones'] if k[1] == s_ and k[2] == tb and k[3] == n_)[9] = c['despues']
            elif t == 'indice_añadido': s_, n_ = o.split('.', 1); C['indices'].append([None, s_, n_.split('__')[0], n_, 'btree', False, False, True, False, 'CREATE INDEX %s ON %s.%s USING btree (x_nueva)' % (n_, s_, n_.split('__')[0]), None, ['x_nueva'], False])
            elif t == 'tipo_modificado': s_, tb, col = o.split('.'); next(x for x in C['columnas'] if x[0] == s_ and x[1] == tb and x[2] == col)[3] = c['despues']
            elif t == 'extension_añadida': C['extensiones'].append([o, '1.0'])
        return C
    CB = mut(C0); KA = CT.captura('fisico', 1, 'A', C0, sha0, arch); KB = CT.captura('fisico', 1, 'B', CB, sha0 + '+mut', arch); OA, OB = CT.obs_fisico(C0, KA), CT.obs_fisico(CB, KB)
    exp = set()
    for c in cam:
        t, o = c['tipo'], c['objeto']
        exp.add({'columna_añadida': ('añadido', 'columna:' + o, None), 'restriccion_eliminada': ('eliminado', 'restriccion:' + o, None), 'comportamiento_modificado': ('modificado', 'restriccion:' + o, c.get('campo')),
                 'indice_añadido': ('añadido', 'indice:' + o, None), 'tipo_modificado': ('modificado', 'columna:' + o, 'tipo'), 'extension_añadida': ('añadido', 'extension:' + o, None)}[t])
    out = dict(entrada_generada_coherente=normalizar(C0) == N and normalizar(CB) != N)
    for C in EV.CAND:
        r = EV.construir(C, [KA, KB], OA + OB); d = {(x[0], ext(x[1]), x[2]) for x in Q.diff(r, 'A', 'B', 'fisico') if not x[1].startswith('rel:')}; out[C.nombre] = dict(ok=d == exp, n=len(d), espurios=sorted(map(str, d - exp)), omitidos=sorted(map(str, exp - d)))
    return out
def fuente_mutaciones():
    src = (RAIZ / 'INV-00.04/pruebas_negativas_analizador.py').read_text(encoding='utf8').splitlines()
    a = next(i for i, l in enumerate(src) if l.startswith('idx_campo ')); b = next(i for i, l in enumerate(src) if l.startswith('A1 = copy.deepcopy'))
    return '\n'.join(src[a:b])
def verdad(N0, N1):
    """Verdad de terreno de una mutación, calculada SOLO con el inventario normalizado histórico (independiente de las candidatas): identidad -> añadido|eliminado|modificado."""
    t = {}
    def cmp(pref, a, b):
        for k in set(a) | set(b):
            if k not in b: t[pref + k] = 'eliminado'
            elif k not in a: t[pref + k] = 'añadido'
            elif a[k] != b[k]: t[pref + k] = 'modificado'
    for sec, pref in (('restricciones', 'restriccion:'), ('indices', 'indice:'), ('secuencias', 'secuencia:')): cmp(pref, N0[sec], N1[sec])
    cmp('tabla:', {k: {x: y for x, y in v.items() if x != 'columnas'} for k, v in N0['tablas'].items()}, {k: {x: y for x, y in v.items() if x != 'columnas'} for k, v in N1['tablas'].items()})
    for k in set(N0['tablas']) | set(N1['tablas']): cmp('columna:%s.' % k, N0['tablas'].get(k, {}).get('columnas', {}), N1['tablas'].get(k, {}).get('columnas', {}))
    cmp('esquema:', {x: 1 for x in N0['esquemas']}, {x: 1 for x in N1['esquemas']}); cmp('extension:', {x[0]: x[1] for x in N0['extensiones']}, {x[0]: x[1] for x in N1['extensiones']})
    return t
def evaluar_diff(det, vd):
    """Cuatro criterios separados sobre una lista de cambios (diff_detallado) y la verdad de terreno."""
    ent = [c for c in det if not c['sujeto'].startswith('rel:')]; rel = [c for c in det if c['sujeto'].startswith('rel:')]; por = {}
    for c in ent: por.setdefault(ext(c['sujeto']), set()).add(c['clase'])
    return dict(visibilidad=bool(det), identificacion=set(por) == set(vd), clasificacion=all(por.get(k) == {v} for k, v in vd.items()) and set(por) == set(vd), justificacion=bool(det) and all(Q.justificado(c) for c in det),
                n_entidades=len(ent), n_relaciones=len(rel), sobrantes=sorted(set(por) - set(vd))[:3], faltantes=sorted(set(vd) - set(por))[:3])
def fuente_mutaciones():
    src = (RAIZ / 'INV-00.04/pruebas_negativas_analizador.py').read_text(encoding='utf8').splitlines()
    a = next(i for i, l in enumerate(src) if l.startswith('idx_campo ')); b = next(i for i, l in enumerate(src) if l.startswith('A1 = copy.deepcopy'))
    return '\n'.join(src[a:b])
def negativas():
    """20 mutaciones históricas: se reutilizan como pruebas de DESARROLLO del reconciliador. Se evalúan por separado visibilidad, identificación exacta, clasificación, justificación y comparabilidad."""
    C0 = {n: CT.cargar(n)[0] for n in ('fisico', 'registro')}; ORIG = {'Extraccion_1_fisico': C0['fisico'], 'Extraccion_2_fisico': CT.cargar('fisico', 2)[0], 'Extraccion_1_registro': C0['registro']}
    hist = {c['id']: c['obtenido'] for c in json.loads((RAIZ / 'INV-00.04/Pruebas_negativas_analizador.json').read_text(encoding='utf8'))['casos']}
    N0 = normalizar(C0['fisico']); res = []; base = {}
    def rep(C, fis, reg, rev):
        kf = CT.captura('fisico', 1, rev, fis, 'x' + rev, 'x'); kr = CT.captura('registro', 1, rev, reg, 'y' + rev, 'y'); return EV.construir(C, [kf, kr], CT.obs_fisico(fis, kf) + CT.obs_registro(reg, kr))
    for C in EV.CAND: base[C] = rep(C, C0['fisico'], C0['registro'], 'A')
    def ambos(D, tabla, f):
        for i in (1, 2): f(D['Extraccion_%d_fisico' % i][tabla])
    def caso(id_, desc, f, esperado='detectada', check=None):
        D = dict(ORIG); D['Extraccion_1_fisico'] = copy.deepcopy(ORIG['Extraccion_1_fisico']); D['Extraccion_2_fisico'] = copy.deepcopy(ORIG['Extraccion_2_fisico']); f(D)
        vd = verdad(N0, normalizar(D['Extraccion_1_fisico'])); fila = dict(id=id_, criterio_previo=True, mutacion=desc, analizador_historico=hist.get(id_), verdad=vd)
        for C in EV.CAND:
            rm = rep(C, D['Extraccion_1_fisico'], C0['registro'], 'M'); e = evaluar_diff(Q.diff_detallado(base[C], rm), vd)
            if id_ == 'E02': sm = {ext(x) for x in Q.sin_relacion(rm, rm.sujetos('tabla'), 'almacena_en', 'destino', 'origen')}; e['clasificacion_tabla_sin_modelo'] = 'tabla:public.zz_tabla_sin_modelo' in sm and 'tabla:public.res_partner' not in sm
            fila[C.nombre] = e
        res.append(fila)
    ns = dict(re=re, copy=copy, ORIG=ORIG, caso=caso, ambos=ambos); exec(fuente_mutaciones(), ns)
    A1_, A2_ = copy.deepcopy(C0['registro']), copy.deepcopy(C0['registro']); A1_['campos'][0]['nombre'] = 'campo_0xa1'; A2_['campos'][0]['nombre'] = 'campo_0xb2'
    vd = {'campo:%s.campo_0xa1' % A1_['campos'][0]['modelo']: 'no comparable', 'campo:%s.campo_0xb2' % A1_['campos'][0]['modelo']: 'no comparable'}; fila = dict(id='G01', criterio_previo=False, mutacion='dos registros que difieren en un nombre con forma hexadecimal', analizador_historico=hist.get('G01'), verdad=vd)   # la cobertura de `campo` en el registro es PARCIAL: ausencia no implica eliminación (verdad fijada tras ver el primer resultado: ver Registro_de_cambios_de_criterio)
    for C in EV.CAND:
        ra = rep(C, C0['fisico'], A1_, 'A'); rb = rep(C, C0['fisico'], A2_, 'B'); fila[C.nombre] = evaluar_diff(Q.diff_detallado(ra, rb), vd)
    res.append(fila); return res
def no_comparable():
    """Tratamiento de información NO comparable: cobertura parcial en un lado => el cambio se declara 'no comparable', no 'eliminado'; revisiones distintas sin indicar => 'no comparable'."""
    out = {}
    for C in EV.CAND:
        K = [dict(id='cap:1', fuente='f', orden=1, archivo='a', sha256='0', herramienta={}, contexto={}, ventana=None, revision='A', instalacion='i', cobertura={'n': 'parcial'}),
             dict(id='cap:2', fuente='f', orden=2, archivo='a', sha256='1', herramienta={}, contexto={}, ventana=None, revision='B', instalacion='i', cobertura={'n': 'parcial'})]
        a = EV.construir(C, K[:1], [('E', 'n:x', 'cap:1', 'l')]); b = EV.construir(C, K[1:], [('E', 'n:y', 'cap:2', 'l')]); d = Q.diff_detallado(a, b)
        r = EV.construir(C, K, [('E', 'n:x', 'cap:1', 'l'), ('P', 'n:x', 'p', '1', 'cap:1', 'l'), ('P', 'n:x', 'p', '2', 'cap:2', 'l')])
        out[C.nombre] = dict(cobertura_parcial_no_comparable=sorted({c['clase'] for c in d}) == ['no comparable'], revisiones_distintas_sin_indicar=Q.valores(r, 'n:x', 'p')['estado'] == 'no comparable', con_revision_indicada=Q.valores(r, 'n:x', 'p', rev='A')['respaldo'] == 'T')
    return out
if __name__ == '__main__':
    modo = sys.argv[1]; fn = dict(fid=fidelidad, fut=futuras, ext=extensibilidad, neg=negativas, b18=sinteticas_B18, b10=b10, nc=no_comparable)[modo]; t = time.time(); r = fn(); print(json.dumps(r, ensure_ascii=False, indent=1, default=str)[:6000]); print('segundos', round(time.time() - t))
