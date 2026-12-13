# Procedencia de las 17 propiedades de sale.order

Las columnas de declaración y observación corresponden a datos recuperados. El orden, la regla y la atribución son deducciones. La predicción de valores quedó fijada en [Predicciones.json](Predicciones.json) antes de la carga. La explicación por propiedad se documentó después. Las claves de archivo se resuelven en [Inventario.md](Inventario.md).

## Lectura de la matriz

Cada fila incluye todas las declaraciones directas encontradas para ese campo en orden deducido por C:382–399. El signo ∅ indica argumento omitido. El destino D aporta metadatos por la relación y queda fuera de la composición directa. Los bloques de [Observaciones.json](Observaciones.json) contienen declaraciones, propiedades y origen local para A inicial, B y A final respectivamente.

|Clave|Clase y declaración|Bloques JSON|
|---|---|---|
|N1|sale.SaleOrder, Char, N:64–71|203–332, 646–775, 1089–1218|
|N2 → S2|sale.SaleOrder, Datetime, N:457–463 → sale_stock.SaleOrder, Datetime, S:41–44|333–476, 776–919, 1219–1362|
|N3|sale.SaleOrder, Boolean, N:379|477–638, 920–1081, 1363–1524|
|D|sale.ResCompany, Boolean, A:77–79|declaraciones_destino y destino dentro de N3|

|Campo · atributo|Declarado|Participantes en orden|Regla|Esperado|Observado A y B|Origen atribuido|Evidencia|Límite|
|---|---|---|---|---|---|---|---|---|
|name · string|Order Reference|N1|Conservar argumento|Order Reference|Order Reference|Explícito de sale|N:64–71, F:445–463|Texto base sin traducción de interfaz|
|name · required|True|N1|Conservar argumento|True|True|Explícito de sale|N:64–71, F:522–547|Sin prueba de validación|
|name · readonly|False|N1|Prima la clave presente|False|False|Explícito de sale|N:64–71, F:289–311,445–463|También coincide con el valor de clase|
|name · copy|False|N1|Se respeta la opción explícita|False|False|Explícito de sale|N:64–71, T:529–534|Sin duplicar registros|
|name · index|trigram|N1|Conservar argumento|trigram|trigram|Explícito de sale|N:64–71, F:445–463|Sin inspección del índice SQL|
|name · default|λ|N1|Conservar función invocable|λ|λ idéntica por is|Explícito de sale|N:70, F:522–547, JSON misma_funcion_default|Retorno indeterminado|
|expected_date · string|Expected Date → ∅|N2 → S2|S2 omite la clave|Expected Date|Expected Date|Explícito de sale|N:457–463, S:41–44, F:445–463|Sin historial de asignaciones|
|expected_date · help|H inicial → H final|N2 → S2|La segunda clave sustituye a la primera|H final|H final|Explícito de sale_stock|N:457–463, S:41–44, F:445–463|Orden reconstruido|
|expected_date · compute|_compute_expected_date → ∅|N2 → S2|Conservar nombre|_compute_expected_date|_compute_expected_date|Explícito de sale|N:457–463, S:41–44, F:445–463|Cadena, sin resolver ni invocar método|
|expected_date · store|False → ∅|N2 → S2|get conserva False explícito|False|False|Explícito de sale|N:457–463, F:489|Mismo valor que la alternativa por omisión|
|expected_date · readonly|∅ → ∅|N2 → S2|compute sin inverse ni readonly|True|True|Derivado por el ORM|F:485–493, argumentos N2 y S2|Sin prueba de escritura|
|show_sol_numbers · related|company_id.show_sol_numbers|N3|Conservar ruta|company_id.show_sol_numbers|company_id.show_sol_numbers|Explícito de sale|N:379, F:445–463|Sin leer valores de pedidos|
|show_sol_numbers · related_field|∅|N3, destino D|Resolver ruta desde company_id|res.company.show_sol_numbers|Objeto de ese campo por is|Derivado por resolución|N:73–75, F:642–671, JSON destino_identico|Sin comparación del destino con su propia declaración|
|show_sol_numbers · string|∅, D indica Line Numbers|N3, destino D|Propagar etiqueta omitida|Line Numbers|Line Numbers|Derivado de D, explícito en sale|A:77–79, F:699–704,883–884|Sin traza de transferencia|
|show_sol_numbers · help|∅, D indica H empresa|N3, destino D|Propagar ayuda omitida|H empresa|H empresa|Derivado de D, explícito en sale|A:77–79, F:699–704,883–884|Sin traza de transferencia|
|show_sol_numbers · readonly|∅|N3|Omisión con related|True|True|Derivado por el ORM|N:379, F:476–484|Sin prueba de permisos|
|show_sol_numbers · store|∅|N3|Omisión con related|False|False|Derivado por el ORM|N:379, F:476–481|Sin prueba de persistencia|

## Valores íntegros

- λ corresponde a `odoo.addons.sale.models.sale_order.SaleOrder.<lambda>`, firma `(s)`, N:70. La predicción textual se contrastó con metadatos y con la función de la declaración mediante `is`.
- H inicial — Delivery date you can promise to the customer, computed from the minimum lead time of the order lines.
- H final — Delivery date you can promise to the customer, computed from the minimum lead time of the order lines in case of Service products. In case of shipping, the shipping policy of the order will be taken into account to either use the minimum or maximum lead time of the order lines.
- H empresa — Display line numbers on Sales Orders.

Las 17 propiedades están en el diccionario de cada campo efectivo. Esa ubicación describe el almacenamiento actual. Entre las 17 no se identificó un valor exclusivamente heredado de clase ni una propiedad sin explicación bajo las reglas examinadas. Sí hay valores de clase en los metadatos de [Identidad.md](Identidad.md). Queda indeterminada la historia causal completa, incluidas posibles escrituras posteriores del mismo valor. La atribución combina argumentos, clases, regla y estado final.
