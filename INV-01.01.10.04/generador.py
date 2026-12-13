"""Generador sintético INDEPENDIENTE de las candidatas (no importa ningún prototipo): produce flujos de observaciones con casos difíciles.
Cubre: relaciones binarias y n-arias; tipos distintos con roles compartidos; multiaristas e instancias repetidas desde capturas distintas; participantes repetidos; ciclos y autorrelaciones;
entidades homónimas en instalaciones y esquemas distintos; revisiones distintas; cobertura parcial y completa; valores incompatibles; polaridad explícita. Semilla = reproducible."""
import random, json
J = lambda v: json.dumps(v, ensure_ascii=False, sort_keys=True, separators=(',', ':'))
def generar(semilla, n_nodos=14, n_rel=40):
    g = random.Random(semilla); K = []; O = []
    insts = ['inst:a', 'inst:b', 'x@y']; revs = ['A', 'B']   # 'x@y' prueba que no hay colisión por concatenación
    for i in range(6):
        K.append(dict(id='cap:%d' % i, fuente='f%d' % (i % 2), orden=i, archivo='x', sha256='0' * 8, herramienta={}, contexto={}, ventana=None, revision=revs[(i // 3) % 2], instalacion=insts[i % 3],
                      estatus='hipotesis' if i == 5 and g.random() < .5 else 'observacion', cobertura={'t1': g.choice(['completa', 'parcial']), 't2': g.choice(['completa', 'parcial'])}))
    tipos = ['n', 'm']; nodos = ['%s:%s' % (g.choice(tipos), x) for x in 'abcdefghijklmn'[:n_nodos]]; nodos += ['tabla:public.t', 'tabla:otro.t', 'tabla:t@x', 'tabla:t']   # homónimos en esquemas distintos
    firmas = dict(bin1=('origen', 'destino'), bin2=('origen', 'destino'), bin3=('x', 'y'), ter1=('r1', 'r2', 'r3'), ter2=('r1', 'r2', 'r3'), rep=('r', 'r', 's'), cuad=('a', 'b', 'c', 'd'), uno=('r',))
    for i in range(len(K)):
        for n in nodos:
            if g.random() < .8: O.append(('E', n, 'cap:%d' % i, 'l%d' % g.randrange(9)))
            for p in ('p', 'q'):
                if g.random() < .5: O.append(('P', n, p, J(g.choice([1, 2, 'a', None, True])), 'cap:%d' % i, 'l'))
                if g.random() < .15: O.append(('N', n, p, J(g.choice([1, 2])), 'cap:%d' % i, 'l'))
    for _ in range(n_rel):
        rt = g.choice(list(firmas)); roles = firmas[rt]; c = 'cap:%d' % g.randrange(len(K))
        parts = [(r, g.choice(nodos)) for r in roles]
        if rt == 'bin1' and g.random() < .3: parts[1] = (parts[1][0], parts[0][1])        # autorrelación
        for _k in range(g.choice([1, 1, 2])): O.append(('R', rt, tuple(g.sample(parts, len(parts))), J({'pos': g.randrange(3)}), c, 'l%d' % g.randrange(9)))   # llega en orden aleatorio; 2 = duplicada desde otra posición
    for i, n in enumerate(nodos[:-5]): O.append(('R', 'bin1', (('origen', n), ('destino', nodos[(i + 1) % len(nodos[:-5])])), '{}', 'cap:0', 'ciclo'))   # un ciclo
    g.shuffle(O); return K, O
