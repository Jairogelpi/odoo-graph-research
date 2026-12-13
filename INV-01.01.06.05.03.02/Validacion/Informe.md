# INV-01.01.06.05.03.02 · Validación experimental

12 de diciembre de 2026 · EXP-5302 · [Protocolo previo](Protocolo.md) · [Corrección](Errata.md) · [Matriz](Matriz.md) · [Inventario y reproducción](Inventario.md)

## 1. Resultado

En estas copias de laboratorio, **cambiar el descuento generó el trabajo pendiente**. Leer el subtotal adelantó el cálculo de la línea. Al sincronizar la transacción, el cálculo del margen del pedido necesitó sumar los márgenes de sus líneas. Esa consulta provocó una escritura de línea antes del SELECT. La cabecera se escribió después, durante el recorrido general de modelos pendientes. Ambas escrituras ocurrieron también con sincronización explícita y posterior rollback. Solo la confirmación hizo visibles los nuevos importes del objetivo al lector independiente.

**Alcance histórico.** K21 localizó F.41 y F.47 dentro del cierre. K22 propuso mecanismos compatibles. La réplica identifica cómo se producen sus equivalentes en condiciones conocidas. Conservamos [F.41, F.47 y F.55](../Evidencias_F.json) con sus lagunas. Ni siquiera la coincidencia del número de línea 136 permite identificar el pedido histórico con el 230 de esta prueba. F.47 conservó una plantilla truncada y F.55 omitió importes adicionales. Sus parámetros y su pila históricos siguen desconocidos.

## 2. Método y validez del contraste

La [preparación](Preparacion.json) registra Odoo Enterprise 20.0+e-20261202, Python 3.12.3, 176 módulos con versiones, MRO de línea y cabecera, campos almacenados y dependencias, orden y datos iniciales. PostgreSQL 17.12. Usuario ORM 1, compañía 1, seguimiento desactivado, USD con redondeo 0,01. Cuatro pedidos en borrador, cada uno con su propio cliente y servicio, dos unidades a 100, sin transacciones de pago ni líneas de factura vinculadas. Pares línea/pedido 136/230 normal, 137/231 testigo, 138/232 con coste 20 y 139/233 con impuesto excluido del 10 %. Las variantes tienen controles propios. Comparten plantilla y difieren también en identificadores, por lo que se contrasta el cambio dentro de cada par antes de comparar variantes.

Se preparó la plantilla antes de intervenir y se copió para cada prueba. Un hijo nuevo heredó un registro ya preparado, sin conexiones abiertas. Se cotejaron ambas filas con el estado inicial y se exigieron colas vacías tras precargar seis campos. El escritor usó REPEATABLE READ. Cada comprobación externa abrió una sesión de solo lectura READ COMMITTED. Véase [experimento.py](experimento.py), líneas 5–60, 61–112, 195–240 y 241 en adelante. La preparación se emitió antes de las pruebas, pero el controlador guardó la salida al finalizar. No existe un sello temporal independiente para ese JSON.

Se analizaron 20 condiciones × 2 modos × 3 bloques, con seis segundos escritores adicionales. La primera serie perdió la salida del cliente por un error de recuento en mi validación. El [registro](Ejecucion.log) conserva ambos intentos. El análisis usa exclusivamente la repetición íntegra del segundo, sin seleccionar ensayos ni sumar réplicas del primero.

## 3. Cadena observada en el brazo 03

Referencia directa a [Observaciones.jsonl](Observaciones.jsonl), filas físicas 27, 64 y 87, numeradas desde 1. Los eventos n y estados s empiezan en 0. Se detalla la fila 27. Las rutas de código son relativas a /opt/odoo/odoo. Las pilas distinguen la línea de llamada del inicio del método. Las [huellas previas](../Inventario.md) identifican las fuentes estudiadas en la reconstrucción.

|Operación y eventos|Observación directa|Qué permite distinguir|
|---|---|---|
|W · 2–39|Field.write #14 recibe 10. En modified #28–31, s4→s5, tocompute pasa de 0 a 13 pares. field_dirty conserva discount y write_date de 136.|El trabajo aparece antes de leer el subtotal. La primera llamada a modified #12–13 no produjo esa transición.|
|R · 40–73|sale/models/sale_order_line.py:1079, _compute_amount #49. Se retiran tres pendientes. Las asignaciones #54, 60 y 66 son 180, 180 y 0. Retorno 180.|Subtotal y total cambian. price_tax se asigna a cero y sigue en cero. En s10 solo hay cuatro marcas sucias, incluidas las dos anteriores.|
|S · 74–87|flush_recordset pide price_subtotal. orm/models.py:5866 → mail/models/models.py:35 bajo addons → orm/models.py:5913 y 4071 → orm/environments.py:563 → sql_db.py:441. UPDATE #82 afecta a 136.|Escribe descuento, subtotal, total y auditoría. En s11 quedan diez pendientes y cero marcas sucias. El escritor lee subtotal 180, margen 200 y pedido 200. El lector aún lee 200 en los tres.|
|C · 89–166|commit #90 → flush #91–92 → flush_all #93. Métodos de línea en addons/sale/models/sale_order_line.py:1091 y 1098 y addons/sale_margin/models/sale_order_line.py:61. Llamadas #100, 116 y 144.|Se asignan reducido sin impuesto 90, margen 180 y reducido con impuesto 90. Todavía no se han enviado en el segundo UPDATE.|
|Cabecera · 166–207|addons/sale/models/sale_order.py:725, _compute_amounts. La consulta #167 solicita order_id, sequence y date_order. #168 y 170 sincronizan esos campos sin UPDATE. #173, 179 y 183 asignan base 180, impuesto 0 y total 180.|Una solicitud de sincronización puede terminar sin escritura. amount_tax conserva su valor.|
|Margen · 208–224|addons/sale_margin/models/sale_order.py:25 → addons/sale_account_accountant/models/sale_order_line.py:18 → addons/account_accountant/models/analytic_mixin.py:21 → orm/models.py:2066 → orm/environments.py:562 → orm/models.py:5845. La agregación margin:sum genera to_flush #211 con order_id repetido y margin. #212 pide ambos. #219 escribe una fila antes de SELECT SUM(margin) para 230 en #224.|En s25 hay cinco marcas y queda pendiente amount_unpaid. En s26 solo siguen sucias base y total de cabecera. La consulta exigió margen y arrastró ambos precios reducidos. El UPDATE tiene su propio execute_query #218 con to_flush vacío.|
|Saldo · 227–279|#227 asigna margen 180 y #233 porcentaje 1, ya igual. _compute_amount_unpaid #252 en addons/sale/models/sale_order.py:935 llama a _compute_amount_paid #261, línea 927. #273 asigna 180.|En s29 ya no hay pendientes y quedan cuatro marcas de cabecera.|
|Cabecera y cierre · 286–368|orm/environments.py:420 en flush_all llama a flush_model sin lista restrictiva #286. UPDATE #347 de 230. Segunda pasada #357–359 sin otro UPDATE. Retorno de conexión #365, retorno ORM #367, fin #368.|En s30 ya se han retirado las marcas. El éxito SQL por sí solo precede al cierre. La sesión nueva verifica 180 en subtotal, margen, base, total y saldo, 90 en ambos reducidos y testigo intacto.|

En s5 los siete campos de 136 son price_subtotal, price_total, price_tax, price_reduce_taxexcl, price_reduce_taxinc, margin y margin_percent. Los seis de 230 son amount_untaxed, amount_tax, amount_total, margin, margin_percent y amount_unpaid. Esta lista de trabajo no equivale a las columnas escritas. Los tres UPDATE incluyen write_date y write_uid. [Servidor.json](Servidor.json) conserva las sentencias completas de ventas y el evento SQL detallado conserva plantilla, parámetros, sentencia expandida, estado y filas. La asignación, el cambio de valor, la extracción de marcas, el SQL y el valor confirmado son evidencias distintas.

## 4. Inferencia y límites

Los brazos 04 y 05 reproducen la cadena antes del desenlace. En 12, anticipar solo la sincronización de margin separa su escritura de la de los precios y desaparece el UPDATE bajo la agregación. En 10, una sola sentencia alcanza dos pedidos con orígenes diferentes. Estos contrastes discriminan las rutas con más precisión que el orden temporal. La [matriz](Matriz.md) delimita las siete decisiones.

El perfil temporal de Python cubre funciones seleccionadas del hilo principal y pilas de Odoo, con estados muestreados, no cada instrucción o mutación intermedia. No proporciona un árbol completo de excepciones, callbacks, savepoints y cambios de contexto. La ausencia de eventos de callback no acredita su ausencia. En X los mapas pertenecen al cursor principal. Se identifica al segundo por fase, PID, SQL, lectura propia y barrera externa. No se provocó una carrera. La modalidad mínima conserva muestreo de frontera y registro del servidor. No hay observador totalmente ausente.

Una configuración, pedidos simples, un usuario privilegiado y tres repeticiones de consistencia limitan la inferencia. No se verificó equivalencia histórica integral de fecha, cambios de divisa, huellas de cada marco, permisos o contexto fiscal. Tampoco se ensayaron otros módulos, pagos parciales, arranque en frío o fallos de conexión. El rollback se refiere a estas filas de PostgreSQL. No acredita reversión de efectos externos.

## 5. Implicaciones para Odoo Graph

- **REQ-CAU-01.** Al explicar un cambio, distinguir quién creó el pendiente, qué método calculó, quién solicitó sincronización y qué conjunto acabó escribiéndose. La coincidencia en un lote no basta para atribuir un origen común.
- **REQ-CAU-02.** Mostrar por campo y fila el valor anterior, asignado, visible al escritor y confirmado externamente. Identificar las sesiones y mantener desconocidos los datos históricos ausentes.
- **REQ-CAU-03.** Conservar controles, evidencia contraria y coste de observación. La misma cifra puede proceder de cálculos distintos. Coste e impuesto separan aquí explicaciones que coincidían en el caso base.

Se cierra la validación local de esta pregunta. No se ha implementado producto ni iniciado otro estudio.
