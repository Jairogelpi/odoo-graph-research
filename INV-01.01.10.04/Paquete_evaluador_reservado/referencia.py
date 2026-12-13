"""Implementación de REFERENCIA sencilla e independiente de las candidatas (no importa base.py ni ninguna candidata): lista de observaciones y barridos lineales (agrupados por tipo de relación
solo para acortar las pasadas; sin índices por sujeto). Define la semántica de las primitivas a partir de la especificación del contrato (ver prototipos_v4/base.py, docstring), no del código de las candidatas.
Identidad: SIEMPRE (instalación, tipo, clave) = `tipo:clave` + U+001F + instalación."""
import json
SEP = '\x1f'
class Ref:
    nombre = 'REF'
    def __init__(s, ambito=None): s.K = {}; s.obs = []; s.ambito = ambito; s._m = {}
    def construir(s, K, obs):
        for k in K: s.K[k['id']] = k
        s.obs += list(obs); s._m = {}
    agregar = construir
    def instalaciones(s): return sorted({k['instalacion'] for k in s.K.values()})
    def revisiones(s, inst=None): return sorted({k['revision'] for k in s.K.values() if inst is None or k['instalacion'] == inst})
    def _q(s, su, cap): return su + SEP + s.K[cap]['instalacion']
    def ambito_ef(s):
        if s.ambito: return s.ambito
        I = s.instalaciones()
        if len(I) == 1: return I[0]
        raise LookupError('ámbito ambiguo')
    def _k(s, su): return su if SEP in su else su + SEP + s.ambito_ef()
    def _R(s):   # {rt: {(parts, aj): {soportes}}}; partes en orden estable por rol; memoizado hasta la siguiente construcción
        if 'R' not in s._m:
            g = {}
            for o in s.obs:
                if o[0] != 'R': continue
                parts = tuple(sorted(((r, s._q(v, o[4])) for r, v in o[2]), key=lambda x: x[0])); g.setdefault(o[1], {}).setdefault((parts, o[3]), set()).add((o[4], o[5]))
            s._m['R'] = g
        return s._m['R']
    def _E(s):
        if 'E' not in s._m: s._m['E'] = {s._q(o[1], o[2]) for o in s.obs if o[0] == 'E'}
        return s._m['E']
    def _P(s, tag):
        if tag not in s._m:
            g = {}
            for o in s.obs:
                if o[0] == tag: g.setdefault((s._q(o[1], o[4]), o[2], o[3]), set()).add((o[4], o[5]))
            s._m[tag] = g
        return s._m[tag]
    def existe(s, su): return s._k(su) in s._E()
    def sujetos(s, tipo, inst=None): suf = SEP + (inst or s.ambito_ef()); return sorted(x for x in s._E() if x.startswith(tipo + ':') and x.endswith(suf))
    def props(s, su):
        d = {}; su = s._k(su)
        for (x, p, vj), sup in s._P('P').items():
            if x == su: d.setdefault(p, {})[vj] = sorted(sup)
        return d
    def negs(s, su):
        d = {}; su = s._k(su)
        for (x, p, vj), sup in s._P('N').items():
            if x == su: d.setdefault(p, {})[vj] = sorted(sup)
        return d
    def buscar(s, tipo, prop, vj, inst=None): suf = SEP + (inst or s.ambito_ef()); return {x for (x, p, v) in s._P('P') if p == prop and v == vj and x.startswith(tipo + ':') and x.endswith(suf)}
    def instancias(s, rt, inst=None):
        suf = SEP + (inst or s.ambito_ef()); return [(parts, aj, sorted(sup)) for (parts, aj), sup in s._R().get(rt, {}).items() if parts[0][1].endswith(suf)]
    def tipos_rel(s): return sorted(s._R())
    def rels(s, su, rt=None, rol=None):
        su = s._k(su); return [(t, parts, aj, sorted(sup)) for t, g in s._R().items() if rt is None or t == rt for (parts, aj), sup in g.items() if any(v == su and (rol is None or r == rol) for r, v in parts)]
    def vecinos(s, su, rt, de, a):
        su = s._k(su); out = []
        for (parts, aj), sup in s._R().get(rt, {}).items():
            for i, (r, v) in enumerate(parts):
                if r == de and v == su:
                    for j, (r2, v2) in enumerate(parts):
                        if j != i and r2 == a: out.append((v2, aj, sorted(sup)))
        return out
    def alcanzables(s, su, rt, de, a, pred=None):
        su = s._k(su); vistos = set(); fr = [su]
        while fr:
            nx = []
            for x in fr:
                for y, aj, _ in s.vecinos(x, rt, de, a):
                    if y != su and y not in vistos and (pred is None or pred(json.loads(aj))): vistos.add(y); nx.append(y)
            fr = nx
        return vistos
    def observaciones_canon(s):   # conjunto canónico de observaciones (partes ordenadas) para comparar la reconstrucción
        O = set()
        for o in s.obs: O.add(o if o[0] != 'R' else ('R', o[1], tuple(sorted(o[2], key=lambda x: x[0])), o[3], o[4], o[5]))
        return O
