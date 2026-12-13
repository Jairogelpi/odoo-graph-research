"""Solo Python 3.12. Descriptor didactico sin ORM, bases de datos ni Odoo."""
import sys
from typing import Literal

assert 'odoo' not in sys.modules
print(sys.implementation.name, sys.version.split()[0])

class Descriptor[T]:
    def __set_name__(self, owner, name):
        self.owner = owner
        self.name = name
        print('__set_name__', owner.__name__, name)

    def __get__(self, instance, owner=None):
        if instance is None:
            print('__get__ clase')
            return self
        print('__get__ instancia')
        return instance.datos[self.name]

    def __set__(self, instance, value):
        print('__set__', value)
        instance.datos[self.name] = value

class Texto(Descriptor[str | Literal[False]]):
    pass

class Referencia(Texto):
    pass

class Pedido:
    name = Referencia()
    def __init__(self):
        self.datos = {}

d = vars(Pedido)['name']
print('metaclase:', type(Referencia).__name__)
print('jerarquia:', *(c.__name__ for c in Referencia.__mro__))
assert type(d) is Referencia and d.owner is Pedido and d.name == 'name'
assert Pedido.name is d
a, b = Pedido(), Pedido()
a.name = 'P-01'
b.name = 'P-02'
a.__dict__['name'] = 'sombra'
x, y = a.name, b.name
print('valor a:', x, 'valor b:', y)
print('entrada homonima:', vars(a)['name'])
assert (x, y) == ('P-01', 'P-02')
assert vars(Pedido)['name'] is d and x is not d and y is not d
assert 'odoo' not in sys.modules
print('OK')
