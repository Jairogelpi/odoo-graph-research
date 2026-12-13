# EXP-5402 · Protocolo propuesto, versión 1

**Sin ejecutar.** Documento previo para una validación futura. No contiene resultados. Se basa en el [protocolo de EXP-5302](../INV-01.01.06.05.03.02/Validacion/Protocolo.md) y su [errata](../INV-01.01.06.05.03.02/Validacion/Errata.md). La pregunta principal es si la disponibilidad y protección de P cambian la ruta de asignación, validación y persistencia al editar A.

## 1. Preparación y comparabilidad

- Usar únicamente una copia efímera aislada de inv00_lab. Sin red exterior, correo, integraciones, cron, HTTP ni actualización de módulos. Código de referencia de solo lectura y datos sintéticos. Descartar cada copia al terminar. No escribir en la base original.
- Antes de intervenir, conservar por separado y verificar las huellas del protocolo, scripts futuros, versión, imágenes, fuentes, lista de módulos y estados, MRO, métodos efectivos y posiciones de A, P y T en _fields_update_order__. Capturar store, compute, inverse, precompute, readonly, precisión, dependencias, grupos de cálculo, restricciones, usuario, su, compañía, contexto y aislamiento. Sellar el manifiesto previo con referencia temporal independiente si está disponible. Si falta, declararlo.
- Mantener la misma compañía, moneda USD 0,01, idioma y fecha, usuario ORM 1 y contexto de EXP-5302 con tracking_disable, mail_create_nosubscribe y mail_notify_force_send=False. Verificar los dos primeros en True. Usar lector SQL solo lectura y una sesión ORM independiente con el mismo contexto para A. No extrapolar permisos a usuarios ordinarios.
- Preparar una plantilla con pedidos independientes en borrador, sin impuestos, facturas, pagos ni descuentos. Un servicio, dos unidades a 100 y P = 0,10, T = 200, A esperado 20. Variante cero con precio 0 y P = 0,10. Testigo normal ajeno en todas las pruebas. Configuración inicial de compañía que produzca P = 0,10 en creación, verificada antes de congelar la plantilla. Si no es posible, rediseñar los valores nominales antes de medir.
- Para create clonar los mismos datos maestros y crear un pedido nuevo con el mismo cliente, moneda y una línea por comando de creación. Excluir name, T y campos de auditoría de la petición. Identificarlo por el ID devuelto o capturado en INSERT. El control de creación comparte el mismo conjunto de entradas salvo las variaciones indicadas. Separar análisis por ruta. No comparar como iguales un registro creado y uno preexistente.
- Una copia nueva de la plantilla y un proceso hijo limpio por prueba, con registro preparado de forma idéntica y sin conexiones heredadas. Verificar testigo, estado SQL y colas vacías. Precargar T, P y A en ese orden para pedidos existentes salvo W05. Registrar ausencia en caché como dato distinto de cero. Si la precarga cambia las colas, conservar el intento y detener esa comparación.

## 2. Matriz previa

W indica registro existente y C creación. A y P designan las claves prepayment_amount y prepayment_percent. Salvo indicación, W usa write, C usa create, se conservan las consultas intermedias y el cierre es rollback tras flush global. La intervención inicial de W00 es vacía, sin llamar a write. Las cifras decimales se expresan como proporciones.

|ID|Única variación respecto del control indicado|Comparación principal|
|---|---|---|
|W00|Sin edición|Base y efecto de los observadores|
|W01|P = 0,25|W00, cambiar solo dependencia|
|W02|A = 50|W01, mismo resultado aritmético por ruta distinta|
|W03|Asignación por atributo de A = 50|W02, descriptor frente a llamada directa|
|W04|A = 20|W00, solicitud igual en caché|
|W05|Como W04 sin precargar A, verificar ausencia|W04, disponibilidad de caché|
|W06|P = 0,10 y A = 50|W02, presencia de P sin modificar su valor inicial|
|W07|Mismas claves de W06 en orden inverso|W06, orden del diccionario|
|W08|A = 50,004|W02, conversión monetaria|
|W09|Variante cero sin edición|Base de W10|
|W10|Variante cero con A = 50|W09 y contraste con W02|
|W11|A = 250|W02, evaluar restricción de P|
|W12|P = 0,10 y A = 250|W11 y W06, valor visto por la restricción|
|W13|Precio unitario de línea a 150, sin A ni P|W00, verificar T = 300 antes de interpretar el recálculo|
|W14|W02 con commit|W02, visibilidad|
|W15|W06 con commit|W06, visibilidad|
|W16|W10 con commit|W10, caché frente a reconstrucción independiente|
|C00|Crear sin A ni P|Control de defaults y precompute|
|C01|Crear con A = 50|C00, P preparado|
|C02|Crear con P = 0,10 y A = 50|C01, P explícito|
|C03|Crear con A = 250|C01, restricción y ruta del destino|
|C04|C01 con commit|C01, fila nueva confirmada|
|C05|Crear dos pedidos juntos, entradas C00 y C01 en ese orden|C00 y C01 aislados, selección de IDs por grupo|
|S01|W02 sin lecturas intermedias añadidas|W02, perturbación|
|S02|C01 sin lecturas intermedias añadidas|C01, perturbación|
|S03|W10 sin lecturas intermedias añadidas|W10, perturbación|

26 condiciones (17 W, 6 C y 3 S) × 2 modos × 3 bloques = **156 pruebas principales previstas**. C05 cuenta como una transacción con dos filas. Generar el orden desde la lista de IDs de esta tabla, permutar con Random(5402) de Python 3.12 y guardar el orden antes de empezar. Bloque dos en orden inverso, tercero con Random(5403). Alternar el modo inicial por posición y bloque. Contar resultados por clave única (bloque, ID, modo), sin incluir preparación, lectores ni reintentos.

W11, W12 y C03 se limitan a observar la validación en copias desechables, siempre con rollback. Si una regla lanza excepción, guardar tipo, pila y último estado, revertir de inmediato y confirmar externamente la restauración. No continuar una transacción fallida ni forzar una confirmación. Si una condición prevista para commit produce un estado de negocio inadmisible o incierto, cancelar ese cierre, documentar la desviación y revertir.

## 3. Observaciones y controles

1. **Antes.** Verificar P y T por SQL sin activar descriptores. Registrar conexión, PID, aislamiento, versiones de fila y XID si ya existe. Almacenar petición original en orden, valores tras cada override y salida de _prepare_create_values por fila, incluido __precomputed__.
2. **Durante.** En modo detallado, capturar llamadas, retornos y excepciones con evento padre, fase, tiempo monotónico, método, archivo, línea, identidad del cursor y registros. Muestrear sin descriptores caché, protección, tocompute y field_dirty antes y después de preparar, convertir, asignar, notificar, validar, ejecutar la inversa, sincronizar y cerrar. Registrar los operandos realmente leídos por el método. Si no se captan, dejar su valor como desconocido. Una caché observada no prueba lectura.
3. **Después de la operación.** Conservar primero la instantánea pasiva. Tomar una lectura explícita de A y marcar si hubo compute o acierto de caché. Comparar SQL interno y externo de P, T y testigo antes y después de Cursor.flush. Usar un escritor REPEATABLE READ y lectores READ COMMITTED nuevos de solo lectura. S01–03 omiten lectura explícita y consultas añadidas entre operación y cierre. No invalidar ni forzar cálculos en el escritor.
4. **Cierre.** Registrar decisiones, SQL parametrizado y filas sintéticas afectadas, motivo de cada flush, to_flush, callbacks, retorno de conexión y retorno ORM. Verificar después en conexiones nuevas. Para rollback de create exigir ausencia de los IDs nuevos. Para commit verificar P y T por SQL y leer A con un entorno ORM de transacción nueva y caché de registro vacía. Anotar si compute se alcanzó. Si el lector ORM necesita escribir, abortar esa lectura y documentar el límite.
5. **Modo mínimo.** Sin perfil interno, con mismas intervenciones, lecturas previstas, control de SQL del servidor de laboratorio y desenlace. Comparar con modo detallado solo resultados observables comunes. Normalizar horas, IDs generados mediante correspondencia de roles y PIDs sin perder orden, claves, cardinalidad, columnas, valores ni errores. Medir aparte el coste temporal.

|Dato que se debe separar|Fuente admisible|
|---|---|
|A solicitado|Entrada original, incluso si la clave falta|
|A en caché y A leído|Conversión y mapa por ID, acceso observado por separado|
|P propuesto por inverse|Argumento de asignación y rama tomada, antes de filtrar iguales|
|P validado|Valor que ve cada llamada a _check_prepayment_percent, con pila y momento|
|A recalculado|Llamada efectiva a _compute_prepayment_amount y asignación correspondiente|
|Estado confirmado|P y T externos tras commit, A derivado en otro entorno, o ausencia/restauración tras rollback|

## 4. Hipótesis y refutación

|HIP-5402|Predicción previa|Resultado adverso con precondiciones verificadas|
|---|---|---|
|01|W01 y W13 afectan a A mediante dependencia. W02 y W03 alcanzan la inversa y proponen 0,25.|Se observa inversa de A causada por la dependencia sola o falta en una edición admitida con referencia efectiva.|
|02|W02 asigna P mediante write anidado. W06 y W07 lo hacen bajo protección por Field.write. El orden de claves no cambia el valor resultante.|La protección y la pila contradicen la ruta prevista o el orden cambia el resultado común.|
|03|W04 conserva el despacho inverso aunque se filtre el valor igual. W05 permite aislar el fallo de caché. W08 redondea a 50,00 antes de dividir.|El grupo se omite por igualdad o el método recibe el valor sin el redondeo esperado con esa moneda.|
|04|W10 y W16 asignan cero a P. Tras confirmar W16, un cálculo nuevo da cero. La permanencia transitoria de 50 en caché se evalúa aparte.|La rama original con T cero asigna otro P o el cálculo fresco con P y T cero devuelve otro A.|
|05|En W11 se espera que la validación anidada observe 1,25 y rechace. En W12 se espera una primera comprobación de 0,10 y se investiga si existe una segunda sobre el valor resultante.|La secuencia comprobada de valores y validadores contradice el camino. Documentar por separado cualquier rechazo de otra capa.|
|06|C01 y C03 pueden incorporar P preparado. Si P está protegido, se espera asignación directa. C05 solo invierte las filas que aportan A en inversed.|Con la misma clasificación se observa otro conjunto de IDs o un write de P iniciado por su descriptor protegido.|
|07|W14, W15 y C04 permiten reconstruir A = 50 con P = 0,25 y T = 200. Las parejas revertidas restauran el estado inicial.|Una sesión independiente demuestra otro estado después del cierre verificado.|
|08|Los modos coinciden en resultados comunes y las parejas S conservan SQL de negocio y estado final.|Cambia la secuencia de escrituras, su contenido, el desenlace o el valor final. Limitar la atribución afectada.|

Exigir tres bloques concordantes para respaldar una afirmación local. No convertir una traza incompleta en refutación. Una diferencia de configuración, ausencia de método efectivo, pérdida de evidencia o perturbación relevante deja inconclusa la comparación correspondiente. Mantener por separado hipótesis aritméticas y de ruta. Los ejemplos de inversa compartida y extensión de res.partner quedan en evidencia estática, fuera de las 156 pruebas. Tampoco se validan aquí interfaz, usuarios ordinarios ni concurrencia.

## 5. Integridad

Guardar cada prueba de forma incremental antes de comprobar el recuento global, con hashes por archivo y manifiesto por bloque. Conservar fallos y reintentos separados, sin sustituir el original ni mezclar series. Evitar credenciales y contenido ajeno. Verificar el inventario de módulos y la eliminación de copias al finalizar. Congelar el plan antes de ejecutar. Una revisión posterior deberá identificar cualquier cambio de predicción.
