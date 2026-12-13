# Inventario · INV-01.01.06.07.04

|Archivo (`Fuentes/`)|Líneas|Para|
|---|---|---|
|`orm_fields_relational.py`|586-897, 1241-1807 (+ 32-205, 898-1240 de fases anteriores)|Many2many y `_RelationalMulti`|
|`orm_registry.py`|329, 498-525, 603-610, 1002-1052|`many2many_relations`, reinicio parcial, FK|
|`orm_fields.py`|263, 272, 889-891|`relational`, `column_type`|
|`addons_base_models_ir_model.py`|644-646, 889-893, 929-968, 2237-2282|campos personalizados, relación|
|`addons_base_models_res_partner.py`|246, 343-344|caso principal|
|`addons_sale_models_sale_order_line.py`|330-337|tabla explícita|
|`addons_sale_models_account_move_line.py`|12-20|inverso de `invoice_lines`|
|`addons_sale_models_sale_order.py`|360-366, 454-456, 792-835, 842|calculados y SQL directo|
|`addons_sale_models_product_template.py`|55-63|autorreferente|
|`addons_sale_subscription_models_sale_order.py`, `addons_sale_renting_intrastat_models_account_intrastat_report.py`|461, 2059; 18, 23|SQL directo sobre la tabla|

`Fuentes.sha256` verificable. No leído: `Command`, `_check_model_extension`, `_reflect_relation`, `_search` internos, `modified`.
