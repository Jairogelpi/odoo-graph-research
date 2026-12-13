"""Base común (v3) de las candidatas: almacén de entidades/propiedades/negaciones (idéntico en las tres: coste COMÚN) + serialización canónica de lo común.
v3: identidad = (instalación, sujeto) [D05]; polaridad explícita 'N' [D07]; participantes en orden canónico estable por rol, con repetidos [D04].
Cada candidata implementa SOLO su representación de relaciones y su navegación (coste PARTICULAR).
Semántica de las primitivas (la que verifica la referencia independiente):
  vecinos(su, rt, de, a) -> [(y, attrs, soportes)] una entrada por (instancia, posición i con parts[i]==(de,su), posición j!=i con rol a)
  alcanzables(su, rt, de, a, pred) -> conjunto de nodos alcanzables en >=1 paso por vecinos (excluye el origen), pred(attrs) filtra pasos
  rels(su, rt, rol) -> [(rt, parts, attrs, soportes)] una entrada por instancia en la que su participa (con rol `rol` si se indica)
  instancias(rt) -> [(parts, attrs, soportes)]"""
import json, time
J = lambda v: json.dumps(v, ensure_ascii=False, sort_keys=True, separators=(',', ':'))
tipo_de = lambda s: s.split(':', 1)[0]
class NoSoportado(Exception): pass
class EsquemaIncompatible(NoSoportado): pass
def canon_partes(parts): return tuple(sorted(((r, v) for r, v in parts), key=lambda x: x[0]))   # sorted es estable: conserva el orden relativo dentro de cada rol
class Base:
    nombre = 'base'
    def __init__(s): s.K = {}; s.ent = {}; s.prop = {}; s.neg = {}; s.ix = {}; s.inst0 = None; s.t_comun = s.t_part = 0.0
    def q(s, su, cap):
        """Identidad local: el sujeto sin calificar pertenece a la instalación de la primera captura (ámbito por defecto); las demás se califican con @instalación."""
        i = s.K[cap]['instalacion']; return su if i == s.inst0 else su + '@' + i
    def desq(s, key, cap):
        suf = '@' + s.K[cap]['instalacion']; return key[:-len(suf)] if s.K[cap]['instalacion'] != s.inst0 and key.endswith(suf) else key
    # ---- construcción / adición
    def construir(s, K, obs):
        t = time.perf_counter(); R = []
        for k in K:
            s.K[k['id']] = k
            if s.inst0 is None: s.inst0 = k['instalacion']
        for o in obs:
            c = o[0]
            if c == 'E': s._sup(s.ent.setdefault(s.q(o[1], o[2]), []), (o[2], o[3]))
            elif c in ('P', 'N'):
                _, su, p, vj, cap, loc = o; su = s.q(su, cap); st = s.prop if c == 'P' else s.neg; d = st.setdefault(su, {}).setdefault(p, {}); l = d.get(vj)
                if l is None:
                    d[vj] = l = []
                    if c == 'P': s.ix.setdefault((tipo_de(su), p, vj), set()).add(su)
                s._sup(l, (cap, loc))
            else: R.append(('R', o[1], tuple((r, s.q(v, o[4])) for r, v in canon_partes(o[2])), o[3], o[4], o[5]))
        t1 = time.perf_counter(); s.t_comun += t1 - t; s._agregar_rels(R); s.t_part += time.perf_counter() - t1
    agregar = construir
    @staticmethod
    def _sup(l, x):
        if x not in l: l.append(x)
    # ---- primitivas comunes
    def sujetos(s, tipo): return [x for x in s.ent if x.startswith(tipo + ':')]
    def props(s, su): return s.prop.get(su, {})
    def negs(s, su): return s.neg.get(su, {})
    def buscar(s, tipo, prop, vj): return s.ix.get((tipo, prop, vj), set())
    def existe(s, su): return su in s.ent
    # ---- serialización canónica de lo común
    def _ser_comun(s):
        return dict(inst0=s.inst0, K=[s.K[k] for k in sorted(s.K)], ent=[[x, sorted(s.ent[x])] for x in sorted(s.ent)],
                    prop=[[x, p, vj, sorted(l)] for x in sorted(s.prop) for p in sorted(s.prop[x]) for vj, l in sorted(s.prop[x][p].items())],
                    neg=[[x, p, vj, sorted(l)] for x in sorted(s.neg) for p in sorted(s.neg[x]) for vj, l in sorted(s.neg[x][p].items())])
    def serializar(s): d = s._ser_comun(); d['rels'] = s._ser_rels(); d['cand'] = s.nombre; return J(d).encode('utf8')
    @classmethod
    def deserializar(c, b):
        d = json.loads(b.decode('utf8')); s = c(); assert d['cand'] == s.nombre, 'candidata distinta'
        t = time.perf_counter(); s.inst0 = d['inst0']
        for k in d['K']: s.K[k['id']] = k
        for x, sup in d['ent']: s.ent[x] = [tuple(y) for y in sup]
        for x, p, vj, sup in d['prop']:
            s.prop.setdefault(x, {}).setdefault(p, {})[vj] = [tuple(y) for y in sup]; s.ix.setdefault((tipo_de(x), p, vj), set()).add(x)
        for x, p, vj, sup in d['neg']: s.neg.setdefault(x, {}).setdefault(p, {})[vj] = [tuple(y) for y in sup]
        s.t_comun += time.perf_counter() - t; t = time.perf_counter(); s._cargar_rels(d['rels']); s.t_part += time.perf_counter() - t
        return s
    def observaciones(s):
        O = [('E', s.desq(x, c), c, l) for x, sup in s.ent.items() for c, l in sup]
        O += [('P', s.desq(x, c), p, vj, c, l) for x, pp in s.prop.items() for p, vv in pp.items() for vj, sup in vv.items() for c, l in sup]
        O += [('N', s.desq(x, c), p, vj, c, l) for x, pp in s.neg.items() for p, vv in pp.items() for vj, sup in vv.items() for c, l in sup]
        O += [('R', rt, tuple((r, s.desq(v, c)) for r, v in parts), aj, c, l) for _, rt, parts, aj, c, l in s._obs_rels()]
        return list(s.K.values()), O
    def estructuras(s): return dict(entidades=len(s.ent), sujetos_con_propiedades=len(s.prop), indice_propiedad_valor=len(s.ix), **s._estructuras())
