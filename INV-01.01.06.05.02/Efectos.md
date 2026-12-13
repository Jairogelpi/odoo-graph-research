# Efectos potenciales de una lectura y límites de la evidencia

[Informe](Informe.md) · [Inventario](Inventario.md)

Las filas distinguen mecanismos visibles en el código de consecuencias condicionadas. No se observó ninguna operación en ejecución.

|Nivel|Mecanismo y condición|Qué podría cambiar|Qué queda sin demostrar|
|---|---|---|---|
|Lectura solicitada|__get__ recibe clase o conjunto. El acceso al campo puede memorizarse (F:1816–1833, M:2744–2751).|Metadatos de acceso del entorno.|Que se consultara almacenamiento o se iniciara el cálculo.|
|Ejecución de código|Pendiente seleccionado o cálculo directo por ausencia. determine resuelve la referencia (F:1835–1837,1912–1925,2073–2082,77–87).|Pueden ejecutarse métodos auxiliares, cálculos para otras líneas y validaciones (L:1080–1089, M:4455–4458).|Método realmente elegido, lote real y ramas tomadas.|
|Estado de la transacción|Se retiran pendientes y se protegen pares. Ante excepción se reencolan almacenados (F:2096–2107, E:443–465).|Cola y protección temporal. Los reintentos pueden repetir código.|Que exista una actualización SQL o que los efectos sean idempotentes.|
|Mutación de caché|Field.write convierte, filtra diferencias y actualiza. También hay nulos convertidos y recuperación de valores (F:1675–1692,1750–1760,1914–1916,1939–1946).|Valores del lote y de campos hermanos. La falta de entrada puede contar como diferencia.|Que toda mutación suponga una escritura pendiente.|
|Actualización potencial|Con dirty=True, column_type y store se añaden IDs verdaderos a _field_dirty (F:1783–1809).|Una línea existente puede quedar marcada para actualización. El camino de False por ausencia no solicita dirty=True.|SQL emitido, filas afectadas o confirmación de transacción.|
|Escritura ordinaria|Si el código asigna otro par existente fuera de protección, __set__ puede llegar a records.write (F:2026–2030).|Puede invocar lógica empresarial adicional. El mero hecho de estar dentro del método no protege cualquier campo.|Que sale ejecute esa rama para sus tres resultados protegidos.|
|Sincronización|flush_model y flush_recordset pueden procesar pendientes. La invalidación del reintento puede pedir flush (M:5834–5858,6240–6252).|Puede iniciarse otra ronda de cálculo o de actualización.|Un flush no demuestra commit. No se investigó la persistencia interna.|
|Persistencia confirmada|No hay observación transaccional en esta fase.|Indeterminada.|Haría falta correlacionar escrituras, resultado de transacción y estado durable.|
|Efectos externos|Hipótesis condicionada a código personalizado alcanzable desde la referencia o auxiliares (F:77–85, L:1084–1086).|Una extensión podría llamar a un servicio o emitir un mensaje. Un reintento podría repetirlo.|No hay evidencia de tales efectos en el fragmento examinado ni de reversión automática.|

## Información candidata para clasificar operaciones de un agente

**Hipótesis de producto.** Distinguir la intención de leer del comportamiento que podría activar. Antes de clasificar una operación convendría conocer el modelo y campo efectivos, el usuario y modo su, el contexto, las restricciones de acceso, la condición de nuevo u original, el estado pendiente y disponible, los compañeros de cálculo y el alcance del lote. La revisión de código tendría que cubrir implementaciones, extensiones y auxiliares con posibles efectos.

Una verificación posterior tendría que separar llamadas efectivas, reintentos, pares protegidos, valores alterados, marcas dirty, escrituras emitidas, confirmación o reversión y efectos fuera de la transacción. Cuando no haya evidencia para una de estas dimensiones, la clasificación de esa dimensión debe quedar abierta.
