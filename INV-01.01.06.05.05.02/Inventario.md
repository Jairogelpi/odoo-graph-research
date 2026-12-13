# Inventario de fuentes · INV-01.01.06.05.05.02

Copias de **solo lectura** de `odoo20_app:/opt/odoo/odoo/` (Odoo 20.0+e-20261202, imagen `local/odoo20-enterprise:latest`). Odoo no se modificó.

| Carpeta | Ficheros | Huella global (REA `inspect_artifact`) | Evidencia REA |
|---|---|---|---|
| [INV-01.01.06.05.05.01/Fuentes](../INV-01.01.06.05.05.01/Fuentes) | 13 | `2c1353a9c667424e44c62d02502b09bf9352085a083e8d09aefa0d32440bb233` | `ev_119e5679…` (inventario), `ev_6d83319b…` (resumen) |
| [INV-01.01.06.05.05.02/Fuentes](Fuentes) | 2 | `fbfa156021c6c1422aa1112501425f4bad9a13866000e2be59741f9be4727d46` | `ev_ec149dbe…` (inventario), `ev_1d17c792…` (resumen) |

Huellas por fichero: [05.01/Fuentes.sha256](../INV-01.01.06.05.05.01/Fuentes.sha256) y [Fuentes.sha256](Fuentes.sha256). Se comprueban desde la carpeta `Fuentes` correspondiente con `sha256sum -c ../Fuentes.sha256` (sin CRLF).

Añadidos en esta fase: `orm/environments.py` (`tz` en 317, `invalidate_all` en 389) y `orm/registry.py` (disparadores de campos, 651-777). Se leyeron además `orm/domains.py`, `orm/fields.py`, `orm/models.py`, `addons/sale/models/sale_order.py`, `tools/date_utils.py` y `orm/fields_temporal.py`, ya inventariados en 05.01.

**Corrección heredada.** El inventario de 05.01 declaraba 12 ficheros y la huella `d707ab45…`; se hizo antes de copiar `tools/date_utils.py`. Queda sustituido por la huella de la tabla (ver [05.01/Inventario](../INV-01.01.06.05.05.01/Inventario.md)).

**No se leyeron:** `ir_access.py` (`_access_domain` llama a `IrAccess`), `compute_sql`, `Domain.custom`, módulos distintos de `sale`. Q-S13.

**Limitación de REA.** Inventaría y fija huellas, no analiza la semántica de Python. La lectura es manual.
