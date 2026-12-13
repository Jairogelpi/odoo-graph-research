# Inventario · INV-01.01.06.07.03

|Archivo|Líneas leídas|Para|
|---|---|---|
|`Fuentes/orm_fields_relational.py`|32-205, 586-897, 898-1240|One2many completo, `_RelationalMulti`|
|`Fuentes/orm_registry.py`|498-520, 603-610, 705-730|`field_inverses`, `concat` de disparadores|
|`Fuentes/orm_models.py`|1380-1400, 3260-3290|permisos de comandos, `fetch` y `read`|
|`Fuentes/orm_fields.py`|1660-1680, 1769-1785|`read`, `_insert_cache`|
|`Fuentes/addons_sale_models_sale_order*.py`, `addons_base_models_res_partner.py`, `addons_product_models_product_product.py`|124-130, 339-345, 306, 117-124, 241-249|casos|

`Fuentes.sha256` verificable. No leído: `search_fetch`/`_search` internos, `_filtered_access`, `check_access`, `_inherits` en x2many, `read_group`, comandos (`Command`).
