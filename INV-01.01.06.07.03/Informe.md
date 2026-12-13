# Informe · INV-01.01.06.07.03 · One2many

12 de diciembre de 2026 · Estudio **estático** (sin experimentos, Odoo sin modificar, sin relación con Q-S15). [Diagrama](Diagrama.md) · [Matriz](Matriz.md) · [Correcciones a 07.01/07.02](Correcciones.md) · [Inventario](Inventario.md) · [Preguntas](Preguntas.md). Etiquetas: **[O]** observación directa del código, **[D]** deducción, **[P]** pendiente. Líneas de `Fuentes/orm_fields_relational.py` salvo indicación (`reg`=orm_registry.py, `models`=orm_models.py). No hay observaciones de comportamiento en ejecución: «observación» aquí es lectura de código.

## 1. Cierre previo

Aceptadas 06.07.01 y 06.07.02 dentro de su alcance. Reconciliación en [Correcciones](Correcciones.md): siete generalizaciones acotadas, con distinción explícita entre identidad del campo, identidad del almacenamiento, declaración, configuración efectiva y observación. Q23–Q38 siguen abiertas.

## 2. Cuatro capas de identidad

|Capa|One2many|
|---|---|
|Identidad del campo|(modelo, nombre) + `comodel_name` + `inverse_name` (:923). Obligatorios salvo related/extensión (:918-919)|
|Identidad del almacenamiento|**no tiene propia**: si el inverso es columna almacenada, las conexiones son las filas del comodelo con `inverse = id` (:1001-1028). Si el One2many es calculado no almacenado, no hay almacenamiento (colección derivada)|
|Configuración efectiva|`setup_nonrelated` exige que el inverso exista en el comodelo y lo monta (`ValueError` si falta, :935-944); `update_db` repite la comprobación (`UserError`, :963-972); dominio efectivo = dominio declarado ∧ condición de `many2one_reference` (:974-984)|
|Observación|conjunto devuelto: ver §4|

## 3. Construcción

1. **[O]** Jerarquía: `One2many` → `_RelationalMulti` → `_Relational` → `Field` (06.07.01). `copy=False` por defecto (:924).
2. **[O]** Validación del inverso: solo existencia (`KeyError`→`ValueError`, :938-944). **[O]** No se comprueba en esta clase que el inverso sea un `Many2one` ni que su comodelo sea el modelo del One2many; el tipo solo altera dos conductas: `setup_inverses` añade `(self, inv)` únicamente si es `Many2one` o `Many2oneReference` (:951-957) y `read` agrupa por `rec.id` si es `many2one` y por `int(...)` en otro caso (:1021-1024). **[D]** Un inverso de otro tipo no se rechaza aquí; **[P]** si otra validación lo impide (Q40).
3. **[O]** `setup_inverses`: `inverses.add(invf, self)` siempre; `inverses.add(self, invf)` solo si `invf` es Many2one/Many2oneReference (:951-957). En campos manuales con inverso inexistente se ignora con aviso (:947-950).
4. **[O]** Con `Many2oneReference` como inverso: `_additional_domain` añade `model_field = <modelo del One2many>` (:974-981); esa condición se suma al dominio de lectura y a la descripción de cliente.
5. **[O]** Dominio y contexto: `get_comodel_domain` (`callable`/lista; una cadena se trata como «sin dominio», :91-103) ∧ condición adicional. `get_depends` convierte las condiciones del dominio en dependencias solo si el campo no es calculado (:783-791): las condiciones del dominio entran como `campo.condición`.
6. **[O]** Combinaciones: calculado (`compute`) con `store=True` (p. ej. `sale.order.line.product_custom_attribute_value_ids`, sale_order_line.py:124-130); calculado no almacenado con `inverse` propio (`product.product.pricelist_rule_ids`, product_product.py:117-124); `related` (la clase `_RelationalMulti._compute_related` fuerza `sudo`, :620-623). **[P]** One2many `related` con `inverse_name`.
7. **[O]** Composición por herencia: `_inherits`/extensiones no se estudian aquí; el campo solo se re-monta con `setup_nonrelated`. **[P]**.

## 4. Lectura: tres conjuntos

**[O]** `One2many.read(records)` (:1001-1028):
1. Contexto: `active_test=False` por defecto, mezclado con el `context` del campo.
2. Dominio: `get_comodel_domain` ∧ `inverse in records.ids`.
3. Consulta: `comodel.sudo().search_fetch(domain, [inverse, activo, campos de reglas de acceso])` — con **sudo**, de modo que el conjunto leído no depende de los permisos del usuario.
4. Agrupa por registro y guarda tuplas de ids en caché (`_insert_cache`, sin pisar pendientes).
5. Orden: el del comodelo (`_order`; p. ej. `sale.order.line`: `order_id, sequence, id`; `res.partner`: `complete_name ASC, id DESC`).

**[O]** `convert_to_record` (:692-725) filtra después, en memoria: acceso de lectura (salvo `bypass_search_access` o superusuario) y `active` (según `active_test` del contexto del campo o del entorno).

|Conjunto|Definición|Dónde|
|---|---|---|
|**Persistido**|filas del comodelo con `inverse = id` (sin dominio)|columna del Many2one inverso|
|**Devuelto por el campo (cache)**|persistido ∧ dominio del campo, incluyendo inactivos|`read`, :1001-1028|
|**Visible/autorizado**|devuelto ∧ acceso de lectura ∧ `active` según contexto|`convert_to_record`, :692-725|

**[D]** Para el caso ordinario estudiado (One2many persistido por una columna Many2one almacenada, registros reales, sin cambios pendientes) se cumple V ⊆ D ⊆ P: el One2many puede excluir conexiones persistidas por dominio, por acceso o por registros archivados. Esta inclusión **no se generaliza**: no vale para One2many calculados, registros nuevos solo en caché (que están en D sin estar en P), relaciones pendientes de persistencia ni configuraciones especiales de acceso. Por tanto dos campos inversos no representan siempre las mismas conexiones.
**[O]** `__get__` fuerza `_recompute_model` si el inverso es calculado (:992-999), para que la caché del One2many sea coherente.

## 5. Registros nuevos y caché

**[O]** La caché de un x2many es una tupla de ids que incluye inactivos (:591-593). Para registros nuevos, `convert_to_cache` convierte ids en `NewId` y los comandos en `comodel.new(...)` (:625-690). `write_batch` tiene tres ramas: **almacenado y real** (:1051-1122, escribe en el inverso del comodelo), **almacenado y nuevo** (:1123-1151, solo caché y `comodel.new`), y **no almacenado** (:1152-1185, solo caché; `UPDATE` sobre líneas sí escribe). **[D]** Una conexión que existe solo en caché (nueva) no es persistida ni aparece en SQL.

## 6. Mantenimiento y propagación

1. Cambiar el Many2one inverso: `_remove_inverses` quita el registro de la caché del One2many del **antiguo** destino y `_update_inverses` lo añade al del **nuevo** solo si cumple el dominio (:423-461).
2. **[O]** Cambiar el One2many (comandos): `write_batch` actúa sobre la columna del inverso (`lines[inverse] = record`; desvincular: `lines[inverse] = False` o borrar si el inverso es `cascade`, :1059-1063). Persiste el cambio sobre el comodelo, no sobre el modelo propio.
3. **[O]** *(corregido en 06.07.05, C15)* Las comprobaciones de permiso sobre `UPDATE`/`LINK`/`UNLINK`/`DELETE` situadas en models:1385-1399 pertenecen a `default_get` (valores por defecto), no a `write`; no se aplican a una escritura ordinaria. En `write_batch` el permiso procede de las operaciones sobre el comodelo (`write`, `create`, `unlink`), que aplican sus propias comprobaciones. **[O]** `_check_sudo_commands` desactiva sudo si el comodelo no admite `_allow_sudo_commands` (:834-839).
4. **[O]** Dependencias: la ruta `M2O.One2many` o `One2many.M2O` se anula en el árbol de disparadores (`concat`, reg:714-722): cambiar el inverso no genera un recálculo redundante del One2many en el mismo modelo.
5. **[O]** En la rama almacenada-real, lo creado (`CREATE`) o vinculado (`LINK`; y `SET`/`CLEAR` cuando `allow_full_delete` es falso) se comprueba contra el dominio y falla con `ValueError "Cannot link inaccessible records"` (:1073-1085); **[D]** el dominio también actúa como restricción de escritura, pero solo en operaciones y ramas concretas (ver §11.4), no como regla general.
6. **[P]** Análisis completo de comandos: 06.07.05.

## 7. Casos nativos

|Caso|Persistido|Devuelto|Qué distingue|
|---|---|---|---|
|`sale.order.order_line` ↔ `sale.order.line.order_id`|FK `order_id` (`required`, `cascade`)|persistido (sin dominio), con `bypass_search_access=True`: sin filtro de acceso|principal: One2many de composición; `copy=True`; el hijo no existe sin padre|
|`res.partner.child_ids` ↔ `parent_id`|FK `parent_id` (`set null`)|persistido ∧ `active=True` (dominio), contexto `active_test=False`|dominio + contexto: inactivos persistidos que el campo no devuelve|
|`product.product.pricelist_rule_ids` (calculado, no almacenado, con `inverse`)|ninguno propio; las reglas viven en `product.pricelist.item.product_id` o en la plantilla|`product_tmpl_id.pricelist_rule_ids` filtradas con `rule.product_id <= product`|colección derivada: puede incluir reglas sin `product_id` (**[D]** `<=` de recordsets es inclusión; el vacío está incluido en cualquier registro)|
|`sale.order.line.product_custom_attribute_value_ids` (calculado, `store=True`)|FK `sale_order_line_id`|persistido tras el cálculo|calculado pero **con** almacenamiento|

Justificación: el caso principal es composición ordinaria; el de contraste muestra dominio y contexto; los calculados muestran que «One2many» no implica «invertir una arista»: uno es colección derivada, otro persiste por el inverso.

## 8. Respuestas a las preguntas

|Pregunta|Respuesta|
|---|---|
|¿Mismas conexiones?|**No siempre** [O]: dominio (lectura y escritura), acceso, archivados, contexto, registros nuevos solo en caché, One2many calculado|
|¿Persistida y ausente?|**Sí** [O/D]: p. ej. inactivo en `child_ids` (dominio `active=True` aplicado en `read`), o línea no autorizada sin `bypass_search_access`|
|¿Dominio, contexto, permisos, caché?|dominio: lectura y restricción de enlace; contexto: `active_test` y mezcla; permisos: filtro en memoria posterior a una lectura en sudo; caché: tupla de ids con inactivos, se actualiza vía inversos|
|¿Registros no persistidos?|`NewId` y `new()`; ramas de `write_batch` «almacenado nuevo» y «no almacenado»; no aparecen en SQL|
|¿Modificar colección vs. inverso?|colección: comandos que actúan sobre el inverso con comprobación de escritura y dominio; inverso: actualiza cachés de ambos One2many; ambas terminan en la columna del Many2one|
|¿Qué necesita el grafo?|ver §9|

## 9. Implicaciones para Odoo Graph (sin fijar representación)

Distinguir en una arista **One2many**: campo (modelo, nombre, inverso), almacenamiento (columna del inverso / ninguno / tabla vía compute), conjunto persistido, dominio y contexto efectivos, modo de acceso (`bypass_search_access`), regla de enlace (dominio como restricción), origen de la colección (almacenada/calculada/related), y evidencia. Un One2many no debe modelarse como Many2one invertido: cardinalidad, dominio y acceso son propios.

## 10. Límites

Sin ejecución: los tres conjuntos son deducción desde el código; **[P]** `search_fetch` interno, `_filtered_access`, `_access_domain`, comportamiento de `check_access` sobre `NewId`, One2many `related`, `_inherits` en x2many, orden efectivo con `sequence` y contexto. No se leyó el comportamiento de One2many sobre vistas ni el de `read_group`.

## 11. Matizaciones tras la revisión (verificación de referencias y acotación de afirmaciones)

1. **Tres conjuntos.** Formulación acotada al caso ordinario (§4). `V ⊆ D ⊆ P` no se generaliza a calculados, registros nuevos, pendientes de persistencia ni accesos especiales. Es deducción, no resultado experimental.
2. **`bypass_search_access`.** **[O]** Solo se localizan tres efectos: en `Many2one.write` sustituye a la comprobación de lectura del destino por otra de lectura (:404-408); en `convert_to_record` omite el filtro de acceso por registro de la colección (:692-725); en `condition_to_sql` activa el modo sin reglas de registro del comodelo (:492, One2many: :855-859). **[O]** No elimina: `check_field_access` por campo y grupos (models:1385-1399 y el acceso a campos en `__get__`), *(corregido en C15: models:1385-1399 es `default_get`)*  ni `_check_sudo_commands` (:834-839). **[P]** Otras comprobaciones (ACL de modelo, reglas en `search_fetch`) no se leyeron: la ausencia de una comprobación localizada **no** demuestra su inexistencia.
3. **Validación del inverso.** **[O]** En `One2many` solo se localizó la comprobación de existencia (:935-944, :963-972). Esto no prueba que no exista una validación de tipo en otra fase (registro de modelos, `ir.model`, `_check_model_extension`); queda **[P]** (Q40).
4. **Dominio como restricción.** **[O]** Dentro de `write_batch`, rama almacenada-real: comprobado en `CREATE` y `LINK`, y en `SET`/`CLEAR` solo cuando `allow_full_delete` es falso (:1073-1085, :1103-1113). **[O]** No se comprueba el dominio en `SET`/`CLEAR` con `allow_full_delete` verdadero (:1114-1119), ni en `UPDATE`, `DELETE`, `UNLINK` ni en las ramas «almacenado y nuevo» y «no almacenado». **[O]** `SET`/`CLEAR` desvinculan solo las líneas que cumplen el dominio (búsqueda con dominio, :1117-1118): una línea persistida fuera del dominio no se desvincula. **[P]** Límites con registros de otros usuarios y contexto.
5. **Eliminación al desvincular.** **[O]** La función `unlink(lines)` (:1059-1063) la usan `UNLINK` y `SET`/`CLEAR`; `DELETE` añade a `to_delete` siempre. Con inverso `cascade` borra; en otro caso asigna `inverse = False` (`lines[inverse] = False`), operación que podría fallar si el inverso es obligatorio sin cascada u otra restricción lo impide **[D/P]**. Las ramas «nuevo» y «no almacenado» no borran: modifican caché. Resultado: depende del comando, del `ondelete` del inverso efectivo (Q31) y de las restricciones; no se generaliza.
6. **Anulación de disparadores inversos.** **[O]** `concat(seq1, seq2)` (reg:714-722) elimina el último eslabón de `seq1` y el primero de `seq2` cuando son un Many2one y un One2many mutuamente inversos (nombre, modelo y comodelo coinciden). **[O]** Se aplica al componer rutas en `transitive_triggers` para el árbol de disparadores (reg:700-722). El código no documenta la razón; **[hipótesis]** es una simplificación del camino «subir al padre y bajar a sus hijos». **[P]** Si los registros hermanos quedan correctamente cubiertos; no se infiere ausencia general de propagación (Q46).
7. **Referencias.** Verificadas individualmente contra `Fuentes/` y corregidas (ver [Verificación de referencias](Verificacion_referencias.md)). Las referencias a archivos fuera de la copia original (`ir_attachment`, `mail_message`, `ir_actions`, `ir_ui_menu`, `res_users`, `fields_properties`) se incorporaron a `Fuentes/` y a `Fuentes.sha256`.
