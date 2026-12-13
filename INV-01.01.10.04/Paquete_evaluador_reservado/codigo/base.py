"""Base común (v4) de las candidatas: almacén de entidades/propiedades/negaciones (idéntico en las tres: coste COMÚN) + serialización canónica de lo común.
v4: la identidad interna es SIEMPRE ID(e) = (instalación, tipo, clave), codificada como  `tipo:clave` + U+001F + `instalación`  (sin ambigüedad: U+001F se prohíbe en nombres e instalaciones).
La identidad NO depende del orden de llegada de las capturas. Las consultas aceptan un sujeto externo `tipo:clave` (se resuelve en el ÁMBITO: el explícito `r.ambito` o la única
instalación presente; con varias y sin ámbito => Abstencion explícita) o un identificador completo.
Semántica de las primitivas (la que verifica la referencia independiente):
  vecinos(su, rt, de, a) -> [(y, attrs, soportes)] una entrada por (instancia, posición i con parts[i]==(de,su), posición j!=i con rol a)
  alcanzables(su, rt, de, a, pred) -> nodos alcanzables en >=1 paso por vecinos (excluye el origen); pred(attrs) filtra pasos
  rels(su, rt, rol) -> [(rt, parts, attrs, soportes)] una entrada por instancia en la que su participa (con rol `rol` si se indica)
  instancias(rt, inst) -> [(parts, attrs, soportes)] de la instalación indicada (o del ámbito)"""
import json, time
J = lambda v: json.dumps(v, ensure_ascii=False, sort_keys=True, separators=(',', ':'))
SEP = '\x1f'
ext = lambda k: k.split(SEP, 1)[0]                    # tipo:clave (nombre externo)
inst_de = lambda k: k.split(SEP, 1)[1] if SEP in k else None
tipo_de = lambda s: ext(s).split(':', 1)[0]
class NoSoportado(Exception): pass
class EsquemaIncompatible(NoSoportado): pass
class Abstencion(Exception):
    """La consulta no puede garantizar su alcance (instalación/revisión): se abstiene explícitamente; `.abstencion` = {estado, motivo}."""
    def __init__(s, estado, motivo): super().__init__(motivo); s.abstencion = dict(estado=estado, motivo=motivo)
def canon_partes(parts): return tuple(sorted(((r, v) for r, v in parts), key=lambda x: x[0]))   # sorted es estable: conserva el orden relativo dentro de cada rol
class Base:
    nombre = 'base'
    def __init__(s): s.K = {}; s.ent = {}; s.prop = {}; s.neg = {}; s.ix = {}; s.ambito = None; s.t_comun = s.t_part = 0.0
    # ---- identidad y ámbito
    def q(s, su, cap):
        i = s.K[cap]['instalacion']
        if SEP in su or SEP in i: raise ValueError('U+001F no se admite en sujetos ni instalaciones')
        return su + SEP + i
    def instalaciones(s): return sorted({k['instalacion'] for k in s.K.values()})
    def ambito_ef(s):
        if s.ambito is not None: return s.ambito
        I = s.instalaciones()
        if len(I) == 1: return I[0]
        raise Abstencion('no comparable', 'ámbito de instalación ambiguo (%d instalaciones) y sin ámbito explícito' % len(I))
    def _k(s, su): return su if SEP in su else su + SEP + s.ambito_ef()
    def revisiones(s, inst=None): return sorted({k['revision'] for k in s.K.values() if inst is None or k['instalacion'] == inst})
    # ---- construcción / adición
    def construir(s, K, obs):
        t = time.perf_counter(); R = []
        for k in K: s.K[k['id']] = k
        for o in obs:
            c = o[0]
            if c == 'E': s._sup(s.ent.setdefault(s.q(o[1], o[2]), []), (o[2], o[3]))
            elif c in ('P', 'N'):
                _, su, p, vj, cap, loc = o; su = s.q(su, cap); st = s.prop if c == 'P' else s.neg; d = st.setdefault(su, {}).setdefault(p, {}); l = d.get(vj)
                if l is None:
                    d[vj] = l = []
                    if c == 'P': s.ix.setdefault((inst_de(su), tipo_de(su), p, vj), set()).add(su)
                s._sup(l, (cap, loc))
            else: R.append(('R', o[1], tuple((r, s.q(v, o[4])) for r, v in canon_partes(o[2])), o[3], o[4], o[5]))
        t1 = time.perf_counter(); s.t_comun += t1 - t; s._agregar_rels(R); s.t_part += time.perf_counter() - t1
    agregar = construir
    @staticmethod
    def _sup(l, x):
        if x not in l: l.append(x)
    # ---- primitivas comunes (aceptan sujeto externo o identificador completo)
    def sujetos(s, tipo, inst=None): suf = SEP + (inst or s.ambito_ef()); return [x for x in s.ent if x.startswith(tipo + ':') and x.endswith(suf)]
    def props(s, su): return s.prop.get(s._k(su), {})
    def negs(s, su): return s.neg.get(s._k(su), {})
    def buscar(s, tipo, prop, vj, inst=None): return s.ix.get((inst or s.ambito_ef(), tipo, prop, vj), set())
    def existe(s, su): return s._k(su) in s.ent
    # ---- primitivas de relaciones: resuelven el sujeto y delegan en la candidata
    def rels(s, su, rt=None, rol=None): return s._rels(s._k(su), rt, rol)
    def vecinos(s, su, rt, de, a): return s._vecinos(s._k(su), rt, de, a)
    def alcanzables(s, su, rt, de, a, pred=None): return s._alcanzables(s._k(su), rt, de, a, pred)
    def instancias(s, rt, inst=None):
        suf = SEP + (inst or s.ambito_ef()); return [x for x in s._instancias(rt) if x[0][0][1].endswith(suf)]
    def tipos_rel(s): return s._tipos_rel()
    # ---- serialización canónica de lo común
    def _ser_comun(s):
        return dict(K=[s.K[k] for k in sorted(s.K)], ent=[[x, sorted(s.ent[x])] for x in sorted(s.ent)],
                    prop=[[x, p, vj, sorted(l)] for x in sorted(s.prop) for p in sorted(s.prop[x]) for vj, l in sorted(s.prop[x][p].items())],
                    neg=[[x, p, vj, sorted(l)] for x in sorted(s.neg) for p in sorted(s.neg[x]) for vj, l in sorted(s.neg[x][p].items())])
    def serializar(s): d = s._ser_comun(); d['rels'] = s._ser_rels(); d['cand'] = s.nombre; return J(d).encode('utf8')
    @classmethod
    def deserializar(c, b):
        d = json.loads(b.decode('utf8')); s = c(); assert d['cand'] == s.nombre, 'candidata distinta'
        t = time.perf_counter()
        for k in d['K']: s.K[k['id']] = k
        for x, sup in d['ent']: s.ent[x] = [tuple(y) for y in sup]
        for x, p, vj, sup in d['prop']:
            s.prop.setdefault(x, {}).setdefault(p, {})[vj] = [tuple(y) for y in sup]; s.ix.setdefault((inst_de(x), tipo_de(x), p, vj), set()).add(x)
        for x, p, vj, sup in d['neg']: s.neg.setdefault(x, {}).setdefault(p, {})[vj] = [tuple(y) for y in sup]
        s.t_comun += time.perf_counter() - t; t = time.perf_counter(); s._cargar_rels(d['rels']); s.t_part += time.perf_counter() - t
        return s
    def observaciones(s):
        O = [('E', ext(x), c, l) for x, sup in s.ent.items() for c, l in sup]
        O += [('P', ext(x), p, vj, c, l) for x, pp in s.prop.items() for p, vv in pp.items() for vj, sup in vv.items() for c, l in sup]
        O += [('N', ext(x), p, vj, c, l) for x, pp in s.neg.items() for p, vv in pp.items() for vj, sup in vv.items() for c, l in sup]
        O += [('R', rt, tuple((r, ext(v)) for r, v in parts), aj, c, l) for _, rt, parts, aj, c, l in s._obs_rels()]
        return list(s.K.values()), O
    def estructuras(s): return dict(entidades=len(s.ent), sujetos_con_propiedades=len(s.prop), indice_propiedad_valor=len(s.ix), **s._estructuras())
