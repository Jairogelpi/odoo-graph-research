# Inventario de fuentes · INV-01.01.06.07.01

Copias en `Fuentes/` con hashes en `Fuentes.sha256` (contenedor `odoo20_app`, `/opt/odoo/odoo/...`). Solo lectura estática; no se ejecutó nada.

|Archivo|Líneas leídas|Para|
|---|---|---|
|`orm_fields_relational.py`|32-420, 586-680, 855-1000, 1241-1385|jerarquía, Many2one, x2many, One2many, Many2many, inversos|
|`orm_fields_reference.py`|13-80|pseudorrelacionales|
|`orm_registry.py`|498-520, 598-610|`many2many_relations`, `field_inverses`|
|`orm_fields.py`|255-275, 889-902, 1225-1240|`relational`, `column_type`, `update_db`|
|`addons_sale_models_sale_order.py`|73-80, 339-366|casos|
|`addons_sale_models_sale_order_line.py`|40-52, 124-128, 179-192, 202-206, 330-336|casos|
|`addons_base_models_res_partner.py`|242-246, 303-306, 343|casos|
|`addons_product_models_product_product.py`|19, 61-66|casos|
|Referencias no copiadas (solo localizadas con `grep`)|ir_attachment.py:614, mail_message.py:199, ir_actions.py:670, ir_ui_menu.py:35, res_users.py:176|familias fuera de clasificación|

No leídas (pendientes de 06.07.02–06): `read_group`/`_read`, SQL de `condition_to_sql` de cada tipo, `Command` y `write` de x2many, eliminación (`unlink`), `_inherits` en profundidad, `Properties`.
