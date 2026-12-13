"""Pruebas unitarias (unittest) sobre datos pequeños y sintéticos. Python -B test_unitarios.py"""
import unittest, random, json, re, pathlib, itertools, collections
import contrato as CT, consultas as Q
from base import Base
from a1_relacional import A1
from a2_multigrafo import A2
from a4_hipergrafo import A4
CAND = (A1, A2, A4); J = CT.J
def mini(seed=0, n=40):
    rnd = random.Random(seed); cap = dict(id='cap:t', fuente='t', revision='A', cobertura={}, orden=1, archivo='x', sha256='0', instalacion='i'); O = []
    for i in range(n): O += [('E', 'n:%d' % i, 'cap:t', 'e%d' % i), ('P', 'n:%d' % i, 'v', J(rnd.randint(0, 5)), 'cap:t', 'p%d' % i)]
    for i in range(80): O.append(('R', 'e', (('origen', 'n:%d' % rnd.randrange(n)), ('destino', 'n:%d' % rnd.randrange(n))), J(dict(k=rnd.randint(0, 2))), 'cap:t', 'r%d' % i))
    for i in range(20): O.append(('R', 't', (('a', 'n:%d' % rnd.randrange(n)), ('b', 'n:%d' % rnd.randrange(n)), ('c', 'n:%d' % rnd.randrange(n))), '{}', 'cap:t', 't%d' % i))
    return [cap], O
class T(unittest.TestCase):
    def test_belnap(self): self.assertEqual([Q.belnap(a, b) for a, b in ((0, 0), (1, 0), (0, 1), (2, 3))], ['N', 'T', 'F', 'B'])
    def test_contrato_determinista(self):
        a = CT.construir(0.25)[1]; b = CT.construir(0.25)[1]; self.assertEqual(a, b)
    def test_contrato_sin_oid_ni_memoria(self):
        K, O = CT.construir(0.25); self.assertFalse([o for o in O if o[0] == 'P' and o[2] in ('oid', 'id_oid')])
    def test_ida_y_vuelta_y_equivalencia_de_primitivas(self):
        K, O = mini(); R = {}; canon = {o if o[0] != 'R' else ('R', o[1], tuple(sorted(o[2], key=lambda x: x[0])), o[3], o[4], o[5]) for o in O}
        for C in CAND: r = C(); r.construir(K, O); R[C.nombre] = r; self.assertEqual(set(r.observaciones()[1]), canon); self.assertEqual(set(C.deserializar(r.serializar()).observaciones()[1]), canon)
        for s in ['n:%d' % i for i in range(40)]:
            v = {n: sorted((y, aj) for y, aj, _ in r.vecinos(s, 'e', 'origen', 'destino')) for n, r in R.items()}; self.assertEqual(len({J(x) for x in v.values()}), 1)
            a = {n: sorted(r.alcanzables(s, 'e', 'origen', 'destino')) for n, r in R.items()}; self.assertEqual(len({J(x) for x in a.values()}), 1)
            t = {n: sorted((y, aj) for y, aj, _ in r.vecinos(s, 't', 'a', 'c')) for n, r in R.items()}; self.assertEqual(len({J(x) for x in t.values()}), 1)
    def test_alcanzables_contra_referencia(self):
        K, O = mini(3); adj = collections.defaultdict(set)
        for o in O:
            if o[0] == 'R' and o[1] == 'e': adj[o[2][0][1]].add(o[2][1][1])
        def ref(s):
            v, fr = set(), [s]
            while fr:
                nx = []
                for x in fr:
                    for y in adj[x]:
                        if y != s and y not in v: v.add(y); nx.append(y)
                fr = nx
            return v
        for C in CAND:
            r = C(); r.construir(K, O)
            for i in range(40): self.assertEqual({y.split('\x1f')[0] for y in r.alcanzables('n:%d' % i, 'e', 'origen', 'destino')}, ref('n:%d' % i))
    def test_filtro_por_atributos(self):
        K, O = mini(); 
        for C in CAND:
            r = C(); r.construir(K, O); a = r.alcanzables('n:1', 'e', 'origen', 'destino', lambda at: at['k'] == 0); b = r.alcanzables('n:1', 'e', 'origen', 'destino'); self.assertTrue(a <= b)
    def test_contradiccion_se_conserva_y_no_invalida(self):
        K, O = mini(); O += [('P', 'n:1', 'v', J(99), 'cap:t', 'x')]
        for C in CAND:
            r = C(); r.construir(K, O); v = Q.valores(r, 'n:1', 'v'); self.assertEqual(v['respaldo'], 'I'); self.assertTrue(v['incompatibles']); self.assertEqual(Q.valores(r, 'n:2', 'v')['estado'], 'valor')
    def test_abstencion_no_nulo(self):
        K, O = mini()
        for C in CAND: r = C(); r.construir(K, O); x = Q.valores(r, 'n:1', 'zz'); self.assertEqual(x['estado'], 'no observado'); self.assertIsNone(x.get('valor'))
    def test_adicion_idempotente(self):
        K, O = mini()
        for C in CAND: r = C(); r.construir(K, O); b = r.serializar(); r.agregar(K, O); self.assertEqual(r.serializar(), b)
    def test_a1_esquema_rigido(self):
        from base import EsquemaIncompatible
        k = dict(id='c', fuente='t', revision='A', instalacion='i', cobertura={}); r = A1(); r.construir([k], [('R', 'x', (('a', 'p'), ('b', 'q')), '{}', 'c', 'l')])
        with self.assertRaises(EsquemaIncompatible): r.construir([], [('R', 'x', (('a', 'p'), ('z', 'q')), '{}', 'c', 'l')])
    def test_identidad_por_esquema(self):
        K, O = CT.sintetico('B18')
        for C in CAND: r = C(); r.construir(K, O); self.assertEqual(len(r.sujetos('tabla')), 2); self.assertEqual(len(r.sujetos('restriccion')), 2)
    def test_candidatas_no_conocen_el_benchmark(self):
        d = pathlib.Path(__file__).parent
        for f in ('base.py', 'a1_relacional.py', 'a2_multigrafo.py', 'a4_hipergrafo.py', 'consultas.py', 'contrato.py'):
            t = (d / f).read_text(encoding='utf8')
            self.assertNotIn('Benchmark_esperados', t); self.assertNotIn('esperad', t.lower())
            for lit in ('sale_order_line', 'ir_actions', 'res.users', 'account_account__', 'password', 'discuss_channel'): self.assertNotIn(lit, t, (f, lit))
    def test_v2_revisiones_distintas_no_se_agregan(self):
        K = [dict(id='cA', fuente='t', revision='A', instalacion='i', cobertura={}), dict(id='cB', fuente='t', revision='B', instalacion='i', cobertura={})]; O = [('P', 's:1', 'p', J(1), 'cA', 'l'), ('P', 's:1', 'p', J(2), 'cB', 'l')]
        for C in CAND:
            r = C(); r.construir(K, O); self.assertEqual(Q.valores(r, 's:1', 'p')['estado'], 'no comparable'); self.assertEqual(Q.valores(r, 's:1', 'p', rev='A')['respaldo'], 'T')
    def test_instancias_por_tipo_equivalentes(self):
        K, O = mini(5); R = []
        for C in CAND: r = C(); r.construir(K, O); R.append({rt: sorted((tuple(sorted(p)), aj) for p, aj, _ in r.instancias(rt)) for rt in ('e', 't')})
        self.assertEqual(J(R[0]), J(R[1])); self.assertEqual(J(R[1]), J(R[2]))
if __name__ == '__main__': unittest.main(verbosity=1)
