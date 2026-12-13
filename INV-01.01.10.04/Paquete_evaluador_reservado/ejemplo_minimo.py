"""Ejemplo público mínimo (datos inventados): construye las tres candidatas y hace consultas básicas."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent / 'codigo'))
from a1_relacional import A1
from a2_multigrafo import A2
from a4_hipergrafo import A4
from base import ext
import consultas as Q
K = [dict(id='cap:1', fuente='demo', orden=1, archivo='ejemplo_entrada.json', sha256='0', herramienta={}, contexto={}, ventana=None, revision='A', instalacion='inst:demo', estatus='observacion', cobertura={'amistad': 'completa'})]
O = [('E', 'persona:ana', 'cap:1', 'l1'), ('E', 'persona:beto', 'cap:1', 'l2'), ('P', 'persona:ana', 'edad', '30', 'cap:1', 'l1'),
     ('R', 'amistad', (('a', 'persona:ana'), ('b', 'persona:beto')), '{}', 'cap:1', 'l3'), ('R', 'reunion', (('anfitrion', 'persona:ana'), ('invitado', 'persona:beto'), ('invitado', 'persona:ana')), '{}', 'cap:1', 'l4')]
for C in (A1, A2, A4):
    r = C(); r.construir(K, O)
    print(C.nombre, [ext(y) for y, _, _ in r.vecinos('persona:ana', 'amistad', 'a', 'b')], Q.valores(r, 'persona:ana', 'edad')['respaldo'], Q.valores(r, 'persona:beto', 'edad')['estado'], len(r.instancias('reunion')), len(C.deserializar(r.serializar()).observaciones()[1]))
