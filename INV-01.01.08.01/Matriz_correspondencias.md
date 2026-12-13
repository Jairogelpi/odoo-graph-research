# Matriz de correspondencias (08.01)

Clases de evidencia: **DC** deducido del código; **RF** restricción física observada (extracciones de 07.01, ya existentes); **CE** configuración efectiva observada; **HI** hipótesis; **DE** desconocido (se evaluaría en la extracción propuesta). Nada nuevo se ha ejecutado en esta fase.

|ID|Correspondencia|Mecanismo (código)|Evidencia|Lo que aún no se sabe|
|---|---|---|---|---|
|M01|modelo `_auto` ordinario → tabla con `id SERIAL` y PK `id`|`tools_sql.py:267-290`, `orm_models.py:2543`|DC; 514 modelos concretos (07.01)|existencia de las 514 tablas y de sus secuencias: DE|
|M02|columnas en orden por tipo|`orm_fields.py:1230-1232`, `tools_sql.py:254-265`|DC|orden real: DE (irrelevante para la identidad)|
|M03|`Integer`→`int4`; `Boolean`→`bool`; `Json`→`jsonb`; `Date`→`date`; `Datetime`→`timestamp`; `Monetary`→`numeric`; `Float`→`float8` o `numeric`; `Char`→`varchar[(n)]`; `Text`/`Html`→`text`; `Reference`→`varchar`; `Many2one`→`int4`|`orm_fields_numeric.py:20,129-137,201`, `orm_fields_misc.py:24,64`, `orm_fields_temporal.py:130,209`, `orm_fields_textual.py:537-540,586,607`, `orm_fields_reference.py:21`, `orm_fields_relational.py:240`|DC|tipos reales por columna: DE|
|M04|traducible o `company_dependent` → `jsonb` (prevalece sobre el tipo propio)|`orm_fields.py:889-891`|DC; 40 Many2one `company_dependent` (07.01)|columnas reales: DE|
|M05|`required` → `NOT NULL`, aplicado tras inicializar y diferido|`orm_fields.py:1255-1279`|DC; 0 divergencias en 2 294 Many2one (06.07.07)|resto de tipos: DE|
|M06|Many2one almacenado → FK `ON DELETE <ondelete o set null>` si ambos son tablas ordinarias, comodelo `_auto` y tabla ≠ `ir_actions`|`orm_fields_relational.py:293-318`|DC; RF 2 286/2 294; los 8 sin FK tienen comodelo `ir.actions.actions` (post hoc)|FK con definición completa: DE|
|M07|FK se crean/reemplazan al final de la inicialización|`orm_registry.py:1003-1050`|DC|—|
|M08|Many2many → tabla `(col1 int, col2 int, PK(col1,col2))` + índice `(col2,col1)` + FK col1 `cascade` (`force=False`) y col2 con `ondelete`|`orm_fields_relational.py:1373-1430`|DC; RF 5 casos (06.07.07), 357/358 ternas con tabla|PK/índices completos: DE|
|M09|Many2many de un modelo abstracto → sin tabla|`orm_models.py:2506`, `orm_models.py:406`|DC; RF `ir_attachment_spreadsheet_mixin_rel`|modelos concretos que lo heredan: DE (Q79)|
|M10|hermanos de Many2many comparten tabla; la PK es la del primer campo|`orm_fields_relational.py:1347-1360`|DC; RF 1 terna compartida|—|
|M11|dos modelos con una tabla (`ir_actions`)|—|RF (07.01)|otros casos: DE|
|M12|campo delegado con `store` propio → columna y FK propias|`orm_model_classes.py:512-537`|RF 2 (`account_bank_statement_line.company_id/journal_id`)|—|
|M13|modelos `_auto=False` con tabla propia creada en `init()` y FK sin campo ORM «almacenado» en el cálculo de 06.07.07|`orm_models.py:2587`|RF 2 (`auth_totp_device`, `res_users_apikeys`)|los otros 16 modelos `_auto=False`: DE|
|M14|`Constraint`/`Index`/`UniqueIndex` → restricción/índice `<tabla>_<nombre>`; definición guardada en el **comentario**|`orm_table_objects.py:27-241`, `tools_sql.py:463-474,578-589,624-643`|DC|cuántos existen: DE (Q83)|
|M15|`index=` de campo → `<tabla>__<col>_index` (btree, `btree_not_null`, trigram/gin)|`orm_registry.py:908-1000`, `tools_sql.py:788-790`|DC|índices reales: DE|
|M16|identificadores > 63 caracteres se acortan con crc32|`tools_sql.py:776-790`|DC|colisiones/identidad: DE (Q85)|
|M17|reflejo de restricciones y relaciones en metadatos|`addons_base_models_ir_model.py:2164-2235,2282-2300,1651-1700`|DC; `ir_model_inherit` 12/544 (07.01)|`ir_model_constraint` vs catálogo: DE|
|M18|`ir_sequence` estándar → `ir_sequence_<id>`; `id SERIAL` → secuencia propietaria|`addons_base_models_ir_sequence.py:12-18,52-53`, `tools_sql.py:267-290`|DC|DE|
|M19|vistas de modelos personalizados/ `_auto=False` (`table_kind`)|`tools_sql.py:214-247`, `orm_model_classes.py:588-606`|DC|DE|
|M20|columnas físicas sin campo ORM (restos)|`orm_models.py:2462-2490` (solo quita `NOT NULL`)|DC|existencia y cantidad: DE (Q86)|
