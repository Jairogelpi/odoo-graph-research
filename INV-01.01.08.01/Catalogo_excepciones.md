# Catálogo de excepciones a la correspondencia uno a uno (08.01)

Cada excepción tiene causa (código), evidencia y consecuencia para la representación.

|ID|Excepción|Causa|Evidencia|Consecuencia|
|---|---|---|---|---|
|X01|Modelo sin tabla|modelos abstractos (`_auto=False`)|DC; RF 158 abstractos, ninguno con `_auto` (07.01)|el modelo lógico no implica objeto físico|
|X02|Campo almacenado de un abstracto sin tabla|`update_db` solo corre si `_auto`|DC; RF `spreadsheet.mixin.spreadsheet_image_ids`|corrige la nota de «sin PK» de 06.07.07 (K119)|
|X03|Dos modelos, una tabla|`ir.actions.actions` e `ir.actions.act_window_close` usan `ir_actions`|RF|identidad física ≠ función del modelo; la FK a `ir_actions` se omite|
|X04|Many2one sin FK|comodelo `ir_actions`, no `_auto`, tablas no ordinarias, `company_dependent`|DC; RF 8 `action_id` (comodelo `ir.actions.actions`)|«Many2one» no implica FK|
|X05|FK sin campo registrado como relación almacenada|delegado almacenado (2) y modelos `_auto=False` con tabla propia (2)|RF (post hoc)|FK sin campo ORM «ordinario»: Q82 parcialmente respondida|
|X06|Columna `jsonb` para un tipo lógico distinto|traducción, `company_dependent`|DC|el tipo físico no equivale al lógico|
|X07|Many2many: PK y orientación de la tabla, no del campo|el primer campo crea la tabla|RF (K105)|dos campos, una tabla, una orientación|
|X08|Restricción declarada, no existente|`post_constraint` captura el fallo y lo difiere/avisa|DC|declarado ≠ existente (Q83)|
|X09|Índice sin definición declarada|se conserva si existe sin comentario (ajustes de soporte)|DC|el catálogo puede divergir legítimamente|
|X10|Nombre físico distinto de `<tabla>_<nombre>`|`make_identifier` (63 caracteres + crc32)|DC|no derivar el nombre físico por concatenación (Q85)|
|X11|FK identificada por (tabla, columna)|el código solo considera la primera columna de la FK|DC|ampliar la identidad (ver modelo, §2)|
|X12|Columna física sin campo|el ORM solo elimina `NOT NULL`|DC|inventario puede contener restos (Q86)|
|X13|Objetos sin contraparte directa|secuencias `ir_sequence_*`, vistas, extensiones|DC|no comparables 1:1 con campos|
|X14|OID no persistentes|restauración/otra instalación|conocimiento general de PostgreSQL (HI; no verificado aquí)|no usar OID como identidad|
