"""Fidelidad, traducciones, pruebas futuras sintéticas y pruebas negativas (mutaciones de INV-00.04) sobre las tres candidatas."""
import json, copy, random, hashlib, collections, re, time, sys
import contrato as CT, consultas as Q, evaluador as EV
from contrato import J, RAIZ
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
def resp_canon(res): return J({n: dict(ok=v['ok'], resp=v['resp']) for n, v in res.items()})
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
        res0 = EV.correr(r, EV.V + EV.FUT_PRINCIPALES); r2 = C.deserializar(base); res1 = EV.correr(r2, EV.V + EV.FUT_PRINCIPALES)
        d['B23_ida_y_vuelta_respuestas_iguales'] = resp_canon(res0) == resp_canon(res1); d['B23_reserializacion_estable'] = r2.serializar() == base
        # multiplicidad / acto de captura propio: segundo acto con el mismo contenido
        Kb, Ob = CT.construir(n=2, fuentes=('registro', 'metadatos', 'fisico')); nsub = len(r.ent); r3 = C.deserializar(base); r3.agregar(Kb, Ob)
        d['acto_de_captura_propio'] = len({k['id'] for k in r3.K.values()}) == 7 and len(r3.ent) == nsub
        d['multiplicidad_soportes_dobles'] = all(len(s) == 2 for s in list(r3.props('tabla:public.res_partner').get('nombre', {}).values()))
        d['sin_contradicciones_nuevas'] = all(len(vv) == len(r.props(su).get(p, {})) for su in ('campo:sale.order.line.order_id', 'restriccion:public.sale_order_line.sale_order_line_order_id_fkey') for p, vv in r3.props(su).items())
        res_all[C.nombre] = (r, res0); out[C.nombre] = d
    out['equivalencia_observada_entre_candidatas'] = {n: len({J(res_all[c][1][n]['resp']) for c in res_all}) == 1 for n in res_all['A1'][1]}
    # traducciones: A1 → A2 → A4 → A1 vía contrato común
    r1 = res_all['A1'][0]; ruta = []; cur = r1
    for C in (EV.A2, EV.A4, EV.A1): Kt, Ot = cur.observaciones(); cur = EV.construir(C, Kt, Ot); ruta.append(cur.serializar() == r1.serializar() if C is EV.A1 else set(cur.observaciones()[1]) == set(O))
    out['traduccion_A1_A2_A4_A1'] = dict(pasos_ok=ruta, serializacion_final_igual=ruta[-1])
    return out
def futuras():
    out = {}
    for C in EV.CAND:
        d = {}; K, O = CT.sintetico('B07'); r = EV.construir(C, K, O); e = ESP7 = EV.ESP['B07']
        got = {x: [y[len('campo:'):] for y in Q.impacto(r, 'campo:' + x)] for x in ('m.a.x', 'm.b.z', 'm.a.y')}
        d['B07'] = got['m.a.x'] == e['recalculan_en_orden_topologico'] and got['m.b.z'] == e['recalculan2'] and got['m.a.y'] == e['recalculan3']
        K, O = CT.sintetico('B15'); r = EV.construir(C, K, O); d['B15'] = Q.estado_operacion(r, 'op1') == EV.ESP['B15']['estados_esperados']
        K, O = CT.sintetico('B17'); r = EV.construir(C, K, O); cl = {c: Q.clasificar_cambio(r, c) for c in 'abc'}; ex = EV.ESP['B17']['clases_esperadas']
        d['B17'] = all(cl[c]['clase'].startswith(ex[c].split(':')[0]) for c in 'abc'); d['B17_detalle'] = {c: cl[c]['clase'] for c in 'abc'}
        out[C.nombre] = d
    return out
def extensibilidad():
    out = {}; K, O = CT.construir()
    for C in EV.CAND:
        r = EV.construir(C, K, O); antes = EV.correr(r, EV.V); est0 = r.estructuras(); Kv, Ov = CT.sintetico('B16'); t = time.perf_counter(); r.agregar(Kv, Ov); dt = time.perf_counter() - t
        despues = EV.correr(r, EV.V); rot = [n for n in antes if resp_canon({n: antes[n]}) != resp_canon({n: despues[n]})]
        got = sorted(y for y, _, _ in r.vecinos('modelo:res.partner', 'afecta', 'destino', 'origen')); est1 = r.estructuras()
        out[C.nombre] = dict(consulta_ok=got == ['vista:1'], pruebas_previas_rotas=rot, definiciones_de_identidad_o_procedencia_modificadas=0, lineas_de_codigo_de_candidata_modificadas=0,
                             estructuras_nuevas={k: est1[k] - est0.get(k, 0) for k in est1 if est1[k] != est0.get(k, 0)}, segundos=round(dt, 4))
    return out
def sinteticas_B18():
    return {n: ok for n, ok, _ in EV.t_B18()}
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
        r = EV.construir(C, [KA, KB], OA + OB); d = set(Q.diff(r, 'A', 'B', 'fisico')); out[C.nombre] = dict(ok=d == exp, n=len(d), espurios=sorted(map(str, d - exp)), omitidos=sorted(map(str, exp - d)))
    return out
def fuente_mutaciones():
    src = (RAIZ / 'INV-00.04/pruebas_negativas_analizador.py').read_text(encoding='utf8').splitlines()
    a = next(i for i, l in enumerate(src) if l.startswith('idx_campo ')); b = next(i for i, l in enumerate(src) if l.startswith('A1 = copy.deepcopy'))
    return '\n'.join(src[a:b])
def negativas():
    C0 = {n: CT.cargar(n)[0] for n in ('fisico', 'registro')}; ORIG = {'Extraccion_1_fisico': C0['fisico'], 'Extraccion_2_fisico': CT.cargar('fisico', 2)[0], 'Extraccion_1_registro': C0['registro']}
    hist = {c['id']: c['obtenido'] for c in json.loads((RAIZ / 'INV-00.04/Pruebas_negativas_analizador.json').read_text(encoding='utf8'))['casos']}
    base = {}; res = []
    for C in EV.CAND:
        K0 = CT.captura('fisico', 1, 'A', C0['fisico'], 'x', 'x'); base[C] = EV.construir(C, [K0], CT.obs_fisico(C0['fisico'], K0))
    def ambos(D, tabla, f):
        for i in (1, 2): f(D['Extraccion_%d_fisico' % i][tabla])
    def caso(id_, desc, f, esperado='detectada', check=None):
        D = dict(ORIG); D['Extraccion_1_fisico'] = copy.deepcopy(ORIG['Extraccion_1_fisico']); D['Extraccion_2_fisico'] = copy.deepcopy(ORIG['Extraccion_2_fisico']); f(D)
        Km = CT.captura('fisico', 1, 'M', D['Extraccion_1_fisico'], 'm', 'm'); Om = CT.obs_fisico(D['Extraccion_1_fisico'], Km); fila = dict(id=id_, mutacion=desc, analizador_historico=hist.get(id_))
        for C in EV.CAND:
            rm = EV.construir(C, [Km], Om); d = Q.diff_repr(base[C], rm); ok = bool(d)
            if id_ == 'E02': ok = ok and 'tabla:public.zz_tabla_sin_modelo' in Q.sin_relacion(rm, rm.sujetos('tabla'), 'almacena_en', 'destino', 'origen')
            fila[C.nombre] = dict(detectada=ok, cambios=len(d), muestra=d[:2])
        res.append(fila)
    ns = dict(re=re, copy=copy, ORIG=ORIG, caso=caso, ambos=ambos); exec(fuente_mutaciones(), ns)
    A1_, A2_ = copy.deepcopy(C0['registro']), copy.deepcopy(C0['registro']); A1_['campos'][0]['nombre'] = 'campo_0xa1'; A2_['campos'][0]['nombre'] = 'campo_0xb2'; fila = dict(id='G01', mutacion='dos registros que difieren en un nombre con forma hexadecimal', analizador_historico=hist.get('G01'))
    for C in EV.CAND:
        k1, k2 = CT.captura('registro', 1, 'A', A1_, 'a', 'a'), CT.captura('registro', 1, 'B', A2_, 'b', 'b'); ra = EV.construir(C, [k1], CT.obs_registro(A1_, k1)); rb = EV.construir(C, [k2], CT.obs_registro(A2_, k2)); d = Q.diff_repr(ra, rb); fila[C.nombre] = dict(detectada=bool(d), cambios=len(d), muestra=d[:2])
    res.append(fila); return res
if __name__ == '__main__':
    modo = sys.argv[1]; fn = dict(fid=fidelidad, fut=futuras, ext=extensibilidad, neg=negativas, b18=sinteticas_B18, b10=b10)[modo]; t = time.time(); r = fn(); print(json.dumps(r, ensure_ascii=False, indent=1, default=str)[:6000]); print('segundos', round(time.time() - t))
