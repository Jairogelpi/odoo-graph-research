# INV-01.01.06.05.03.01 — Validación experimental transaccional

**El escritor leyó 180 USD mientras otra conexión todavía veía 200 USD.** Ambas consultas se hicieron después de un UPDATE que afectó a una fila. Tras revertir la transacción, una nueva conexión vio 200 USD. Tras confirmar otra transacción comparable, una nueva conexión vio 180 USD. La diferencia entre memoria, actualización pendiente, SQL y confirmación se observó sobre la misma línea sintética.

Las [seis hipótesis](Hipotesis.md) quedaron confirmadas en esta muestra. Se empleó Odoo Enterprise 20.0+e.20261202, Python 3.12.3 y PostgreSQL 17.12. Los códigos como F.28 indican la letra de caso y el número n dentro de [Observaciones.json](Observaciones.json). Las referencias de código se resuelven en el [inventario](Inventario.md).

## 1. Preparación separada de la medición

Se fijaron los seis escenarios en [Predicciones.json](Predicciones.json). Su SHA-256 fue `be6f7413d89073148f8f099e73207765ff52379b36b80f833b5546f08754ba09`. El controlador comprobó y registró esa huella antes de crear la copia. No se corrigió el archivo tras medir.

En una copia aislada de inv00_lab se crearon el cliente 209, servicio 2, pedido 230 y línea 136. Todos eran sintéticos. Se usaron dos unidades a 100 USD, descuento inicial 0 %, moneda USD con redondeo 0,01, modo tax_excluded y ningún impuesto en la línea. La transacción de preparación se confirmó al salir normalmente del contexto de cursor (Q:331–337). Un lector independiente verificó subtotal 200, impuesto 0, total 200 y estado draft, con xmin 16592. Confirmar esta transacción dejó el pedido en borrador.

**Configuración efectiva observada** en preparacion.configuracion y preparacion.grupo. Los tres campos pertenecían al grupo de _compute_amount, con store, readonly, precompute y compute_sudo verdaderos, módulos [sale] y dependencias de contexto vacías.

|Campo|Tipo Odoo|Columna|Inicial|Con descuento del 10 %|
|---|---|---|---:|---:|
|price_subtotal|monetary|numeric|200|180|
|price_tax|float|float8|0|0|
|price_total|monetary|numeric|200|180|

## 2. Intervención y comparabilidad

Se usó un cursor Odoo nuevo por escenario. La conexión física del escritor se reutilizó con backend 157 y aislamiento REPEATABLE READ. Los seis controles externos iniciales observaron la misma versión xmin 16592. Se precargaron seis campos, se verificó la fila mediante SQL y se comprobó la ausencia de marcas y pendientes de esos campos antes de iniciar el perfil. La prueba A se refiere a una lectura caliente.

La única modificación empresarial solicitada durante B–F fue escribir discount=10 mediante line.write y, en C, devolverlo a 0. Las salidas se obtuvieron leyendo price_subtotal. No se escribieron directamente resultados, cachés ni colas. En D–F se solicitó line.flush_recordset(['price_subtotal']). A–E terminaron con rollback. F se dejó para el final y terminó con commit. D y E repiten el mismo procedimiento para separar la evidencia anterior al cierre de la comprobación de la reversión. No son pruebas en instalaciones diferentes.

## 3. Resultados observados

|Caso|Intervención y resultado|Evidencia principal|
|---|---|---|
|A|Lectura disponible de 200 sin llamada a _compute_amount ni SQL durante leer.|A.3–5|
|B|Tras write solo discount estaba sucio y los tres resultados pendientes. La lectura ejecutó el cálculo para [136]. Subtotal y total pasaron a 180 y quedaron sucios. El impuesto siguió en cero.|B.5–25|
|C|La segunda escritura volvió al 0 %. La segunda lectura devolvió 200. Las marcas de descuento, subtotal y total permanecieron sin UPDATE intermedio registrado.|C.25,30–44|
|D|Se sincronizó la línea. UPDATE 1. El escritor vio 180 y el lector independiente 200 antes del cierre.|D.26–34|
|E|Tras la misma divergencia, rollback. Otro lector observó 200 y la versión inicial 16592.|E.28,33–41|
|F|Tras commit, un nuevo lector observó descuento 10, subtotal y total 180, impuesto 0 y xmin 16595, coincidente con el XID del escritor.|F.28,33–55|

### Un resultado adicional del cierre

En D, E y F las marcas observadas ya estaban vacías al entrar en _write_multi, antes de registrar el UPDATE de la línea. La sentencia incluyó descuento, subtotal, total y campos de auditoría. El impuesto no formó parte de esa actualización. La [matriz de efectos](Efectos.md) documenta cada etapa.

**En F se registraron otros dos UPDATE antes de la confirmación.** En F.41 se actualizaron margin, price_reduce_taxexcl y price_reduce_taxinc de la línea 136, con valores 180, 90 y 90. F.47 registró una actualización de sale_order con una fila afectada. La plantilla parcial permite identificar columnas de importes, sin identificar por sí sola el pedido afectado. Ambas se produjeron durante el flush del cierre. No se observaron llamadas adicionales a _compute_amount durante ese tramo. La proyección de seis campos no abarca todo el trabajo de la transacción.

F.35 indicó que no había callbacks postcommit encolados al inicio del cierre. F.51 es el retorno del commit de la conexión, F.53 el retorno de Cursor.commit y F.55 la verificación independiente. No se registró ejecución de postcommit.run. No se ensayó un callback fallido. En los rollback también se distinguió el retorno de conexión del posterior vaciado de estructuras del ORM.

## 4. Cómo se obtuvo la evidencia

**Eventos.** El perfil temporal sys.setprofile se instaló solo en el proceso y el hilo experimentales. Capturó llamadas y retornos de _compute_amount, Field.write, _update_cache, _flush, _write_multi y operaciones del cursor seleccionadas. La entrada identificó la implementación de sale en L:1079–1089 y el conjunto [136]. Para los límites de conexión se recogió c_return. El perfil se retiró al terminar cada escenario. Un retorno de Python aislado no bastaría para probar éxito.

**Muestras.** Los bloques valores, pendientes y sucios leen directamente field_data, tocompute y field_dirty mediante get sin invocar el descriptor del importe. El marcador ausente identifica la falta de entrada. Son fotografías en puntos seleccionados, no un registro de cada mutación. El momento ns es relativo al inicio de cada caso. La instrumentación añade trabajo y latencia. No se usó para medir rendimiento.

**SQL.** Al retorno de Cursor.execute se recogieron el estado y rowcount del cursor subyacente. Para UPDATE de sale_order_line se conservó el SQL materializado, para otras escrituras una plantilla acotada y para SELECT un resumen. La evidencia de la fila reúne la sentencia, UPDATE 1, ID, valores y xmin. El perfil no cubre vías ajenas al cursor instrumentado. Los contadores de PostgreSQL no se usaron para atribuir un efecto.

**Visibilidad.** La consulta de contraste del escritor empleó directamente el cursor, sin Environment.execute_query. Cada lectura externa abrió y cerró una nueva conexión psycopg2, de solo lectura y READ COMMITTED, y obtuvo importes, estado, PID, instantánea, XID si existía y xmin en una sola sentencia. Los lectores anteriores al cierre no mantuvieron instantáneas para las comprobaciones posteriores. El SQL de observación produce lecturas y establece instantáneas. La precarga y la consulta inicial pueden influir en el entorno. Se separaron de la ventana perfilada. No se invocaron flush ni cálculos desde el muestreo de mapas.

## 5. Interpretación y límites de atribución

**Deducción apoyada por el código.** En B.9 el cálculo seguía pendiente tras cambiar la entrada. B.10–23 sitúa las asignaciones dentro del método activado al leer. El descuento ya estaba marcado antes del método. En C, la comparación de F:1750–1760 se hace con la versión inmediatamente disponible, que era 180. La vuelta a 200 es otro cambio respecto a esa versión. La extracción temprana de M:5868–5877 explica las colas vacías antes del SQL. La ruta de Q:554–569 explica la separación entre sincronización de cierre y confirmación.

**Atribución para un futuro agente.** Conviene enlazar petición, actor, transacción, operación anidada, intento, campo, ID, estado previo, lote, sentencia, filas afectadas y desenlace. La muestra permite atribuir temporalmente las dos asignaciones monetarias a la llamada observada. Para demostrar la causa exacta de cada actualización adicional se necesitarían las dependencias activadas, las demás funciones de cálculo, marcas de otros campos y el vínculo entre intentos y SQL. Coincidir en una transacción no demuestra esa causalidad.

Se estudió una sola línea, sin impuestos, en borrador, con uid 1 y su=True. No se probaron concurrencia empresarial, otras monedas, usuarios ordinarios, fallos de conexión ni efectos externos. La visibilidad confirmada se verificó en la copia antes de su eliminación. No se extrapola a otras instalaciones.

[Seguridad y reproducción](Seguridad.md) · [Ejecución](Ejecucion.log) · [Controlador](laboratorio.py) · [Experimento](experimento.py)
