# Informe · INV-01.01.06.07.06 · Integridad, eliminación y propagación

12 de diciembre de 2026 · Estudio **estático** (sin experimentos, Odoo sin modificar, sin relación con Q-S15). [Matriz de integridad](Matriz_integridad.md) · [Matriz de efectos](Matriz_efectos.md) · [Diagramas](Diagramas.md) · [Inventario](Inventario.md) · [Preguntas](Preguntas.md) · [Requisitos candidatos](Requisitos_candidatos.md) · [Protocolo propuesto para 06.07.07](Protocolo_propuesto.md) · [Verificación de referencias](Verificacion_referencias.md). Etiquetas: **[O]** observación (lectura de código), **[D]** deducción, **[H]** hipótesis, **[P]** pendiente. Líneas: sin prefijo = `orm_fields_relational.py`; `models`=orm_models.py; `reg`=orm_registry.py; `sale_order.py`, `sale_order_line.py`, `res_partner.py` = addons correspondientes. Que no se localice una comprobación no prueba que no exista.

## 1. Cierre previo

- 06.07.05 aceptado dentro de su alcance estático; Q57–Q63 y las deducciones sobre secuencias de comandos siguen pendientes de contraste.
- **Verificación de identificadores REQ-REL.** REQ-REL-15 a 20 son únicos como definiciones. Detecté **una duplicación conceptual propia**: REQ-REL-20 repetía la dependencia física ya definida en REQ-REL-13 (06.07.04). Se redefine como **ampliación de REQ-REL-13** (añade la declaración de que el análisis estático no garantiza completitud) y así consta en `INV-01.01.06.07.05/Requisitos_candidatos.md` y en `PRODUCT.md`. No hubo sobrescritura de REQ-REL-13.
- Siguen pendientes la copia cifrada de recuperación y la comprobación de aislamiento. Q-S15 no se investiga.

## 2. Integridad física

Distinción: **declarada** (atributos del campo), **generada** (lo que el ORM decide construir: `ondelete` por defecto, FK esperadas) y **físicamente existente** (catálogo de PostgreSQL; no consultado en esta fase).

1. **Many2one, política por defecto.** **[O]** Si no se declara `ondelete`: `restrict` si el campo es `required`, `set null` si no lo es; en modelos transitorios hacia comodelos no transitorios, `cascade` si `required` y `set null` si no (:269-279). `set null` explícito en un campo `required` es un error de programación (`ValueError`, :280-285); `restrict` hacia comodelos de `IR_MODELS` se rechaza (:286-291).
2. **Many2one, FK.** **[O]** `update_db_foreign_key` registra la FK esperada con `ondelete or 'set null'` (:299-317); no se registra en vistas ni en modelos heredados de `ir_actions` (:307-312, comentarios). **[D]** Un Many2one sobre una vista o modelo `_auto=False` carece de integridad física del ORM (Q38 sigue abierta).
3. **Many2many, FK.** **[O]** `column1` con `cascade` (sin forzar) y `column2` con el `ondelete` del campo (`cascade` por defecto o `restrict`), solo si ambas tablas son ordinarias (:1417-1429; detalle en 06.07.04). PK `(id1,id2)` e índice `(id2,id1)` (:1384-1388). **[D]** La unicidad del par la impone la PK; el `INSERT … ON CONFLICT DO NOTHING` (:1618) la usa.
4. **One2many.** **[O]** No tiene columna ni FK propias; su integridad es la del Many2one inverso (06.07.03).
5. **Pseudorelacionales.** **[O]** `Reference` y `Many2oneReference` no son `_Relational` y no tienen FK (06.07.01). En `unlink` no se localizó tratamiento de referencias entrantes de ese tipo (models:3658-3803) **[D: pueden quedar colgantes; Q70]**.
6. **Compañía.** **[O]** Many2one `company_dependent` se almacena como JSON (`jsonb`) y su `ondelete` se aplica **por SQL explícito dentro de `unlink`**, no por FK: `restrict` → `UserError`; el resto → pone `NULL` en el JSON (models:3741-3784); además impide borrar un registro usado como valor por defecto de `ir.default` (models:3729-3739).
7. **NOT NULL.** **[O]** El registro lee de la base los `NOT NULL` reales (reg:880-906; `not_null_fields`) y avisa si falta uno esperado (reg:904). **[D]** La declaración `required` y el `NOT NULL` real se contrastan en esa verificación; el resultado en esta instalación no se conoce (Q32).
8. **Generado frente a existente.** **[O]** `check_foreign_keys` crea la FK si falta y la **sustituye** si el destino o la acción difieren (reg:1042-1051); se invoca al final de la inicialización de modelos (reg:867-868). **[D]** La FK real puede cambiar al actualizar módulos: la acción física es una propiedad de la instalación, no del código; solo la consulta a `pg_constraint` la establece (Q66).

## 3. Integridad lógica y empresarial

1. **Restricciones Python.** **[O]** `_validate_fields(field_names, excluded)` ejecuta los métodos `@constrains` cuyos campos intersecan con los **escritos** (models:1299-1314). En `write` se llama dos veces: antes de las inversas, con los campos no inversos (models:3955-3957), y después, con los inversos (models:3986-3987); en `create`, sobre los campos almacenados (models:4448). **[D]** Se valida el estado resultante **de los campos tocados**, no un invariante global; una restricción sobre otro campo no se ejecuta.
2. **Restricciones SQL.** **[O]** Se aplican a la base (`_add_sql_constraints`, models:2599-2604) y su error se traduce a mensaje (models:2606-2622). **[D]** Valen para cualquier ruta que escriba en la tabla, incluidos SQL directo y cascadas.
3. **`_check_company`.** **[O]** Solo si `_check_company_auto` (models:493) y se llama tras el `write` sobre los campos escritos (models:3989-3990) y tras `create` (models:4232-4233). Compara la compañía de los destinos con la del origen mediante `_check_company_domain` (models:3339-3349), con `sudo()` (models:3400, 3411) y produce `UserError` con la lista de inconsistencias. **[D]** Es una **validación posterior** a la operación y limitada a los campos escritos; no se localiza una llamada en `unlink`, ni en `write_batch` (Q62, Q68).
4. **Dominios.** **[O]** Restringen creación/vinculación y la desvinculación masiva de One2many, y las adiciones de Many2many (06.07.05); no restringen la existencia de la fila física ni el borrado. **[D]** Un dominio es una condición de uso del campo, no una restricción de integridad.
5. **Inverso obligatorio.** **[O]** Si el inverso es `required` y no `cascade`, es `restrict` (:269-279). **[D]** `UNLINK` en One2many con `inverse=False` sobre él chocaría con `NOT NULL` (Q58, sin contrastar).
6. **Autorización.** **[O]** `unlink` exige `check_access('unlink')` sobre `self` (models:3667). **[D]** Los registros eliminados por cascada física **no** pasan por esa comprobación ni por las reglas de registro: PostgreSQL ejecuta la cascada. Se limita a funcionamiento ordinario; no se estudian rutas de seguridad.
7. **Operación frente a resultado.** **[D]** Dos momentos: (a) durante la operación (acceso, dominio, existencia, FK al ejecutar SQL, `restrict`) y (b) sobre el estado resultante (`@constrains`, `_check_company`, SQL constraints diferidas por PostgreSQL si lo fueran **[P]**).

## 4. Eliminación (`unlink`, models:3658-3803)

**[O]** Secuencia:
1. `check_access('unlink')` (3667) y marca la transacción como escrita (3668).
2. Métodos `@api.ondelete` de la clase, **solo sobre `self`** (3670-3678); se omiten los de módulos en desinstalación según `at_uninstall`.
3. Quita del recálculo pendiente los campos de `self` (3684-3685) y hace `flush_all` (3687).
4. `modified(self._fields, before=True)` bajo protección (3698-3699): marca como pendientes los campos dependientes de los registros que desaparecen.
5. Por bloques: `DELETE FROM tabla WHERE id IN …` (3701-3707); busca `ir.model.data` y adjuntos con SQL (3716-3727); comprueba valores por defecto de `ir.default` y Many2one `company_dependent` (3729-3784); descarta defaults (3788).
6. `invalidate_all(flush=False)` — comentario del código: *«the ORM does not handle all changes made in the database, like cascading delete»* (3790-3792).
7. Borra `ir.model.data` y adjuntos asociados con `unlink()` (3793-3796); invalida cachés `ormcache` (3797-3798); registra en el log (3801).

**Qué ejecuta Python y qué ocurre en PostgreSQL** **[D]**:

|Recorrido|Python sobre los afectados|
|---|---|
|Registros de `self`|`@api.ondelete`, `modified`, borrado SQL|
|Filas con FK `cascade` hacia `self` (p. ej. `sale.order.line.order_id`)|**Ninguno**: las borra PostgreSQL; ni `@api.ondelete` ni `unlink` del modelo hijo|
|Filas con FK `set null`|Ninguno; PostgreSQL actualiza la columna|
|FK `restrict`|PostgreSQL rechaza el `DELETE`; el ORM traduce la excepción (Q33)|
|Filas de tablas relacionales Many2many|Ninguno; caen por `column1`/`column2` con `cascade`|
|`company_dependent` Many2one|SQL emitido por el ORM (no FK)|
|`ir.model.data`, adjuntos|`unlink()` del ORM (con sus propios efectos)|

**[D]** Consecuencia: las comprobaciones de negocio de los hijos no se ejecutan al borrar el padre. Ejemplo nativo **[O]**: `sale.order` impide borrar si no está en borrador o cancelado (sale_order.py:1490-1499) y `sale.order.line` si el pedido está confirmado (sale_order_line.py:2008-2016); la segunda no se ejecuta cuando las líneas caen por la cascada de `order_id` (sale_order_line.py:42-49), de modo que la protección efectiva es la del pedido. Para `res.partner`, la comprobación de usuarios vinculados es del propio partner (res_partner.py:1087-1096).

**Invalidación [O/D]:** se invalida **toda** la caché sin flush; los dependientes marcados antes quedan para recalcular. **[P]** Si las filas modificadas por `set null` o borradas por cascada generan recálculos de los dependientes **de esas filas** (distintas de `self`) no se localizó; Q64–Q65.

## 5. Propagación

1. **`modified`** (models:6276-6358) **[O]**: construye una lista perezosa de `(campo, registros, creado)` desde `_modified_triggers` (6324), descarta registros protegidos (6328), y marca para recálculo inmediato o diferido; con `before=True` solo recoge lo que depende hoy de `self`, sin recalcular antes de modificar (6309-6314); con `before=False` marca ya (6316-6321). Los no almacenados se invalidan en caché, no se recalculan (6350-6352).
2. **Árbol de disparadores** **[O]**: `get_trigger_tree` fusiona árboles (6366-6380) y se recorre con sudo y `active_test=False` (6380). Para cada campo del árbol: en creación no se sigue Many2one (6396-6398) ni Many2many almacenado sin inversos (6401-6404). Se usa el **primer inverso sin dominio** (6408-6431) y, si todos tienen dominio o no hay, se hace una **búsqueda** `(campo in ids)` con `order='id'` y, para nuevos, se filtra la caché (6432-6442).
3. **`field_inverses`** **[O]**: se llena en `setup_inverses` (:1365-1371; 06.07.03/04) y condiciona qué ruta se toma arriba. **[D]** Un One2many con dominio no sirve como inverso para propagar; se recurre a la búsqueda por la columna, que sí ve registros que el dominio ocultaría.
4. **Relaciones modificadas** **[O]**: `write` llama a `modified` **antes y después** cuando el campo modifica relaciones (models:3887-3888, 3930, 3950); `write_batch` de Many2many lo invoca al final para los campos que dependen de la inversa (:1704-1707) y actualiza antes las cachés de hermanos e inversos (:1641-1702).
5. **Agrupación** **[D]**: varios registros de origen se procesan en bloque (un `modified` por llamada), de modo que el conjunto de dependientes es la unión; no se localizó razón para que el resultado dependa del orden de los comandos, salvo las ya vistas en 06.07.05.
6. **Efectos**: declarados (árbol de disparadores, `ondelete` de las FK), **deducidos** (los de este informe) y observados (**ninguno** en esta fase).

## 6. Casos nativos

|Caso|Qué aporta|
|---|---|
|`sale.order.line.order_id` / `sale.order.order_line`|Many2one `required`, `ondelete="cascade"` (sale_order_line.py:42-49): borrar el pedido borra líneas por PostgreSQL sin `@api.ondelete` de la línea; `UNLINK`/`SET`/`CLEAR` desde el pedido borran líneas por el ORM (06.07.05), que sí ejecutan `@api.ondelete` **[D]**|
|`res.partner.parent_id` / `child_ids`|`parent_id` sin `ondelete` ni `required` (res_partner.py:303): por defecto `set null` (:269-279) **[D]**; dominio `active=True` y contexto `active_test=False` en `child_ids` (res_partner.py:306)|
|`res.partner.category_id` / `partner_ids`|Many2many con tabla implícita; `cascade` en ambas columnas por defecto; borrar una categoría o un contacto elimina solo pares **[D]**|
|`sale.order.line.invoice_lines`|tabla `sale_order_line_invoice_rel` con consumidores SQL directos (06.07.04): borrar o archivar altera el SQL de otros módulos sin que el ORM lo vea; `account.move.line` tiene restricciones propias no estudiadas (Q61)|
|Contraste necesario: `res.partner.category.parent_id`|Many2one `ondelete='cascade'` autorreferente (res_partner.py:242): borrar una categoría arrastra subcategorías **[O: declaración; D: efecto]**; ejemplo mínimo de cascada transitiva|

## 7. Implicaciones para Odoo Graph (sin fijar ontología)

- **Impacto:** cada arista Many2one lleva la **acción física** (declarada, esperada, verificada o desconocida) y el grafo calcula la clausura transitiva de cascadas; `set null` abre dependientes (recálculos y `@constrains`); `restrict` marca operaciones no permitidas.
- **Conexión frente a entidad:** una arista M2M se elimina sin tocar entidades; una One2many se elimina según el inverso; `DELETE` y la cascada eliminan entidades.
- **Tres canales de eliminación** (Python en `self`, ORM por SQL, PostgreSQL por FK) con distinto conjunto de comprobaciones de negocio; el grafo debe indicar cuáles se **omiten** en cada ruta.
- **Divergencias:** declarado frente a `pg_constraint`; `required` frente a `NOT NULL`; relación sin FK (`Reference`, vistas); SQL directo.
- **Efectos que exigen observación independiente:** recálculo tras `set null` y cascada; `@constrains` sobre campos no escritos; restricciones de módulos contables.
- **Abstención:** si falta la acción física verificada, hay SQL dinámico no analizado o se cruza un modelo no estudiado, el sistema declara cobertura insuficiente.

## 8. Límites

No se leyó: `ir.model.constraint._reflect_constraint`, la traducción de excepciones de FK (`_sql_error_to_message`) más allá de su cabecera, `invalidate_all`, `add_to_compute`/`_recompute_field`, `get_trigger_tree` ni los `unlink` de modelos contables. Sin consulta a PostgreSQL. Los recorridos y tablas de «qué ejecuta Python» son deducciones del flujo y del comportamiento estándar de las FK, no observaciones.
