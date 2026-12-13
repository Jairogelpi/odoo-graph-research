"""A2 (v3) · Multigrafo dirigido y tipado con instancias REIFICADAS. Relación binaria con roles distintos = arista (tipo, (rol,a), (rol,b), atributos) con listas de adyacencia por nodo y tipo
(entrada (arista, lado)); relaciones de aridad != 2 o con roles repetidos = nodo de instancia (id = SHA-256 completo del contenido: tipo, participantes en orden canónico, atributos)
con una arista `rol:<rol>` por participante y posición (se conservan repetidos y orden). Soportes en la arista / el nodo de instancia."""
import json, hashlib
from base import Base, J
class A2(Base):
    nombre = 'A2'
    def __init__(s): super().__init__(); s.E = {}; s.adj = {}; s.N = {}; s.pt = {}   # E: (rt,(ra,a),(rb,b),aj) -> [rt, (ra,a), (rb,b), aj, sup]; adj[nodo][etiqueta]: [(arista, lado)]; N: nid -> [rt, parts, aj, sup]
    def _arista(s, rt, p0, p1, aj, sup_item):
        k = (rt, p0, p1, aj); e = s.E.get(k)
        if e is None:
            s.E[k] = e = [rt, p0, p1, aj, []]; s.pt.setdefault(rt, []).append(e)
            s.adj.setdefault(p0[1], {}).setdefault(rt, []).append((e, 0)); s.adj.setdefault(p1[1], {}).setdefault(rt, []).append((e, 1))
        if sup_item: s._sup(e[4], sup_item)
    def _nodo(s, nid, rt, parts, aj):
        s.N[nid] = n = [rt, tuple(parts), aj, []]
        for pos, (ro, v) in enumerate(parts): s.adj.setdefault(v, {}).setdefault('rol:' + ro, []).append((nid, pos))
        return n
    def _agregar_rels(s, R):
        for _, rt, parts, aj, cap, loc in R:
            if len(parts) == 2 and parts[0][0] != parts[1][0]: s._arista(rt, parts[0], parts[1], aj, (cap, loc))
            else:
                nid = 'rel:' + hashlib.sha256(J([rt, parts, aj]).encode()).hexdigest(); n = s.N.get(nid) or s._nodo(nid, rt, parts, aj); s._sup(n[3], (cap, loc))
    def _rels(s, su, rt=None, rol=None):
        out = []; vistos = set()
        for lab, lst in s.adj.get(su, {}).items():
            if lab.startswith('rol:'):
                for nid, pos in lst:
                    n = s.N[nid]
                    if (rt and n[0] != rt) or (rol and n[1][pos][0] != rol) or nid in vistos: continue
                    vistos.add(nid); out.append((n[0], n[1], n[2], n[3]))
            else:
                if rt and lab != rt: continue
                for e, lado in lst:
                    if rol and e[1 + lado][0] != rol: continue
                    if id(e) not in vistos: vistos.add(id(e)); out.append((e[0], (e[1], e[2]), e[3], e[4]))
        return out
    def _pasos(s, su, rt, de, a):   # (y, attrs, soportes)
        for e, lado in s.adj.get(su, {}).get(rt, ()):
            if e[1 + lado][0] == de and e[2 - lado][0] == a: yield e[2 - lado][1], e[3], e[4]
        for nid, pos in s.adj.get(su, {}).get('rol:' + de, ()):
            n = s.N[nid]
            if n[0] != rt: continue
            for j, (ro, v) in enumerate(n[1]):
                if ro == a and j != pos: yield v, n[2], n[3]
    def _vecinos(s, su, rt, de, a): return list(s._pasos(su, rt, de, a))
    def _alcanzables(s, su, rt, de, a, pred=None):
        vistos = set(); fr = [su]
        while fr:
            nx = []
            for x in fr:
                for y, aj, _ in s._pasos(x, rt, de, a):
                    if y != su and y not in vistos and (pred is None or pred(json.loads(aj))): vistos.add(y); nx.append(y)
            fr = nx
        return vistos
    def _instancias(s, rt):
        return [((e[1], e[2]), e[3], e[4]) for e in s.pt.get(rt, ())] + [(n[1], n[2], n[3]) for n in s.N.values() if n[0] == rt]
    def _tipos_rel(s): return sorted(set(s.pt) | {n[0] for n in s.N.values()})
    def _ser_rels(s): return dict(aristas=[[k[0], list(k[1]), list(k[2]), k[3], sorted(e[4])] for k, e in sorted(s.E.items())],
                                  instancias=[[nid, n[0], [list(p) for p in n[1]], n[2], sorted(n[3])] for nid, n in sorted(s.N.items())])
    def _cargar_rels(s, d):
        for rt, p0, p1, aj, sup in d['aristas']:
            for x in sup: s._arista(rt, tuple(p0), tuple(p1), aj, tuple(x))
        for nid, rt, parts, aj, sup in d['instancias']: s._nodo(nid, rt, tuple(tuple(p) for p in parts), aj)[3].extend(tuple(x) for x in sup)
    def _obs_rels(s):
        for e in s.E.values():
            for c, l in e[4]: yield ('R', e[0], (e[1], e[2]), e[3], c, l)
        for n in s.N.values():
            for c, l in n[3]: yield ('R', n[0], n[1], n[2], c, l)
    def _estructuras(s): return dict(aristas=len(s.E), nodos_de_instancia_reificados=len(s.N), listas_adyacencia=sum(len(v) for d in s.adj.values() for v in d.values()))
