# Inventario de fuentes · INV-01.01.06.06.02

Sin fuentes nuevas copiadas: se leyeron las ya inventariadas (solo lectura).

|Fuente|Inventario|Uso|
|---|---|---|
|`orm/fields.py` (`__get__` 1816-1960, `setup_related` 642-729, `_compute_related` 731-774, `_search_related` 815-851, `recompute`/`compute_value` 2036-2105, `resolve_depends` 927-990)|[05.01](../INV-01.01.06.05.05.01/Fuentes.sha256)|resolución, ejecución|
|`orm/fields_relational.py` (`_compute_related` 620-623)|[05.01](../INV-01.01.06.05.05.01/Fuentes.sha256)|x2many en sudo|
|`orm/models.py` (`write` 3870-3990, `modified` 6276-6360, `_modified` 6360-6380, `has_field_access` 2703-2760, precompute 4264-4330)|[05.01](../INV-01.01.06.05.05.01/Fuentes.sha256)|propagación, autorización|
|`orm/registry.py` (498-764)|[05.02](../INV-01.01.06.05.05.02/Fuentes.sha256)|disparadores, invalidación|
|`addons/sale/models/{sale_order,sale_order_line,res_company}.py`|[06.01](../INV-01.01.06.06.01/Fuentes.sha256)|casos|

Declaración: no se ejecutó nada contra Odoo; no se consultó la base. Las fuentes no se modificaron. Verificación de huellas de 06.01 realizada en esa fase (3 ficheros).
