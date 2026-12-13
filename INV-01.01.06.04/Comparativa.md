# Construcción y reutilización de campos · INV-01.01.06.04

[Informe](Informe.md) · [Diagrama](Ciclo.svg) · [Inventario](Inventario.md)

**Lectura estática.** L representa la lista no vacía de objetos de un nombre después de las posibles adiciones sintéticas (C:393–434). La condición «propia» compara `L[0].model_name` con `model_cls._name`. Las columnas B1 y B2 son resultados alternativos de una misma consulta de caché.

| Aspecto | A · Directa | B1 · Fallo de caché | B2 · Acierto de caché | C · No compartible |
|---|---|---|---|---|
| Condición | Todas compartibles, una propia | Todas compartibles, varias o una ajena, sin valor en caché | Igual que B1 con valor vivo | Al menos una con `_shareable` falso |
| Objeto elegido | `L[0]` | Nuevo objeto de `type(L[-1])` | Objeto recuperado | Nuevo objeto de `type(L[-1])` |
| Clave | No se consulta | `(model_cls._name, tuple(L))` | Misma forma de clave | No se consulta |
| Identidad prevista | Misma declaración | Distinto de las declaraciones para los tipos estudiados | Idéntico al valor recuperado | Distinto de la declaración en el caso Boolean |
| Ruta de incorporación | Asignación directa al mapa | `add_field(..., shareable=True)` | Igual que B1 | `add_field(...)` usa `False` |
| Descriptor local en la clase del registro | Esta rama no lo asigna. Puede resolverse por herencia | Se asigna | Se asigna la misma referencia | Se asigna |
| `__set_name__` en la clase del registro | No se llama en esta rama | Prepara atributos | Con `_args__ is None`, comprueba coherencia y retorna | Prepara atributos |
| `_args__` del objeto elegido después | Conserva los de la declaración | Elimina la entrada local | Normalmente ya eliminada | Elimina la entrada local |
| `_base_fields__` después | Habitualmente `()` de clase | Se retira localmente si no es relacionado | Se conserva el estado del objeto reutilizado | Se conserva si es relacionado, se retira si no lo es |
| Módulos | Metadatos de la definición | Resultado de combinar argumentos | Metadatos del objeto recuperado | Resultado de combinar argumentos, con posibles ajustes posteriores |
| Posible identidad entre registros | Sí, con la misma declaración en memoria | Puede poblar la caché para otro registro | Sí, con la misma clave y valor vivo | La construcción ordinaria no comparte el receptor por esa caché |
| Referencias | C:435–437 · F:418–427 | C:438–444,647–652 · F:428–434 | C:439–444 · F:406–413 | C:445–447,647–652 · F:422–434 |

**Punto común.** Las cuatro rutas dejan una referencia en `model_cls._fields__[name]`, visible por `model_cls._fields[name]`. La configuración aún puede cambiar estado o fallar. La caché no contiene los valores empresariales ni garantiza duración. La clave usa los objetos de L en orden, no sus nombres de módulo ni una comparación de sus argumentos. C:34–35,192–204,461–464,543–564 y W:92–97.

**Excepción temporal.** Reconstruir un campo no compartible en una nueva pasada completa y reinicializarlo por invalidación parcial son operaciones diferentes. R:544–556 puede conservar la identidad del receptor incluso manteniendo `_shareable=False`.

