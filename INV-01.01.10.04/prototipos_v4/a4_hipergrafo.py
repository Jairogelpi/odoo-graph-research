"""A4 (v3) · Hipergrafo con participantes, roles y anotaciones. TODA relación (binaria o n-aria) es una hiperarista (tipo, participantes en orden canónico con rol, atributos, soportes);
índice de incidencia nodo → tipo → [(hiperarista, posición)]. Navegación por incidencia. Sin nodos de instancia: la hiperarista es la instancia."""
import json
from base import Base, J
class A4(Base):
    nombre = 'A4'
    def __init__(s): super().__init__(); s.H = {}; s.inc = {}; s.pt = {}   # H: (rtipo, parts, attrs) -> [rtipo, parts, attrs, sup]; pt: índice por tipo
    def _agregar_rels(s, R):
        for _, rt, parts, aj, cap, loc in R:
            k = (rt, tuple(parts), aj); h = s.H.get(k)
            if h is None:
                s.H[k] = h = [rt, tuple(parts), aj, []]; s.pt.setdefault(rt, []).append(h)
                for pos, (ro, v) in enumerate(parts): s.inc.setdefault(v, {}).setdefault(rt, []).append((h, pos))
            s._sup(h[3], (cap, loc))
    def _rels(s, su, rt=None, rol=None):
        out = []
        for r, lst in s.inc.get(su, {}).items():
            if rt and r != rt: continue
            vistos = set()
            for h, pos in lst:
                if rol and h[1][pos][0] != rol: continue
                if id(h) not in vistos: vistos.add(id(h)); out.append((r, h[1], h[2], h[3]))
        return out
    def _pasos(s, su, rt, de, a):
        for h, pos in s.inc.get(su, {}).get(rt, ()):
            if h[1][pos][0] != de: continue
            for j, (ro, v) in enumerate(h[1]):
                if ro == a and j != pos: yield h, v
    def _vecinos(s, su, rt, de, a): return [(v, h[2], h[3]) for h, v in s._pasos(su, rt, de, a)]
    def _alcanzables(s, su, rt, de, a, pred=None):
        vistos = set(); fr = [su]
        while fr:
            nx = []
            for x in fr:
                for h, y in s._pasos(x, rt, de, a):
                    if y != su and y not in vistos and (pred is None or pred(json.loads(h[2]))): vistos.add(y); nx.append(y)
            fr = nx
        return vistos
    def _instancias(s, rt): return [(h[1], h[2], h[3]) for h in s.pt.get(rt, ())]
    def _tipos_rel(s): return sorted(s.pt)
    def _ser_rels(s): return [[k[0], [list(p) for p in k[1]], k[2], sorted(h[3])] for k, h in sorted(s.H.items())]
    def _cargar_rels(s, d): s._agregar_rels([('R', rt, tuple(tuple(p) for p in parts), aj, tuple(x)[0], tuple(x)[1]) for rt, parts, aj, sup in d for x in sup])
    def _obs_rels(s):
        for k, h in s.H.items():
            for c, l in h[3]: yield ('R', k[0], k[1], k[2], c, l)
    def _estructuras(s): return dict(hiperaristas=len(s.H), nodos_incidentes=len(s.inc), entradas_de_incidencia=sum(len(v) for d in s.inc.values() for v in d.values()))
