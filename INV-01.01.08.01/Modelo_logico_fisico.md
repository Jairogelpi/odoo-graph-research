# Modelo conceptual lógico–físico (08.01)

Principio: **las entidades lógicas (registro de Odoo) y las físicas (catálogo de PostgreSQL) tienen identidades independientes, unidas por correspondencias explícitas con cardinalidad y condición**. Nunca se identifica un modelo con una tabla, un campo con una columna ni una relación con una FK. Las referencias `archivo.py:línea` apuntan a [Fuentes](Fuentes.sha256); lo comprobable por tipo de evidencia está en la [Matriz](Matriz_correspondencias.md).

## 1. Capas y fuentes
|Capa|Contiene|Fuente|
|---|---|---|
|A · registro efectivo|modelos, campos, `_table`, `column_type`, `store`, `required`, `index`, `_table_objects`, `many2many_relations`|memoria del servidor tras componer módulos|
|B · metadatos persistidos|`ir_model`, `ir_model_fields`, `ir_model_constraint`, `ir_model_relation`, `ir_model_inherit`, `ir_model_data`|tablas de Odoo, escritas por reflexión (`orm_registry.py:823-878`)|
|C · catálogo físico|relaciones (`pg_class`), columnas (`pg_attribute`), restricciones (`pg_constraint`), índices (`pg_index`), secuencias, vistas, comentarios|PostgreSQL|

## 2. Entidades físicas y su identidad
|Objeto físico|Identidad propuesta (dentro de una instalación)|No usar|
|---|---|---|
|Tabla / vista|(esquema, nombre de relación, `relkind`)|OID|
|Columna|(esquema, tabla, nombre de columna)|`attnum` (cambia con `DROP COLUMN`; las columnas eliminadas siguen ocupando número)|
|Restricción (`p`,`u`,`c`,`f`,`x`)|(esquema, tabla, nombre) **más** su definición normalizada|el nombre solo; el OID|
|FK|(esquema, tabla origen, **columnas** origen, tabla destino, **columnas** destino, `confdeltype`, `confupdtype`, `confmatchtype`, diferible, validada, nombre)|(tabla, columna) solamente (`orm_registry.py:1015-1050` indexa así y solo mira la primera columna)|
|Índice|(esquema, nombre de índice) + definición (`indexdef`), `indisunique`, `indisprimary`, predicado|el OID|
|Secuencia|(esquema, nombre) + columna propietaria|—|
Los **OID** son identificadores internos que cambian con una restauración (`pg_dump`/`pg_restore`) o en otra instalación: solo sirven como clave de unión dentro de **una** extracción.

## 3. Correspondencias lógico → físico
|Lógico|Físico|Cardinalidad y condición|Código|
|---|---|---|---|
|Modelo ordinario (`_auto=True`)|tabla con `id SERIAL`, `PRIMARY KEY(id)`|1 : 1 normalmente; `COMMENT` = descripción|`orm_models.py:2506-2560`, `tools_sql.py:267-290`|
|Modelo abstracto|ninguno|1 : 0 (`_auto=False`)|`orm_models.py:406`, `orm_models.py:2506`|
|Modelo con `_auto=False`|tabla o vista creada en `init()` o ninguna gestión automática|1 : 0..1, sin garantía estructural|`orm_models.py:2587`, `orm_model_classes.py:588-606`|
|Dos modelos con una tabla|una tabla|n : 1 (p. ej. `ir_actions`)|`orm_fields_relational.py:293-318`|
|Campo almacenado con `column_type`|columna de ese tipo, `NOT NULL` si `required`|1 : 1|`orm_fields.py:1234-1297`|
|Campo traducible o `company_dependent`|columna `jsonb`|1 : 1, tipo distinto del lógico|`orm_fields.py:889-891`|
|Campo no almacenado / One2many|ninguno (en el One2many, la columna es del inverso)|1 : 0|`orm_fields_relational.py:963-973`|
|Campo heredado por delegación (`_inherits`)|normalmente ninguno; con `store=True` propio, columna y FK|1 : 0..1|`orm_model_classes.py:512-537`|
|Many2one|columna `int4` + FK `(col → tabla comodelo(id))` con `ondelete`|1 : 1 + 0..1 FK según condiciones|`orm_fields_relational.py:240`, `293-318`|
|Many2many|tabla relacional con PK `(col1,col2)`, índice `(col2,col1)`, dos FK|1 : 0..1 tabla (compartida por hermanos); n : 1|`orm_fields_relational.py:1373-1430`|
|`required`|`NOT NULL` en la columna, aplicado tras inicializar|declarado ≠ físico hasta `set_not_null`|`orm_fields.py:1255-1279`, `orm_registry.py:880-906`|
|`Constraint` / `Index` de un modelo|restricción o índice `"<tabla>_<nombre>"` (identificador acortado si > 63 car.)|1 : 0..1; aplicación diferida, fallo tolerado|`orm_table_objects.py:27-241`, `orm_registry.py:790-822`|
|`index=` de un campo|índice `<tabla>__<columna>_index`|1 : 0..1|`orm_registry.py:908-1000`, `tools_sql.py:788-790`|

## 4. Estados de una restricción u objeto físico
**Declarado** (código) → **efectivo** (registro) → **reflejado** (`ir_model_constraint`/`ir_model_relation`) → **existente** (catálogo) → **verificado** (definición coincide). El código tolera que un paso falle sin abortar (`orm_registry.py:790-822`): *declarado no implica existente*.
