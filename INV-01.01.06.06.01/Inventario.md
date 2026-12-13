# Inventario de fuentes · INV-01.01.06.06.01

Copias de solo lectura, extraídas con `docker exec … cat` de `odoo20_app:/opt/odoo/odoo/` (Odoo no se modificó); y copias previas de fases anteriores, cuyas huellas se verificaron entonces.

|Fuente|Origen|Uso|
|---|---|---|
|`orm/fields.py`, `orm/models.py`, `orm/fields_relational.py`, `orm/fields_numeric.py`|[05.01/Fuentes](../INV-01.01.06.05.05.01/Fuentes.sha256)|`related` (257, 302, 476-493, 605-729, 731-880, 1030, 1373), `inverse`/`search`/`compute_sql`|
|`orm/registry.py`|[05.02/Fuentes](../INV-01.01.06.05.05.02/Fuentes.sha256)|`field_depends`, `field_setup_dependents`, disparadores (498-764)|
|`addons/sale/models/sale_order.py`|[Fuentes.sha256](Fuentes.sha256) (idéntica a 05.01)|`show_sol_numbers` (379)|
|`addons/sale/models/sale_order_line.py`|[Fuentes.sha256](Fuentes.sha256)|`salesman_id` (65-67) y otros `related`|
|`addons/sale/models/res_company.py`|[Fuentes.sha256](Fuentes.sha256)|destino `show_sol_numbers` (77-79)|

Verificación: `cd Fuentes && sha256sum -c ../Fuentes.sha256` (rutas relativas; tolerar CRLF con `tr -d '\r'`). La huella de directorio REA no se calculó en esta fase.

Declaración: no se ejecutó nada contra Odoo salvo la lectura de ficheros (sin consultas a la base).
