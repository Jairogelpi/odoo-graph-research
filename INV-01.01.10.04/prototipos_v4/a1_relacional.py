"""A1 (v3) · Modelo relacional con anotaciones. Una TABLA por tipo de relación (columnas = posiciones con su rol, orden canónico), filas únicas con tabla de soportes (anotación de procedencia),
un índice hash por POSICIÓN. Navegación = búsqueda por índice; alcanzabilidad = punto fijo semi-ingenuo. Esquema rígido: un tipo con otra firma de roles lanza EsquemaIncompatible (necesitaría DDL)."""
import json
from base import Base, J, EsquemaIncompatible
class A1(Base):
    nombre = 'A1'
    def __init__(s): super().__init__(); s.T = {}   # rtipo -> dict(roles, filas{(vals,attrs): [sup]}, ix[pos]{sujeto:[clave]})
    def _tabla(s, rt, roles):
        t = s.T.get(rt)
        if t is None: t = s.T[rt] = dict(roles=roles, filas={}, ix=[{} for _ in roles])
        if t['roles'] != roles: raise EsquemaIncompatible('A1: roles %s incompatibles con la tabla %s%s (DDL necesario)' % (roles, rt, t['roles']))
        return t
    def _agregar_rels(s, R):
        for _, rt, parts, aj, cap, loc in R:
            roles = tuple(r for r, _ in parts); t = s._tabla(rt, roles); vals = tuple(v for _, v in parts); k = (vals, aj); l = t['filas'].get(k)
            if l is None:
                t['filas'][k] = l = []
                for i, v in enumerate(vals): t['ix'][i].setdefault(v, []).append(k)
            s._sup(l, (cap, loc))
    def _pasos(s, su, rt, de, a):   # (clave, i, j): su está en la posición i con rol de; j != i con rol a
        t = s.T.get(rt)
        if not t: return
        P = [i for i, r in enumerate(t['roles']) if r == de]; Q_ = [j for j, r in enumerate(t['roles']) if r == a]
        for i in P:
            for k in t['ix'][i].get(su, ()):
                for j in Q_:
                    if j != i: yield t, k, j
    def _rels(s, su, rt=None, rol=None):
        out = []
        for r in ([rt] if rt else s.T):
            t = s.T.get(r)
            if not t: continue
            vistos = set()
            for i, ro in enumerate(t['roles']):
                if rol and ro != rol: continue
                for k in t['ix'][i].get(su, ()):
                    if k not in vistos: vistos.add(k); out.append((r, tuple(zip(t['roles'], k[0])), k[1], t['filas'][k]))
        return out
    def _vecinos(s, su, rt, de, a): return [(k[0][j], k[1], t['filas'][k]) for t, k, j in s._pasos(su, rt, de, a)]
    def _alcanzables(s, su, rt, de, a, pred=None):
        vistos = set(); fr = {su}
        while fr:                                     # semi-ingenuo: solo se une la frontera nueva
            nuevo = set()
            for x in fr:
                for t, k, j in s._pasos(x, rt, de, a):
                    y = k[0][j]
                    if y != su and y not in vistos and (pred is None or pred(json.loads(k[1]))): nuevo.add(y)
            vistos |= nuevo; fr = nuevo
        return vistos
    def _instancias(s, rt):
        t = s.T.get(rt); return [(tuple(zip(t['roles'], k[0])), k[1], sup) for k, sup in t['filas'].items()] if t else []
    def _tipos_rel(s): return sorted(s.T)
    def _ser_rels(s): return {rt: dict(roles=list(t['roles']), filas=[[list(k[0]), k[1], sorted(sup)] for k, sup in sorted(t['filas'].items())]) for rt, t in sorted(s.T.items())}
    def _cargar_rels(s, d):
        for rt, t in d.items():
            tb = s._tabla(rt, tuple(t['roles']))
            for vals, aj, sup in t['filas']:
                k = (tuple(vals), aj); tb['filas'][k] = [tuple(x) for x in sup]
                for i, v in enumerate(k[0]): tb['ix'][i].setdefault(v, []).append(k)
    def _obs_rels(s):
        for rt, t in s.T.items():
            for k, sup in t['filas'].items():
                for c, l in sup: yield ('R', rt, tuple(zip(t['roles'], k[0])), k[1], c, l)
    def _estructuras(s): return dict(tablas_de_relacion=len(s.T), filas_de_relacion=sum(len(t['filas']) for t in s.T.values()), indices_por_posicion=sum(len(ix) for t in s.T.values() for ix in t['ix']))
