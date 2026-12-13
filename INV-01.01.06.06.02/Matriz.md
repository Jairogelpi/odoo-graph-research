# Matriz de condiciones · `related`

Todo [L]/[D] desde el código; ninguna celda está contrastada. «Principal» = `show_sol_numbers`; «contraste» = `salesman_id`.

## 1. Disponibilidad de mecanismos según condiciones

|Condición|`compute`|`inverse`|`search`|`compute_sql`|
|---|---|---|---|---|
|`related` sin más|`_compute_related`|no (readonly por defecto)|sí si eslabones buscables|sí si cadena representable|
|`store=True`|ídem|según readonly|**no** (se busca la columna)|**no**|
|campo **y** destino editables (ninguno `readonly`)|ídem|**sí**|—|—|
|`inherited=True` (`_inherits`)|ídem|**sí** siempre|—|—|
|algún eslabón no buscable|ídem|—|**no**|—|
|algún eslabón sin `column_type`, o sin `store` ni `compute_sql` propio|ídem|—|—|**no** (un eslabón no almacenado con `compute_sql` propio sí vale)|
|modelo intermedio con `_access_domain_heavy`|ídem|—|—|**no**|
|`compute` declarado a la vez|se descarta con aviso|—|—|—|

## 2. Atributos por defecto y heredados

|Atributo|Origen|
|---|---|
|`store`, `readonly`, `copy`, `compute_sudo`|valores por defecto de `related` (`False`, `True`, `False`, `True`)|
|`string`, `help`, `groups`, `aggregator`|copiados del destino si no declarados|
|`comodel_name`, `context`, `domain` (many2one), `_digits` (numéricos)|copiados del destino si no declarados|
|`required` (solo `inherited`)|del destino|

## 3. Qué dispara qué

|Cambio|Efecto en el principal|Efecto en el contraste|
|---|---|---|
|`sale.order.company_id` / `order_id.user_id`|invalida `show_sol_numbers` (ese pedido)|recalcula `salesman_id` de las líneas del pedido|
|destino (`res.company.show_sol_numbers` / `sale.order.user_id`)|invalida los pedidos de la compañía con datos en caché|marca para recalcular las líneas|
|definición de un campo de la cadena|reconfiguración vía `field_setup_dependents`|ídem|
|escritura SQL directa|no propaga [H]|la copia queda desfasada [H]|

## 4. Privilegios por paso

|Paso|Quién|
|---|---|
|acceso al campo (`groups`)|usuario|
|cálculo|`sudo` si `compute_sudo` (por defecto)|
|búsqueda|`any!` si `compute_sudo`|
|SQL|tabla `sudo` si `compute_sudo`|
|disparadores|`sudo`, `active_test=False`|
|`inverse`|usuario (permisos de escritura del destino)|
|x2many en cadena|`sudo` forzado|

## 5. Hipótesis (para el protocolo)

|ID|Hipótesis [H]|Refutación|
|---|---|---|
|HR1|`search` y lectura de `show_sol_numbers` devuelven los mismos pedidos para `=` True/False con compañías con y sin el valor|diferencia de conjuntos|
|HR2|`show_sol_numbers` y `salesman_id` tienen las propiedades de §1 en `_fields[...]` (internas: `compute`, `inverse`, `search`, `compute_sql`, `compute_sudo`, `precompute`, `depends`); `fields_get` solo expone la descripción (`store`, `readonly`, `related`, `searchable`, `string`, `help`, `groups`, `depends`…)|difiere de los atributos internos, o `fields_get` no coincide con ellos|
|HR3|cambiar el destino invalida el no almacenado en la misma transacción|valor obsoleto|
|HR4|cambiar el destino marca y recalcula el almacenado al siguiente flush/lectura|valor obsoleto tras el flush|
|HR5|**Caracterización sin predicción:** qué devuelven la lectura de `show_sol_numbers` y de `res.company` directamente, para un usuario ordinario, y su escritura en el destino|no aplica (se registra lo observado)|
|HR6|`salesman_id` vacío da recordset vacío|error o valor|
