"""Base común de las candidatas: almacén de entidades/propiedades (idéntico en las tres: coste COMÚN) + serialización canónica de lo común.
Cada candidata implementa SOLO su representación de relaciones y su navegación (coste PARTICULAR)."""
import json, time
J = lambda v: json.dumps(v, ensure_ascii=False, sort_keys=True, separators=(',', ':'))
tipo_de = lambda s: s.split(':', 1)[0]
class Base:
    nombre = 'base'
    def __init__(s): s.K = {}; s.ent = {}; s.prop = {}; s.ix = {}; s.t_comun = s.t_part = 0.0
    # ---- construcción / adición
    def construir(s, K, obs):
        t = time.perf_counter(); R = []
        for k in K: s.K[k['id']] = k
        for o in obs:
            if o[0] == 'E': s._sup(s.ent.setdefault(o[1], []), (o[2], o[3]))
            elif o[0] == 'P':
                _, su, p, vj, cap, loc = o; d = s.prop.setdefault(su, {}).setdefault(p, {}); l = d.get(vj)
                if l is None: d[vj] = l = []; s.ix.setdefault((tipo_de(su), p, vj), set()).add(su)
                s._sup(l, (cap, loc))
            else: R.append(o)
        t1 = time.perf_counter(); s.t_comun += t1 - t; s._agregar_rels(R); s.t_part += time.perf_counter() - t1
    agregar = construir
    @staticmethod
    def _sup(l, x):
        if x not in l: l.append(x)
    # ---- primitivas comunes
    def sujetos(s, tipo): return [x for x in s.ent if x.startswith(tipo + ':')]
    def props(s, su): return s.prop.get(su, {})
    def buscar(s, tipo, prop, vj): return s.ix.get((tipo, prop, vj), set())
    def existe(s, su): return su in s.ent
    # ---- serialización canónica de lo común
    def _ser_comun(s):
        return dict(K=[s.K[k] for k in sorted(s.K)], ent=[[x, sorted(s.ent[x])] for x in sorted(s.ent)],
                    prop=[[x, p, vj, sorted(l)] for x in sorted(s.prop) for p in sorted(s.prop[x]) for vj, l in sorted(s.prop[x][p].items())])
    def serializar(s): d = s._ser_comun(); d['rels'] = s._ser_rels(); d['cand'] = s.nombre; return J(d).encode('utf8')
    @classmethod
    def deserializar(c, b):
        d = json.loads(b.decode('utf8')); s = c(); assert d['cand'] == s.nombre, 'candidata distinta'
        t = time.perf_counter()
        for k in d['K']: s.K[k['id']] = k
        for x, sup in d['ent']: s.ent[x] = [tuple(y) for y in sup]
        for x, p, vj, sup in d['prop']:
            s.prop.setdefault(x, {}).setdefault(p, {})[vj] = [tuple(y) for y in sup]; s.ix.setdefault((tipo_de(x), p, vj), set()).add(x)
        s.t_comun += time.perf_counter() - t; t = time.perf_counter(); s._cargar_rels(d['rels']); s.t_part += time.perf_counter() - t
        return s
    def observaciones(s):
        O = [('E', x, c, l) for x, sup in s.ent.items() for c, l in sup]
        O += [('P', x, p, vj, c, l) for x, pp in s.prop.items() for p, vv in pp.items() for vj, sup in vv.items() for c, l in sup]
        return list(s.K.values()), O + list(s._obs_rels())
    def estructuras(s): return dict(entidades=len(s.ent), sujetos_con_propiedades=len(s.prop), indice_propiedad_valor=len(s.ix), **s._estructuras())
