"""Pruebas mínimas que REPRODUCEN cada defecto (D01–D10). Se ejecutan sobre una versión del código (v2 = INV-01.01.10.03/prototipos, v3 = prototipos_v3).
Uso: python -B test_defectos.py <carpeta_de_prototipos> <salida.json>   (exit 0 siempre; el resultado está en el JSON)
Un fallo en v2 CONFIRMA el defecto; en v3 debe pasar o dar una abstención explícita (NO_SOPORTADO cuenta como pasa solo si la operación lo declara)."""
import sys, json, pathlib, importlib
P = pathlib.Path(sys.argv[1]).resolve(); sys.path.insert(0, str(P))
from a1_relacional import A1
from a2_multigrafo import A2
from a4_hipergrafo import A4
import consultas as Q, base as B
ext = getattr(B, 'ext', lambda k: k.split('\x1f')[0]); Abst = getattr(B, 'Abstencion', ())
X = lambda L: [ext(y) for y in L]
J = lambda v: json.dumps(v, ensure_ascii=False, sort_keys=True, separators=(',', ':'))
def cap(i, rev='A', inst='inst:x', cob=None, **kw): return dict(id='cap:%s' % i, fuente='f%s' % i, orden=1, archivo='a', sha256='0', herramienta={}, contexto={}, ventana=None, revision=rev, instalacion=inst, cobertura=cob or {}, **kw)
def S(C, K, O): r = C(); r.construir(K, O); return r
R = lambda rt, parts, c='cap:1', aj='{}', loc='l': ('R', rt, tuple(parts), aj, c, loc)
def d01(C):   # roles de relaciones binarias con nombres propios
    r = S(C, [cap(1)], [('E', 'n:a', 'cap:1', 'l'), ('E', 'n:b', 'cap:1', 'l'), R('amistad', [('a', 'n:a'), ('b', 'n:b')])])
    rr = r.rels('n:a', 'amistad'); ok = [tuple((ro, ext(v)) for ro, v in x[1]) for x in rr] == [(('a', 'n:a'), ('b', 'n:b'))] and X(y for y, _, _ in r.vecinos('n:a', 'amistad', 'a', 'b')) == ['n:b'] and r.vecinos('n:a', 'amistad', 'origen', 'destino') == []
    return ok, str(rr)
def d02(C):   # navegación n-aria filtrada por tipo de relación
    O = [R('t1', [('r1', 'n:x'), ('r2', 'n:y'), ('r3', 'n:z')]), R('t2', [('r1', 'n:x'), ('r2', 'n:w'), ('r3', 'n:z')])]
    r = S(C, [cap(1)], O); v1 = sorted(X(y for y, _, _ in r.vecinos('n:x', 't1', 'r1', 'r2'))); v2 = sorted(X(y for y, _, _ in r.vecinos('n:x', 't2', 'r1', 'r2')))
    return v1 == ['n:y'] and v2 == ['n:w'], (v1, v2)
def d03(C):   # alcanzabilidad sobre roles admitidos o NO_SOPORTADO explícito, nunca vacío incorrecto
    O = [R('amistad', [('a', 'n:1'), ('b', 'n:2')]), R('amistad', [('a', 'n:2'), ('b', 'n:3')]), R('t', [('r1', 'n:1'), ('r2', 'n:2'), ('r3', 'n:9')]), R('t', [('r1', 'n:2'), ('r2', 'n:3'), ('r3', 'n:9')])]
    r = S(C, [cap(1)], O)
    try: x = r.alcanzables('n:1', 'amistad', 'a', 'b'); y = r.alcanzables('n:1', 't', 'r1', 'r2')
    except Exception as e: return type(e).__name__ == 'NoSoportado', repr(e)
    return set(X(x)) == {'n:2', 'n:3'} and set(X(y)) == {'n:2', 'n:3'}, (sorted(x), sorted(y))
def d04(C):   # participantes repetidos, orden e identidad de instancia
    O = [R('t', [('r', 'n:x'), ('r', 'n:y'), ('s', 'n:x')]), R('t', [('r', 'n:y'), ('r', 'n:x'), ('s', 'n:x')], c='cap:1'), R('u', [('r', 'n:x'), ('r', 'n:x')])]
    r = S(C, [cap(1)], O); ins = r.instancias('t'); iu = r.instancias('u')
    ok = len(ins) == 2 and sorted(tuple((a, ext(b)) for a, b in p) for p, _, _ in ins) == sorted([(('r', 'n:x'), ('r', 'n:y'), ('s', 'n:x')), (('r', 'n:y'), ('r', 'n:x'), ('s', 'n:x')) ]) and len(iu) == 1 and tuple((a, ext(b)) for a, b in iu[0][0]) == (('r', 'n:x'), ('r', 'n:x'))
    vv = sorted(X(y for y, _, _ in r.vecinos('n:x', 't', 'r', 's')))
    return ok and vv == ['n:x', 'n:x'], (str(ins), str(iu), vv)
def d05(C):   # colisión de identidad entre instalaciones
    K = [cap(1, inst='inst:a'), cap(2, inst='inst:b')]; O = [('E', 'tabla:public.t', 'cap:1', 'l'), ('P', 'tabla:public.t', 'filas', '1', 'cap:1', 'l'), ('E', 'tabla:public.t', 'cap:2', 'l'), ('P', 'tabla:public.t', 'filas', '2', 'cap:2', 'l')]
    r = S(C, K, O); n = len([s for s in r.ent if ext(s) == 'tabla:public.t']); I = r.instalaciones()
    try: v = str(Q.valores(r, 'tabla:public.t', 'filas'))[:120]
    except Abst as e: v = 'abstención: ' + e.abstencion['motivo']
    return n == 2, (n, v)
def d06(C):   # alcance y revisión en cobertura y correspondencias
    K = [cap(1, rev='A', cob={'x': 'completa'}), cap(2, rev='B', cob={'x': 'parcial'})]; r = S(C, K, [('E', 'n:a', 'cap:1', 'l')])
    try: a, b = Q.cobertura(r, 'x', rev='A'), Q.cobertura(r, 'x', rev='B'); c = Q.correspondencias(r, 'n:a', 'x', 'sal', rev='A'); d = Q.correspondencias(r, 'n:a', 'x', 'sal', rev='B')
    except TypeError as e: return False, repr(e)
    return (a, b) == ('completa', 'parcial') and c['estado'] == 'ausencia observada' and d['estado'] == 'no observado', (a, b, c, d)
def d07(C):   # polaridad explícita, incompatibilidad de valores, hipótesis, desconocimiento
    K = [cap(1), cap(2), cap(3, estatus='hipotesis')]
    r = S(C, K, [('E', 'n:a', 'cap:1', 'l'), ('P', 'n:a', 'p', '1', 'cap:1', 'l'), ('P', 'n:a', 'p', '2', 'cap:2', 'l'), ('N', 'n:a', 'q', '5', 'cap:1', 'l'), ('P', 'n:a', 'q', '5', 'cap:2', 'l'), ('P', 'n:a', 'h', '7', 'cap:3', 'l'), ('N', 'n:a', 'z', '3', 'cap:1', 'l')])
    inc, pol, hip, neg, des = Q.valores(r, 'n:a', 'p'), Q.valores(r, 'n:a', 'q'), Q.valores(r, 'n:a', 'h'), Q.valores(r, 'n:a', 'z'), Q.valores(r, 'n:a', 'w')
    ok = inc.get('incompatibles') is True and inc.get('respaldo') != 'B' and pol.get('respaldo') == 'B' and hip.get('estado') != 'valor' and neg.get('respaldo') == 'F' and des['estado'] == 'no observado'
    return ok, (str(inc)[:150], pol.get('respaldo'), hip.get('estado'), neg.get('respaldo'))
def d08(C):   # comparación de relaciones
    K = [cap(1), cap(2)]; a = S(C, [cap(1)], [('E', 'n:a', 'cap:1', 'l'), R('t', [('origen', 'n:a'), ('destino', 'n:b')])]); b = S(C, [cap(1)], [('E', 'n:a', 'cap:1', 'l'), R('t', [('origen', 'n:a'), ('destino', 'n:c')])])
    d = Q.diff_repr(a, b); return len(d) >= 2, d
def d09(C):   # correspondencia derivada con regla, premisas y versión
    K = [cap(1, cob={})]; O = [('E', 'campo:m.f', 'cap:1', 'l'), R('almacena_columna', [('origen', 'campo:m.f'), ('destino', 'columna:public.t.f')]), R('contiene', [('origen', 'tabla:public.t'), ('destino', 'columna:public.t.f')])]
    r = S(C, K, O); c = Q.constituyentes(r, 'campo:m.f'); d = c.get('derivacion', {}).get(r._k('columna:public.t.f'))
    return bool(d) and all(k in d for k in ('regla', 'version', 'premisas')) and d['premisas'], str(c.get('derivacion'))[:200]
def d10(C):   # identidad física completa en la reconciliación
    O = [('E', 'fila_restriccion:c1', 'cap:1', 'l'), ('P', 'fila_restriccion:c1', 'nombre', J('c1'), 'cap:1', 'l'), ('P', 'fila_restriccion:c1', 'modelo', J('m1'), 'cap:1', 'l'),
         ('E', 'modelo:m1', 'cap:1', 'l'), ('P', 'modelo:m1', 'tabla', J('t1'), 'cap:1', 'l'),
         ('E', 'restriccion:public.t2.c1', 'cap:1', 'l'), ('P', 'restriccion:public.t2.c1', 'nombre', J('c1'), 'cap:1', 'l'), ('P', 'restriccion:public.t2.c1', 'tabla', J('t2'), 'cap:1', 'l'), ('P', 'restriccion:public.t2.c1', 'esquema', J('public'), 'cap:1', 'l')]
    r = S(C, [cap(1, cob={'restriccion': 'completa', 'indice': 'completa'})], O)
    f = getattr(Q, 'reconciliar_restricciones', None)
    res = f(r) if f else Q.reconciliar_existencia(r, 'fila_restriccion', 'nombre', ['restriccion', 'indice'], 'nombre')
    return len(res) == 1 and ext(res[0]['sujeto']) == 'fila_restriccion:c1', str(res)[:250]
def mk2(insts, orden):
    K = [cap(i + 1, inst=x) for i, x in enumerate(insts)]; O = []
    for i, x in enumerate(insts): O += [('E', 'tabla:public.t', 'cap:%d' % (i + 1), 'l'), ('P', 'tabla:public.t', 'filas', J(i), 'cap:%d' % (i + 1), 'l'), R('t', [('origen', 'tabla:public.t'), ('destino', 'tabla:public.u')], c='cap:%d' % (i + 1))]
    return [K[i] for i in orden], O
def e01(C):   # identidad e serialización independientes del orden de capturas e instalaciones
    a = S(C, *mk2(['inst:a', 'inst:b'], [0, 1])); b = S(C, *mk2(['inst:a', 'inst:b'], [1, 0])); K, O = mk2(['inst:a', 'inst:b'], [0, 1]); c = S(C, K[::-1], O[::-1])
    return a.serializar() == b.serializar() == c.serializar() and sorted(a.ent) == sorted(b.ent) == sorted(c.ent), (sorted(map(repr, a.ent)), sorted(map(repr, b.ent)))
def e02(C):   # sin colisión por concatenación de nombres e instalaciones
    K = [cap(1, inst='y'), cap(2, inst='x@y')]; r = S(C, K, [('E', 'tabla:t@x', 'cap:1', 'l'), ('E', 'tabla:t', 'cap:2', 'l')])
    try: S(C, [cap(3, inst='a\x1fb')], [('E', 'n:q', 'cap:3', 'l')]); rechaza = False
    except ValueError: rechaza = True
    except Exception: rechaza = False
    return len(r.ent) == 2 and rechaza, (len(r.ent), rechaza)
def e03(C):   # aislamiento de instalación: sin ámbito, abstención; con ámbito, solo esa instalación
    K, O = mk2(['inst:a', 'inst:b'], [0, 1]); r = S(C, K, O); res = []
    for f in (lambda: Q.valores(r, 'tabla:public.t', 'filas'), lambda: Q.seleccion(r, 'tabla', filas=0), lambda: Q.correspondencias(r, 'tabla:public.t', 't', 'sal')):
        try: v = f(); res.append(isinstance(v, dict) and v.get('estado') in ('no comparable',))
        except Abst: res.append(True)
    c = Q.cobertura(r, 'x'); r.ambito = 'inst:a'; v = Q.valores(r, 'tabla:public.t', 'filas'); s = Q.seleccion(r, 'tabla', filas=0)
    return all(res) and c == 'no comparable' and v['estado'] == 'valor' and [x['valor'] for x in v['valores']] == [0] and X(s) == ['tabla:public.t'] and len(s) == 1, (res, c, str(v)[:100])
def e04(C):   # aislamiento de revisión
    K = [cap(1, rev='A', cob={'x': 'completa'}), cap(2, rev='B', cob={'x': 'parcial'})]; O = [('E', 'n:a', 'cap:1', 'l'), ('P', 'n:a', 'p', '1', 'cap:1', 'l'), ('P', 'n:a', 'p', '2', 'cap:2', 'l'), R('x', [('origen', 'n:a'), ('destino', 'n:b')], c='cap:1')]; r = S(C, K, O); res = []
    try: Q.seleccion(r, 'n', p=1); res.append(False)
    except Abst: res.append(True)
    c = Q.correspondencias(r, 'n:a', 'x', 'sal'); k = Q.constituyentes(r, 'n:a')
    return all(res) and X(Q.seleccion(r, 'n', _rev='A', p=1)) == ['n:a'] and not Q.seleccion(r, 'n', _rev='B', p=1) and c['estado'] == 'no comparable' and k['estado'] == 'no comparable' and Q.cobertura(r, 'x') == 'no comparable', (res, c, k)
D = dict(E01=e01, E02=e02, E03=e03, E04=e04, D01=d01, D02=d02, D03=d03, D04=d04, D05=d05, D06=d06, D07=d07, D08=d08, D09=d09, D10=d10)
out = {}
for k, f in D.items():
    out[k] = {}
    for C in (A1, A2, A4):
        try: ok, det = f(C)
        except Exception as e: ok, det = False, 'EXCEPCIÓN %s: %s' % (type(e).__name__, str(e)[:150])
        out[k][C.nombre] = dict(ok=bool(ok), detalle=str(det)[:300])
pathlib.Path(sys.argv[2]).write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding='utf8')
print({k: {c: v['ok'] for c, v in d.items()} for k, d in out.items()})
