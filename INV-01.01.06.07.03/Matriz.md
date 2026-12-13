# Matriz de condiciones · One2many

Condición → efecto sobre conjuntos (**P** persistido, **D** devuelto por el campo, **V** visible). Todo **[O]** salvo la columna Deducción.

|Condición|P|D|V|Líneas|Deducción|
|---|---|---|---|---|---|
|Dominio del campo (lista/`callable`)|—|filtra|filtra|:91-103, :1001-1028|el dominio también impide enlazar fuera de él (:1073-1085)|
|Dominio como cadena|—|ignorado en servidor|ignorado|:99-101|la cadena solo sirve al cliente|
|`context` del campo|—|mezcla con `active_test=False`|decide `active` en V|:1001-1006, :720-725|`child_ids` devuelve inactivos al leer pero V depende de `active_test`|
|Registro archivado|incluido|incluido (caché)|filtrado salvo `active_test=False`|:591-593, :720-725|—|
|`bypass_search_access=True`|—|—|sin filtro de acceso|:692-720|`order_line` expone todas las líneas aunque el usuario no pueda leer alguna|
|Usuario sin permiso|—|incluido (lectura en sudo)|filtrado|:1014-1019, :692-725|conjunto autorizado ⊂ devuelto|
|Inverso `many2one_reference`|—|dominio adicional `model_field=modelo`|igual|:974-984|—|
|Inverso calculado|—|`_recompute_model` antes de leer|igual|:992-999|—|
|One2many calculado no almacenado|ninguno|desde `compute`|igual|product_product.py:117-124|no hay persistido propio|
|One2many calculado `store=True`|inverso|tras el cálculo, escrito vía inverso|igual|sale_order_line.py:124-130; :1051-1122|—|
|Registro nuevo|—|`NewId`, solo caché|igual|:625-690, :1123-1151|no existe en SQL|
|Cambio del M2O inverso|cambia|caché antigua y nueva actualizadas (según dominio)|—|:423-461|—|
|`LINK`/`UNLINK` sin sudo|—|**retirado (C15)**: models:1385-1399 es `default_get`, no `write`|—|—|—|
|`Command.UNLINK` con inverso `cascade`|borra la fila|—|—|:1059-1063|desvincular puede significar borrar|
