# INV-01.01.06.04 — Construcción y ciclo de vida del campo efectivo

**12 de diciembre de 2026 · Odoo Enterprise 20.0+e.20261202 · Investigación estática**

**Respuesta.** La clase del registro puede utilizar el objeto de la declaración original, recuperar un objeto compuesto compartido o crear uno nuevo. La elección depende de las aportaciones reunidas, su posibilidad de compartirse, el nombre del modelo y la disponibilidad de un valor en caché. Incorporar el objeto al mapa del modelo y completar su configuración son pasos distintos. Además, una preparación incremental puede conservar la identidad de un objeto mientras reemplaza sus atributos.

[Diagrama del ciclo](Ciclo.svg) · [Comparativa de construcción](Comparativa.md) · [Matriz de validación futura](Matriz.md) · [Inventario y claves de fuentes](Inventario.md)

## 1. Estructuras y responsabilidades

**Observaciones directas.** Las referencias combinan una letra del inventario y líneas de la fuente instalada. El diccionario interno se escribe exactamente `_fields__`, con un guion bajo inicial y dos finales.

| Estructura | Contenido, modificaciones y duración |
|---|---|
| `cls._field_definitions` | Lista que la metaclase prepara para cada declaración. `Field.__set_name__` añade el propio objeto. La preparación lee estas listas en orden inverso de las clases del MRO filtrado. La limpieza del mapa del registro no vacía esas listas (M:247–253, F:415–427, C:382–399). |
| `model_cls._fields__` | Diccionario local de la clase del registro, de nombre a objeto Field. Se crea vacío, se limpia en una reconstrucción, se rellena directamente o por `add_field` y admite retirada mediante `pop_field` (C:192–204,389–391,437,652–658). |
| `model_cls._fields` | Vista `MappingProxyType` sobre el diccionario anterior. Refleja sus cambios. Impide modificar el mapa a través de la vista, pero no congela los objetos que contiene (C:200–204, M:396–397). |
| `field._base_fields__` | Tupla de objetos de partida en orden de composición. Se pasa al constructor dentro de `_args__`, se incorpora a los atributos y en determinadas ramas se elimina la clave local. El valor de clase es `()` (C:439–447, F:278,327–329,431–434,445–455,531). |
| `SHARED_FIELD_CACHE` | Diccionario de valores débiles del módulo `odoo.orm.model_classes`. C:34–35,439–443 muestra la búsqueda y la inserción. Una entrada puede desaparecer cuando ya no hay referencias fuertes al valor (W:92–97). |

## 2. Cómo se elige el objeto

**Observación directa.** `setup_model_classes` separa la preparación de las bases Python, la recopilación de campos, su configuración y el trabajo posterior (C:321–350). `_setup` retorna inmediatamente si `model_cls._setup_done__` ya es verdadero. En caso contrario actualiza la selección del MRO, intenta eliminar los descriptores locales anteriores y limpia el diccionario sin sustituirlo (C:147–152,373–391).

C:393–399 agrupa las definiciones por nombre. C:401–434 contempla aportaciones sintéticas de traducción o dependencia de empresa. Las decisiones siguientes se toman sobre la lista resultante `fields_`. Contar coincidencias en archivos no basta para decidir qué rama se ejecutaría.

1. **Reutilización directa, C:435–437.** Todas las entradas deben ser compartibles, la lista debe contener exactamente una y su `model_name` debe coincidir con `model_cls._name`. Se asigna `fields_[0]` al diccionario. La rama no llama a `add_field`, no instala una copia local del descriptor ni consulta la caché.
2. **Composición compartible, C:438–444.** Si todas son compartibles y falla la condición anterior, busca con la clave `(model_cls._name, tuple(fields_))`. También entra aquí una sola declaración de otro modelo. Si falta el valor, obtiene la clase Python de la última entrada, construye un campo con `_base_fields__=tuple(fields_)` y lo guarda antes de llamar a `add_field`.
3. **Acierto de caché, C:439–444 y F:406–413.** Utiliza el valor recuperado y llama igualmente a `add_field(..., shareable=True)`. Si el objeto ya no conserva argumentos, `__set_name__` verifica propietario de registro, posibilidad de compartir, módulo salvo excepciones, modelo y nombre mediante aserciones. Después retorna sin rehacer los atributos iniciales. La configuración posterior tiene sus propias guardas.
4. **Alguna declaración no compartible, C:445–447.** Construye un receptor del tipo de la última entrada con la tupla completa. Llama a `add_field` con su valor predeterminado `shareable=False`. No busca ni publica el receptor en esa caché.

**Deducción sobre el alcance.** La clave no incluye identificador de base de datos ni nombre de campo como componente separado. Contiene el nombre del modelo y los objetos de definición ordenados. Dos listas con textos idénticos no acreditan igualdad de clave. Dos registros que comparten el mismo módulo Python en memoria podrían usar el mismo objeto por la vía directa o por un acierto de caché. La caché no garantiza esa identidad entre ejecuciones o procesos. Tampoco equivale a una caché de valores de pedidos.

## 3. Incorporación mediante add_field

**Implementación íntegra · C:628–652**

```python
def add_field(model_cls: type[BaseModel], name: str, field: Field, shareable: bool = False):
    """Add ``field`` to ``model_cls`` under ``name`` and set its _shareable flag."""
    # Assert the name is an existing field in the model, or any model in the _inherits
    # or a custom field (starting by `x_`)
    is_class_field = any(
        isinstance(getattr(model, name, None), fields.Field)
        for model in [model_cls] + [model_cls.pool[inherit] for inherit in model_cls._inherits]
    )
    if not (is_class_field or model_cls.pool['ir.model.fields']._is_manual_name(None, name)):
        raise ValidationError(  # pylint: disable=missing-gettext
            f"The field `{name}` is not defined in the `{model_cls._name}` Python class and does not start with 'x_'"
        )

    # Assert the attribute to assign is a Field
    if not isinstance(field, fields.Field):
        raise ValidationError("You can only add `fields.Field` objects to a model fields")  # pylint: disable=missing-gettext

    if not isinstance(getattr(model_cls, name, field), fields.Field):
        _logger.warning("In model %r, field %r overriding existing value", model_cls._name, name)
    setattr(model_cls, name, field)
    if field._shareable != shareable:
        field._shareable = shareable
    field.__set_name__(model_cls, name)
    # add field as an attribute and in model_cls._fields__ (for reflection)
    model_cls._fields__[name] = field
```

| Líneas C | Efecto |
|---|---|
| 632–635 | Busca mediante `getattr` si el nombre resuelve a un Field en la clase o en alguna clase indicada por `_inherits`. Puede encontrar un atributo heredado. |
| 636–639 | Si no se encontró un campo, exige que el validador admita el nombre manual. La implementación base de `ir.model.fields` comprueba el prefijo `x_` (I:579–580,1586–1587). Si ambas pruebas fallan lanza `ValidationError`. |
| 642–643 | Un objeto que no sea instancia de `fields.Field` produce otro `ValidationError`. |
| 645–647 | Si se llegó aquí y el nombre resuelve a un valor que no es campo, registra un aviso y ejecuta `setattr`. Un campo anterior puede ser reemplazado sin ese aviso. Si falta el atributo, el valor de reserva es el campo entrante. El aviso no permite eludir las dos validaciones anteriores. |
| 648–650 | Ajusta `_shareable` solo si difiere del parámetro recibido. A continuación llama expresamente a `field.__set_name__(model_cls, name)`. |
| 651–652 | Una vez terminada esa llamada, escribe el mismo objeto en el diccionario interno. La vista pública refleja la entrada. |

**Deducción.** Una excepción en `__set_name__` puede impedir llegar a C:652 después de ejecutar `setattr`. La función no muestra una reversión local. No se ha comprobado el resultado global de una carga fallida. Tras una incorporación satisfactoria aún quedan la preparación por campo, su validación y las operaciones posteriores del modelo.

## 4. Del campo incorporado al campo configurado

### 4.1. El modelo y el campo llevan marcas distintas

C:449–458 contempla campos manuales y heredados. C:461 pone `model_cls._setup_done__ = True`. Inmediatamente después C:463–464 llama a `field.prepare_setup()` para cada campo. La implementación base pone `field._setup_done = False` (F:554–555), aunque el atributo de clase parta de verdadero (F:277). El modelo ya está marcado cuando sus campos quedan pendientes. C:466–494 comprueba o deriva los nombres de representación y actividad y reúne los objetos de tabla.

### 4.2. Pasada de configuración y errores

1. C:543–550 crea un conjunto vacío del modelo con el entorno, recorre `_fields.items()` y llama a `field.setup(model)`. El método declara fuera de su alcance los disparadores de recálculo.
2. F:557–569 hace el trabajo solo si `_setup_done` es falso. Contrasta cada clave adicional con `model._valid_field_parameter`. Una clave no reconocida produce un aviso. M:521–523 contiene la implementación base de esa consulta.
3. F:570–573 elige `setup_related` o `setup_nonrelated`. En F:595–597 la implementación base de esta última no realiza trabajo. Una subclase puede especializarla.
4. F:575–586 avisa ante `required` o `readonly` no booleanos y ante ciertas dependencias de contexto en campos almacenados. Las excepciones previstas para las claves de contexto son idioma con traducción y empresa con dependencia de empresa. F:588–590 marca el campo como configurado y restablece propiedades memorizadas.
5. C:551–559 captura excepciones de configuración. Si `field.base_field.manual` es verdadero, aplaza la retirada de ese nombre y continúa. En otro caso propaga la excepción. F:905–908 sigue el campo heredado hasta su base o devuelve el propio objeto. C:560–564 registra los Many2one dependientes de empresa que pasaron la configuración y retira después los campos fallidos. `pop_field` elimina entrada y atributo local y contempla ajustes si era `_rec_name` (C:655–666).
6. C:345–350 calcula el orden de actualización y llama a `_post_model_setup__`. R:575–590 muestra que aún queda trabajo de registro. Ninguna de las dos marcas anteriores demuestra por sí sola que la instalación esté lista.

### 4.3. Límite de la rama relacionada

F:642–671 exige una ruta textual, recorre sus componentes y configura antes cualquier destino pendiente. Una ruta inalcanzable puede producir `ValueError`, un campo ausente `KeyError` y un tipo final incompatible `TypeError`. Guarda `related_field` y añade la dependencia de preparación desde el destino hacia el campo relacionado. F:673–709 contempla funciones auxiliares y copia atributos que no se fijaron localmente. Esta llamada anticipada explica por qué un campo podría llegar al recorrido general con su marca ya activa. No se siguieron los cálculos ni la persistencia.

## 5. Qué permanece y qué se puede reconstruir

| Atributo | Conservación y pérdida |
|---|---|
| `_args__` | F:327–329 conserva los argumentos filtrados. La declaración los mantiene. En la rama de registro con argumentos se retira la clave local tras preparar atributos (F:428–431). La lectura puede devolver entonces el valor de clase `None` (F:274). |
| `_base_fields__` | En la nueva composición entra como tupla. Si el receptor no es relacionado se descarta localmente. Para un relacionado se conserva a fin de repetir la preparación (F:432–434). Una tupla vacía al final no prueba que hubiese una sola declaración. |
| `_module` y `_modules` | F:420,445–463 recoge los módulos que sobreviven a la compatibilidad, elige el último y forma una tupla sin duplicados. F:710–719 puede ampliarla en la rama heredada. No se almacena ahí el autor de cada propiedad. |
| `_shareable` | Parte de verdadero en Field. Una declaración con `related` verdadero o desactivación explícita puede perder esa condición (F:280,422–424). C:648–649 ajusta el receptor. En una reinicialización parcial R:552 lo fuerza a falso. Es una condición de uso, no una prueba de que dos registros lo compartan. |

**Preparación incremental.** R:505–515 contrasta el caso completo con R:516–536, que marca modelos afectados, sus descendientes y modelos personalizados. La cola parte de los campos de los modelos concretos pendientes. Se evitan visitas repetidas y se añaden los dependientes de preparación (R:538–543,566–571).

Cuando el propietario de un campo alcanzado sigue preparado y el campo conserva bases, R:544–556 salva nombre y tupla, vacía `field.__dict__`, llama a `field.__init__(_base_fields__=base_fields)`, desactiva el uso compartido, repite `__set_name__` y deja el campo pendiente. **La variable sigue señalando el mismo objeto.** La información que se reconstruye procede del nombre, el propietario y las definiciones retenidas. No se recupera el historial a partir del último valor.

Si la primera condición falla y el propietario sigue preparado con un campo relacionado manual, R:558–564 marca todo el modelo para una nueva preparación. Esa alternativa no se aplica automáticamente a cualquier campo sin bases. R:566–575 invalida las entradas afectadas y vuelve a `setup_model_classes`.

## 6. Tres reconstrucciones estáticas

Los tres casos son **deducciones condicionales**. Se supone que el modelo necesita preparación, que se reúnen exactamente las declaraciones indicadas, que no hay adiciones sintéticas ni sustituciones posteriores y que las validaciones pasan. No se afirma que estas condiciones se den en `inv00_lab`.

### A. sale.order.name · declaración original reutilizada

N:34–35,64–71 muestra el `Char` de `SaleOrder` en Ventas. No solicita relación ni desactiva el uso compartido. Si es la única entrada y pertenece a `sale.order`, C:435–437 guarda ese mismo objeto en `_fields__['name']`. La vista `_fields` lo expone y el descriptor puede resolverse a través de la clase de definición. No hace falta una entrada local en el diccionario de la clase de registro.

Se espera conservar `_args__`, el módulo `sale` y la declaración de partida. La ruta no genera una tupla de composición. La configuración posterior sí puede cambiar estado en ese objeto. Falta comprobar cuántas declaraciones reales se reúnen y si dos registros del mismo proceso comparten la referencia.

### B. sale.order.expected_date · composición compartible

N:457–463 declara `Datetime` con etiqueta, cálculo, `store=False` y ayuda. S:16–17,41–44 aporta otro `Datetime` que solo cambia la ayuda. Bajo el orden supuesto Ventas → Inventario y con ambos objetos compartibles, la clave sería `('sale.order', (campo_sale, campo_sale_stock))`.

En un fallo de caché se espera un nuevo `Datetime` diferente de ambas declaraciones. En un acierto se usaría el valor vivo asociado. En ambos caminos `add_field` lo deja como descriptor local y valor del mapa. La etiqueta procedería de Ventas y la ayuda de Inventario. Dado que no es relacionado, el receptor recién preparado perdería las entradas locales `_args__` y `_base_fields__`, aunque las declaraciones conservarían sus argumentos. Se esperan `_module='sale_stock'` y `_modules=('sale','sale_stock')`. Estos metadatos no asignan la etiqueta a su autor. Faltan la lista y el orden reales, el estado previo de la caché y la comparación entre registros.

### C. sale.order.show_sol_numbers · receptor no compartible

**Declaración comprobada** en N:379, clase `SaleOrder` del módulo `sale`.

```python
    show_sol_numbers = fields.Boolean(related="company_id.show_sol_numbers")
```

N:73–75 declara `company_id` hacia `res.company`. A:12–13,77–79 aporta en esa empresa un `Boolean` con etiqueta `"Line Numbers"` y ayuda. B:21–25 identifica el tipo. Para la reconstrucción se requiere que el destino exista y permanezca compatible.

La cadena `related` verdadera hace que la declaración pase a no compartible y omita la preparación directa (F:418–427). Incluso con una sola entrada, C:445–447 crearía un receptor distinto mediante la tupla de una declaración. `add_field` lo asignaría a la clase y al mapa con `_shareable=False`. Se eliminaría `_args__` local, pero `_base_fields__` conservaría el objeto de origen. Se esperaría que `related_field` apuntase al Boolean de la empresa y que la etiqueta y la ayuda ausentes pudieran venir de ese destino (F:668–671,699–704,883–884).

El receptor podría conservar identidad ante un reinicio parcial y, en cambio, ser sustituido ante una nueva construcción completa. No se ha comprobado el destino efectivo, la copia de atributos ni qué modalidad de invalidación se produciría.

## 7. Conocimiento recuperable y límites

**Conclusión del código.** El registro final permite consultar el campo accesible por nombre en un momento determinado. La identidad con la declaración, la procedencia de cada valor y el camino de caché son cuestiones diferentes. Un atributo de clase heredado puede ocultar la desaparición de una clave local. Dos observaciones de un mismo objeto pueden corresponder a configuraciones distintas.

**Fuentes que habría que contrastar.** Para justificar el origen de una propiedad harían falta las declaraciones y sus argumentos, el orden real de aportaciones, los ajustes sintéticos, el tipo receptor, las reglas de preparación, el destino cuando sea relacionado y la instantánea del registro correspondiente. Para explicar una reutilización harían falta además la identidad de los objetos en el mismo proceso y el estado de la caché antes de la selección.

**Hipótesis para Odoo Graph.** Una explicación útil podría indicar si el origen de una propiedad se comprobó directamente, se dedujo de una regla o quedó indeterminado. Un lector limitado al registro final podría confundir un campo compuesto sin bases locales con una declaración única, o atribuir una etiqueta al último módulo aunque proceda de otro. La [matriz futura](Matriz.md) separa las pruebas necesarias para distinguir esos casos.

No se ejecutaron experimentos, no se importó ni ejecutó Odoo y no se consultaron bases de datos. Se leyeron exclusivamente archivos locales. No se implementó ningún componente del producto ni se avanzó a la siguiente fase.

