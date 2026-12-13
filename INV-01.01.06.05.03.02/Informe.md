# INV-01.01.06.05.03.02 · Atribución causal de efectos indirectos

**Estado al 12 de diciembre de 2026 · Reconstrucción y diseño, sin ejecución.** [Evidencias](Evidencias_F.json) · [Diseño y predicciones](Diseno.md) · [Inventario](Inventario.md) · [Auditoría abierta](../INV-00.03/Informe.md)

**Se puede identificar la escritura de la línea 136 y acotar el mecanismo del pedido. Aún no se puede atribuir cada escritura exclusivamente a la lectura.** La intervención original fue un cambio de descuento de 0 a 10 %, con precio unitario constante de 100 USD. Después se leyó el subtotal, se sincronizó ese campo y se solicitó commit. Los dos UPDATE adicionales ocurrieron dentro del primer flush del cierre. El momento en que se envía una modificación puede diferir del momento y la operación que la hicieron necesaria.

## 1. Qué se observó en la prueba anterior

El [original](../INV-01.01.06.05.03.01/Observaciones.json) es la fuente primaria. El [recorte](Evidencias_F.json) conserva los tres objetos completos como datos JSON. Las líneas siguientes corresponden al original. Los tiempos son nanosegundos relativos al inicio del caso, no tiempos absolutos ni duraciones de las consultas.

|ID permanente|Hecho observado|Información ausente|
|---|---|---|
|EV-05302-41 · F.41, líneas 4633–4654, 60 777 903 ns|UPDATE 1 en sale_order_line, ID 136. SQL materializado con espacios normalizados. margin=180, price_reduce_taxexcl=90, price_reduce_taxinc=90, write_uid=1 y write_date=2026-12-12T10:58:10.514517. La condición une el ID con el de VALUES.|Valores previos de esas tres columnas, autor de cada asignación, momento de encolado, coste y lectura posterior de esos campos. write_uid no identifica una operación de agente.|
|EV-05302-47 · F.47, líneas 4727–4748, 68 776 124 ns|UPDATE 1 sobre sale_order. Los primeros 180 caracteres muestran amount_total, amount_unpaid y el inicio de la asignación a amount_untaxed.|Resto de columnas, parámetros, importes, predicado, ID, métodos y filas del lote. El pedido 230 es candidato por la preparación. El contador de una fila no identifica cuál.|
|EV-05302-55 · F.55, líneas 4861–4882, 78 947 270 ns|Lector independiente PID 173, READ COMMITTED, solo lectura, snapshot 16596:16596:, xid nulo. Línea 136, cantidad 2, precio 100, descuento 10, subtotal 180, impuesto 0, total 180, estado draft, xmin 16595.|El SELECT solo proyectó el estado del pedido y datos de la línea. No recuperó los tres campos de F.41, los importes de F.47 ni el ID de cabecera. xmin coincide con el XID de F.33 y no discrimina escrituras de esa transacción.|

F.41 y F.47 contienen la misma muestra de seis valores de línea y dos mapas vacíos. El conjunto vigilado solo incluía discount, price_unit, product_uom_qty, price_subtotal, price_tax y price_total. **Ninguna de las seis columnas de negocio visibles en los dos UPDATE estaba en esa muestra.** No se puede concluir que estuvieran limpias antes del cierre. El perfil limitaba _flush y _write_multi a sale.order.line y, entre los métodos empresariales, vigilaba _compute_amount. Para SQL de cabecera guardaba solo una plantilla truncada (experimento.py:42–55,57–82,90–127).

### Secuencia que restringe las explicaciones

- F.3–25 muestra la precarga, el cambio de discount y una llamada a _compute_amount para [136] durante la lectura. F.28 actualizó discount, price_subtotal, price_total y auditoría. F.31 únicamente acredita limpieza en la proyección.
- F.33–34 registró 180 para el escritor y 200 para el lector. F.35 indica que postcommit estaba vacío en ese momento. F.36–37 abre commit y el primer Cursor.flush.
- F.38 es un SELECT que menciona la tabla de líneas. F.39 entra en _flush con IDs vacíos y F.40 entra en _write_multi con [136]. Es compatible con sincronización por modelo. F.41 sucede dentro de ese tramo y F.42–43 registran los retornos. En F.44 otro SELECT menciona la línea y devuelve una fila. No se conserva su expresión de agregación. F.45–46 devuelven cero filas. Los tres SELECT no identifican por sí mismos al llamante.
- F.47 precede al retorno F.48. F.49–50 es otro flush. F.51 registra el retorno del commit de conexión, F.53 el de Cursor.commit y F.55 la consulta independiente. Por orden, un callback posterior a ese commit no explica F.41 ni F.47. La ventana anterior aún admite trabajo ajeno o callbacks previos.

## 2. Reconstrucción estática de los caminos candidatos

Las letras remiten a rutas y SHA-256 del [inventario](Inventario.md). Las dos capturas históricas EV-05302-M y EV-05302-F registran la misma huella del listado de módulos. La primera enumera sale_margin y sale_stock_margin 20.0.1.0 y no incluye pos_sale. Es evidencia indirecta de configuración comparable. No reconstruye el MRO ni la pila efectiva del segundo proceso.

### Origen potencial del trabajo

L:231–248,1079–1089 vincula discount con _compute_amount y las salidas price_subtotal, price_total y price_tax. L:1872–1939 delega write. M:3936–3950 notifica modified(vals). M:6308–6328,6346–6358,6392–6437 permite encolar campos almacenados y alcanzar otros registros mediante relaciones. O:339–344 y L:42–46 vinculan pedido y líneas. Parte del trabajo descendiente podría quedar pendiente desde write, antes de leer el importe. Una asignación protegida usa Field.write directamente (F:1994–2010,2084–2107). No debe darse por supuesto que cada resultado origina una nueva llamada a BaseModel.write.

### F.41 · Tres resultados en una sola fila

|Campo|Ruta candidata|Predicción retrospectiva, no prueba de ejecución|
|---|---|---|
|price_reduce_taxexcl|L:249–254,1091–1096. _compute_price_reduce_taxexcl depende de price_subtotal y product_uom_qty.|180 / 2 = 90. Con cantidad cero la rama devuelve cero.|
|price_reduce_taxinc|L:255–260,1098–1103. _compute_price_reduce_taxinc usa price_total y product_uom_qty.|180 / 2 = 90. Sin impuestos ambos cocientes coinciden y no discriminan la fuente.|
|margin|G:10–21,61–65,111–133. sale_margin añade _compute_margin. Resta purchase_price por _get_product_qty() de _get_subtotal().|Con dos unidades y coste unitario cero resultaría 180. F no midió purchase_price. S:7–36 muestra una extensión de su cálculo en sale_stock_margin. Su participación no está probada.|

**Cómo pudieron agruparse.** E:400–422 y M:6446–6486 procesan cálculos pendientes. M:5834–5913 toma los pares sucios del modelo, incluso si se llegó por un solo campo. M:3997–4037,4068–4081 agrupa por columnas y genera UPDATE, añadiendo auditoría si procede. La coincidencia en una sentencia no implica un único método de cálculo.

**Alternativa discriminante.** H:6–31 declara el margen del pedido dependiente de order_line.margin y amount_untaxed. Para IDs reales usa _read_group con margin:sum. M:2049–2066,2087–2122 construye la agregación. F:1357–1377 puede etiquetar la columna con to_flush y E:550–563 sincroniza las referencias antes del SELECT. Esto podría explicar una escritura de líneas justo antes de F.44. Otra posibilidad es el recorrido general de modelos sucios de flush_all, u otra consulta con metadatos de sincronización. Haría falta observar el llamante inmediato de flush_model, el SQL de la consulta y sus campos to_flush. F.44 por sí solo no permite elegir.

### F.47 · Importes del pedido

O:347–353,722–741 declara _compute_amounts con order_line.price_subtotal, currency_id, company_id y payment_term_id. Reconstruye bases fiscales de líneas con precio, contempla descuento por pronto pago, redondea y asigna amount_untaxed, amount_tax y amount_total. La dependencia declarada del subtotal no significa que el cuerpo se limite a sumar subtotales.

O:413–418,928–953 vincula _compute_amount_unpaid con amount_total, amount_paid, amount_invoiced y transaction_ids.invoice_ids. Deduce pagos y líneas de factura aplicables con suelo cero. Pueden coexistir otros motivos de recálculo. V:62–72 muestra una variante de pos_sale con super y pagos de punto de venta. No hay respaldo para atribuirla al ensayo. Tampoco se sabe si la parte truncada contenía margin, amount_tax u otras columnas.

Q:295–306,554–569 y E:743–752,937–951 explican por qué commit puede ejecutar trabajo antes de confirmar. Los casos D y E anteriores terminaron con rollback tras un flush selectivo. No igualaron el vaciado global de F. Esa diferencia impide adjudicar los UPDATE al acto de confirmar en sí.

## 3. Qué queda justificado

**K21.** La secuencia de F.41 y F.47 se sitúa en sincronización previa al commit. La escritura de la línea está identificada y la de cabecera solo en parte. **K22.** Existen rutas concretas y predicciones numéricas compatibles con las observaciones. Continúan abiertas la causa inicial de cada marca, la causa inmediata del flush, la identificación de la cabecera y la persistencia individual de los valores adicionales. Un nuevo ensayo puede comprobar el mecanismo en una réplica. No puede recuperar los parámetros históricos perdidos.

El [diseño](Diseno.md) distingue la variación de entrada, la lectura que puede adelantar el trabajo, la sincronización que lo materializa y el desenlace. La auditoría permanece abierta. No se inicia otra fase ni se ejecutan los controles.

## 4. Implicaciones para Odoo Graph

|Distinción|Información que convendría conservar|Ejemplo y límite|
|---|---|---|
|Dependencia estructural|Modelo, relación, dirección, claves y revisión de instalación.|order_id enlaza una línea con una cabecera. No identifica la fila de F.47.|
|Dependencia de cálculo|Entradas declaradas, implementación efectiva y condiciones.|El margen depende de subtotal, coste y cantidad. La declaración no fecha su cálculo.|
|Llamada efectiva|Actor, contexto, padre, intento, método, lote y excepciones.|F.40 observó _write_multi para [136]. Falta la pila que lo solicitó.|
|Efecto potencial|Ruta, precondiciones, evidencia y alternativas.|Una consulta de agregación puede exigir flush de margin.|
|Efecto observado|Evento SQL, valores, filas y transacción.|F.41 registra una fila concreta. F.47 solo un recuento e información parcial.|
|Atribución causal respaldada|Cambio controlado, mecanismo, comparación y explicaciones descartadas.|Distinguir quién generó la marca de quién provocó su escritura. Sigue pendiente.|
|Efecto confirmado|Versión vigente, cierre y comprobación independiente por columna.|F.55 confirma el subtotal visible de 180, no el margen ni el saldo.|

El contraste de intervenciones y la separación entre solicitud y efecto son principios metodológicos transferibles. Los identificadores de métodos, mapas de la transacción y rutas de sincronización son específicos de esta distribución. No se presupone que otro ERP comparta esos mecanismos. No se ha definido un esquema de grafo.
