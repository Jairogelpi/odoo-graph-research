# Informe · INV-01.01.06.07.04 · Many2many

12 de diciembre de 2026 · Estudio **estático** (sin experimentos, Odoo sin modificar, sin relación con Q-S15). [Diagrama](Diagrama.md) · [Matriz](Matriz.md) · [Inventario](Inventario.md) · [Preguntas](Preguntas.md) · [Verificación de referencias](Verificacion_referencias.md). Etiquetas: **[O]** observación directa del código leído, **[D]** deducción, **[H]** hipótesis, **[P]** pendiente. Las líneas son de `Fuentes/orm_fields_relational.py` salvo prefijo (`reg`=orm_registry.py; `fields`=orm_fields.py; `ir_model`=addons_base_models_ir_model.py; el resto, nombre de archivo). «Observación» significa lectura de código, no ejecución. La ausencia de una comprobación localizada **no** prueba que no exista en otro punto.

## 1. Cierre previo

06.07.03 aceptado dentro de su alcance estático. Antes de esta fase se verificaron individualmente las referencias de 06.07.01–06.07.03 (catorce correcciones; ver [Correcciones de 06.07.03](../INV-01.01.06.07.03/Correcciones.md) C14 y su [verificación](../INV-01.01.06.07.03/Verificacion_referencias.md)), se acotó la formulación de los tres conjuntos al caso ordinario, se distinguió `bypass_search_access` de una ausencia de autorización y se precisaron dominio, eliminación y disparadores (§11 de 06.07.03). Q39–Q46 siguen abiertas. Siguen pendientes la copia cifrada y la comprobación de aislamiento.

## 2. Cuatro identidades distintas

|Identidad|Many2many|
|---|---|
|**Campo**|(modelo, nombre), `comodel_name`, `relation`/`column1`/`column2` efectivos tras `setup`|
|**Tabla**|solo el nombre `relation`; una tabla puede ser compartida por dos direcciones|
|**Almacenamiento (dirección)**|terna `(relation, column1, column2)` registrada en `registry.many2many_relations` (reg:329; :1347, :1363). `column1` referencia al registro del modelo y `column2` al del comodelo (:1286-1287)|
|**Conexión física**|el par `(id en column1, id en column2)` de una fila; clave primaria compuesta y un índice en orden inverso (:1384-1388)|

**[D]** Dos campos con ternas **iguales** comparten la dirección (hermanos, *siblings*); con ternas **invertidas** (`(rel, a, b)` y `(rel, b, a)`) comparten la tabla con direcciones opuestas y se consideran inversos (:1365-1371); un campo sin pareja es un Many2many unidireccional (p. ej. `optional_product_ids`).

## 3. Declaración y construcción

1. **[O]** Jerarquía: `Many2many` → `_RelationalMulti` → `_Relational` → `Field` (06.07.01). Atributos: `relation`, `column1`, `column2`, `ondelete = 'cascade'` por defecto (:1284-1288).
2. **[O]** `setup_related` y `setup_nonrelated` ejecutan `_setup_relation` (:1302-1308). Allí: `ondelete` solo puede ser `cascade` o `restrict` (`ValueError`, :1315-1320).
3. **[O]** Si el campo es almacenado: si faltan `relation`, `column1` o `column2` se generan (:1322-1339): la tabla es `<t1>_<t2>_rel` con las dos tablas en orden alfabético (`assert` de que no coinciden, :1327-1333); `column1 = <tabla del modelo>_id`, `column2 = <tabla del comodelo>_id` (:1336-1339); `_explicit = False` si no se dio `relation` (:1323-1324). El nombre se valida con `check_pg_name` (:1341). Si **no** es almacenado, `relation`, `column1` y `column2` pasan a `None` (:1342-1343).
4. **[O]** Registro y colisiones (:1345-1363): se compara con cada campo ya registrado con la misma terna y se lanza `TypeError "Many2many fields … use the same table and columns"` salvo que (a) sea el propio campo, (b) mismo modelo y comodelo con ambos esquemas explícitos, o (c) modelos distintos y al menos uno con `_auto=False`.
5. **[D]** Consecuencias: la implícita (nombre generado) entre el mismo par de modelos solo se admite una vez por dirección; dos campos implícitos que generan la misma terna chocan. Un par de inversos nativos tiene ternas distintas (columnas cruzadas), por lo que no choca. **[H]** El orden de carga de módulos decide qué campo «llega segundo» y recibe el error; no localizado en el código leído.
6. **[O]** Autorreferente: con `relation` implícita no es posible (`assert`, :1327-1333); requiere `relation`/`column1`/`column2` explícitos, como `product.template.optional_product_ids` (sale/product_template.py:55-60).
7. **[O]** Reinicio parcial del registro: si se vuelven a montar solo algunos modelos, se descartan los pares `(modelo, campo)` de los modelos afectados antes de volver a registrarlos (reg:519-522).
8. **[O]** `setup_inverses` (:1365-1371): para cada campo registrado con la terna `(relation, column2, column1)` añade `(self, campo)` y `(campo, self)` a `field_inverses`. Pueden existir varios inversos y varios hermanos.
9. **[O]** Extensiones: un Many2many declarado en un módulo sobre un modelo de otro (como `sale` sobre `product.template`) se registra igual que uno propio. **[P]** efecto de redeclarar un Many2many existente con otros `relation`/columnas (`_check_model_extension`).
10. **[O]** Campos personalizados (`ir.model.fields`): guardan `relation_table`, `column1`, `column2` (ir_model:644-646; nombre por defecto `x_<t1>_<t2>_rel`, `id1`/`id2` si ambas tablas coinciden, ir_model:929-937); `onchange` avisa de que otra tabla la usa y **sugiere cruzar las columnas** si detecta un candidato inverso (ir_model:951-968), pero solo es un aviso de interfaz.

## 4. Materialización física

**[O]** `update_db` (:1373-1415):
- registra la reflexión de la relación en `ir.model.relation` (salvo campos personalizados, :1378-1380);
- si la tabla no existe: `CREATE TABLE rel (id1 INTEGER NOT NULL, id2 INTEGER NOT NULL, PRIMARY KEY(id1,id2))` más un comentario y `CREATE INDEX ON rel (id2, id1)` (:1384-1388); no hay otra restricción de unicidad;
- pone en cola `update_db_foreign_keys` (:1395, :1415) y, si el campo es calculado, marca para recalcular los registros sin fila en la tabla (:1404-1413).

**[O]** Si la tabla ya existe, `update_db` no modifica su estructura (solo se crea con `CREATE TABLE` cuando falta, :1382-1393); sus claves y su índice no se revisan en este método **[D]**: la coincidencia entre lo declarado y lo real queda **[P]** (Q47).

**[O]** `update_db_foreign_keys` (:1417-1429): FK de `column1` hacia la tabla del modelo con `cascade` y `force=False` (no pisa una FK ya registrada); FK de `column2` hacia la tabla del comodelo con `ondelete` del campo (`cascade` o `restrict`); cada una **solo** si la tabla respectiva es ordinaria (no vista).

**[D]** Si el modelo o el comodelo no son tablas ordinarias, falta la FK correspondiente y la integridad referencial física no está garantizada para ese lado; **[P]** su efecto real en esta instalación (Q52). **[D]** `ondelete='restrict'` en `column2` impide borrar el comodelo mientras haya filas; `cascade` en `column1` borra las filas al borrar el modelo (consecuencia de la FK; no se contrastó). Los atributos declarados (`ondelete`) y las restricciones reales dependen de que `check_foreign_keys` las cree (reg:1015-1052).

## 5. Lectura y representación

**[O]** `read(records)` (:1431-1458): contexto `active_test=False` mezclado con el contexto del campo; consulta `comodel.sudo()._search(dominio, order=comodel._order, bypass_access=True)`, une con la tabla relacional `JOIN … ON column2 = comodel.id`, filtra `column1 IN ids` y agrupa; guarda tuplas de ids en caché (`_insert_cache`, sin pisar pendientes).

**[O]** `convert_to_record` es el de `_RelationalMulti` (06.07.03): después filtra acceso de lectura (salvo `bypass_search_access`) y `active` según el contexto.

|Conjunto|Definición para un Many2many almacenado|
|---|---|
|**Persistido (P)**|todas las filas de la tabla con `column1 = id`, existan o no los destinos|
|**Devuelto (D)**|filas cuyo destino existe y satisface el dominio del campo, con inactivos, leído con sudo y orden `_order` del comodelo|
|**Visible (V)**|D filtrado por acceso de lectura y `active`|

**[D]** Para el caso ordinario (Many2many almacenado, registros reales, tabla con FK en ambos lados, sin cambios pendientes) V ⊆ D ⊆ P, como en One2many. Una fila cuyo destino no exista (sin FK) o no cumpla el dominio no se devuelve (`JOIN` + dominio). No se generaliza a calculados, nuevos ni pendientes. **[D]** La colección **no equivale** necesariamente a todas las conexiones materializadas: dominio, existencia del destino, archivado y acceso pueden diferir.
**[O]** Registros nuevos: `convert_to_cache` con comandos crea `comodel.new` y `NewId` (compartido con 06.07.03: :625-690); `write_batch` con `is_real` falso solo toca caché (:1538-1542, :1562-1569, :1574-1575, :1601-1609). **[O]** No almacenado: `relation=None` (:1342-1343); `write_batch` actualiza caché pero no ejecuta SQL (:1615).

## 6. Escritura y mantenimiento

**[O]** Punto de entrada: `write_batch` (:1460-1707); `create`/`write` comunes de `_RelationalMulti` (:793-806). Pasos:
1. **Estado previo** (:1487-1496): relación vieja por registro (en sudo si es almacenado, para ver toda la relación); si `active_test` es verdadero, los inactivos se guardan aparte y no participan en la comparación.
2. **Inaccesibles** (:1497-1501): para campos almacenados y no superusuario, `inaccessible_coids` = ids en la relación completa que el usuario no puede leer.
3. **Operaciones** (:1505-1531): `relation_add`, `relation_remove` (omite los inaccesibles), `relation_set` (conserva los inaccesibles), `relation_delete` (excluye inaccesibles).
4. **Comandos** (:1533-1587): `CREATE` crea el registro y lo vincula; `UPDATE` escribe en el comodelo; `DELETE` **borra el registro** del comodelo (`unlink`, :1584-1587); `UNLINK` quita solo la conexión; `LINK` añade; `CLEAR`/`SET` sustituyen el conjunto (:1570-1576). Detalle de comandos: 06.07.05.
5. **Comprobaciones** (:1592-1599): con usuario no superusuario, todos los registros añadidos deben ser legibles (`AccessError`); en modo real deben cumplir el dominio del campo (`ValueError "Cannot link inaccessible records"`).
6. **Persistencia** (:1615-1633): `INSERT … ON CONFLICT DO NOTHING` de los pares nuevos y `DELETE` de los retirados, solo para campos almacenados y reales.
7. **Hermanos** (:1641-1671): actualiza la caché de los campos con la misma terna (aplicando el dominio de cada hermano a los añadidos).
8. **Inversos** (:1673-1702): actualiza la caché de los campos con la terna invertida (filtrando por el dominio de cada inverso).
9. **Recálculo** (:1704-1707): `modified()` sobre los campos hermanos e inversos.

**[D]** Consecuencias: (a) `UNLINK`/`SET`/`CLEAR` no eliminan conexiones con registros que el usuario no puede leer (se preservan); (b) con `active_test` verdadero, los destinos archivados no se quitan con `SET`/`CLEAR` (no entran en la comparación, aunque se conservan en caché); (c) `DELETE` elimina el registro del comodelo, y las filas desaparecen por la FK (comentario «cascade-deleted», :1527), no por este código; (d) una colección derivada modificable (como `pricelist_rule_ids`) tiene otra semántica, pues escribe vía `inverse`.
**[P]** Si dos usuarios con permisos distintos obtienen conjuntos finales distintos tras el mismo comando; **no se investiga seguridad** (Q51 se limita a semántica de conjuntos).

## 7. Consulta (búsqueda y unión)

**[O]** `_RelationalMulti.condition_to_sql` rechaza campos no almacenados (`ValueError`, :849-850) y admite solo `any`/`not any`/`any!`/`not any!` (:852-854). `_condition_to_sql_relational` genera `EXISTS (SELECT 1 FROM rel … WHERE column1 = id [AND column2 IN (subconsulta)])` (:1769-1794); `join` hace dos uniones (tabla relacional y comodelo, :1709-1767) y para no almacenados sigue la cadena `related` o falla (:1713-1726). **[D]** Una búsqueda sobre un Many2many no almacenado depende de `search` propio (p. ej. `_search_invoice_ids`, sale_order.py:812-).

## 8. Casos nativos

|Caso|Qué muestra|
|---|---|
|`res.partner.category_id` ↔ `res.partner.category.partner_ids` (res_partner.py:343-344, 246)|**Principal.** Dos campos en modelos distintos, sin `relation`: la tabla se genera por orden alfabético y las columnas se declaran cruzadas (`partner_id`/`category_id` frente a `category_id`/`partner_id`), de modo que sus ternas son inversas. **[D]** Nombre de tabla esperado `res_partner_res_partner_category_rel` (por la regla de :1327-1333; no verificado en la base). Cada lado tiene su dominio, contexto y `copy` (`partner_ids`: `copy=False`)|
|`sale.order.line.invoice_lines` ↔ `account.move.line.sale_line_ids` (sale_order_line.py:330-337; account_move_line.py:12-20)|**Tabla explícita**: `relation="sale_order_line_invoice_rel"`, columnas cruzadas, dos campos en dos módulos del mismo addon `sale`. **[O]** La tabla se usa además por SQL directo en otros módulos (sale_order.py:842, sale_subscription/sale_order.py:461 y sale_subscription/sale_order.py:2059, sale_renting_intrastat/account_intrastat_report.py:18 y sale_renting_intrastat/account_intrastat_report.py:23): dependencia física sin pasar por el campo|
|`sale.order.invoice_ids` (sale_order.py:360-366, 792-802)|**Calculado no almacenado**: sin tabla, `relation=None`; se obtiene de `order_line.invoice_lines.move_id` filtrado por tipo de movimiento; `search` propio. Una colección derivada de otra relación Many2many|
|`product.template.optional_product_ids` (sale/product_template.py:55-60)|**Autorreferente** explícito: `product_optional_rel` (`src_id`, `dest_id`), sin inverso declarado; extensión de un modelo de otro módulo|
|`sale.order.duplicated_order_ids` (sale_order.py:454-456)|Calculado no almacenado sobre el mismo modelo (comodelo = modelo): colección derivada sin tabla|

Justificación: el principal es un par inverso con tabla implícita; `invoice_lines` muestra tabla explícita y compartida con otro módulo y usos por SQL; `invoice_ids` muestra colección derivada sin almacenamiento; `optional_product_ids` muestra el autorreferente con tabla explícita y sin inverso.

## 9. Preguntas del encargo

|Pregunta|Respuesta|
|---|---|
|¿Colección = todas las conexiones materializadas?|**No necesariamente [D]**: dominio, destino inexistente, archivado y acceso pueden excluir conexiones; además las escrituras de usuarios sin acceso a algunos destinos las preservan|
|¿Cuándo comparten tabla y columnas?|Hermanos: misma terna, solo con mismo modelo/comodelo y esquema explícito en ambos, o modelos distintos con uno `_auto=False` (:1350-1360)|
|¿Y con columnas invertidas?|Inversos (:1365-1371). Es lo habitual en pares nativos|
|¿Dominios o contextos diferentes?|Cada campo tiene los suyos; las cachés de hermanos e inversos se actualizan aplicando el dominio de cada uno (:1663-1671, :1691-1702)|
|¿Varios campos sobre las mismas conexiones?|Sí **[O]** (hermanos, varios inversos); no se ha observado ningún caso nativo de hermanos|
|¿Eliminar conexión, registro, sustituir, modificar derivada?|`UNLINK` = quitar la fila; `DELETE` = borrar el registro del comodelo (las filas caen por FK); `SET`/`CLEAR` = sustituir (preservando inaccesibles e inactivos); derivada = depende de su `inverse` **[P]**|

## 10. Implicaciones para Odoo Graph (sin fijar ontología)

1. Representar **la conexión física una sola vez** (par + tabla + dirección) y los **campos como proyecciones** (con dominio, contexto, orientación y derivación) sobre ella; si no, un par inverso cuenta cada conexión dos veces.
2. Guardar la **terna** declarada y la efectiva como atributo del almacenamiento, y registrar si es implícita (nombre generado) o explícita.
3. Distinguir **hermanos** (misma dirección), **inversos** (dirección opuesta) y **unidireccionales**.
4. Marcar relaciones **sin almacenamiento propio** (calculadas) y su **fuente** (`invoice_ids` ← `invoice_lines`).
5. Registrar los **consumidores físicos directos** de la tabla (SQL en otros módulos) como dependencias ocultas, y las **personalizaciones** (`x_…`) que reutilizan una tabla.
6. Para la lectura: P, D y V como tres conjuntos explícitos para el caso ordinario, con las condiciones que los separan.
7. Para modificar: traducir la intención a comando (`UNLINK`, `DELETE`, `SET`…) con su semántica; eliminar una conexión no es borrar un registro.

## 11. Límites

Sin ejecución. No se leyeron `Command`, `_check_model_extension`, `ir.model.relation._reflect_relation`, los `_search` internos, el comportamiento de `modified()` sobre hermanos e inversos, ni la existencia real de tablas, claves e índices en esta instalación.
