# Tabla comparativa inicial · tipos y casos nativos

|Aspecto|Many2one|One2many|Many2many|Reference|Many2oneReference|
|---|---|---|---|---|---|
|Clase base|`_Relational` (:208)|`_RelationalMulti` (:898)|`_RelationalMulti` (:1241)|`Selection` (fields_reference.py:13)|`Integer` (fields_reference.py:58)|
|`relational`|sí|sí|sí|no|no|
|Destino conocido|`comodel_name` fijo|`comodel_name` fijo|`comodel_name` fijo|texto `modelo,id` (por valor)|nombre en otro campo (`model_field`)|
|Almacenamiento propio|columna `int4` + FK (:240, :303-318)|ninguno (`_column_type` heredado `None`)|tabla `relation` con `column1`, `column2` (:1286-1288, :1373-1430)|columna `varchar`|columna entera (`Integer`)|
|Cardinalidad del valor|0 o 1 registro|0..n|0..n|0 o 1 por valor|0 o 1 por valor|
|Ausencia de destino|`None` en caché; recordset vacío (:326-349, 357-361)|tupla vacía|tupla vacía|`None`|falso/0|
|Inverso|ninguno obligatorio|`inverse_name` obligatorio salvo related/extensión (:918)|inverso implícito por tabla compartida (:1365-1370)|—|`One2many` puede usarlo con dominio adicional (:974-981)|
|`ondelete`|`restrict`/`set null`/`cascade` (:262-290)|no tiene `ondelete` propio; al **desvincular** una línea, se borra si el M2O inverso es `cascade`, si no se vacía el inverso (:1060-1063)|`cascade` por defecto, solo `cascade`/`restrict` (:1288, 1315)|—|—|

## Casos nativos elegidos (declaración observada)

|Tipo|Caso|Justificación|
|---|---|---|
|Many2one|`sale.order.line.order_id` → `sale.order` (`required`, `ondelete='cascade'`, `copy=False`; sale_order_line.py:42-49)|dependencia fuerte con borrado en cascada|
|Many2one|`sale.order.partner_id` → `res.partner` (`required`; sale_order.py:76-)|destino compartido, caso común|
|Many2one|`res.partner.parent_id` → `res.partner` (res_partner.py:303)|relación autorreferente|
|Many2one + `_inherits`|`product.product.product_tmpl_id` → `product.template` (`_inherits`, product_product.py:19, `ondelete='cascade'`, `bypass_search_access`; product_product.py:61-63)|delegación|
|One2many|`sale.order.order_line` ↔ `order_id` (`copy=True`, `bypass_search_access=True`; sale_order.py:339-345)|par ordinario con inverso M2O|
|One2many|`res.partner.child_ids` ↔ `parent_id` (dominio y contexto propios; res_partner.py:306)|el dominio no cambia la relación pero sí lo visible|
|One2many calculado|`sale.order.line.product_custom_attribute_value_ids` (`compute`, `inverse_name`; sale_order_line.py:124)|One2many no almacenado con inverso|
|Many2many|`sale.order.line.invoice_lines` (tabla `sale_order_line_invoice_rel`, `column1`, `column2` explícitos; sale_order_line.py:330-334)|esquema explícito|
|Many2many|`res.partner.category_id` ↔ `res.partner.category.partner_ids` (res_partner.py:343, 246)|par inverso por tabla compartida|
|Many2many calculado|`sale.order.invoice_ids` (`compute`, `search`, `copy=False`; sale_order.py:360-366)|x2many sin almacenamiento propio|
|Pseudorrelacional|`ir.attachment.res_id` (+ `res_model`; base/ir_attachment.py:614), `mail.message.res_id` (mail/mail_message.py:199)|relación sin FK ni clase relacional|

## Familias fuera de la clasificación

`Reference` (ir_actions.py:670, ir_ui_menu.py:35), `Many2oneReference`, `Properties`, delegación `_inherits` (`res.users` → `res.partner`, res_users.py:176), relaciones `company_dependent`, campos `related` con destino relacional.
