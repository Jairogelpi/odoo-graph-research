# INV-01.01.06.05.04.03 · Validación experimental de funciones inversas y cobertura de restricciones

12 de diciembre de 2026 · EXP-5403 · Odoo Enterprise 20.0+e.20261202

[Protocolo previo](Protocolo.md) · [Matriz](Matriz.md) · [Resultados por prueba](Resultados.csv) · [Inventario y reproducción](Inventario.md)

## 1. Respuesta a la pregunta

**Que se ejecute una restricción no demuestra que haya examinado el último valor asignado.** Al editar solo el anticipo para pedir 50 sobre un pedido de 200, la comprobación de porcentaje leyó 0,25. Al enviar también el porcentaje inicial de 0,10, la comprobación leyó 0,10 y después la inversa asignó 0,25. En la creación normal con importe se observó también la comprobación anterior a la asignación. Los porcentajes resultantes de esos ensayos son válidos.

La diferencia temporal se registra como hallazgo local para revisión de cobertura. **No se observó ningún porcentaje confirmado fuera de [0, 1].** La serie no permite afirmar que todas las combinaciones posibles se rechacen ni que se haya demostrado una vulnerabilidad. Se distingue el valor visto por el validador de la propiedad que el oráculo verificó después.

Con total cero apareció una diferencia de otra naturaleza. En las seis pruebas W16 la lectura inmediata en el escritor devolvió 50, el porcentaje confirmado fue 0 y una nueva transacción calculó un importe de 0. Se conservó la regla aritmética. Se perdió la correspondencia con el importe solicitado.

## 2. Población, controles y procedencia

**Observación.** [Preparacion.json](Preparacion.json) conserva la configuración emitida antes de iniciar la matriz. Versión interna 20.0+e-20261202, Python 3.12.3, PostgreSQL 17.12, 176 módulos y 66 entradas en la MRO de sale.order. El orden, las definiciones y sus huellas se guardaron antes de bifurcar los procesos. El controlador verificó 16 fuentes contra [Fuentes.sha256](Fuentes.sha256). La marca temporal del log de mensajes CONTROL corresponde a su recogida por el controlador. No es un sello independiente del instante de cada evento.

La fuente inv00_lab se leyó mediante pg_dump con transacciones de solo lectura. Se prepararon una compañía de prueba configurada en la copia, un usuario nuevo y pedidos sintéticos, sin modificar fuentes ni la base de origen. Se usó un único servidor temporal aislado sin red exterior y una copia de la plantilla por prueba, con proceso hijo y registro preparado. La compañía 1 ya existía en la copia. Clientes, servicios, líneas, usuario comercial y pedidos del ensayo se crearon allí. Se emplearon usuario ORM 1 y comercial sintético 95, sin sudo inicial para este último, grupos explícitos 1 y 25, sin grupo de sistema. Se comprobó el acceso de escritura del comercial sobre los pedidos.

Pedidos 230 y 231, líneas 136 y 137, testigo 232/138. Dos unidades, precio 100 o 0, USD con redondeo 0,01, descuento cero, sin impuestos, facturas ni transacciones de pago asociadas. Porcentaje inicial 0,10. En la preparación se registraron tracking_disable=True, mail_create_nosubscribe=True y mail_notify_force_send=False. HTTP, cron y workers desactivados. Consulte [experimento.py](experimento.py), líneas 1–126 y 276 en adelante.

**Incidencia.** El primer montaje falló en el callback del bus tras confirmar la preparación. El servidor temporal rechazó la conexión de notificación a su base auxiliar postgres. No llegó a ejecutar brazos. Se conservó Montaje1 y se permitió esa conexión en el loopback del contenedor desechable. Se recreó el laboratorio sin cambiar el cliente ni las predicciones. La serie válida quedó en [Ejecucion.log](Ejecucion.log). Se retiraron los contenedores de ambos montajes.

**Alcance previo.** Se revisó [EXP-5402](Base.md). Se ejecutaron 24 condiciones heredadas, W17 y seis comparaciones de usuario. W12 y C03 quedaron limitados a la evaluación decimal del dominio. No se probaron en el ORM las entradas fuera de rango de esas dos rutas. Las pruebas ordinarias de rechazo W11, W17 y U17 se revirtieron. No se incorporaron resultados anteriores a esta muestra.

## 3. Qué ejecutó esta instalación

|Campo|Propiedades efectivas|Método y procedencia|
|---|---|---|
|A · prepayment_amount|No almacenado, editable, sin precompute ni compute_sudo, orden (10,49), grupo propio.|sale/models/sale_order.py:538–548. Compute e inversa por nombre. Dependencias P y T.|
|P · prepayment_percent|Almacenado, editable, precompute y compute_sudo, sin inversa, orden (0,48).|sale_management/models/sale_order.py:44–48 amplía el cálculo de sale/models/sale_order.py:530–536. Depende de plantilla y compañía.|
|T · amount_total|Almacenado, readonly, compute_sudo, orden (10,72). Comparte cálculo con base e impuesto.|sale/models/sale_order.py:725 y siguientes. Depende de subtotal de línea, divisa, compañía y plazo de pago.|

Rutas de módulos relativas a /opt/odoo/odoo/addons. El primer write resuelto fue spreadsheet_sale_management/models/sale_order.py:49–54 y create correspondió a sale/models/sale_order.py:1456–1471. El método de porcentaje no se reducía al de venta base. No se observó _onchange_prepayment_amount en los perfiles. Las pruebas fueron de servidor, sin interfaz.

En los 93 perfiles detallados hubo 69 invocaciones de la inversa de A dentro de la operación. Todas apuntaron al método de sale:543. Se observaron 84 entradas en _check_prepayment_percent y 21 en cada una de las otras dos restricciones de modelo. Son conteos de llamadas por conjunto de registros, no de filas.

## 4. Reconstrucciones observadas

Referencias a [Observaciones.jsonl](Observaciones.jsonl), líneas físicas desde 1 y eventos n desde 0. Los ejemplos son del primer bloque detallado. [analisis.py](analisis.py) compara los valores y rutas seleccionadas entre los tres bloques. Los números de evento son locales a cada prueba.

### 4.1. Edición ordinaria y edición conjunta

**W02, línea 6.** El write del modelo base n25 entrega A al campo n28. La inversa n39 obtiene T = 200, A = 50 y T = 200 en n40–42. La asignación n43 propone P = 0,25. P no estaba protegido en la entrada a la inversa. Se observan otro write del modelo n52 y Field.write n55. La comprobación n64 lee 0,25 en n65. Al retorno n93 el estado s10 muestra P y write_date pendientes de escritura, A = 50 en caché y tocompute vacío. SQL interior aún daba P = 0,10. Tras el UPDATE n101 dio 0,25. El lector externo siguió en 0,10 y la reversión conservó 0,10. W14, línea 2, confirmó el cambio y el lector nuevo obtuvo A = 50.

**W06, línea 7.** P y A figuraban protegidos. La comprobación n41 leyó P = 0,10 en n42. La inversa n46 asignó 0,25 en n50. El campo recibió la asignación n51. No se registró otro write de modelo para esa asignación ni otra lectura de P por la restricción antes del retorno. W07, línea 46, mantuvo esa secuencia al invertir las claves. W15, línea 43, confirmó el 0,25 válido. Las variantes con comercial autorizado coincidieron en resultados de negocio en los pares previstos.

**Interpretación.** La diferencia concuerda con orm/fields.py:1994–2030, orm/models.py:3873–3911,3955–3987 y orm/environments.py:443–465. La protección es específica de campo y registro. Para revisar una regla importa saber si hubo otra asignación tras su última lectura. Esta observación por sí sola no determina la respuesta de otra entrada.

### 4.2. Creación, preparación y lote

**C01, línea 27.** La petición incluía A y omitía P. Al terminar _prepare_create_values en n31, P = 0,10 estaba en los precomputados. Se insertó el pedido n33. La restricción n46 leyó 0,10 en n47. Al entrar en la inversa n58 se observó _compute_amounts n59. La lectura devolvió T = 200 en n71 y A = 50 en n72. Se asignó P = 0,25 en n74. La consulta interior previa al flush mostró P = 0,10 y T SQL nulo, serializado como «None». Tras sincronizar mostró 0,25 y 200. C04, línea 35, confirmó la nueva fila. C02, línea 19, recibió P explícito y no lo incluyó entre los precomputados.

**C05, línea 31.** La comprobación de porcentaje leyó los dos porcentajes iniciales. La inversa n74 recibió únicamente el pedido 234 de los dos creados. La lectura posterior devolvió 20 y 50. La reversión dejó ausentes ambas filas. Esto diferencia el conjunto calculado del conjunto al que se aplica la inversa.

### 4.3. Caché, igualdad, redondeo y dependencia

W04, línea 38, descartó el importe igual en el filtro de actualización y aun así ejecutó la inversa. El UPDATE solo incluyó auditoría. W05, línea 51, partió sin A en caché y el filtro conservó el ID. Coincidieron importe y porcentaje de negocio. W08, línea 47, pidió 50,004 y la inversa leyó 50,00. W01 y W13, líneas 39 y 23, provocaron nuevo cálculo en la lectura y ninguna inversa de A. La lectura dio 50 al cambiar P y 30 al llevar T a 300 a través de la línea.

**W16, línea 55.** La inversa n39 leyó T = 0 en n40, asignó P = 0 en n41 y no necesitó leer A en esa rama. La comprobación leyó 0 en n63. La lectura n92 devolvió 50. El UPDATE n99 antecedió al retorno de commit de conexión n115. En otra transacción, n118–130 documenta un nuevo cálculo y la lectura de A = 0. El rollback del lector en la fase externa no revierte el commit del escritor.

## 5. Restricciones y oráculo independiente

Se inspeccionaron los tres métodos registrados en sale.order y sus campos. Solo _check_prepayment_percent (sale/models/sale_order.py:1286–1292) declara P. _check_order_line_company_id (1264–1279) comprueba compañía y líneas. _check_warehouse (sale_stock/models/sale_order.py:128–141) se refiere a almacén, estado y líneas. La única restricción CHECK consultada en sale_order condiciona la fecha del pedido al estado. No se encontraron triggers de usuario en esa tabla. Esta inspección no descarta otras reglas de módulos, accesos, tablas relacionadas ni lógica fuera de esos mecanismos.

W11, línea 59, mostró la propuesta 1,25, lectura de 1,25 en n65 y ValidationError en sale_order.py:1290. W17 y U17, líneas 15 y 3, rechazaron el porcentaje fuera de dominio por la vía ordinaria. En los perfiles del comercial la inversa mantuvo su entorno sin sudo y la restricción se ejecutó con sudo. U02, línea 14, n41 y n66 ilustra la diferencia.

El oráculo usa Decimal y redondeo a céntimos sobre P y T externos. Compara 0 ≤ P ≤ 1 y el producto redondeado con A reconstruido en otra transacción de solo lectura. Verifica además la identidad del testigo, restauración o ausencia tras rollback y visibilidad exterior previa y posterior. Las 336 observaciones de filas posteriores, incluidas las repeticiones del testigo, cumplieron ambos criterios. En 24 de 30 operaciones confirmadas coincidió también la solicitud monetaria con A fresco. Las otras seis corresponden al total cero. No hay columna de A que consultar. No se equipara el retorno ORM a confirmación.

## 6. Límites y decisiones para Odoo Graph

Se ejecutaron 186 transacciones principales. Hubo 168 operaciones o controles sin excepción, de los que 30 se confirmaron y 138 se revirtieron. Los 18 rechazos se revirtieron. Los controles sin edición no cuentan como llamadas exitosas a write. Las 294 sentencias de modificación de pedidos y líneas se reconciliaron por backend. Las 147 detalladas coincidieron con el registro del servidor. La [matriz](Matriz.md) separa las hipótesis respaldadas y las inconclusas.

El perfil muestrea funciones seleccionadas, no todas las instrucciones. Captura los valores efectivamente leídos de A, P y T, la selección de restricciones y sus IDs. No conserva todos los valores internos de compañía, producto y almacén. Las instantáneas de estados corresponden al escritor incluso en la fase externa. Para esta última se usan eventos de acceso y cálculo, PID, lectura SQL y reconstrucción del lector. El modo mínimo mantiene muestreos de frontera. No se midió el coste temporal del perfil con una ventana homogénea. Se usó una sola compañía, divisa, instalación, plantilla y configuración de permisos, sin concurrencia de escritores ni prueba de cliente web.

Para Odoo Graph conviene distinguir «se llamó a la regla», «la regla examinó este valor», «hubo una asignación posterior» y «el estado confirmado cumple el invariante». Conservar también solicitud y valor reconstruido permite advertir al usuario cuando una edición no puede conservarse con el total actual. Son requisitos candidatos. No se ha implementado producto ni se ha abierto otra investigación.
