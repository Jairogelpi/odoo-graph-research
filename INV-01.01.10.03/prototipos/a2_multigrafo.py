"""A2 · Multigrafo dirigido y tipado con instancias REIFICADAS. Relaciones binarias = aristas con propiedades (listas de adyacencia entrante/saliente por tipo);
relaciones de aridad ≠ 2 = nodo de instancia (id por contenido: tipo, participantes con rol, atributos) con una arista por rol. Soportes en arista/nodo de instancia."""
import json, hashlib
from base import Base, J
class A2(Base):
    nombre = 'A2'
    def __init__(s): super().__init__(); s.E = {}; s.out = {}; s.inn = {}; s.N = {}; s.pt = {}   # pt: índice por tipo de arista (v2)  # E: clave de arista -> arista; N: nodo de instancia -> [rtipo, parts, attrs, sup]
    def _arista(s, rt, a, b, aj, sup_item, lab=None):
        k = (rt, a, b, aj); e = s.E.get(k)
        if e is None:
            s.E[k] = e = [rt, a, b, aj, []]; s.pt.setdefault(rt, []).append(e); s.out.setdefault(a, {}).setdefault(rt, []).append(e); s.inn.setdefault(b, {}).setdefault(rt, []).append(e)
        if sup_item: s._sup(e[4], sup_item)
    def _agregar_rels(s, R):
        for _, rt, parts, aj, cap, loc in R:
            if len(parts) == 2: s._arista(rt, parts[0][1], parts[1][1], aj, (cap, loc))
            else:
                nid = 'rel:' + hashlib.sha256(J([rt, parts, aj]).encode()).hexdigest()[:16]; n = s.N.get(nid)
                if n is None:
                    s.N[nid] = n = [rt, tuple(parts), aj, []]
                    for ro, v in parts: s._arista('rol:' + ro, nid, v, '{}', None)
                s._sup(n[3], (cap, loc))
    def rels(s, su, rt=None, rol=None):
        out = []
        for lab, es in s.out.get(su, {}).items():
            if lab.startswith('rol:'): continue
            if rt and lab != rt: continue
            if rol and rol != 'origen': continue
            out += [(e[0], (('origen', e[1]), ('destino', e[2])), e[3], e[4]) for e in es]
        for lab, es in s.inn.get(su, {}).items():
            if lab.startswith('rol:'):
                if rol and lab != 'rol:' + rol: continue
                for e in es:
                    n = s.N[e[1]]
                    if rt and n[0] != rt: continue
                    out.append((n[0], n[1], n[2], n[3]))
            else:
                if rt and lab != rt: continue
                if rol and rol != 'destino': continue
                out += [(e[0], (('origen', e[1]), ('destino', e[2])), e[3], e[4]) for e in es]
        return out
    def vecinos(s, su, rt, de, a):
        if de == 'origen' and a == 'destino': return [(e[2], e[3], e[4]) for e in s.out.get(su, {}).get(rt, ())]
        if de == 'destino' and a == 'origen': return [(e[1], e[3], e[4]) for e in s.inn.get(su, {}).get(rt, ())]
        r = []   # n-aria reificada: participante -> nodo de instancia -> otro rol
        for e in s.inn.get(su, {}).get('rol:' + de, ()):
            n = s.N[e[1]]; d = dict(n[1])
            if d.get(de) == su: r.append((d[a], n[2], n[3]))
        return r
    def alcanzables(s, su, rt, de, a, pred=None):
        if not ((de, a) in (('origen', 'destino'), ('destino', 'origen'))): return set()
        adj = s.out if de == 'origen' else s.inn; j = 2 if de == 'origen' else 1; vistos = set(); fr = [su]
        while fr:
            nx = []
            for x in fr:
                for e in adj.get(x, {}).get(rt, ()):
                    y = e[j]
                    if y != su and y not in vistos and (pred is None or pred(json.loads(e[3]))): vistos.add(y); nx.append(y)
            fr = nx
        return vistos
    def instancias(s, rt):
        r = [((('origen', e[1]), ('destino', e[2])), e[3], e[4]) for e in s.pt.get(rt, ())]
        return r + [(n[1], n[2], n[3]) for n in s.N.values() if n[0] == rt]
    def tipos_rel(s): return sorted({k[0] for k in s.E if not k[0].startswith('rol:')} | {n[0] for n in s.N.values()})
    def _ser_rels(s): return dict(aristas=[[k[0], k[1], k[2], k[3], sorted(e[4])] for k, e in sorted(s.E.items()) if not k[0].startswith('rol:')],
                                  instancias=[[nid, n[0], [list(p) for p in n[1]], n[2], sorted(n[3])] for nid, n in sorted(s.N.items())])
    def _cargar_rels(s, d):
        for rt, a, b, aj, sup in d['aristas']:
            for x in sup: s._arista(rt, a, b, aj, tuple(x))
        for nid, rt, parts, aj, sup in d['instancias']:
            s.N[nid] = [rt, tuple(tuple(p) for p in parts), aj, [tuple(x) for x in sup]]
            for ro, v in parts: s._arista('rol:' + ro, nid, v, '{}', None)
    def _obs_rels(s):
        for k, e in s.E.items():
            if not k[0].startswith('rol:'):
                for c, l in e[4]: yield ('R', k[0], (('origen', k[1]), ('destino', k[2])), k[3], c, l)
        for n in s.N.values():
            for c, l in n[3]: yield ('R', n[0], n[1], n[2], c, l)
    def _estructuras(s): return dict(aristas=len(s.E), nodos_de_instancia_reificados=len(s.N), listas_adyacencia=sum(len(v) for v in s.out.values()) + sum(len(v) for v in s.inn.values()))
