# Preguntas abiertas · INV-01.01.06.07.02

|ID|Pregunta|Para contrastar|
|---|---|---|
|Q31|En esta instalación, ¿qué Many2one tienen `ondelete` efectivo distinto del declarado y cuáles carecen de FK (vistas, `_auto=False`, `company_dependent`)?|Consulta a `ir_model_fields`/`pg_constraint`|
|Q32|¿`required` declarado coincide con `NOT NULL` real en todos los Many2one?|`registry.not_null_fields` vs declaración|
|Q33|¿Qué ve el usuario cuando una FK `restrict` impide un `unlink`, y se distingue de `UserError` del ORM?|Experimento de borrado|
|Q34|¿Cómo se propagan `create`/`write` a los campos delegados por `_inherits` (`product.product`)?|Estático + experimento|
|Q35|¿Cuándo difiere la caché de un One2many de los registros que cumplen la FK (por dominio, p. ej. `res.partner.child_ids`)?|Experimento|
|Q36|¿Cómo se comporta la condición de búsqueda del Many2one con `=`, `in`, `child_of` (rutas fuera de `any`)?|Lectura de `Field.condition_to_sql`|
|Q37|¿Cómo afecta `check_company` a la validez de un valor de Many2one y a qué estados?|Lectura de `_check_company` + experimento|
|Q38|¿Cuándo una relación Many2one a un modelo de vista o `_auto=False` pierde integridad física y cómo lo detectaría un grafo?|Estático + consulta|
