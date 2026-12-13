# Matriz de efectos observados

[Informe](Informe.md) · [Datos originales](Observaciones.json)

Los valores están en USD. Cada referencia combina letra de caso y número local de evento n. T representa los tres campos price_subtotal, price_tax y price_total. D representa discount. P representa el par price_subtotal y price_total. Las colas se limitan a esos cuatro campos más price_unit y product_uom_qty. Todas las marcas indicadas corresponden al ID 136.

|Operación|Eventos del experimento|Importe de caché|tocompute|field_dirty|SQL observado y estado|
|---|---|---:|---|---|---|
|Precarga completada|A–F.3|200|Vacío|Vacío|El lector inicial y el escritor ya ven 200.|
|Lectura disponible|A.4–5|200|Vacío|Vacío|Sin SQL perfilado durante leer.|
|Cambiar descuento a 10|B–F.5–9|200|T|D|Escritura ORM de entrada. No aparece UPDATE de línea en write_10.|
|Entrar en _compute_amount|B–F.10|200|Vacío|D|Los pendientes ya desaparecieron antes del cuerpo.|
|Asignar las salidas|B–F.13–23|180|Vacío|D + P al salir|Field.write para los tres. _update_cache solo para subtotal y total entre esas asignaciones.|
|Deshacer el descuento por ORM|C.30|180|T|D + P|Coexisten valor anterior, cálculo pendiente y actualización pendiente.|
|Segunda lectura|C.31–44|200|Vacío|D + P|Sin UPDATE intermedio. El precio unitario y la cantidad siguen en 100 y 2.|
|Entrada a _flush|D–F.26|180|Vacío|D + P|Se solicitó solo el subtotal.|
|Entrada a _write_multi|D–F.27|180|Vacío|Vacío|La marca ya se ha retirado antes del evento SQL.|
|Retorno del UPDATE y final del flush|D–F.28–31|180|Vacío|Vacío|UPDATE 1 sobre la línea 136. Se incluyeron descuento, subtotal, total, write_uid y write_date.|
|Consulta interior y exterior|D–F.32–34|180|Vacío en muestra previa|Vacío en muestra previa|La consulta propia devolvió 180. La externa devolvió 200.|
|Rollback sin sincronización solicitada|B.28–32, C.47–51|Ausente tras cierre|Vacío|Vacío|Observación posterior de 200.|
|Rollback tras sincronizar|D–E.37–41|Ausente tras cierre|Vacío|Vacío|El lector posterior conserva 200.|
|Sincronización anterior a commit|F.36–50|180|Vacío para los campos muestreados|Vacío para los campos muestreados|F.41 actualiza margin, price_reduce_taxexcl y price_reduce_taxinc además de auditoría. F.47 actualiza sale_order. Cada sentencia informa UPDATE 1.|
|Confirmación|F.51–55|180 al retornar la conexión, ausente después|Vacío|Vacío|El lector nuevo ve 180. No se registró postcommit.run.|

## Comparación de filas independientes

El pedido permaneció en borrador. El impuesto fue 0 y el total coincidió con el subtotal. El escritor usó el backend 157 y REPEATABLE READ. Los lectores usaron conexiones nuevas, READ COMMITTED y solo lectura. El formato de cada celda es PID / subtotal / xmin.

|Caso|Tras flush, escritor n=33|Lector antes del cierre n=34|Lector posterior n=41 o 55|
|---|---|---|---|
|D|157 / 180 / 16593|166 / 200 / 16592|167 / 200 / 16592|
|E|157 / 180 / 16594|169 / 200 / 16592|170 / 200 / 16592|
|F|157 / 180 / 16595|172 / 200 / 16592|173 / 180 / 16595|

La instantánea externa de F antes del cierre fue `16595:16595:` y después `16596:16596:`. La identificación de la fila se apoya en el ID, la sentencia, el estado del controlador, la versión y los valores devueltos. xmin identifica aquí la versión escrita por una transacción. No distingue las dos sentencias de F sobre la línea. La plantilla de F.47 se conserva truncada, sin parámetros. No se atribuye ese UPDATE a un ID concreto basándose solo en su contador.
