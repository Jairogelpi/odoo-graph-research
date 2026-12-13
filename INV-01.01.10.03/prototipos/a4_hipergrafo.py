"""A4 · Hipergrafo con participantes, roles y anotaciones. TODA relación (binaria o n-aria) es una hiperarista (tipo, participantes con rol, atributos, soportes);
índice de incidencia nodo → tipo → [(hiperarista, rol)]. Navegación por incidencia. Sin nodos de instancia: la hiperarista es la instancia."""
import json
from base import Base, J
class A4(Base):
    nombre = 'A4'
    def __init__(s): super().__init__(); s.H = {}; s.inc = {}; s.pt = {}   # pt: índice por tipo (v2)   # H: (rtipo, parts, attrs) -> [rtipo, parts_dict, attrs, sup]
    def _agregar_rels(s, R):
        for _, rt, parts, aj, cap, loc in R:
            k = (rt, tuple(parts), aj); h = s.H.get(k)
            if h is None:
                s.H[k] = h = [rt, dict(parts), aj, []]; s.pt.setdefault(rt, []).append(h)
                for ro, v in parts: s.inc.setdefault(v, {}).setdefault(rt, []).append((h, ro))
            s._sup(h[3], (cap, loc))
    def rels(s, su, rt=None, rol=None):
        out = []
        for r, lst in s.inc.get(su, {}).items():
            if rt and r != rt: continue
            for h, ro in lst:
                if rol and ro != rol: continue
                out.append((r, tuple(h[1].items()), h[2], h[3]))
        return out
    def vecinos(s, su, rt, de, a): return [(h[1][a], h[2], h[3]) for h, ro in s.inc.get(su, {}).get(rt, ()) if ro == de and h[1][de] == su and a in h[1]]
    def alcanzables(s, su, rt, de, a, pred=None):
        vistos = set(); fr = [su]
        while fr:
            nx = []
            for x in fr:
                for h, ro in s.inc.get(x, {}).get(rt, ()):
                    if ro != de: continue
                    y = h[1][a]
                    if y != su and y not in vistos and (pred is None or pred(json.loads(h[2]))): vistos.add(y); nx.append(y)
            fr = nx
        return vistos
    def instancias(s, rt): return [(tuple(h[1].items()), h[2], h[3]) for h in s.pt.get(rt, ())]
    def tipos_rel(s): return sorted({k[0] for k in s.H})
    def _ser_rels(s): return [[k[0], [list(p) for p in k[1]], k[2], sorted(h[3])] for k, h in sorted(s.H.items())]
    def _cargar_rels(s, d): s._agregar_rels([('R', rt, tuple(tuple(p) for p in parts), aj, tuple(x)[0], tuple(x)[1]) for rt, parts, aj, sup in d for x in sup])
    def _obs_rels(s):
        for k, h in s.H.items():
            for c, l in h[3]: yield ('R', k[0], k[1], k[2], c, l)
    def _estructuras(s): return dict(hiperaristas=len(s.H), nodos_incidentes=len(s.inc), entradas_de_incidencia=sum(len(v) for d in s.inc.values() for v in d.values()))
