# Informe · INV-01.01.06.07.01 · Naturaleza e identidad de los campos relacionales

12 de diciembre de 2026 · Estudio **estático** (sin experimentos; Odoo sin modificar; sin relación con Q-S15). [Jerarquía](Jerarquia.md) · [Diagrama](Diagrama.md) · [Tabla](Tabla.md) · [Inventario](Inventario.md) · [Preguntas](Preguntas.md). Etiquetas: **[O]** observación directa del código, **[D]** deducción, **[P]** pendiente.

## 1. Cierre de E-REL-1 y registros asociados

Cierre experimental aceptado dentro de su alcance. Registrado: Q23 (significado de una escritura exitosa sobre un `related` sin `inverse` cuyo estado resultante no se observó), el vínculo del piloto U1 con Q-S15 (observación adicional **no confirmatoria**, ver nota confidencial), y el requisito candidato REQ-CONS-01 (divergencias entre valor de origen, derivado esperado, efectivo observado y persistido). Siguen pendientes la copia cifrada y la comprobación efectiva del aislamiento.

## 2. Qué es una relación para el ORM

1. **[O]** Una relación no es un objeto propio: es un **campo** (`Field`) de un modelo con `relational = True`, `comodel_name` y, según el tipo, `inverse_name` o `relation/column1/column2` (fields_relational.py:32-36, 923, 1286-1288). No existe una clase «arista»; el par se reconstruye en `registry.field_inverses` (registry.py:603-609).
2. **[O]** El valor de un campo relacional es un recordset del comodelo; en caché es un id o `None` (Many2one: :326-349) o una tupla de ids (x2many: :591-593, :625-690). La relación vacía es un recordset vacío, no un valor nulo del tipo (:351-355).
3. **[O]** `Many2one` tiene columna `int4` y clave foránea con `ondelete` (:240, :303-318); `One2many` no tiene columna propia (hereda `_column_type = None`, fields.py:272); **si** su inverso es una columna almacenada, la colección se obtiene consultando esa columna del comodelo (`read`, :1001-1028); un One2many calculado no almacenado no se resuelve así (ver [06.07.03](../INV-01.01.06.07.03/Informe.md)); `Many2many` usa una tabla de relación con dos columnas (:1286-1288, :1373-1430).
4. **[O]** `Reference` y `Many2oneReference` **no** heredan de `_Relational`: son pseudorrelacionales sin FK (fields_reference.py:13, 58). Solo se integran en `field_inverses` si un `One2many` apunta a un `Many2oneReference` (:946-959, :974-981).

## 3. Respuestas a las preguntas fundamentales

|Pregunta|Respuesta|
|---|---|
|¿Qué identifica una relación?|**[D]** No hay identificador propio. Un `Many2one`/`One2many` se identifica por (modelo, nombre de campo) y su inverso por `inverse_name`; un `Many2many`, por la terna (`relation`, `column1`, `column2`) registrada en `many2many_relations` (:1347-1362). Dos campos distintos pueden compartir la misma terna solo en casos permitidos (mismo modelo/comodelo con parámetros explícitos o `_auto=False`).|
|¿Sin almacenamiento propio?|**[O]** Sí: `One2many` (siempre) y cualquier x2many/Many2one **calculado** no almacenado (`invoice_ids`, sale_order.py:360-366).|
|¿Cuándo se conoce el destino?|**[O]** En el montaje del registro: `setup_nonrelated` exige `comodel_name ∈ pool` (:83-86). **[D]** En `Reference`/`Many2oneReference` se conoce **por registro/valor**, no por campo. **[P]** Resolución exacta para campos `related` y extensiones (`comodel_name` se copia de `_related_comodel_name`, :118).|
|¿Qué significa «inversos»?|**[O]** En `One2many`: se añaden `(self, invf)` solo si el inverso es `Many2one`/`Many2oneReference`, y siempre `(invf, self)` (:946-959); en `Many2many`: dos campos que comparten la tabla con columnas cruzadas (:1365-1370). Es simetría de **mantenimiento de caché/invalidación**, no una restricción semántica. **[P]** Efecto de esas inversiones en escritura (06.07.05).|
|¿Declarada vs efectiva?|**[D]** Declarada: los parámetros de la clase; efectiva: tras `setup` (`ondelete` por defecto :262-290, nombres de tabla/columnas :1309-1343, `delegate` por `_inherits` :248-260, dominio adicional :974-981). Las extensiones heredadas y los campos `related` pueden cambiar parámetros. **[P]** Cuantificar con el registro real (requiere experimento; fuera de esta fase).|
|¿Ausencia de destino?|**[O]** Many2one: `None` (columna `NULL`), `convert_to_column` devuelve `value or None` (:323-324); x2many: tupla vacía. **[D]** `required` + `set null` está prohibido (:280-285).|
|¿Una extensión puede cambiar la naturaleza?|**[D]** No el *tipo* (la clase de campo se fija al montar), sí atributos (`ondelete`, `domain`, `string`…); cambiar de tipo exige redefinir el campo. **[P]** Verificar el mensaje/error de conflicto (`_check_model_extension`).|
|¿Qué necesitaría una representación computacional?|**[D]** Modelo y campo de origen; tipo (clase); comodelo (fijo o por valor); mecanismo de almacenamiento (columna / ninguno / tabla); inverso (par); cardinalidad del valor y representación de lo vacío; política de borrado; parámetros efectivos frente a declarados; estado calculado/almacenado/related; evidencia que lo respalda.|

## 4. Casos nativos

Ver [Tabla](Tabla.md). Elegidos por contraste: dependencia fuerte con cascada (`order_id`), relación autorreferente (`parent_id`), delegación (`product_tmpl_id` / `_inherits`), pares inversos (`order_line`/`order_id`, `category_id`/`partner_ids`), x2many calculado (`invoice_ids`), tabla explícita (`invoice_lines`) y pseudorrelacional (`ir.attachment.res_id`).

## 5. Límites y qué NO se concluye

No se leyeron lectura masiva, SQL de cada tipo, comandos, borrado ni `_inherits` completos (planificados en 06.07.02–06). Las deducciones **[D]** no están contrastadas con el registro real. **No se decide** la representación del grafo: esta fase solo enumera qué información necesitaría. Pendientes en [Preguntas](Preguntas.md).

## 6. Relación con lo ya estudiado

Los atributos efectivos de un campo relacional heredan el modelo de E-REL-1 (declarado vs efectivo; `fields_get` vs internos): el almacenamiento (columna / ninguno / tabla) condiciona qué estados de un valor pueden distinguirse (origen, derivado esperado, efectivo observado, persistido). Un `One2many` no tiene columna propia; lo persistido, cuando existe, es la columna del Many2one inverso (identidad del almacenamiento ≠ identidad del campo). Un One2many calculado puede no tener persistido alguno, o escribirlo a través de su inverso si `store=True`.

**Corrección (06.07.02):** en la tabla comparativa, la celda `ondelete` de One2many decía «el del M2O del comodelo (:1060)»; la lectura de :1060-1063 muestra que es la consecuencia al desvincular una línea desde el One2many, no un atributo. Corregido en `Tabla.md`.
