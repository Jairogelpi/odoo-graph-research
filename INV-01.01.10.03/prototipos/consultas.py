"""Consultas GENERALES sobre la interfaz de una candidata (primitivas: props, buscar, rels, vecinos, alcanzables, instancias). Capa común de conocimiento (A3):
respaldo de Belnap, abstención, cobertura y reconciliación. Ninguna función conoce el benchmark ni valores de referencia."""
import json, hashlib, pathlib
from contrato import NO_EXTRAIDO, NO_OBSERVABLE, CONSTITUYENTES, RAIZ, J
# ---------- conocimiento (A3) ----------
def belnap(pos, neg): return {(0, 0): 'N', (1, 0): 'T', (0, 1): 'F', (1, 1): 'B'}[(int(pos > 0), int(neg > 0))]
def abst(estado, motivo): return dict(estado=estado, motivo=motivo)   # abstención explícita (nunca un nulo)
def en_rev(r, sup, rev, fuente=None): return [x for x in sup if (rev is None or r.K[x[0]]['revision'] == rev) and (fuente is None or r.K[x[0]]['fuente'] == fuente)]
def cobertura(r, clave):
    n = [k['cobertura'][clave] for k in r.K.values() if clave in k['cobertura']]
    return 'no evaluada' if not n else ('completa' if all(x == 'completa' for x in n) else 'parcial')
# ---------- lectura ----------
def valores(r, su, prop, rev=None):
    """Valores observados de una propiedad con su respaldo y soportes; si no hay, abstención."""
    vv = r.props(su).get(prop, {}); out = []
    if rev is None and len(vv) > 1 and len({r.K[c_]['revision'] for sup in vv.values() for c_, _ in sup}) > 1:   # v2: valores distintos de revisiones distintas no son comparables (Addendum 9)
        return abst('no comparable', 'observaciones de revisiones distintas de %s en %s; indique la revisión' % (prop, su))
    for vj, sup in sorted(vv.items()):
        s2 = en_rev(r, sup, rev)
        if s2: out.append(dict(valor=json.loads(vj), n_fuentes=len({r.K[c]['fuente'] for c, _ in s2}), soportes=s2))
    if out: return dict(estado='valor', respaldo=belnap(len(out), 0) if len(out) == 1 else 'B', valores=out)
    return abst('no observado', 'sin observación de %s en %s' % (prop, su))
def valor1(r, su, prop, rev=None):
    v = valores(r, su, prop, rev); return v['valores'][0]['valor'] if v['estado'] == 'valor' and len(v['valores']) == 1 else v
def seleccion(r, tipo_ent, /, **cond):
    """Sujetos del tipo que cumplen prop == valor (conjunción); los valores se comparan como JSON canónico."""
    it = iter(cond.items()); p, v = next(it); S = set(r.buscar(tipo_ent, p, J(v)))
    for p, v in it: S &= r.buscar(tipo_ent, p, J(v))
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
def constituyentes(r, su, rev=None):
    vistos = {su}; fr = [su]
    while fr:
        nx = []
        for x in fr:
            for rt in CORR:
                for y, _, sup in r.vecinos(x, rt, 'origen', 'destino'):
                    if y not in vistos and (rev is None or en_rev(r, sup, rev)): vistos.add(y); nx.append(y)
        fr = nx
    tipos = {x.split(':', 1)[0] for x in vistos}
    falta = {t: abst('no observado', NO_EXTRAIDO.get(t, 'sin fuente')) for t in CONSTITUYENTES.get(su.split(':', 1)[0], []) if t not in tipos}
    return dict(observados=sorted(vistos), no_observados=falta)
def correspondencias(r, su, rt, sentido):
    de, a = ('origen', 'destino') if sentido == 'sal' else ('destino', 'origen'); v = [y for y, _, _ in r.vecinos(su, rt, de, a)]
    if v: return dict(estado='valor', correspondientes=sorted(set(v)))
    niv = cobertura(r, rt)
    return abst('ausencia observada', 'cobertura completa de %s sin correspondencia' % rt) if niv == 'completa' else abst('no observado', 'cobertura %s de %s' % (niv, rt))
def anti_join(r, tipoA, propA, tiposB, propB):
    """Sujetos de tipoA cuyo valor de propA no aparece en propB de ningún tipo de tiposB."""
    out = []
    for a in sorted(r.sujetos(tipoA)):
        for vj in r.props(a).get(propA, {}):
            if not any(r.buscar(t, propB, vj) for t in tiposB): out.append((a, json.loads(vj)))
    return out
def reconciliar_existencia(r, tipoA, propA, tiposB, propB):
    cob = {cobertura(r, t) for t in tiposB}; res = []
    for a, v in anti_join(r, tipoA, propA, tiposB, propB):
        clase = 'discrepancia no explicada (reflejo persistido sin respaldo físico en la captura)' if cob == {'completa'} else 'no comparable'
        res.append(dict(sujeto=a, valor=v, clase=clase, afirma_existencia_actual=False, observaciones_conservadas=2 if r.props(a) else 1))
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
    ev = [valor1(r, su, 't') for su in r.sujetos('evento') if su == 'evento:' + caso]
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
