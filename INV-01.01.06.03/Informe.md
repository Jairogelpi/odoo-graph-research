# INV-01.01.06.03 — Composición de declaraciones de un mismo campo

**12 de diciembre de 2026 · Odoo Enterprise 20.0+e.20261202 · Análisis estático**

**¿Conserva Odoo la procedencia individual de cada propiedad?** En el mecanismo estudiado, **no**. El campo reúne nombres de módulos y puede conservar temporalmente los objetos de partida. La actualización del diccionario de atributos no registra qué declaración aportó cada clave, qué valor sustituyó ni qué regla generó el resultado. Una extensión que solo cambia la ayuda puede figurar como último módulo de un campo cuya etiqueta sigue procediendo de Ventas.

[Tabla de composición](Tabla.md) · [Reconstrucción simbólica](Reconstruccion.md) · [Inventario y referencias](Inventario.md). Las letras seguidas de números identifican archivos y líneas originales.

## 1. De las clases a la tupla de campos

**Observación directa.** La búsqueda literal de `_base_fields__` en los archivos Python de la distribución y de los complementos adicionales encontró 16 líneas en cuatro archivos, incluidos comentarios. El inventario clasifica todas las coincidencias.

1. **Origen de los objetos.** En una clase de definición, `Field.__set_name__` comprueba que los argumentos no traigan ya `_base_fields__`, toma el módulo del propietario y añade el objeto a `owner._field_definitions` (F:418–427).
2. **Selección.** `model_classes._setup` retorna si `_setup_done__` es verdadero. En caso contrario guarda en `_model_classes__` las clases del MRO con `pool` ausente o `None` y limpia los atributos de campos anteriores (C:373–391).
3. **Agrupación.** En C:393–399 recorre esa tupla en sentido inverso. Solo procesa clases que son instancias de `models.MetaModel`. Recorre su lista local en orden y añade cada objeto a `definitions[field.name]`. Por tanto, el orden para un campo procede de la jerarquía Python y de las listas locales. No se ordena alfabéticamente por módulo. El auxiliar `resolve_mro` de F:51–64 no es el bucle empleado aquí.
4. **Ajustes condicionales.** C:401–416 puede añadir una declaración sintética con `translate` si la información previa del registro indica traducción y la última opción encontrada no la mantiene. C:417–434 contempla otro ajuste para `company_dependent` tras comprobar el tipo de la columna. Ambos crean un objeto del tipo de la **primera** entrada y lo añaden al final. No se consultó la base ni se supone que ocurran. Son relevantes porque el último objeto determina el tipo receptor.
5. **Construcción o reutilización.** C:435–447 distingue los caminos de la tabla siguiente. La colección transitoria es una lista. Aunque F:369–373 habla de una lista, el argumento suministrado en C:442,447 es una **tupla de objetos Field**, no una colección de nombres o de diccionarios.

| Condición | Operación |
|---|---|
| Todas las definiciones son compartibles, hay una sola y su modelo coincide | C:435–437 reutiliza el objeto directamente. No construye otra tupla para este camino. |
| Todas son compartibles y no se cumple lo anterior | C:438–444 busca en la caché débil por modelo y tupla ordenada (C:34). Si falta, crea un objeto de `type(fields_[-1])` con `_base_fields__=tuple(fields_)`. Lo añade con `shareable=True`. |
| Alguna no es compartible | C:445–447 crea un objeto del tipo de la última entrada con la misma forma de argumento y lo pasa a `add_field` sin solicitar uso compartido. |

**Vinculación y vida útil.** C:628–652 valida nombre y objeto, asigna el atributo a la clase, ajusta `_shareable`, llama expresamente a `__set_name__` y registra el campo. Si el objeto compartido ya no tiene argumentos, F:406–413 comprueba coherencia y retorna. Si se prepara sobre la clase del registro, F:428–434 elimina `_args__` del objeto receptor. Para campos no relacionados elimina también la entrada local `_base_fields__`. La lectura posterior puede devolver la tupla vacía de clase de F:278. Esto no borra las declaraciones de las clases originales.

**Otros consumidores.** `Selection._setup_attrs__` recorre las bases y el propio campo para procesar sus opciones específicas (Q:96–130). `Registry._setup_models__` puede recuperar una tupla conservada, vaciar el diccionario del objeto y reinicializarlo con esas bases (R:544–556). R:558–563 contempla una alternativa cuando falta dicha información en un campo relacionado manual. Estos caminos delimitan la vigencia de la evidencia.

## 2. Cómo se decide qué propiedades sobreviven

**Código original · Field._get_attrs · F:440–463**

```python
    def _get_attrs(self, model_class: type[BaseModel], name: str) -> dict[str, typing.Any]:
        """ Return the field parameter attributes as a dictionary. """
        # determine all inherited field attributes
        attrs = {}
        modules: list[str] = []
        for field in self._args__.get('_base_fields__', ()):
            if not isinstance(self, type(field)):
                # 'self' overrides 'field' and their types are not compatible;
                # so we ignore all the parameters collected so far
                attrs.clear()
                modules.clear()
                continue
            attrs.update(field._args__)
            if field._module:
                modules.append(field._module)
        attrs.update(self._args__)
        if self._module:
            modules.append(self._module)

        attrs['model_name'] = model_class._name
        attrs['name'] = name
        attrs['_module'] = modules[-1] if modules else None
        # the following is faster than calling unique or using OrderedSet
        attrs['_modules'] = tuple(unique(modules) if len(modules) > 1 else modules)
```

| Líneas F | Lectura del algoritmo |
|---|---|
| 443–445 | Empieza con un mapa y una lista de módulos vacíos. Recorre la tupla conservada en los argumentos del receptor. Si falta, utiliza una secuencia vacía. |
| 446–451 | Para cada aportación pregunta si el **receptor** es instancia del tipo Python de esa aportación. Si falla, vacía **ambos** acumuladores y salta la aportación incompatible. El recorrido sigue. No lanza aquí una excepción de cambio de tipo. |
| 452–454 | Para una aportación compatible copia las claves de `field._args__`. Una clave repetida sustituye su valor completo. Una omitida conserva el valor acumulado mientras no haya un reinicio. Si existe un módulo verdadero se añade a la lista, incluso cuando otra aportación vaya a reemplazar todas sus claves. |
| 455–457 | Actualiza con los argumentos del propio receptor y añade su módulo si lo tiene. En C:441–447 la última declaración ya fue incluida en la tupla. El receptor recién construido recibe el argumento técnico `_base_fields__`. No debe contarse como una segunda declaración empresarial del último módulo. |
| 459–463 | Fija modelo y nombre. `_module` toma el último módulo recogido o `None`. `_modules` usa `unique` para conservar la primera aparición de cada módulo superviviente (U:1181–1194). |

**Deducciones estáticas.** La compatibilidad es direccional. Si el receptor pertenece a una subclase del tipo anterior, puede satisfacer la prueba aunque las clases no sean idénticas. Compartir un antecesor no basta. Tras la última incompatibilidad solo sobreviven las contribuciones compatibles posteriores y los argumentos propios del receptor. Si la lista de módulos fuese A, B, A, quedarían `_module='A'` y `_modules=('A','B')`. Ni siquiera el último elemento de la tupla identifica siempre el último módulo procesado.

La pérdida de historial ocurre en dos momentos. `attrs.update` sustituye el valor sin guardar su autor. `attrs.clear()` y `modules.clear()` descartan lo acumulado cuando falla la prueba. La tupla original sigue disponible durante esa preparación, pero no se garantiza su conservación posterior. En otra fase, F:712–719 incluso puede ampliar `_modules` para campos heredados por delegación. La lectura de ese atributo depende del momento.

## 3. Cuándo intervienen las reglas y los valores predeterminados

**Observación directa.** Los insumos son los argumentos conservados de cada objeto. Pueden haber pasado ya por un constructor especializado. Por ejemplo, `BaseString` normaliza `translate` no invocable antes de delegar (T:34–38). F:327–329 filtra por identidad con `SENTINEL`. No copia todos los atributos ya preparados de una definición.

1. F:445–463 combina argumentos compatibles, incorpora los del receptor y asigna identidad y procedencia.
2. F:465–520 aplica reglas generales al mapa resultante. Entre ellas hay condiciones sobre nombre, cálculo, relación y dependencia de empresa. Algunas usan valores predeterminados solo cuando falta la clave. Otras pueden eliminar o transformar opciones. No se profundiza en esos subsistemas.
3. Para `Char`, T:529–534 recibe el mapa general. Si el nombre es `name` o `x_name`, la condición de traducción se cumple y la clave `copy` falta, genera una función de copia. Que una declaración aislada hubiese obtenido esta función no basta para que la transmita mediante `_args__`.
4. F:522–547 registra claves adicionales, actualiza el diccionario de instancia y completa precarga, etiqueta y valor predeterminado. Los valores de clase actúan por búsqueda de atributos cuando no hay un valor local. No se insertan todos en el mapa al inicio. T:524–527 añade la comprobación de tamaño para Char.

**Ausencia y falsedad.** Para `copy`, si ninguna normalización previa lo elimina, un argumento explícito `False` o `None` reemplaza la entrada anterior y evita la regla que exige ausencia de clave. Esto no acredita que `None` sea un valor admitido por todo el ciclo (F:139–145). Si se omite, un valor anterior compatible permanece. Para `default`, un `False` explícito termina envuelto en una función y `None` queda sin envolver (F:544–547). Para `string`, una etiqueta falsa puede regenerarse desde el nombre (F:537–542). Por eso el último valor escrito durante la mezcla no siempre coincide con el atributo preparado.

## 4. Dos casos reales de sale.order

**Observaciones de fuente.** Las cuatro declaraciones siguientes pertenecen a clases Python llamadas `SaleOrder(models.Model)`. El módulo `sale` declara `_name = "sale.order"` (N:34–35). Las rutas exactas se indican junto a cada fragmento. Se han seleccionado pares de aportaciones disponibles. No se afirma que sean exhaustivos, estén instalados juntos ni que se procesen en el orden mostrado.

### 4.1. expected_date · sustitución de una propiedad

**sale** · `odoo/addons/sale/models/sale_order.py:457–463`

```python
    expected_date = fields.Datetime(
        string="Expected Date",
        compute="_compute_expected_date",
        store=False,  # Note: can not be stored since depends on today()
        help="Delivery date you can promise to the customer, computed from the minimum lead time of"
        " the order lines.",
    )
```

**sale_stock** · `odoo/addons/sale_stock/models/sale_order.py:16–17,41–44`. La clase declara `_inherit = "sale.order"`.

```python
    expected_date = fields.Datetime( help="Delivery date you can promise to the customer, computed from the minimum lead time of "
                                          "the order lines in case of Service products. In case of shipping, the shipping policy of "
                                          "the order will be taken into account to either use the minimum or maximum lead time of "
                                          "the order lines.")
```

**Deducción.** Si Ventas se procesa antes y solo intervienen estas dos aportaciones de tipo `Datetime`, la segunda sustituye la ayuda íntegra. Se conservarían `string`, `compute` y `store=False` del primer objeto. La modificación del texto de ayuda por sí sola no demuestra un cambio del cálculo. E:11 y D:29,206 identifican la jerarquía del tipo.

### 4.2. payment_term_id · adición de una propiedad

**sale** · `odoo/addons/sale/models/sale_order.py:244–253`

```python
    payment_term_id = fields.Many2one(
        comodel_name="account.payment.term",
        string="Payment Terms",
        compute="_compute_payment_term_id",
        store=True,
        readonly=False,
        precompute=True,
        check_company=True,  # Unrequired company
        domain="['|', ('company_id', '=', False), ('company_id', '=', company_id)]",
    )
```

**sale_subscription** · `odoo/addons/sale_subscription/models/sale_order.py:37–39,106`. La clase declara `_name = 'sale.order'` y `_inherit = ["rating.mixin", "sale.order"]`.

```python
    payment_term_id = fields.Many2one(tracking=True)
```

**Deducción.** En ese orden, los dos objetos `Many2one` son compatibles. M:245–246 utiliza el marcador de omisión para el modelo relacionado y la etiqueta. El filtro F:327–329 permite que la extensión aporte únicamente `tracking=True`. El mapa conservaría los argumentos anteriores, incluido `readonly=False`. Que el mapa incluya `tracking` no demuestra que se haya registrado ningún cambio empresarial. La aceptación posterior de parámetros adicionales se distingue de la mezcla en F:526–531,557–569.

## 5. Qué se puede atribuir y qué se pierde

**Conclusión del código.** En este recorrido no se construye un mapa de propiedad a módulo de origen. Se conserva información de participación a nivel de campo, con las limitaciones señaladas. Tampoco se guarda en el valor preparado una explicación de si procede de una constante de clase, de una clave explícita o de una regla. El segundo orden de la [reconstrucción](Reconstruccion.md) deja un módulo en `_modules` sin que conserve ninguna clave ganadora.

Para reconstruir la procedencia de una propiedad concreta harían falta la versión de las fuentes, las clases aportantes y su orden real, los objetos y argumentos por declaración antes de perderlos, el tipo receptor, los reinicios por incompatibilidad y los ajustes sintéticos. También habría que distinguir la última escritura explícita de la regla que produjo el valor preparado. Si se desea explicar el valor efectivo de una instalación, falta contrastarlo con su registro y con cualquier transformación posterior.

## 6. Personalización segura

| Cambio | Mecanismo observado | Política candidata, pendiente de validar |
|---|---|---|
| Redefinir una propiedad | Una clave posterior compatible sustituye el valor completo (F:452). | Mostrar valor anterior, contribución que lo sustituye y regla posterior aplicable. |
| Omitirla | La omisión puede preservar una clave previa o dejar actuar al tipo. | Diferenciar «heredar», «fijar en falso» y «retirar el valor anterior». |
| Cambiar el tipo | La incompatibilidad reinicia argumentos y módulos. La rama no rechaza por sí sola el cambio (F:446–451). | Pedir revisión de las propiedades que se perderían antes de aceptar el cambio. |
| Alterar precedencia | El orden deriva del MRO filtrado inverso y de cada lista local (C:382–399). | Comparar conflictos por propiedad. Un cambio de orden no altera necesariamente todos los resultados. |
| Atribuir al módulo equivocado | `_module` y `_modules` resumen participantes, sin autor por clave (F:453–463). | Si falta la evidencia, mostrar origen indeterminado en lugar de atribuirlo al último módulo. |

**Barreras explícitas.** F:419 contiene una aserción contra introducir `_base_fields__` directamente en la declaración. C:630–646 valida el nombre admisible y la naturaleza de campo del objeto, y contempla un aviso por sobrescribir otro atributo. Estas comprobaciones no prueban que se mantenga la intención empresarial.

## 7. Alcance y preguntas abiertas

Se usaron exclusivamente lectura de fuentes y verificación de archivos. No se importó ni ejecutó Odoo, no se consultaron bases de datos y no se modificaron repositorios. No se construyeron extractores ni componentes de producto.

Quedan abiertas la composición concreta en una instalación, la presencia de aportaciones sintéticas, la identidad del campo que permanece en cada registro y la evidencia recuperable una vez finalizada su preparación. No se estudiaron las consecuencias sobre datos persistentes o migraciones.

