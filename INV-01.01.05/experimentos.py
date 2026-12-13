"""Experimentos de Python puro. No requieren Odoo."""
import sys

print(sys.implementation.name, sys.version.split()[0])
assert 'odoo' not in sys.modules

class A:
    def confirmar(self, eventos):
        eventos.append('A')
        return True

class B:
    def confirmar(self, eventos):
        eventos.append('B+')
        resultado = super().confirmar(eventos)
        eventos.append('B-')
        return resultado

class C:
    def confirmar(self, eventos):
        eventos.append('C+')
        resultado = super(C, self).confirmar(eventos)
        eventos.append('C-')
        return resultado

class D:
    def confirmar(self, eventos):
        eventos.append('D+')
        resultado = super().confirmar(eventos)
        eventos.append('D-')
        return resultado

class E:
    def confirmar(self, eventos):
        if self.cortar:
            eventos.append('E:fin')
            return True
        eventos.append('E+')
        resultado = super().confirmar(eventos)
        eventos.append('E-')
        return resultado

def mostrar(clase):
    print('bases', *(b.__name__ for b in clase.__bases__))
    print('MRO', *(b.__name__ for b in clase.__mro__))

def probar(objeto, cortar, esperado):
    objeto.cortar = cortar
    eventos = []
    resultado = objeto.confirmar(eventos)
    print(cortar, resultado, *eventos)
    assert resultado is True and eventos == esperado.split()

Modelo = type('Modelo', (A,), {})
objeto = Modelo()
mostrar(Modelo)
identidad = Modelo
Modelo.__bases__ = (E, D, C, B, A)
assert type(objeto) is identidad
mostrar(Modelo)
probar(objeto, False, 'E+ D+ C+ B+ A B- C- D- E-')
probar(objeto, True, 'E:fin')
Modelo.__bases__ = (C, E, D, B, A)
mostrar(Modelo)
probar(objeto, True, 'C+ E:fin C-')

class Raiz: pass
class Izquierda(Raiz): pass
class Derecha(Raiz): pass
class Diamante(Izquierda, Derecha): pass
mostrar(Diamante)
assert Diamante.__mro__ == (Diamante, Izquierda, Derecha, Raiz, object)

class Inverso(Derecha, Izquierda): pass
try:
    type('Conflicto', (Diamante, Inverso), {})
except TypeError as error:
    print(type(error).__name__, ' '.join(str(error).split()))
else:
    raise AssertionError('Se esperaba un conflicto de MRO')
assert 'odoo' not in sys.modules
print('OK')
