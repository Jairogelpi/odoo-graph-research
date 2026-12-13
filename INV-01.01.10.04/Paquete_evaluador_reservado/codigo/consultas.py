"""Consultas GENERALES sobre la interfaz de una candidata (primitivas: props, buscar, rels, vecinos, alcanzables, instancias). Capa común de conocimiento (A3):
respaldo de Belnap, abstención, cobertura y reconciliación. Ninguna función conoce el benchmark ni valores de referencia."""
import json, hashlib, pathlib
from contrato import NO_EXTRAIDO, NO_OBSERVABLE, CONSTITUYENTES, RAIZ, J
from base import ext, SEP, Abstencion, inst_de
# ---------- conocimiento (A3) ----------
def belnap(pos, neg): return {(0, 0): 'N', (1, 0): 'T', (0, 1): 'F', (1, 1): 'B'}[(int(pos > 0), int(neg > 0))]
def abst(estado, motivo): return dict(estado=estado, motivo=motivo)   # abstención explícita (nunca un nulo)
def en_rev(r, sup, rev, fuente=None): return [x for x in sup if (rev is None or r.K[x[0]]['revision'] == rev) and (fuente is None or r.K[x[0]]['fuente'] == fuente)]
def cobertura(r, clave, rev=None, inst=None):
    """Nivel de cobertura declarado para `clave` por las capturas del alcance (instalación del ámbito y revisión). Sin revisión y con niveles distintos entre revisiones: 'no comparable'. Ámbito ambiguo: 'no comparable'."""
    try: inst = inst or r.ambito_ef()
    except Abstencion: return 'no comparable'
    ks = [k for k in r.K.values() if clave in k['cobertura'] and (rev is None or k['revision'] == rev) and k['instalacion'] == inst]
    if not ks: return 'no evaluada'
    niv = lambda L: 'completa' if all(k['cobertura'][clave] == 'completa' for k in L) else 'parcial'
    if rev is None and len({niv([k for k in ks if k['revision'] == v]) for v in {k['revision'] for k in ks}}) > 1: return 'no comparable'
    return niv(ks)
def alcance(r, rev=None, inst=None):
    """Garantiza el aislamiento de instalación y de revisión: devuelve la instalación del ámbito; sin revisión indicada y con varias revisiones en ella, se abstiene (Abstencion)."""
    inst = inst or r.ambito_ef()
    if rev is None and len(r.revisiones(inst)) > 1: raise Abstencion('no comparable', 'varias revisiones (%s) en %s y ninguna indicada' % (r.revisiones(inst), inst))
    return inst
# ---------- lectura ----------
VERSION_REGLAS = '3.0'
def valores(r, su, prop, rev=None, multivaluada=False):
    """Respaldo de un valor = Belnap de (soportes positivos, soportes negativos EXPLÍCITOS); distinto de la incompatibilidad entre valores ('I', una propiedad univaluada con >1 valor positivo),
    de las hipótesis (no cuentan como soporte) y del desconocimiento (abstención). Un respaldo mide soporte registrado, no verdad."""
    pos, neg = r.props(su).get(prop, {}), r.negs(su).get(prop, {}); hip = []; ent = []
    hay = lambda sup: [x for x in en_rev(r, sup, rev) if r.K[x[0]].get('estatus', 'observacion') != 'hipotesis']
    for vj in sorted(set(pos) | set(neg)):
        p, n = hay(pos.get(vj, [])), hay(neg.get(vj, [])); h = [x for x in en_rev(r, pos.get(vj, []) + neg.get(vj, []), rev) if r.K[x[0]].get('estatus') == 'hipotesis']
        if h: hip.append(dict(valor=json.loads(vj), soportes=h))
        if p or n: ent.append(dict(valor=json.loads(vj), respaldo=belnap(len(p), len(n)), n_fuentes=len({r.K[c]['fuente'] for c, _ in p + n}), soportes=p, soportes_negativos=n))
    positivos = [e for e in ent if e['soportes']]
    if len(positivos) > 1 and not multivaluada:
        por_rev = {}
        for e in positivos:
            for c, _ in e['soportes']: por_rev.setdefault(r.K[c]['revision'], set()).add(json.dumps(e['valor']))
        if rev is None and all(len(v) == 1 for v in por_rev.values()):
            return abst('no comparable', 'valores distintos de %s en %s proceden de revisiones distintas (%s); indique la revisión' % (prop, su, sorted(por_rev)))
        return dict(estado='valor', respaldo='I', incompatibles=True, valores=ent, hipotesis=hip)
    if ent: return dict(estado='valor', respaldo=ent[0]['respaldo'] if len(ent) == 1 else 'T', incompatibles=False, valores=ent, hipotesis=hip)
    if hip: return dict(estado='hipótesis', motivo='solo respaldo de hipótesis; no se afirma el valor', hipotesis=hip)
    return abst('no observado', 'sin observación de %s en %s' % (prop, su))
def valor1(r, su, prop, rev=None):
    v = valores(r, su, prop, rev); return v['valores'][0]['valor'] if v['estado'] == 'valor' and len(v['valores']) == 1 and v['valores'][0]['respaldo'] == 'T' else v
def seleccion(r, tipo_ent, /, _rev=None, **cond):
    """Sujetos del tipo (en el ámbito) que cumplen prop == valor (conjunción); valores como JSON canónico; con `_rev`, solo cuentan soportes de esa revisión. Alcance ambiguo => Abstencion."""
    alcance(r, _rev); it = iter(cond.items()); p, v = next(it); S = set(r.buscar(tipo_ent, p, J(v)))
    for p, v in it: S &= r.buscar(tipo_ent, p, J(v))
    if _rev is not None: S = {x for x in S if all(en_rev(r, r.props(x)[p].get(J(v), []), _rev) for p, v in cond.items())}
    return S
def procedencia(r, su, prop, rev=None):
    out = []
    for vj, sup in sorted(r.props(su).get(prop, {}).items()):
        for c, loc in en_rev(r, sup, rev): k = r.K[c]; out.append(dict(valor=json.loads(vj), captura=c, fuente=k['fuente'], archivo=k['archivo'], localizador=loc, sha256=k['sha256']))
    return out or abst('no observado', 'sin observación de %s en %s' % (prop, su))
def integridad(p):
    return hashlib.sha256((RAIZ / p['archivo']).read_bytes()).hexdigest() == p['sha256']
def declaracion(r, su, prop):
    return abst('no observado', NO_EXTRAIDO[prop]) if prop in NO_EXTRAIDO else valores(r, su, prop)
def no_observable(clase): return abst('no observable', 'sin fuente de %s en el contrato de observación' % clase) if clase in NO_OBSERVABLE else None
# ---------- navegación y correspondencias ----------
CORR = ('declarado_en', 'almacena_en', 'almacena_columna', 'reflejado_en', 'restringe')   # relaciones de correspondencia/constitución, SALIENTES
REGLAS = {'CORR-1': dict(version=VERSION_REGLAS, descripcion='cierre saliente sobre relaciones de correspondencia/constitución', relaciones=CORR)}
def constituyentes(r, su, rev=None):
    """Cierre saliente por CORR-1. Cada elemento derivado conserva su regla, su versión y sus premisas (la relación y los soportes que lo introducen)."""
    try: alcance(r, rev)
    except Abstencion as e: return e.abstencion
    su = r._k(su); vistos = {su}; fr = [su]; der = {}
    while fr:
        nx = []
        for x in fr:
            for rt in CORR:
                for y, _, sup in r.vecinos(x, rt, 'origen', 'destino'):
                    if y in vistos: continue
                    ss = en_rev(r, sup, rev)
                    if rev is None or ss: vistos.add(y); nx.append(y); der[y] = dict(regla='CORR-1', version=REGLAS['CORR-1']['version'], premisas=[dict(desde=x, relacion=rt, soportes=sorted(ss))])
        fr = nx
    tipos = {x.split(':', 1)[0] for x in vistos}
    falta = {t: abst('no observado', NO_EXTRAIDO.get(t, 'sin fuente')) for t in CONSTITUYENTES.get(su.split(':', 1)[0], []) if t not in tipos}
    return dict(observados=sorted(vistos), no_observados=falta, derivacion=der)
def correspondencias(r, su, rt, sentido, rev=None):
    try: alcance(r, rev)
    except Abstencion as e: return e.abstencion
    de, a = ('origen', 'destino') if sentido == 'sal' else ('destino', 'origen'); v = [y for y, _, sup in r.vecinos(su, rt, de, a) if rev is None or en_rev(r, sup, rev)]
    if v: return dict(estado='valor', correspondientes=sorted(set(v)), regla='directa', version=VERSION_REGLAS)
    niv = cobertura(r, rt, rev)
    return abst('ausencia observada', 'cobertura completa de %s sin correspondencia' % rt) if niv == 'completa' else abst('no observado', 'cobertura %s de %s' % (niv, rt))
def anti_join(r, tipoA, propA, tiposB, propB):
    """Sujetos de tipoA cuyo valor de propA no aparece en propB de ningún tipo de tiposB."""
    out = []
    for a in sorted(r.sujetos(tipoA)):
        for vj in r.props(a).get(propA, {}):
            if not any(r.buscar(t, propB, vj) for t in tiposB): out.append((a, json.loads(vj)))
    return out
def reconciliar_existencia(r, tipoA, propA, tiposB, propB):   # v1/v2: compara SOLO por nombre; insuficiente para identidad física (D10); se conserva para comparación histórica
    cob = {cobertura(r, t) for t in tiposB}; res = []
    for a, v in anti_join(r, tipoA, propA, tiposB, propB):
        clase = 'discrepancia no explicada (reflejo persistido sin respaldo físico en la captura)' if cob == {'completa'} else 'no comparable'
        res.append(dict(sujeto=a, valor=v, clase=clase, afirma_existencia_actual=False, observaciones_conservadas=2 if r.props(a) else 1))
    return res
def reconciliar_restricciones(r, rev=None):
    """Reconcilia filas de metadatos de restricción con el catálogo por IDENTIDAD FÍSICA COMPLETA (esquema, tabla, nombre). La tabla de la fila sale de la tabla de su modelo.
    Clases: 'conforme' (no se lista), 'identidad física distinta' (mismo nombre en otra tabla/esquema), 'discrepancia no explicada ...' (con cobertura completa), 'no comparable'."""
    alcance(r, rev); fis = {}; esq0 = 'public'   # el contrato de metadatos no contiene esquema: se asume public (supuesto del contrato, no observado)
    for t in ('restriccion', 'indice'):
        for x in r.sujetos(t):
            p = r.props(x)
            if 'nombre' in p and 'tabla' in p: fis.setdefault(json.loads(next(iter(p['nombre']))), set()).add((json.loads(next(iter(p['esquema']))) if 'esquema' in p else esq0, json.loads(next(iter(p['tabla'])))))
    cob = {cobertura(r, t, rev) for t in ('restriccion', 'indice')}; res = []
    for a in sorted(r.sujetos('fila_restriccion')):
        n, m = valor1(r, a, 'nombre', rev), valor1(r, a, 'modelo', rev); tabla = valor1(r, 'modelo:' + m, 'tabla', rev) if isinstance(m, str) else None
        if not isinstance(n, str) or not isinstance(tabla, str) or tabla == '_unknown': res.append(dict(sujeto=a, valor=n, clase='no comparable', motivo='tabla del modelo no observada', afirma_existencia_actual=False)); continue
        # tablas donde Odoo registra la restricción de un modelo: la suya y las tablas de relación de sus campos Many2many (ambos extremos)
        cand = {tabla} | {ext(dict(p)['tabla']).split('.', 1)[1] for ro in ('modelo_origen', 'modelo_destino') for _, p, _, _ in r.rels('modelo:' + m, 'relacion_m2m', ro)}
        if any((esq0, t) in fis.get(n, set()) for t in cand): continue
        if fis.get(n): clase = 'identidad física distinta (el nombre existe en %s)' % sorted(fis[n])
        elif cob == {'completa'}: clase = 'discrepancia no explicada (reflejo persistido sin respaldo físico en la captura)'
        else: clase = 'no comparable'
        res.append(dict(sujeto=a, valor=n, tablas_previstas=sorted((esq0, t) for t in cand), clase=clase, afirma_existencia_actual=False))
    return res
def sin_relacion(r, sujetos, rt, de, a):
    return [s for s in sujetos if not r.vecinos(s, rt, de, a)]
# ---------- revisiones (cambios) ----------
def _firmas(r, rev, fuente=None):
    ents = {}
    for su, sup in r.ent.items():
        if en_rev(r, sup, rev, fuente): ents.setdefault(su, {})
    for su, pp in r.prop.items():
        for p, vv in pp.items():
            vs = sorted(vj for vj, sup in vv.items() if en_rev(r, sup, rev, fuente))
            if vs: ents.setdefault(su, {})[p] = vs
    for rt in r.tipos_rel():
        for parts, aj, sup in [x for i in r.instalaciones() for x in r.instancias(rt, i)]:
            if en_rev(r, sup, rev, fuente): ents.setdefault('rel:%s|%s|%s' % (rt, J(parts), aj), {})
    return ents
def _cmp(A, B):
    out = []
    for su in sorted(set(A) | set(B)):
        if su not in B: out.append(('eliminado', su, None))
        elif su not in A: out.append(('añadido', su, None))
        else:
            for p in sorted(set(A[su]) | set(B[su])):
                if A[su].get(p) != B[su].get(p): out.append(('modificado', su, p))
    return out
def diff(r, revA, revB, fuente=None): return _cmp(_firmas(r, revA, fuente), _firmas(r, revB, fuente))
def diff_repr(rA, rB, fuente=None): return _cmp(_firmas(rA, None, fuente), _firmas(rB, None, fuente))
def clasificar_cambio(r, caso):
    v = [(su, valor1(r, su, 'ventana'), valor1(r, su, 'modo')) for su in sorted(r.sujetos('captura_t')) if su.startswith('captura_t:' + caso)]
    if len(v) < 2: return abst('no observado', 'faltan capturas')
    (_, w1, modo), (_, w2, _) = v[0], v[1]
    if modo == 'instantanea_unica': return dict(clase='contradicción dentro de la misma instantánea')
    ev = [valor1(r, su, 't') for su in r.sujetos('evento') if ext(su) == 'evento:' + caso]
    if any(w1[1] < t < w2[0] for t in ev): return dict(clase='cambio entre capturas explicado por evento registrado')
    return dict(clase='indeterminado', motivo='cambio entre capturas sin evento; no se concluye inconsistencia de Odoo ni modificación concurrente')
# ---------- dependencias / operaciones ----------
def impacto(r, campo):
    """Cierre de recomputación por condiciones de DISPARO y orden topológico por relaciones de CÁLCULO (argumentos)."""
    alc = r.alcanzables(campo, 'disparo', 'origen', 'destino'); grado = {c: 0 for c in alc}
    for c in alc:
        for y, _, _ in r.vecinos(c, 'calculo', 'origen', 'destino'):
            if y in alc: grado[y] += 1
    orden = []; lista = sorted(c for c in alc if grado[c] == 0)
    while lista:
        x = lista.pop(0); orden.append(x)
        for y, _, _ in r.vecinos(x, 'calculo', 'origen', 'destino'):
            if y in grado:
                grado[y] -= 1
                if grado[y] == 0: lista.append(y)
    return orden
def estado_operacion(r, op):
    pasos = sorted((valor1(r, s, 'paso'), s) for s in r.sujetos('paso') if s.startswith('paso:' + op))
    tipos = {valor1(r, s, 'tipo'): s for _, s in pasos}; ef = tipos.get('efecto')
    return dict(intencion='registrada' if 'intencion' in tipos else 'no observado', ejecucion=valor1(r, tipos['ejecucion'], 'estado') if 'ejecucion' in tipos else 'no observado',
                efecto='no observado' if ef is None or valor1(r, ef, 'observado') is False else 'observado',
                resultado='excepción observada; reversión no demostrada' if 'excepcion' in tipos and 'reversion' not in tipos else 'sin excepción')
# ---------- operaciones generales añadidas en v3 (evaluador estricto) ----------
def secuencias_propias(r, tabla_nombre, col='id'):
    """Secuencias cuya propietaria es tabla.col (propiedad `propietaria` del catálogo)."""
    return sorted(r.buscar('secuencia', 'propietaria', J('%s.%s' % (tabla_nombre, col))))
def tablas_de_modelo(r, modelo, rev=None): return sorted(y for y, _, sup in r.vecinos('modelo:' + modelo, 'almacena_en', 'origen', 'destino') if rev is None or en_rev(r, sup, rev))
def columnas_sin_campo(r, tablas):
    """Columnas de las tablas dadas sin ningún campo que las almacene (sin correspondencia entrante por `almacena_columna`)."""
    return sorted(c for t in tablas for c, _, _ in r.vecinos(t, 'contiene', 'origen', 'destino') if not r.vecinos(c, 'almacena_columna', 'destino', 'origen'))
# ---------- reconciliación entre representaciones: visibilidad, identificación, clasificación, justificación, comparabilidad (v3) ----------
def _det(r, rev=None, fuente=None):
    d = {}
    for su, sup in r.ent.items():
        s = en_rev(r, sup, rev, fuente)
        if s: d.setdefault(su, {})['__ent'] = {'1': sorted(s)}
    for su, pp in r.prop.items():
        for p, vv in pp.items():
            for vj, sup in vv.items():
                s = en_rev(r, sup, rev, fuente)
                if s: d.setdefault(su, {}).setdefault(p, {})[vj] = sorted(s)
    for rt in r.tipos_rel():
        for parts, aj, sup in [x for i in r.instalaciones() for x in r.instancias(rt, i)]:
            s = en_rev(r, sup, rev, fuente)
            if s: d.setdefault('rel:%s|%s|%s' % (rt, J(parts), aj), {})['__ent'] = {'1': sorted(s)}
    return d
def _tipos_de(su):   # [(instalación, tipo)] de la entidad o de los participantes de la relación
    if not su.startswith('rel:'): return [(inst_de(su), ext(su).split(':', 1)[0])]
    return sorted({(inst_de(v), ext(v).split(':', 1)[0]) for _, v in json.loads(su.split('|')[1])})
def diff_detallado(rA, rB, fuente=None, revA=None, revB=None):
    """Cambios entre dos representaciones con clase, objeto, justificación (valores antes/después y soportes de ambos lados) y comparabilidad (cobertura completa en ambos lados; si no, 'no comparable')."""
    A, B = _det(rA, revA, fuente), _det(rB, revB, fuente); out = []
    comp = lambda su: all(cobertura(rA, t, inst=i) == 'completa' and cobertura(rB, t, inst=i) == 'completa' for i, t in _tipos_de(su))
    for su in sorted(set(A) | set(B)):
        if su not in B: out.append(dict(clase='eliminado' if comp(su) else 'no comparable', sujeto=su, soportes_antes=A[su].get('__ent', {}).get('1', []), soportes_despues=[]))
        elif su not in A: out.append(dict(clase='añadido' if comp(su) else 'no comparable', sujeto=su, soportes_antes=[], soportes_despues=B[su].get('__ent', {}).get('1', [])))
        else:
            for p in sorted((set(A[su]) | set(B[su])) - {'__ent'}):
                if sorted(A[su].get(p, {})) != sorted(B[su].get(p, {})):
                    out.append(dict(clase='modificado' if comp(su) else 'no comparable', sujeto=su, propiedad=p, antes=sorted(A[su].get(p, {})), despues=sorted(B[su].get(p, {})),
                                    soportes_antes=[x for v in A[su].get(p, {}).values() for x in v], soportes_despues=[x for v in B[su].get(p, {}).values() for x in v]))
    return out
def justificado(c): return bool(c['soportes_antes'] or c['soportes_despues']) and (c['clase'] != 'modificado' or (c['antes'] != c['despues'] and (c['soportes_antes'] or c['soportes_despues'])))
