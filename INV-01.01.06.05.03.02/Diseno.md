# Diseño experimental previo · INV-01.01.06.05.03.02

[Reconstrucción](Informe.md) · [Inventario](Inventario.md)

**Versión 1, solo propuesta.** Estas predicciones se fijan después de conocer la corrida histórica F y antes de cualquier nuevo ensayo. F sirve para formular hipótesis, no como réplica independiente. Se propone congelar esta versión con su huella. Toda corrección posterior deberá conservar la original y explicar sus efectos.

## 1. Preguntas y unidades de comparación

La unidad primaria es una operación sobre una línea y su pedido en una transacción. Se distinguirán cinco resultados por campo y registro. ¿Se encoló un cálculo? ¿Se invocó una implementación? ¿Se marcó un cambio? ¿Una sentencia afectó a la fila? ¿Se verificó su valor después del cierre? Medir cada uno por separado permite que dos caminos con idéntico importe tengan explicaciones distintas.

**Resultado principal.** Identificar el equivalente de F.41 y de F.47 por modelo, clave sintética y columnas, incluso si el ORM reparte o combina sentencias de otra manera. Los números de evento, las horas, PID e IDs de base no son criterios de igualdad entre copias.

## 2. Estado inicial y seguridad propuestos

- Reutilizar el aislamiento de [la fase anterior](../INV-01.01.06.05.03.01/Seguridad.md). Solo laboratorio, código montado en lectura, red sin salida, sin servidores Odoo, cron, workers, correo o integraciones reales. Sin instalar ni actualizar módulos. Excluir credenciales de producción. Descartar cada copia al terminar. Detener ante fallo de aislamiento.
- Crear en una base temporal de preparación un cliente, servicio, pedido en borrador y línea sintéticos. Dos unidades a 100 USD, redondeo 0,01, descuento cero, impuestos vacíos, sin facturas ni pagos, coste unitario verificado en cero. Preparar además un segundo pedido independiente de control. Confirmar la preparación, cerrar conexiones y conservar una plantilla local desechable sin actividad. Cada réplica recibe una copia nueva de esa plantilla, un proceso nuevo y un cursor nuevo. Nunca encadenar la salida confirmada de una prueba como entrada a otra.
- Verificar por SQL independiente las dos claves y su relación, estado, impuestos, cantidades, costes, monedas, entradas, tres resultados principales, tres columnas de F.41, totales de cabecera, saldos y márgenes. Registrar las versiones iniciales. Esperados para la línea objetivo 200 de subtotal, total y margen, ambos reducidos 100. Para cabecera sin pagos ni facturas, base, total y saldo 200. Si difieren, detener esa comparación y documentar la desviación sin ajustar la predicción.
- Igualar versión, huellas, módulos y revisiones efectivas, compañía, usuario ORM 1 y su, contexto de seguimiento de la prueba original, fecha y tipos de cambio relevantes, aislamiento y secuencia de precarga. No extrapolar permisos. Precargar exactamente los seis campos anteriores en todos los brazos normales. Observar los demás mediante mapas internos o SQL sin leer descriptores adicionales. Un valor ausente difiere de cero.
- Separar preparación, precarga y ventana causal. Tras abrir el registro y tras precargar, comprobar todas las colas por modelo y los pares relevantes de ambas entidades. Si hay trabajo anterior no previsto, clasificar la réplica como no comparable. No limpiar manualmente mapas ni introducir flush correctivos. El control de trabajo previo es la excepción deliberada.

## 3. Intervenciones y predicciones

Un bloque contiene todos los brazos. Propuesta de tres bloques independientes con orden alternado y semilla de orden 5302 registrada antes de medir. Ejecutar dos modalidades por brazo, instrumentación mínima y detallada, en copias distintas. Repeticiones de consistencia, sin pretensión de potencia estadística.

W cambia únicamente discount de 0 a 10 por ORM. R lee price_subtotal. S solicita flush_recordset solo de price_subtotal. G solicita Cursor.flush, incluyendo hooks previos. B revierte y C confirma. Cada punto de sincronización explícito lleva muestra anterior y posterior. Tras S y G obtener la fila del escritor por SQL y otra desde conexión nueva de solo lectura. Tras B o C verificar ambas entidades con otra conexión nueva.

|Experimento|Secuencia desde la base común|Predicción previa y contraste decisivo|
|---|---|---|
|EXP-5302-00|G, B|Sin intervención ni lectura objetivo. No esperamos UPDATE de los pares objetivo. Identifica actividad basal del cierre.|
|EXP-5302-01|R, S, G, B|Precarga sola más lectura disponible. Se espera 200 y ausencia de cambios del grupo. Frente a 00 incluye S.|
|EXP-5302-02|W, R, S, B|R devuelve 180, S reproduce el primer UPDATE. Antes de B, escritor 180 y lector 200. Se esperan derivados pendientes o aún no sincronizados. Tras B vuelve 200.|
|EXP-5302-03|W, R, S, C|Réplica de F. Esperamos ambos conjuntos de columnas durante el cierre, versión final de línea 180, margen 180, reducidos 90, total y saldo del pedido 180.|
|EXP-5302-04|W, R, S, G, B|Se esperan derivados de línea y cabecera antes de B, visibles solo al escritor. Tras B ambos vuelven a la referencia. Frente a 02 aísla G.|
|EXP-5302-05|W, R, S, G, C|Igual que 04 hasta el cierre. Tras C esperamos persistencia independiente de ambas filas. Frente a 03 distingue adelantar G de confirmar.|
|EXP-5302-06|W, S, G, B|Omitir R. S puede activar el cálculo pendiente. Si reproduce los resultados de 04, la lectura explícita no es necesaria para el efecto final.|
|EXP-5302-07|W, R, G, B|Omitir S. Frente a 04 se espera igual resultado interno con posible agrupación SQL distinta.|
|EXP-5302-08|W, G, B|Sin R ni S. Frente a 00 cambia únicamente W. Esperamos que G baste para materializar sus derivados.|
|EXP-5302-09|Escribir descuento 0, R, S, G, B|Mismo valor inicial. Pueden aparecer auditoría, invalidaciones o cálculos. No se predice diferencia económica neta. Separar asignación de cambio de valor.|
|EXP-5302-10|Modificar antes el descuento de la línea testigo al 5 %, después W, R, S, G, B|Deben distinguirse ambos orígenes incluso con lotes compartidos. Testigo esperado 190 y objetivo 180. Una sola sentencia puede atender a las dos operaciones.|
|EXP-5302-11|Solo cambio previo del testigo al 5 %, R, S, G, B|Control de 10. Esperamos 190 en el testigo y 200 en el objetivo. Un efecto del testigo no se adjudicará a W.|
|EXP-5302-12|W, R, S, flush_model de margin de línea, G, B|Se espera adelantar el margen de línea si estaba pendiente. Registrar si adelanta también los reducidos. Una consulta posterior podría encontrar la línea ya sincronizada.|

**Variantes de mecanismo.** EXP-5302-13 replica 04 con coste unitario 20 en una plantilla separada y su control 01 con idéntico coste. Se esperan margen inicial 160 y final 140 con reducidos 90. EXP-5302-14 replica 04 y 01 con impuesto sintético simple excluido del 10 %, sin redondeo adicional, sin descuento por pronto pago ni sustitución fiscal. Se esperan base inicial 200, total 220, luego base 180, impuesto 18, total 198, reducidos 90 y 99, saldo 198. Validar la configuración antes de admitir estas variantes. Las plantillas alteradas sirven para discriminar fórmulas, no para agregar réplicas a la referencia.

**Control de coexistencia.** EXP-5302-15 repite 04 con un segundo escritor aislado sobre el pedido testigo, sin filas empresariales compartidas deliberadamente. Fijar una barrera después de la precarga principal y antes de W. La segunda sesión aplica 5 %, sincroniza y confirma antes de liberar W. Esperamos testigo 190 visible al lector nuevo, objetivo 200 después de B. No exigir que la instantánea REPEATABLE READ inicial vea ese commit. Atribuir por PID, XID, clave y operación. Si hay conflicto o reintento, preservar ambos intentos y excluir la pareja de la comparación simple.

## 4. Prueba de hipótesis y refutaciones

|ID|Hipótesis|Evidencia necesaria|Resultado adverso|
|---|---|---|---|
|HIP-5302-01|W origina los cambios económicos adicionales en la configuración base.|04 frente a 01, 08 frente a 00 y 10 frente a 11. Registrar altas o asignaciones por cada par objetivo después de W y antes del SQL.|El mismo efecto aparece sin W en pares inicialmente limpios o falta sistemáticamente con W equivalente. Revisar otra causa.|
|HIP-5302-02|R puede adelantar el cálculo principal pero no es necesaria para esos cambios.|04/06 y 07/08 con momento de primera llamada y resultados antes de B.|Solo con R aparecen los cambios pese al mismo G. Si cambia solo el momento, distinguirlo de cambiar el estado final.|
|HIP-5302-03|La sincronización global previa basta sin confirmar.|04 y 05 coinciden hasta G. Comparar 02 y 03 con ambos.|Los cambios solo aparecen después de G dentro del cierre. Identificar callbacks u otros pasos exclusivos antes de concluir.|
|HIP-5302-04|La ruta de agregación de margen provoca la sincronización inmediata de F.41 en la réplica.|Pila completa desde margen de cabecera hasta _read_group, consulta margin:sum, to_flush, flush_model y UPDATE de línea en 03 o 04. Contrastar 12.|Una pila completa muestra otro llamante del UPDATE. La falta de pila no refuta la hipótesis, la deja inconclusa.|
|HIP-5302-05|El equivalente de F.47 actualiza la cabecera vinculada por los métodos previstos.|ID de cabecera, vínculo order_id, _compute_amounts y _compute_amount_unpaid efectivos, asignaciones y UPDATE con verificación interior y exterior.|Otra cabecera, otro método o valores incompatibles. Separar resultados por columna.|
|HIP-5302-06|Las fórmulas candidatas separan coste e impuesto.|Pares de 13 y 14 con costes, impuestos, implementaciones y resultados previstos.|Una fórmula falla con precondiciones verificadas. Comprobar extensiones y redondeos antes de extrapolar.|
|HIP-5302-07|La instrumentación no altera los efectos medidos.|Comparación por parejas de los dos modos dentro de cada bloque.|Cambian valores, disparos observables comunes, conjuntos de columnas, transacciones o cierres. Medir aparte el coste temporal.|

Aceptar una atribución local solo si la cadena por campo y fila es completa en el modo detallado, las tres repeticiones comparables coinciden y los controles discriminan la alternativa. Si se demuestra la fila y el efecto pero falta el camino, informar «efecto observado, causa inconclusa». Si no se preserva el estado inicial, hay eventos perdidos, el método cambia entre brazos o el observador altera el desenlace, declarar inconclusa la comparación. Registrar discrepancias sin suprimir casos. No exigir números de evento ni orden fijo entre acciones independientes.

## 5. Qué habría que observar

**Modalidad mínima.** Sin perfil Python ni lectura adicional de campos ORM. Conservar solo comandos de intervención, respuestas previstas, contrastes SQL explícitos en los mismos puntos, desenlace y registro de sentencias del servidor temporal limitado al ensayo sintético, con filtrado inmediato. No almacenar sentencias con datos ajenos. El control de servidor se mantendría igual en las dos modalidades. Para comprobar si las propias consultas de contraste adelantan efectos, repetir 03 y 04 sin consultas intermedias en una copia adicional por bloque. Comparar actividad SQL y estado posterior.

**Modalidad detallada.** Instrumentación efímera en memoria para estas operaciones, sin editar fuentes. Delimitar la ventana antes de la intervención y cerrarla solo después de callbacks y verificación. Capturar llamadas, retornos y excepciones con contador secuencial, profundidad, padre, intento y tiempo monotónico. Distinguir altas en cola de asignaciones y de extracción para SQL. Observar también el acceso directo a tocompute en modified, no solo add_to_compute.

- Registrar operación raíz, iniciador inmediato, fase, proceso, hilo, cursor, PID, aislamiento, instantánea, XID si ya existe y frontera de savepoint. Evitar asignar XID solo para identificar una lectura.
- Usar alias sintéticos de usuario y compañía, su, idioma, moneda, opciones de precarga y contexto permitido. Registrar cambios de entorno. No volcar contextos completos, credenciales, correos, direcciones ni contenido ajeno.
- Identificar modelo, MRO efectivo, método, módulo, archivo, huella y línea, conjunto real de registros, delegaciones a super y llamadas anidadas. Incluir ambos modelos, métodos de margen, costes, precios reducidos, importes, saldo, consultas agrupadas y callbacks. Distinguir definición disponible de método alcanzado.
- Muestrear field_data, tocompute y field_dirty antes y después de cada operación, de modified, del cálculo, de la extracción de marcas y del cierre. Usar mapas sin descriptores y distinguir ausencia de cero. Para otros modelos, solo conteos y claves seudonimizadas necesarias para detectar trabajo ajeno.
- Correlacionar cada ejecución SQL con llamante, modelo, columnas, metadatos de flush, IDs y parámetros sintéticos autorizados, código de estado, filas y error. Conservar condiciones de identificación de la fila sin truncar. Ante lotes, verificar cada fila. No añadir RETURNING ni cambiar el SQL medido. Un rowcount global no resuelve la identidad.
- Separar el retorno de la conexión, callbacks, retorno ORM y lectura independiente posterior. Verificar los tres campos de F.41, todos los importes de F.47 y cualquier otra columna empresarial actualizada, además del pedido testigo. Abrir una conexión READ COMMITTED de solo lectura nueva en cada observación externa. Conservar el vínculo de la línea con el pedido y las versiones de ambas filas.

**Límite.** El perfil introduce coste y puede alterar tiempos. Ningún control valida efectos fuera de su cobertura. El prototipo de observación no se implementa en esta entrega. Las conclusiones futuras se restringirían a la réplica, no a hechos históricos ausentes de F.
