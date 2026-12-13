# INV-01.01.06.02 · Transformación de las propiedades de sale.order.name

[Informe](Informe.md) · [Archivos y huellas](Inventario.md)

**Alcance.** Declaración original de `SaleOrder` en S:34–35,64–71. La última columna de valores expresa una deducción tras la preparación de esa definición aislada. No se inspeccionó el registro. Las letras remiten al inventario y los números a líneas de código.

**Cómo leer la tabla.** El valor de clase es el que Python encontraría si el objeto no lo sobrescribe. La ausencia de una clave en `_args__` no implica que falte el atributo. La letra λ representa exactamente la función `lambda s: s.env._("New")`. «Alta» indica una regla explícita con entradas conocidas. «Condicionada» señala una premisa adicional indicada en la fila. Ningún grado equivale a observación dinámica.

## Seis argumentos proporcionados

| Propiedad | Declarado | En `_args__` | Predeterminado de clase | Regla aplicable | Esperado tras preparar la definición | Fuentes | Certeza |
|---|---|---|---|---|---|---|---|
| `string` | `"Order Reference"` | `"Order Reference"` | `None` | La etiqueta tiene contenido. No se genera otra desde el nombre. | `"Order Reference"` | S:65 · F:307,327–329,455,531,537–542 | Alta |
| `required` | `True` | `True` | `False` | Asignación directa. Sin regla de empresa activa. La comprobación de tipo es posterior. | `True` | S:66 · F:311,455,501–503,531,575–576 | Alta |
| `copy` | `False` | `False` | `True` en Field | La clave ya existe. Char no añade `mark_as_copy('name')`. | `False` | S:67 · F:292,329,455,531 · T:499–501,529–534 | Alta |
| `readonly` | `False` | `False` | `False` | La clave explícita se conserva. No se activan ramas de campo relacionado o calculado. | `False` explícito | S:68 · F:310,329,455,476–493,531 | Alta |
| `index` | `"trigram"` | `"trigram"` | `None` | La cadena se conserva. No se activa la regla de empresa. No se deduce un índice físico. | `"trigram"` | S:69 · F:107–115,290,455,501–512,531 | Alta |
| `default` | λ | La misma λ | `None` | La función ya es invocable. No se sustituye ni se ejecuta. | La misma λ. Su retorno queda sin evaluar. | S:70 · F:117–120,304,329,455,531,544–547 · A:346–359 | Alta sobre la función |

## Identidad y propiedades auxiliares

| Propiedad | Declarado | En `_args__` | Predeterminado de clase | Regla aplicable | Esperado tras preparar la definición | Fuentes | Certeza |
|---|---|---|---|---|---|---|---|
| `type` | Selección de `Char` | Ausente | `'char'` | Se resuelve en la clase del campo. | `'char'` | S:64 · T:495,520 | Alta |
| `name` | Atributo izquierdo `name` | Ausente | `''` | Nombre recibido de la clase propietaria. | `'name'` | S:64 · F:286,415–416,459–460 | Alta |
| `model_name` | `SaleOrder._name` | Ausente | `''` | Se toma del propietario. | `'sale.order'` | S:34–35 · F:287,415,459 | Alta |
| `_module` | Implícito | Ausente | `None` | El propietario aporta el módulo de la declaración. | `'sale'` bajo importación ordinaria | M:255–261 · F:275,420,456–461 | Condicionada |
| `_modules` | Omitido | Ausente | `()` | Tupla de módulos recogidos para esta aportación. | `('sale',)` bajo la misma premisa | F:276,443–463 | Condicionada |
| `_shareable` | Omitido | Ausente | `True` | Sin `related` verdadero ni desactivación explícita. | `True`, sin afirmar reutilización posterior | F:280,422–427 | Alta |
| `translate` | Omitido | Ausente | `False` | BaseString no normaliza una clave ausente. | `False` de clase | T:28–38 | Alta |
| `size` | Omitido | Ausente | `None` | Supera la comprobación de Char. | `None` | T:521–527,536–540 | Alta |
| `store` | Omitido | Ausente | `True` | No hay `compute` ni `related`. | `True` de clase | F:289,296,302,476–493 | Alta |
| `prefetch` | Omitido | Ausente | `True` | Se mantienen almacenamiento declarado, tipo de columna no vacío y `manual=False`. | `True` de clase | F:289–291,303,319,533–535,888–891 · T:30,536–540 | Alta |

**Lo que la tabla no establece.** No se ha comprobado el objeto efectivo de ninguna base, el texto traducido, el número definitivo de pedido, la configuración de una vista, el esquema físico ni el resultado de duplicar un registro.

