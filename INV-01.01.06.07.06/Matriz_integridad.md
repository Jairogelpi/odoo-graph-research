# Matriz de integridad (06.07.06)

Estado: **D**eclarada · **G**enerada (por el ORM) · **F**ísica (catálogo PostgreSQL; **no consultada**, [P]). Referencias según el [Informe](Informe.md).

|Mecanismo|D|G|F|Evidencia|
|---|---|---|---|---|
|Many2one `ondelete` por defecto|`ondelete` opcional|`restrict` si `required`, si no `set null`; transitorio→`cascade`/`set null`|[P] Q31, Q66|:269-279|
|Many2one `required` + `set null`|—|`ValueError`|—|:280-285|
|Many2one `restrict` hacia `IR_MODELS`|—|`ValueError`|—|:286-291|
|FK Many2one|—|`add_foreign_key(... ondelete or 'set null')`; no en vistas ni `ir_actions`|[P]|:299-317|
|Sustitución de FK distinta|—|`check_foreign_keys` crea o sustituye|[P] Q66|reg:1042-1051|
|NOT NULL|`required`|esperado; avisa si falta|[P] Q32|reg:880-906|
|FK Many2many|`ondelete` (`cascade`/`restrict`) en `column2`|`column1` cascade sin forzar; solo tablas ordinarias|[P] Q47|:1417-1429|
|PK/índice de relación|—|PK `(id1,id2)`, índice `(id2,id1)`|[P]|:1384-1388|
|One2many|`inverse_name`|sin columna ni FK|—|06.07.03|
|`Reference`/`Many2oneReference`|—|sin FK|—|06.07.01|
|Many2one `company_dependent`|`ondelete`|SQL explícito en `unlink` (no FK)|—|models:3741-3784|
|`ir.default` de M2O company-dependent|—|bloquea el borrado si es valor por defecto|—|models:3729-3739|
|`@constrains`|método|`_validate_fields` sobre campos escritos|—|models:1299-1314, 3955-3957, 3986-3987, 4448|
|Restricción SQL|`_table_objects`|`_add_sql_constraints`|[P]|models:2599-2604|
|`_check_company`|`_check_company_auto`, `check_company`|tras `write`/`create`, campos escritos|—|models:3339-3349, 3989-3990, 4232-4233|
