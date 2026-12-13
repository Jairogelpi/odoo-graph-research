"""Implementación de REFERENCIA sencilla e independiente de las candidatas (no importa base.py ni ninguna candidata): lista de observaciones y barridos lineales.
Define la semántica de las primitivas a partir de la especificación del contrato (ver prototipos_v3/base.py, docstring), no a partir del código de las candidatas."""
import json
class Ref:
    nombre = 'REF'
    def __init__(s): s.K = {}; s.obs = []; s.i0 = None; s._m = {}
    def construir(s, K, obs):
        for k in K:
            s.K[k['id']] = k
            if s.i0 is None: s.i0 = k['instalacion']
        for o in obs: s.obs.append(o)
        s._m = {}
    agregar = construir
    def _q(s, su, cap): i = s.K[cap]['instalacion']; return su if i == s.i0 else su + '@' + i
    def _R(s):   # relaciones calificadas, partes en orden estable por rol; agrupadas por contenido (memoizado hasta la siguiente construcción)
        if 'R' in s._m: return s._m['R']
        g = {}; s._m['R'] = g
        for o in s.obs:
            if o[0] != 'R': continue
            parts = tuple(sorted(((r, s._q(v, o[4])) for r, v in o[2]), key=lambda x: x[0])); g.setdefault((o[1], parts, o[3]), set()).add((o[4], o[5]))
        return g
    def _E(s):
        if 'E' not in s._m: s._m['E'] = {s._q(o[1], o[2]) for o in s.obs if o[0] == 'E'}
        return s._m['E']
    def _P(s, tag):
        if tag in s._m: return s._m[tag]
        g = {}; s._m[tag] = g
        for o in s.obs:
            if o[0] == tag: g.setdefault((s._q(o[1], o[4]), o[2], o[3]), set()).add((o[4], o[5]))
        return g
    def existe(s, su): return su in s._E()
    def sujetos(s, tipo): return sorted(x for x in s._E() if x.startswith(tipo + ':'))
    def props(s, su):
        d = {}
        for (x, p, vj), sup in s._P('P').items():
            if x == su: d.setdefault(p, {})[vj] = sorted(sup)
        return d
    def negs(s, su):
        d = {}
        for (x, p, vj), sup in s._P('N').items():
            if x == su: d.setdefault(p, {})[vj] = sorted(sup)
        return d
    def buscar(s, tipo, prop, vj): return {x for (x, p, v) in s._P('P') if p == prop and v == vj and x.startswith(tipo + ':')}
    def instancias(s, rt): return [(parts, aj, sorted(sup)) for (t, parts, aj), sup in s._R().items() if t == rt]
    def tipos_rel(s): return sorted({t for (t, _, _) in s._R()})
    def rels(s, su, rt=None, rol=None):
        return [(t, parts, aj, sorted(sup)) for (t, parts, aj), sup in s._R().items() if (rt is None or t == rt) and any(v == su and (rol is None or r == rol) for r, v in parts)]
    def vecinos(s, su, rt, de, a):
        out = []
        for (t, parts, aj), sup in s._R().items():
            if t != rt: continue
            for i, (r, v) in enumerate(parts):
                if r == de and v == su:
                    for j, (r2, v2) in enumerate(parts):
                        if j != i and r2 == a: out.append((v2, aj, sorted(sup)))
        return out
    def alcanzables(s, su, rt, de, a, pred=None):
        vistos = set(); fr = [su]
        while fr:
            nx = []
            for x in fr:
                for y, aj, _ in s.vecinos(x, rt, de, a):
                    if y != su and y not in vistos and (pred is None or pred(json.loads(aj))): vistos.add(y); nx.append(y)
            fr = nx
        return vistos
    def observaciones_canon(s):   # conjunto canónico de observaciones (con partes ordenadas) para comparar la reconstrucción
        O = set()
        for o in s.obs: O.add(o if o[0] != 'R' else ('R', o[1], tuple(sorted(o[2], key=lambda x: x[0])), o[3], o[4], o[5]))
        return O
