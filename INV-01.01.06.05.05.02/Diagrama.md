# Diagrama de ejecución · de la condición a los registros (INV-01.01.06.05.05.02)

Lectura estática. Referencias en [Fuentes](../INV-01.01.06.05.05.01/Fuentes). Las dos rutas de abajo (A y B) **no se cruzan** en ningún punto del ORM.

```mermaid
flowchart TD
  S["Model.search(domain)<br/>models.py:4861"] --> O["optimize_full → _optimize<br/>BASIC → DYNAMIC_VALUES → FULL<br/>domains.py:461-495"]
  O --> N["BASIC: = → in; in [] → FALSE<br/>booleano: [False] → operador inverso con [True]<br/>domains.py:1372, 1557"]
  N --> T{"in [True,False]?<br/>domains.py:1010"}
  T -- sí --> BT["TRUE / FALSE"]
  T -- no --> Q{"FULL y field.search?<br/>domains.py:1009"}
  Q -- no --> NS{"¿store o compute_sql?<br/>domains.py:1021"}
  NS -- no --> ERR["error: sin representación SQL<br/>(prepayment_amount)"]
  NS -- sí --> DT["fecha: 'today' → parse_date(env.tz)<br/>DYNAMIC_VALUES, domains.py:1631"]
  Q -- sí --> M["_optimize_field_search_method<br/>domains.py:1041"]
  M --> ME["método search<br/>(is_expired: in → dominio; resto → negado)"]
  ME --> NI{"¿NotImplemented?"}
  NI -- sí --> CP["inverso negado, o in/not in por '=' / '!='<br/>domains.py:1080-1106<br/>(ruta de is_unfulfilled)"]
  CP --> D
  NI -- no --> D["dominio devuelto → Domain(internal=True)<br/>re-optimizar, domains.py:1017"]
  D --> NG["'!' → DomainNot: optimizar hijo y _negate<br/>desigualdad: añade «o nulo»<br/>domains.py:585, 897-909"]
  NG --> DT
  DT --> AC["+ ir.access del usuario<br/>models.py:4889-4919"]
  AC --> SQ["_to_sql → condition_to_sql<br/>fecha: nulo no cumple <<br/>fields.py:1432, 1509"]
  SQ --> RS["R_s = ids de la consulta"]

  F["filtered_domain(U)<br/>models.py:5732"] --> P["_as_predicate: DYNAMIC_VALUES<br/>sin invocar Field.search<br/>domains.py:1119-1123"]
  P --> FF["filter_function → getter = Field.__get__<br/>domains.py:1168, fields.py:1558-1567"]
  FF --> C{"¿en caché?<br/>fields.py:1840"}
  C -- sí --> V["valor cacheado<br/>sin depends / depends_context"]
  C -- no --> CO["no almacenado y calculado → _compute_is_expired<br/>no almacenado sin cálculo → valor por defecto<br/>fields.py:1853"]
  V --> RE["R_e"]
  CO --> RE
  RS -. "ningún mecanismo compara R_s con R_e" .- RE
```

Leyenda de dependencias temporales: A resuelve «hoy» al optimizar (`domains.py:1631`); B lo resuelve al calcular y lo conserva en caché (`fields.py:1714-1721`).
