# Matriz de clasificación de efectos

[Informe](Informe.md) · [Claves](Inventario.md)

**Lectura de la matriz.** Un evento ocurre en un instante. Un estado puede mantenerse mientras se producen otros eventos. Para interpretar las combinaciones hay que identificar la transacción, el campo, el registro y, cuando proceda, la variante de contexto. La evidencia mínima es una propuesta para futura observación.

|Categoría|Naturaleza y evidencia en código|Coexistencia o transición|Qué habría que acreditar|
|---|---|---|---|
|Lectura lógica|Solicitud de valor, F:1816–1852|Puede resolverse en memoria o abrir cálculo y recuperación.|Operación solicitada, actor, entorno, campo y registros.|
|Ejecución de código|Evento, F:2084–2107, M:4452–4458|Puede producir cero o múltiples cambios. El lote y los hermanos amplían el alcance.|Método resuelto, llamadas, reintentos, privilegios y entradas efectivas.|
|Mutación de caché|Evento sobre field_data, F:1769–1809|Una recuperación puede añadir una entrada limpia. Una asignación puede dejar valor y marca simultáneos.|Valor anterior o ausencia, conversión y valor posterior bajo la misma clave.|
|Invalidación|Evento de retirada, F:1723–1735, E:389–398|Puede venir después de un flush. Puede quedar una entrada ausente con cálculo pendiente. No equivale a borrar la fila.|IDs, vistas de contexto, alcance y sincronización previa.|
|Cálculo pendiente|Estado de tocompute, E:467–501, M:6346–6358|Puede coexistir con un valor anterior e incluso con una actualización previa pendiente. Se retira antes del intento y puede reponerse si falla.|Pertenencia del par antes y después y causa de alta o baja.|
|Modificación pendiente de sincronización|Estado de field_dirty, F:1799–1802|La cola se extrae antes de SQL. Tras un UPDATE pueden aparecer nuevos cambios del mismo par.|Valor asociado, extracción del lote y destino del lote.|
|Escritura transaccional|Evento de UPDATE y estado provisional si afectó a la fila, M:4071–4081, Q:398–422|Puede coexistir con nuevas marcas y con valores en caché. Admite otra escritura, reversión o confirmación.|Sentencia, transacción, fila afectada, versión del valor y savepoint aplicable.|
|Escritura confirmada|Transición por commit exitoso, Q:554–567|Una versión intermedia puede haberse sustituido o revertido antes del commit. Un rollback posterior de otra transacción no deshace esa confirmación.|Resultado de la conexión, correspondencia con el último cambio vigente y verificación independiente cuando se necesite.|
|Efectos externos potenciales|Hipótesis sobre código alcanzable y callbacks, F:77–85, Q:295–306,554–589|Pueden ocurrir antes o después del cierre. Una reversión SQL no acredita compensación externa.|Destino, instante, resultado, idempotencia y evidencia de compensación independiente.|

## Combinaciones importantes

**Deducciones estáticas.** Un par puede estar en field_data y en tocompute. El descriptor comprueba la segunda estructura antes de devolver la primera. El algoritmo de alta en tocompute no retira marcas de field_dirty. Una excepción tras una asignación parcial puede reponer el trabajo del grupo sin restaurar cada entrada local (F:1835–1852,2096–2107, E:485–501).

Para una misma versión de una escritura en una transacción, confirmación y reversión total son desenlaces incompatibles. Dentro de una transacción pueden coexistir cambios anteriores conservados y cambios posteriores revertidos a un savepoint. La ausencia de una marca dirty admite varias explicaciones, entre ellas igualdad, registro nuevo, campo no almacenado, extracción en curso o limpieza transaccional. Ninguna permite deducir por sí sola el desenlace.
