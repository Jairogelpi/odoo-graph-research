# Inventario de fuentes · INV-01.01.06.05.05.01

Copias de **solo lectura** extraídas con `docker cp` de `odoo20_app:/opt/odoo/odoo/` a [Fuentes/](Fuentes). Odoo no se modificó. La huella global de directorio la calcula REA (`inspect_artifact`): **`2c1353a9c667424e44c62d02502b09bf9352085a083e8d09aefa0d32440bb233`**, 13 ficheros y 8 directorios, cobertura completa (evidencia `ev_119e5679…` inventario, `ev_6d83319b…` resumen). **Corrección del 12-dic:** el primer inventario (`d707ab45…`, 12 ficheros) se hizo antes de copiar `tools/date_utils.py`; queda sustituido por este. Lista completa en [Fuentes.sha256](Fuentes.sha256) (verificar con `sha256sum -c` desde `Fuentes/` con la lista tal cual; son rutas relativas y se guardó sin CRLF).

Coinciden con las huellas de la fase anterior (INV-01.01.06.05.04.03): `release.py`, `orm/fields.py`, `orm/models.py`, `orm/fields_numeric.py`, `orm/model_classes.py`, `addons/sale/models/sale_order.py`, `addons/base/models/res_users.py`.

| Fuente | Para qué se usó |
|---|---|
| `orm/fields.py` | `Field.search` (153-178, 301), `determine` (67), `_get_attrs` (440-513), related (690-692), searchable (1030), `determine_domain` (2113), `filter_function` (1570) |
| `orm/domains.py` | Optimización y método de búsqueda (1009-1115), negación (897), `_as_predicate` (1119) |
| `orm/models.py` | `_search` (4861-4925), `filtered_domain` (5732) |
| `addons/sale/models/sale_order.py` | `prepayment_amount` (154), `is_expired` (465, 1114-1127), `is_unfulfilled` (468, 1129), `invoice_ids` (364, 812) |
| `orm/fields_temporal.py`, `tools/date_utils.py` | Resolución de «today» |
| `release.py` | Versión |
| `orm/decorators.py`, `orm/fields_numeric.py`, `orm/fields_relational.py`, `orm/model_classes.py`, `orm/query.py`, `addons/base/models/res_users.py` | Copiadas por si hacía falta contexto; **no se citan** en el informe |

**Limitación de REA.** REA inventaría y fija huellas, pero no analiza semántica de Python: la lectura del código es manual, con `Read`, `grep` y `sed`.
