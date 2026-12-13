# Informe · INV-01.01.06.07.02 · Many2one

12 de diciembre de 2026 · Estudio **estático** (sin experimentos, Odoo sin modificar, sin relación con Q-S15). Parte de [06.07.01](../INV-01.01.06.07.01/Informe.md). [Matriz](Matriz.md) · [Diagrama](Diagrama.md) · [Inventario](Inventario.md) · [Preguntas](Preguntas.md). Etiquetas: **[O]** observación directa, **[D]** deducción, **[P]** pendiente. Líneas: `orm_fields_relational.py` salvo indicación (`models`=`orm_models.py`, `reg`=`orm_registry.py`, `fields`=`orm_fields.py`).

## 1. Qué es un Many2one

**[O]** Campo cuyo valor es un recordset de 0 o 1 registro (:209-211). Es el único tipo relacional ordinario (`_Relational`) con **columna propia** (`int4`, :240) y con clave foránea física (:303-318). Es la base de los demás: el `One2many` se define por él (`inverse_name`) y `_inherits` delega mediante él (`delegate`, :248-260).

## 2. Declaración y atributos efectivos

|Atributo|Observación|
|---|---|
|`comodel_name`|obligatorio salvo related/extensión (:212-214); se comprueba en el montaje (:83-86)|
|`ondelete`|si no se declara: `restrict` si `required`, si no `set null`; en un modelo transitorio con comodelo no transitorio: `cascade` si requerido, `set null` si no (:262-291). `set null` con `required` → `ValueError` (:262-291); `restrict` con comodelo en `IR_MODELS` → `ValueError` (:262-291)|
|`delegate`|se activa solo si el campo figura en `_inherits`; declararlo sin `_inherits` → `TypeError` (:248-260); implica `bypass_search_access` (:252-253)|
|`bypass_search_access`|al escribir, exige permiso de lectura del destino (:404-408); en la búsqueda omite reglas de acceso del comodelo (:492)|
|`index`|por defecto ninguno (`None`, fields:290); `btree`/`btree_not_null` si se declara; el valor `btree_not_null` por defecto se aplica solo a `company_dependent` (fields:510). **[D]** un Many2one no declarado `index` no tiene índice propio salvo que la FK lo implique (no lo implica en PostgreSQL). **[P]** `check_indexes`|
|`required`|**[O]** el `NOT NULL` real se lee de la base: `registry.not_null_fields` se rellena desde `pg_attribute` (reg:880-906); la búsqueda y el `join` lo usan para decidir `IS NULL OR` y `JOIN` frente a `LEFT JOIN` (:491, :556-574)|
|`company_dependent`|columna `jsonb` (fields:889-891); sin clave foránea (:304-305); `to_sql` envuelve la referencia en una subconsulta (:463-475)|
|`check_company`|marca el campo para `_check_company` (models:3351), que se invoca al escribir (models:3990) y crear (models:4233) [O]. **[P]** reglas exactas|

## 3. Materialización en PostgreSQL

**[O]** `update_db` valida que un modelo ordinario no apunte a uno transitorio (:293-298) y, tras crear la columna, pone en cola la FK (`update_db_column` :299-301, `update_db_foreign_key` :303-318) con `add_foreign_key` (reg:1002); `check_foreign_keys` crea o corrige la restricción cuando falta o difiere en tabla, columna o tipo de borrado (reg:1015-1052). No se crea FK si el campo es `company_dependent`, si modelo o comodelo no son tablas ordinarias (vistas), si el comodelo no es `_auto`, o si es `ir_actions` (:304-314).
**[D]** Las relaciones «a vistas», a modelos `_auto=False` y `company_dependent` **no** tienen integridad referencial física: la integridad sigue dependiendo del ORM.

## 4. Valor y conversión (ORM ↔ caché ↔ columna ↔ cliente)

|Formato|Contenido|Líneas|
|---|---|---|
|caché|`int` o `NewId` o `None`|:326-349|
|columna|`value or None`|:323-324|
|record|recordset de 0 o 1 del comodelo (con `Prefetch.relational`)|:351-355|
|read|`(id, display_name)` con `sudo()`; si falta el registro → `False` (`MissingError`)|:363-375|
|write|`id`, `False`, recordset, par `(id, nombre)` o diccionario (crea un registro nuevo)|:377-389|
|aceptado en `convert_to_cache`|`int`/`NewId`, recordset (≤1 y mismo modelo, `ValueError` si no), tupla, dict (registro nuevo con origen), cualquier otro → `None`|:326-349|

**[O]** El nombre visible del destino se evalúa **como superusuario**: la visibilidad del par `(id, nombre)` depende de los derechos sobre el registro actual, no sobre el destino (:364-374).
**[D]** En el caso ordinario, vacío ≡ `None` en caché ≡ `NULL` en columna ≡ recordset vacío ≡ `False` al leer/escribir. No es general: en `company_dependent` la columna es `jsonb` y un valor por compañía puede faltar; un valor no reconocido en `convert_to_cache` se convierte en `None` sin error (:326-349); con `delegate` y registros nuevos el id puede ser un `NewId`.

## 5. Escritura y mantenimiento de inversos

**[O]** `write(records, value)` (:397-421): descarta recálculos pendientes del campo → convierte a caché → comprueba lectura del destino si `bypass_search_access` y no es superusuario → `_filter_not_equal` (solo registros cuyo valor cambia) → `_remove_inverses` (quita los registros de la caché de los `One2many` del **antiguo** destino, :423-444) → `_update_cache(..., dirty=True)` → `_update_inverses` (añade al **nuevo** destino únicamente los registros que cumplen el dominio del One2many, :446-461).
**[D]** La caché de un `One2many` puede omitir registros que cumplen la FK pero no el dominio del campo (y `One2many.read` aplica el mismo dominio a la consulta, :1001-1028; ver [06.07.03](../INV-01.01.06.07.03/Informe.md)) (p. ej. `res.partner.child_ids`, dominio `active=True`): la caché del inverso depende del dominio, la columna no.
**[P]** Persistencia: el volcado a la columna lo hace `flush` (no estudiado aquí); el `One2many` solo se actualiza en caché, no escribe nada.

## 6. Búsqueda y consulta

**[O]** `condition_to_sql` trata los operadores `any`, `not any`, `any!`, `not any!` con subconsulta `IN`/`NOT IN` o `JOIN` según haya `bypass` y la forma de las condiciones (:483-548); en las negativas añade `IS NULL OR` si la columna admite nulos (`can_be_null` :491). `join()` añade `LEFT JOIN` (o `JOIN` si la columna es `NOT NULL` y la tabla izquierda es la principal o ya unida) y, salvo `compute_sudo`/`delegate`/superusuario, une con una subconsulta que aplica reglas de acceso (:550-585). `property_to_sql` navega propiedades del destino manteniendo la cardinalidad (:477-481).
**[D]** La misma condición sobre el Many2one produce SQL distinto según el usuario y los atributos del campo (`bypass`, `delegate`, `compute_sudo`): forma parte de la «relación efectiva».
**[P]** Los otros operadores (`=`, `in`, `child_of`) llegan a `Field.condition_to_sql`; no se leyeron.

## 7. Eliminación

**[O]** `unlink` (models:3658-): ejecuta `_ondelete_methods`, vuelca pendientes, marca dependientes con `modified(before=True)`, **borra por SQL** (`DELETE FROM`) y a continuación invalida **toda** la caché con el comentario «el ORM no gestiona todos los cambios hechos en la base, como los borrados en cascada» (models:3684-3699, 3790-3792). **[D]** Para campos con FK el comportamiento (`cascade`, `set null`, `restrict`) lo aplica PostgreSQL, no el ORM. **[O]** Para Many2one `company_dependent` (jsonb) el ORM emula `restrict` y `set null` con consultas `jsonpath` (models:3731-3787) y protege los `ir.default` que los usan (models:3729-3739).
**[P]** Qué excepción ve el usuario cuando salta una FK `restrict`; interacción entre cascada física y `unlink` de los modelos hijos (que no se ejecutan).

## 8. Casos nativos (declaración observada)

|Caso|Atributos efectivos|Qué ilustra|
|---|---|---|
|`sale.order.line.order_id`|`required`, `ondelete='cascade'`, `index`, `copy=False`; inverso `sale.order.order_line` (copy=True, bypass)|línea que no existe sin pedido|
|`sale.order.company_id`|`required`, `index`, `default=env.company`; `ondelete` por defecto `restrict`|requerido sin cascada|
|`sale.order.partner_id`|`required`, `change_default`|destino compartido|
|`sale.order.line.linked_line_id`|autorreferente, `ondelete='cascade'`, `index='btree_not_null'`, dominio de cliente|jerarquía de líneas|
|`res.partner.parent_id`|sin `ondelete` declarado → efectivo `set null`; inverso `child_ids` (dominio `active`, contexto `active_test=False`)|autorreferente con dominio en el inverso|
|`product.product.product_tmpl_id`|`_inherits`, `delegate`, `required`, `cascade`, `bypass_search_access`|delegación|

## 9. Qué necesitaría el grafo para describir un Many2one (sin decidir la representación)

Modelo y campo de origen; comodelo; **vacío permitido** (`required` declarado **y** `NOT NULL` real); política de borrado declarada y **efectiva** (valor por defecto, FK ausente, `company_dependent`); existencia de FK; `delegate`; `bypass_search_access`; `check_company`; inverso(s) y dominio de cada uno; índice; estado de caché/almacenado.

## 10. Límites

Sin experimentos ni registro real: `ondelete` efectivos y existencia de FK son **[D]** hasta comprobarlos en `ir_model_fields`/`pg_constraint` (Q31). No se leyó `_read`/`flush`, `_check_company`, ni la creación y escritura de campos delegados.
