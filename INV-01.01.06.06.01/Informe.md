# INV-01.01.06.06.01 · Naturaleza y vinculación de los campos `related` en Odoo 20

12 de diciembre de 2026 · Odoo Enterprise 20.0+e-20261202 · **investigación exclusivamente estática**: no se ejecutó ningún experimento ni se modificó Odoo.

[Inventario](Inventario.md) · [Preguntas](Preguntas.md) · Fuentes: [05.01/Fuentes](../INV-01.01.06.05.05.01/Fuentes), [05.02/Fuentes](../INV-01.01.06.05.05.02/Fuentes), [Fuentes locales](Fuentes)

Convención: **[L]** leído literalmente en el código, **[D]** deducido, **[H]** hipótesis pendiente de contraste. Las rutas `fields.py:n` remiten a `INV-01.01.06.05.05.01/Fuentes/orm/fields.py`; `registry.py` y `models.py` a las copias de 05.02 y 05.01. Esta fase no toca el hallazgo restringido de 05.04.

## 1. Respuesta resumida

Un campo `related='a.b.c'` **no es un tipo de campo distinto: es un campo ordinario del mismo tipo que su destino, al que el registro le sintetiza, en el momento de la configuración, un `compute`, y según las condiciones un `inverse`, un `search` y un `compute_sql`**, copiándole propiedades del campo de destino. [L] No es una referencia viva al campo remoto: es un campo calculado con un camino de cálculo conocido por el ORM, y sus propiedades cambian según el valor de `store`, `readonly`, `related_sudo`, `inherited`, las condiciones de la cadena y la capacidad de búsqueda de cada eslabón.

## 2. Dónde se define y cómo se declara

- **Atributo `Field.related`:** `str | None`, «secuencia de nombres de campos» (`fields.py:257, 302`); `related_field` es el campo de destino resuelto (`:315`). [L]
- **Formato admitido:** una cadena con nombres separados por punto: `'order_id.user_id'`. Todos los eslabones salvo el último deben ser relacionales (many2one, one2many, many2many): si no, `ValueError: Field … is not reachable` (`:649-653`). Los eslabones intermedios x2many se recorren tomando el primer registro (`[:1]`, `:762, 804`). [L]
- **Parámetros asociados:** `related_sudo` (único parámetro de campo aceptado de forma explícita por `_valid_field_parameter`, `models.py:521-523`); `store`, `readonly`, `copy`, `depends`, `precompute`, `compute_sudo`, `string`, `help`, `groups`. [L]
- **No existe otro formato** (lista, tupla, objeto) en este código: solo cadena. [D]
- **Efecto de declarar `compute` y `related` a la vez:** advertencia y se descarta el `compute` (`:476-478`). [L]

### Valores por defecto que impone `related` (`fields.py:476-493`) [L]

|Atributo|Valor por defecto|Observación|
|---|---|---|
|`store`|`False`|se puede forzar `store=True`|
|`compute_sudo`|`related_sudo` (por defecto `True`)|el cálculo se hace como superusuario|
|`copy`|`False`|no se copia al duplicar|
|`readonly`|`True`|salvo que se indique otra cosa|

[D] El valor `compute_sudo=True` por defecto es una decisión de diseño con consecuencia de autorización: el valor relacionado se obtiene sin las reglas del usuario sobre la cadena. Se trata aquí como propiedad de diseño, sin conexión con otras líneas de investigación; su representación se planteará en §7.

## 3. Cómo se construye: `setup_related` (`fields.py:642-729`) [L]

1. **Recorre la cadena.** Para cada nombre: debe haber modelo alcanzable, el campo debe existir (`KeyError` si no) y se configura si no lo estaba. Anota el siguiente modelo mediante `comodel_name` si el campo es relacional. (`:649-663`)
2. **Compatibilidad de tipos.** Solo se compara `self.type != field.type` del **último** eslabón; si difiere, `TypeError` (`:665-666`). No se comparan `comodel_name`, `selection`, precisión ni longitud en este punto. [L] [H] Hay compatibilidad de tipo, no de forma; los atributos específicos se heredan por las propiedades `_related_*` (ver abajo).
3. **Registra el vínculo de invalidación.** `model.pool.field_setup_dependents.add(field, self)` (`:671`): si la configuración del campo de destino se invalida, la del campo `related` también.
4. **Sintetiza el comportamiento** (`:674-692`):
   - `compute = _compute_related` siempre.
   - `inverse = _inverse_related` si `inherited` o si ni el campo ni el destino son `readonly`.
   - `compute_sql = _compute_sql_related` si no es `store` y **todos** los eslabones tienen `column_type`, son `store` o tienen `compute_sql`, y ninguno de los intermedios pertenece a un modelo con `_access_domain_heavy`.
   - `search = _search_related` si no es `store` y todos los eslabones son buscables (`store`, `search` o `compute_sql`, `:1030-1031`).
5. **Copia propiedades del destino** (`:700-708`): para cada `_related_<attr>` de la clase del campo: `string`, `help`, `groups`, `aggregator` (`:883-886`); en many2one `comodel_name`, `context` y `domain` (`fields_relational.py:104-120`); en numéricos `_digits` y `_min_display_digits` (`fields_numeric.py:150-151`). Solo si el atributo **no** está declarado en el propio campo. Además copia `_extra_keys__` del destino si el modelo los admite. [L]
6. **Campos heredados (`_inherits`):** `inherited=True` fuerza `inverse`, añade `required` del destino y fusiona módulos (`:710-720`). [L]
7. **Inicialización de columna** para `store=True` con una sola relación (`'x_id.y'`), destino almacenado, no calculado y con columna: se usa `_init_column_related` (SQL directo `UPDATE … FROM`, `:723-729, 853-880`). [L]

## 4. Cómo obtiene su valor

- **Lectura (`_compute_related`, `:731-774`).** Recorre los eslabones **un campo cada vez para todos los registros** (para aprovechar la precarga) tomando `value[name][:1]`, y asigna `value[related_field.name]` pasado por `_process_related` (gancho sin transformación, `:795`). Si un eslabón lanza `AccessError`, lo reenvía añadiendo «Implicitly accessed through…» (`:763-772`). El valor se calcula en `sudo` si `compute_sudo`. [L]
- **SQL (`_compute_sql_related`, `:776-793`).** Encadena `sql[fname]` por la cadena; pasa a `sudo` si `compute_sudo`. `Field.to_sql` lo usa cuando el campo no es almacenado (`:1373-1376`). [L]
- **Escritura (`_inverse_related`, `:799-813`).** Camina hasta el penúltimo eslabón (primer registro) y asigna el destino **solo si** registro y destino son ambos reales o ambos nuevos. Escribe en el modelo remoto. [L]
- **Búsqueda (`_search_related`, `:815-851`).** Reescribe `('x.y.z', op, v)` como `('x','any',[('y','any',[('z',op,v)])])`, con `any!` si `compute_sudo`; añade «o nulo» a many2one no obligatorios cuando la condición admite nulos; con operador negativo y valor no nulo devuelve `NotImplemented` para que el ORM reintente con el operador positivo. [L] Es el mecanismo de reescritura de dominio de 05.01/05.02 aplicado a una cadena.

## 5. Relaciones con `compute`, `inverse`, `search`, `store` y `compute_sudo`

|Propiedad|Efecto en un `related` [L]|
|---|---|
|`compute`|siempre `_compute_related` (el declarado se descarta con aviso)|
|`inverse`|presente solo si `inherited` o ambos no `readonly`|
|`search`|presente solo si no es `store` y todos los eslabones son buscables; si `store=True`, se busca la columna|
|`compute_sql`|presente solo si no es `store` y la cadena es representable en SQL|
|`store`|`False` por defecto; con `True` hay columna, `precompute` posible y recálculo por disparadores|
|`compute_sudo`|`True` por defecto; gobierna también `any!` en la búsqueda y la reasignación del entorno en SQL|

[D] Consecuencia para la investigación anterior: un `related` no almacenado cuya cadena sea buscable tiene `search` y `compute_sql` sintetizados, así que **no es el caso `prepayment_amount`** («no SQL representation») ni el caso `is_expired` (método de búsqueda escrito a mano): es un tercer mecanismo con reescritura algorítmica. Su equivalencia con la lectura no se ha contrastado (Q16).

## 6. Dependencias y modificación

- **Dependencias.** `get_depends` (`:605-618`): si hay `depends` explícito, tiene prioridad (`:601-603`); si no, `[self.related]` y `depends_context` es la unión de los de los eslabones. El registro lo guarda en `field_depends` (`registry.py:577-586`). [L]
- **Disparadores.** `_field_triggers` invierte las dependencias: para cada `dep` con camino `x.y.f` guarda `triggers[f][reverse(path)] = {campo}` (`registry.py:741-764`); `get_field_trigger_tree` calcula el cierre transitivo (`:690-737`) y `Model.modified()` recorre el árbol hacia atrás con los inversos de los many2one/one2many para hallar los registros a recalcular (`models.py:6276, 6360-6410`). Un eslabón no buscable emite advertencia (`fields.py:964-972`): sin forma de saber qué registros recalcular. [L]
- **Cambio en la definición de un campo intermedio o de destino.** `setup_models` invalida los campos afectados, reinicia sus atributos y arrastra `field_setup_dependents.pop(field)` (`registry.py:556-571`); luego recalcula `field_depends` (`:577-586`). Los campos `manual` sin `_base_fields__` fuerzan una reconfiguración completa del modelo (`:558-562`). [L] [D] El campo `related` se reconfigura, no se «actualiza»: copia otra vez las propiedades del destino y, por tanto, **hereda cambios de definición solo tras la reconfiguración del registro**, no en caliente.
- **Qué ocurre con los datos.** En el caso no almacenado el valor se recalcula a partir de la caché al invalidar los disparadores; en el almacenado, `modified` marca para recalcular. [D] El detalle de la invalidación de caché no se ha contrastado (Q17).

## 7. Caso nativo seleccionado

**Seleccionado:** `sale.order.show_sol_numbers = fields.Boolean(related="company_id.show_sol_numbers")` (`sale_order.py:379`), con destino `res.company.show_sol_numbers = fields.Boolean(string="Line Numbers", …)` (`res_company.py:77-79`). **Contraste:** `sale.order.line.salesman_id = fields.Many2one(related="order_id.user_id", string="Salesperson", store=True, precompute=True)` (`sale_order_line.py:65-67`).

**Justificación.** Dos modelos y un único salto many2one obligatorio (`company_id`); el destino es un Booleano almacenado, sin cálculo ni búsqueda especiales: no mezcla otras semánticas. Declaración mínima: ningún parámetro opcional; muestra los valores por defecto puros (`store=False`, solo lectura, `compute_sudo=True`). El contraste almacenado añade `store`, `precompute` y copia de `string` con un many2one al destino. Descartados: `terms_type`, `tax_calculation_rounding_method` y `company_price_include` (su destino no está en los ficheros copiados), `is_storable` (cadena con `product`) y los de `sale_order_line` con `depends=` explícito.

**Propiedades deducidas para `show_sol_numbers`** (nada ejecutado): [D]

|Propiedad|Valor deducido|Base|
|---|---|---|
|tipo|`boolean` (igual al destino)|`:665`|
|`compute`|`_compute_related`|`:674`|
|`store`, `readonly`, `copy`|`False`, `True`, `False`|`:476-493`|
|`compute_sudo`|`True`|`:482`|
|`inverse`|ausente (es `readonly` y no `inherited`)|`:675`|
|`search`|`_search_related` si `company_id` y el destino son buscables (ambos almacenados)|`:690-692`|
|`compute_sql`|`_compute_sql_related` si ambos tienen columna y `res.company` no tiene `_access_domain_heavy`|`:677-689`|
|`depends`|`['company_id.show_sol_numbers']`|`:617`|
|`string`, `help`|copiados del destino («Line Numbers», «Display line numbers on Sales Orders.»)|`:537-538, 700-703`|
|trigger|`res.company.show_sol_numbers` → camino inverso por `company_id` → `sale.order`|`registry.py:741-764`|

[H] Que `res.company` no tenga `_access_domain_heavy` no está verificado (no se leyó su definición). El valor `store` del campo de destino en la base real tampoco se consultó.

## 8. Implicaciones para Odoo Graph (sin fijar esquema)

Un `related` necesita, para ser representado con evidencia, la siguiente información:

1. **Procedencia del valor:** cadena de campos (`order_id.company_id.…`) con modelo, campo y cardinalidad de cada eslabón; campo y modelo de destino; que la lectura toma `[:1]` en los x2many.
2. **Mecanismo de resolución disponible:** qué se sintetizó (`compute`, `inverse`, `search`, `compute_sql`) y por qué condición (`store`, `readonly`, eslabones buscables, `column_type`, `_access_domain_heavy`). No es una propiedad del campo sino del campo **dado el registro de modelos**.
3. **Propiedades heredadas y propias:** cuáles se copiaron (`string`, `help`, `groups`, `aggregator`, comodelo, dominio, precisión) y cuáles se declararon, para saber de quién es cada atributo.
4. **Dependencias y disparadores:** `depends` explícito frente a implícito, contexto, camino de disparadores y eslabones no buscables (puntos ciegos del recálculo).
5. **Posibilidades de modificación:** si hay `inverse`, qué registro remoto se escribe y la condición de «ambos reales o ambos nuevos»; que escribir un `related` modifica el modelo remoto.
6. **Condiciones de autorización:** `compute_sudo`/`related_sudo` y `any!` en la búsqueda indican que el camino se resuelve con privilegios elevados; el grafo debe representar el camino como **cadena de autorizaciones separables**, no asumir que quien lee el campo puede leer cada eslabón. Se registra como requisito de modelado; no se evalúa seguridad.
7. **Vigencia:** el valor y los mecanismos dependen del estado del registro de campos y de la caché (K48); una afirmación sobre un `related` debe llevar la versión y el estado de configuración.
8. **Abstención:** ante cadenas con eslabones no buscables, `_access_domain_heavy`, campos manuales (Studio), reemplazos de `_compute_related` o `_process_related` por herencia.

## 9. Límites

Solo código estático de una versión. No se leyeron las clases de campos relacionales completas (`One2many`/`Many2many` en cadenas), `_access_domain_heavy`, `res.company`, `ir.model.fields` (manuales) ni `_update_field_translations`. Nada se ejecutó: todo lo «deducido» es hipótesis hasta contrastarlo. No se estudiaron multiempresa, traducciones, `company_dependent` ni `_inherits` más allá de lo citado.
