# Diagrama conceptual · de la condición al dominio (INV-01.01.06.05.05.01)

Lectura estática de Odoo 20.0+e-20261202. Las referencias son a [Fuentes/](Fuentes). Los dos caminos de la parte inferior **no se comparan en ningún punto del ORM**.

```mermaid
flowchart TD
  C["Condición (campo, operador, valor)<br/>Model.search → models.py:4909 optimize_full"] --> B["Normalización básica<br/>= → in; booleano → in/not in [True]<br/>domains.py:1557"]
  B --> Q{"¿field.search y<br/>nombre coincide?<br/>domains.py:1009"}
  Q -- no --> S{"¿store o compute_sql?<br/>domains.py:1021"}
  S -- sí --> SQL["condition_to_sql sobre la columna<br/>fields.py:1432"]
  S -- no --> E1["UserError: sin representación SQL<br/>(caso prepayment_amount)"]
  Q -- sí --> P["permiso de lectura del campo<br/>sudo si compute_sudo<br/>domains.py:1041-1050"]
  P --> M["Field.determine_domain → método search<br/>fields.py:2113, determine 67"]
  M --> R{"¿NotImplemented?"}
  R -- no --> D["dominio devuelto sustituye la condición<br/>y se vuelve a optimizar<br/>domains.py:1017"]
  D --> SQL2["SQL sobre otros campos"]
  R -- sí --> I{"¿operador inverso?<br/>domains.py:1080"}
  I -- sí, soportado --> N["~dominio del inverso"] --> D
  I -- no --> V{"in/not in:<br/>probar = / != por valor<br/>domains.py:1102"}
  V -- falla --> E2["UserError: Unsupported operator<br/>domains.py:1109"]
  V -- ok --> D

  subgraph A["Camino A · búsqueda (SQL)"]
    SQL
    SQL2
  end
  subgraph Bp["Camino B · evaluación en memoria"]
    F["filtered_domain<br/>models.py:5732"] --> PR["_as_predicate nivel DYNAMIC_VALUES<br/>domains.py:1119-1123<br/>(no invoca Field.search)"]
    PR --> FF["filter_function sobre el valor<br/>calculado/cacheado<br/>domains.py:1168, fields.py:1570"]
  end
  A -. "sin comprobación de equivalencia" .- Bp
```

Notas:
- La rama «no» de `Q` → `S` incluye campos almacenados normales. Los almacenados **con** `search` pasan por el método (rama «sí» de `Q`).
- Que B no invoque `Field.search` se **deduce** de que la invocación está bajo el nivel `FULL` (`domains.py:1009`) y el predicado exige solo `DYNAMIC_VALUES` (`domains.py:1123`). No se ha ejecutado.
