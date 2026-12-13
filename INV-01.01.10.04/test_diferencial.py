"""Pruebas diferenciales: cada candidata contra la referencia sencilla independiente sobre entradas sintéticas generadas aparte (3 instalaciones, 2 revisiones, homónimos, 'x@y').
Uso: python -B test_diferencial.py <carpeta_prototipos> <salida.json> [n_semillas]"""
import sys, json, pathlib, itertools, collections, random
P = pathlib.Path(sys.argv[1]).resolve(); sys.path.insert(0, str(P)); sys.path.insert(0, str(pathlib.Path(__file__).parent))
from a1_relacional import A1
from a2_multigrafo import A2
from a4_hipergrafo import A4
from base import Abstencion
from referencia import Ref
from generador import generar
N = int(sys.argv[3]) if len(sys.argv) > 3 else 60
mset = lambda L: sorted(json.dumps(x, sort_keys=True, default=str) for x in L)
def S(C, K, O): r = C(); r.construir(K, O); return r
def comparar(C, K, O, sem):
    fallos = []; ref = S(Ref, K, O); r = S(C, K, O); chk = lambda nom, a, b: a == b or fallos.append(nom)
    ents = sorted(ref._E()); insts = ref.instalaciones(); chk('sujetos', sorted(r.ent), ents)
    for i in insts:
        for tp in ('n', 'm', 'tabla'): chk('sujetos_tipo', sorted(r.sujetos(tp, i)), ref.sujetos(tp, i))
        for p in ('p', 'q'):
            for vj in ('1', '2', '"a"', 'null', 'true'):
                for tp in ('n', 'm', 'tabla'): chk('buscar', set(r.buscar(tp, p, vj, i)), ref.buscar(tp, p, vj, i))
    for x in ents:
        chk('existe', r.existe(x), True); chk('props', {p: {v: sorted(l) for v, l in d.items()} for p, d in r.props(x).items()}, ref.props(x)); chk('negs', {p: {v: sorted(l) for v, l in d.items()} for p, d in r.negs(x).items()}, ref.negs(x))
    chk('tipos_rel', r.tipos_rel(), ref.tipos_rel())
    for rt in ref.tipos_rel():
        for i in insts: chk('instancias', mset((p, a, sorted(s)) for p, a, s in r.instancias(rt, i)), mset(ref.instancias(rt, i)))
        roles = sorted({ro for i in insts for p, _, _ in ref.instancias(rt, i) for ro, _ in p})
        for x in ents:
            chk('rels', mset((t, p, a, sorted(s)) for t, p, a, s in r.rels(x, rt)), mset(ref.rels(x, rt)))
            for ro in roles: chk('rels_rol', mset((t, p, a, sorted(s)) for t, p, a, s in r.rels(x, rt, ro)), mset(ref.rels(x, rt, ro)))
            for de, a in itertools.product(roles, roles): chk('vecinos', mset((y, aj, sorted(s)) for y, aj, s in r.vecinos(x, rt, de, a)), mset(ref.vecinos(x, rt, de, a)))
        for x in ents[:12]:
            for de, a in itertools.product(roles, roles):
                chk('alcanzables', r.alcanzables(x, rt, de, a), ref.alcanzables(x, rt, de, a)); pr = lambda at: at.get('pos', 0) % 2 == 0; chk('alcanzables_pred', r.alcanzables(x, rt, de, a, pr), ref.alcanzables(x, rt, de, a, pr))
    Kr, Or = r.observaciones(); chk('reconstruccion', set(Or), ref.observaciones_canon()); chk('reconstruccion_K', sorted(k['id'] for k in Kr), sorted(k['id'] for k in K))
    r2 = C.deserializar(r.serializar()); chk('ida_y_vuelta_bytes', r2.serializar(), r.serializar()); chk('ida_y_vuelta_obs', set(r2.observaciones()[1]), set(Or))
    for x in ents[:8]:
        for rt in ref.tipos_rel(): chk('ida_y_vuelta_rels', mset((t, p, a, sorted(s)) for t, p, a, s in r2.rels(x, rt)), mset(ref.rels(x, rt)))
    h = len(O) // 2; r3 = S(C, K, O[:h]); r3.agregar([], O[h:]); chk('actualizacion', r3.serializar(), r.serializar())
    g = random.Random(sem); K2, O2 = list(K), list(O); g.shuffle(K2); g.shuffle(O2); chk('permutacion_obs_y_capturas', S(C, K2, O2).serializar(), r.serializar()); chk('permutacion_inversa', S(C, K[::-1], O[::-1]).serializar(), r.serializar())
    # ámbito: con varias instalaciones y sin ámbito explícito, abstención; con ámbito explícito, solo esa instalación
    try: r.props('n:a'); fallos.append('ambito_ambiguo_sin_abstencion')
    except Abstencion: pass
    r.ambito = insts[0]; ref.ambito = insts[0]; chk('ambito_explicito', {p: {v: sorted(l) for v, l in d.items()} for p, d in r.props('n:a').items()}, ref.props('n:a')); chk('ambito_sujetos', sorted(r.sujetos('n')), ref.sujetos('n'))
    return fallos
res = {C.nombre: collections.Counter() for C in (A1, A2, A4)}; casos = 0; excep = collections.Counter()
for sem in range(N):
    K, O = generar(sem, n_nodos=6 + sem % 9, n_rel=10 + 3 * (sem % 15)); casos += 1
    for C in (A1, A2, A4):
        try: f = comparar(C, K, O, sem)
        except Exception as e: f = ['EXCEPCIÓN ' + type(e).__name__]; excep[(C.nombre, type(e).__name__, str(e)[:80])] += 1
        for x in f: res[C.nombre][x] += 1
out = dict(semillas=N, casos=casos, instalaciones=3, fallos={c: dict(v) for c, v in res.items()}, excepciones=[[list(k), v] for k, v in excep.items()])
pathlib.Path(sys.argv[2]).write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding='utf8'); print(json.dumps(out['fallos'], ensure_ascii=False), out['excepciones'][:3])
