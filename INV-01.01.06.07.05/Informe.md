# Informe · INV-01.01.06.07.05 · Comandos relacionales

12 de diciembre de 2026 · Estudio **estático** (sin experimentos, Odoo sin modificar, sin relación con Q-S15; la validación se reserva a 06.07.07). [Matriz de comandos](Matriz_comandos.md) · [Matriz de condiciones](Matriz_condiciones.md) · [Diagramas](Diagramas.md) · [Inventario](Inventario.md) · [Preguntas](Preguntas.md) · [Requisitos candidatos](Requisitos_candidatos.md) · [Verificación de referencias](Verificacion_referencias.md). Etiquetas: **[O]** observación (lectura de código), **[D]** deducción, **[H]** hipótesis, **[P]** pendiente. Las líneas son de `Fuentes/orm_fields_relational.py` salvo prefijo (`commands`=orm_commands.py, `models`=orm_models.py, `fields`=orm_fields.py). La ausencia de una comprobación localizada no prueba que no exista en otro punto. «`One2many`/`Many2many` real» = origen con id persistido; «nuevo» = origen con `NewId`.

## 1. Cierre previo

- 06.07.04 aceptado dentro de su alcance estático; Q47–Q56 siguen abiertas.
- Requisito candidato registrado: la dependencia física adicional de `sale_order_line_invoice_rel` (SQL directo en `sale`, `sale_subscription` y `sale_renting_intrastat`) alimenta el análisis de impacto (REQ-REL-13).
- La hipótesis sobre el **orden de carga** de módulos que decide qué campo recibe el `TypeError` de colisión queda **no respaldada**: no se localizó en el código evidencia suficiente. Se retira como afirmación del Informe de 06.07.04 y permanece como pregunta (Q49).
- **Error propio corregido (C15).** Las líneas `models:1385-1399`, citadas en 06.07.03 como «comprobación de permisos de comandos en escritura», están dentro de `default_get` (models:1317); no se aplican a `write`. Retirado de 06.07.03; el verificador de referencias muestra desde ahora la función contenedora de cada línea citada.
- Siguen pendientes la copia cifrada de recuperación y la comprobación de aislamiento.

## 2. Naturaleza de `Command`

- **[O]** `Command` es un `enum.IntEnum` con los códigos `CREATE=0 … SET=6` (commands:11, 35-41). Cada constructor devuelve una tupla de tres elementos `(código, id|0, valores|ids|0)`: `create`, `update`, `delete`, `unlink`, `link`, `clear`, `set` (commands:43-126).
- **[O]** Los constructores **no validan** nada: no comprueban tipos ni existencia (commands:59, 68, 82, 96, 105, 115, 126).
- **[O]** Formatos aceptados al escribir un x2many (`_parse_write_commands`, :810-832): tupla de ids → `SET`; recordset del comodelo → `SET`; `False`/`None` → `CLEAR`; lista cuyo primer elemento no es tupla/lista → `SET`; en otro caso debe ser una lista de comandos (`ValueError` si no). El conjunto de orígenes no puede mezclar reales y nuevos (`assert`, :831).
- **[O]** `write_batch` de One2many y de Many2many despachan por `command[0]` con una cadena `if/elif`. Sin rama `else`, un código desconocido se **ignora en silencio** en las ramas real y «almacenado nuevo» de One2many y en Many2many (:1090-1119, :1131-1150, :1536-1576); solo la rama «no almacenado» de One2many lanza `assert False` (:1183-1184). **[D]** Los comandos con forma incorrecta (sin tres elementos, id inexistente) no se detectan en este punto; su fallo vendría de operaciones posteriores.
- **[O]** `convert_to_cache` (:625-690) interpreta los comandos de otra manera: parte de la relación actual y construye un conjunto (`CREATE`→`comodel.new`; `UPDATE` solo escribe en caché si el registro es nuevo; `DELETE` y `UNLINK` son equivalentes; `LINK`, `CLEAR`, `SET`). Se usa para valores en caché de registros nuevos y valores por defecto. Acepta también diccionarios (→`new`) e ids sueltos (→ `LINK`).
- **[O]** Registros nuevos: `browse` convierte ids en `NewId` cuando el origen es nuevo (:1043-1049; :1541, :1550, :1558, :1563, :1568, :1575); un id `0`/falso se conserva.

## 3. Los siete comandos

**[O]** salvo mención. `One2many` real = rama :1051-1122; Many2many real = :1460-1633 con `is_real and self.store`. Resumen comparativo en la [Matriz de comandos](Matriz_comandos.md).

### 3.1 CREATE `(0, 0, values)`
- **One2many real:** añade a `to_create` **un diccionario por cada registro de origen**, con `inverse = id` forzado (sobrescribe un valor del mismo campo en `values`, :1091); los crea en bloque en `flush` (`comodel.create`, :1074) y comprueba que cumplen el dominio (`ValueError`, :1075-1076). Pone `allow_full_delete = False` (:1092).
- **Many2many real:** crea **un único registro** vinculado a todos los registros de origen (`to_create.append((recs._ids, values))`, :1538-1539; creación y vínculo, :1578-1582). Un `SET`/`CLEAR` posterior excluye de los orígenes a los creados antes (:1572).
- **Nuevo:** `comodel.new(values, ref=command[1])` (O2M :1135; M2M :1541). El `ref` es el segundo elemento de la tupla, que en el uso real vale 0 pero aquí identifica el registro nuevo (**[D]**; ver Q57).
- **Excepciones:** errores de `create` del comodelo, `ValueError` del dominio. **Autorización:** la de `comodel.create` (models:4117, 4449) más lectura y dominio de lo añadido en M2M (:1592-1599).

### 3.2 UPDATE `(1, id, values)`
- **One2many real:** `browse((id,)).write(values)` inmediato (:1093-1095); **no comprueba que el id esté vinculado** al origen. **Many2many real:** `comodel.browse((id,)).write(values)` (:1543-1547), igualmente sin comprobar el vínculo.
- **Nuevo:** `update(values)` sobre el registro (O2M :1137-1138, M2M :1548-1551, no almacenado :1175-1180).
- No cambia conexiones. **Autorización:** `write` del comodelo (models:3849-3852). **[D]** `UPDATE` sobre un registro no vinculado modifica un registro ajeno a la relación.

### 3.3 DELETE `(2, id, 0)`
- **One2many real:** añade a `to_delete` (:1096-1097); se borra en `flush` (`unlink()` del comodelo, :1068-1071). **Many2many real:** añade a `to_delete` y borra al final de cada bloque (:1552-1555, :1584-1587); las filas de la tabla caen por la FK (:1525-1531, comentario «cascade-deleted»).
- **Nuevo / almacenado nuevo:** O2M «almacenado nuevo» y «no almacenado» **no borran**: vacían el inverso o quitan de la caché (:1139-1140, :1181-1182); M2M nuevo: `relation_delete` solo en caché (:1556-1559).
- **Efecto:** elimina un registro del comodelo. **[D]** Con `ondelete='restrict'` en `column2` la FK puede impedirlo; el comentario de `Command.delete` («puede impedirse si sigue vinculado») es coherente con eso (commands:76-78) pero el código leído no lo comprueba antes de borrar.
- **Autorización:** `unlink` del comodelo (models:3667).

### 3.4 UNLINK `(3, id, 0)`
- **One2many real:** `unlink(lines)` (:1059-1063, 1098-1099): si el inverso es `cascade`, **borra el registro** (deferido a `flush`); si no, `lines[inverse] = False` **inmediato**. **Many2many real:** `relation_remove` (:1560-1564, :1510-1514): quita solo la conexión; omite los destinos ilegibles (`inaccessible_coids`).
- **Nuevo:** O2M «almacenado nuevo»: `inverse = False` (:1139-1140); no almacenado: quita de la caché (:1181-1182).
- **Excepciones:** inverso obligatorio sin cascada → fallo de `NOT NULL` **[D, Q58]**.

### 3.5 LINK `(4, id, 0)`
- **One2many real:** `to_link[recs[-1]].add(id)` (:1100-1102): **solo el último registro de origen**; al ejecutarse en `flush`, comprueba que el registro existe (`lines.mapped(inverse)`, :1081-1082) y el dominio (:1083-1084) y asigna `lines[inverse] = record` (:1085): lo **mueve** si estaba en otro padre. **Many2many real:** `relation_add(recs._ids, id)` (:1565-1569): **todos** los orígenes; comprueba lectura y dominio al final (:1592-1599); el insert es `ON CONFLICT DO NOTHING` (:1618).
- **Nuevo:** O2M almacenado nuevo: `inverse = recs[-1]` (:1141-1142); no almacenado: `link(recs[-1], …)` (:1170-1171).

### 3.6 CLEAR `(5, 0, 0)`
- **One2many real:** equivale a `SET` con lista vacía (:1103-1104). **Si `allow_full_delete` es verdadero** (modo escritura y sin `CREATE`/`LINK` previos en la lista): `flush()` y luego `unlink(comodel.search(dominio))` sobre las líneas **visibles para el usuario**, que cumplen el dominio del campo y pertenecen a los orígenes (:1114-1118). **Si es falso (modo creación o tras `CREATE`/`LINK`), no hace nada** (:1105-1113).
- **Many2many real:** `relation_set(recs._ids, ())` conserva los destinos ilegibles (:1516-1523, :1570-1576); los archivados no entran en la comparación si `active_test` es verdadero (:1487-1496, :1607-1608).
- **Nuevo:** vacía la caché (O2M :1143-1144, 1168-1169).

### 3.7 SET `(6, 0, ids)`
- **One2many real:** como `CLEAR`, y además `lines[inverse] = recs[-1]` (:1114-1119): **todas las líneas se asignan al último registro de origen**, aunque haya varios. Si `allow_full_delete` es falso, se convierte en `LINK` de `ids` (:1107-1112).
- **Many2many real:** `relation_set(recs._ids, ids)` asigna `ids` a **todos** los orígenes (:1516-1523).
- **Nuevo:** O2M: vacía y asigna al último (:1145-1150); no almacenado: ídem (:1163-1167).

## 4. Composición

1. **Orden.** **[O]** One2many real **no ejecuta en el orden listado**: `UPDATE` y `UNLINK` no cascada se aplican al leerse; `DELETE`, `UNLINK` con cascada, `CREATE` y `LINK` se acumulan y `flush` los ejecuta en el orden *borrar → crear → vincular* (:1065-1086); `SET`/`CLEAR` hacen `flush` antes de actuar (:1114). **[D]** `[LINK x, UNLINK x]` con inverso no cascada deja `x` **vinculado** (el `UNLINK` se ejecuta primero y el `LINK` al final); con cascada, el `DELETE` se ejecuta antes que el vínculo y éste falla porque el registro ya no existe (`lines.mapped(inverse)`, :1081-1082). El resultado depende de `ondelete`.
2. **Many2many real** acumula el estado en `new_relation` por comandos en orden y aplica los cambios una vez, con la excepción de `DELETE` y `CREATE`, que se ejecutan al final de cada bloque `(recs, commands)` (:1578-1587). **[D]** Un `CREATE` después de un `SET` del mismo bloque se ejecuta después y queda vinculado.
3. **`SET`/`CLEAR` sensibles a comandos previos (One2many).** Tras un `CREATE` o `LINK` en la lista, `CLEAR` no hace nada y `SET` solo añade (:1105-1113). **[D]** `[CLEAR, CREATE]` y `[CREATE, CLEAR]` no equivalen.
4. **Varios orígenes.** One2many: `LINK` y `SET` solo actúan sobre el **último** (:1101, :1119); `CREATE` crea uno por origen. Many2many: todos los orígenes comparten `LINK`/`SET`, y `CREATE` crea uno solo.
5. **`create` frente a `write`.** `create` (`write_batch(create=True)`): `allow_full_delete = not create` (:1056) y no existe estado previo que limpiar. Los x2many almacenados se escriben **después** del `INSERT` y tras los demás campos (models:4434-4442; `write_sequence = 20` en `_RelationalMulti`, :589). **[O]** `write` ordena los campos por `write_sequence` (models:3869-3872) y protege los x2many con `inverse` (models:3876-3900).
6. **Comandos redundantes o contradictorios.** `LINK` repetido es idempotente en Many2many (`ON CONFLICT DO NOTHING`, :1618). **[D]** `[UNLINK x, LINK x]` en One2many con cascada: el `DELETE` precede al vínculo → falla; con no cascada: queda vinculado. **[P]** Resultado preciso de `DELETE` seguido de `UPDATE` del mismo id (el `UPDATE` es inmediato y el `DELETE` diferido).
7. **Relaciones pendientes de persistencia.** Origen nuevo: rama «almacenado nuevo» o «no almacenado»; solo cambian cachés; el vínculo físico llega cuando se crea el origen (`field.create`). **[D]** Las diferencias entre ramas implican que la misma lista de comandos puede dar resultados distintos si el origen es nuevo.

**No se asume** que dos secuencias con el mismo conjunto final de conexiones produzcan los mismos efectos: los puntos 1, 3 y 6 lo contradicen en One2many.

## 5. Contexto y restricciones

|Factor|Efecto localizado|
|---|---|
|Dominio del campo|comprobado al crear y vincular (One2many :1075-1085; Many2many todos los añadidos :1598-1599); el `SET`/`CLEAR` de One2many solo desvincula líneas que lo cumplen (:1117)|
|`active_test`|el comodelo se usa con el contexto del campo (:1039); M2M `SET`/`CLEAR` con `active_test` verdadero no comparan archivados (:1489-1495); One2many `SET`/`CLEAR` usa `comodel.search` con ese contexto (`child_ids` lo fija a falso)|
|Permisos|ver §3: cada operación aplica las comprobaciones del comodelo; en Many2many `LINK`/`UNLINK`/`SET`/`CLEAR` escriben la tabla por SQL y exigen solo lectura sobre lo añadido (:1592-1599) y respetan destinos ilegibles (:1497-1531). `_check_sudo_commands` anula sudo si `_allow_sudo_commands` es falso (:834-839; models:499 = verdadero por defecto)|
|`ondelete`|One2many: decide si `UNLINK`/`SET`/`CLEAR` borran (:1059-1063); Many2many: FK de `column2` (:1427)|
|Inverso obligatorio|**[D, Q58]** `inverse = False` sobre un campo obligatorio sin cascada fallaría|
|Relaciones compartidas|M2M: el cambio se refleja en hermanos e inversos (:1641-1707)|
|Compañías|`check_company`/`_check_company` se invoca desde `write` (models:3989-3990) tras las escrituras; no se localizó una comprobación propia de compañías en `write_batch` **[P]**|

## 6. Casos nativos

|Caso|Qué permite estudiar|
|---|---|
|`sale.order.order_line` (inverso `order_id` `cascade`, `required`, `copy=True`)|`UNLINK` = borrado; `SET`/`CLEAR` borran; `CREATE` por origen; orden *borrar→crear→vincular*|
|`res.partner.child_ids` (inverso `parent_id` no obligatorio, dominio `active=True`, contexto `active_test=False`)|`UNLINK` solo vacía el inverso **[D: set null por defecto]**; `SET`/`CLEAR` no tocan hijos archivados (dominio)|
|`res.partner.category_id` (Many2many, inverso `partner_ids`)|`LINK`/`SET` a todos los orígenes; `CREATE` único; `CLEAR`/`SET` con categorías archivadas o ilegibles|
|`sale.order.line.invoice_lines` (tabla `sale_order_line_invoice_rel`, comodelo `account.move.line`)|`DELETE` pasa por `unlink` del comodelo contable (no analizado, **[P]**); tabla con consumidores SQL; hermano `sale_line_ids` actualizado en caché|

## 7. Implicaciones para Odoo Graph (sin fijar representación)

1. Una edición visual debe traducirse a un **programa de comandos con semántica por tipo de campo, `ondelete` efectivo y estado del origen**, no a «eliminar arista».
2. Separar y etiquetar efectos: **desvincular** (O2M no cascada; M2M `UNLINK`), **eliminar registro** (`DELETE`; O2M cascada), **mover** (`LINK` en O2M cambia el padre), **sustituir** (`SET`).
3. Marcar como **potencialmente irreversibles** `DELETE` y los `UNLINK`/`SET`/`CLEAR` de One2many con inverso `cascade`.
4. El grafo debe conocer: tipo de campo, ¿real o nuevo?, ¿almacenado?, `ondelete` efectivo del inverso, dominio/contexto, obligatoriedad del inverso, hermanos/inversos, consumidores físicos.
5. **Composición**: el orden de los comandos importa (ejecución diferida y dependencias de `allow_full_delete`); un compilador debe generar listas canónicas o abstenerse.
6. **Precondiciones:** vínculo existente para `UPDATE`; visibilidad para `SET`/`CLEAR`; dominio para `LINK`.
7. **Abstención:** cuando el campo es calculado no almacenado con `inverse`, cuando hay varios orígenes en One2many (solo el último actúa) o cuando el comodelo pertenece a otro dominio con restricciones propias (contabilidad), el sistema no debe justificar su comportamiento sin evidencia.

## 8. Límites

Sin ejecución. No se leyó: `unlink`/`create`/`write` del comodelo más allá de sus comprobaciones iniciales, `modified`, `_validate_fields`, `determine_inverse` de x2many calculados, la restricción de `NOT NULL` real ni el comportamiento de los hijos contables. Los efectos «inmediato frente a diferido» y los resultados de las composiciones son **deducciones del flujo de control**, no observaciones de ejecución.
