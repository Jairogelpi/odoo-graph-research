# INV-01.01.06.05.03 — Caché, persistencia y estado transaccional de los campos calculados

**Un subtotal devuelto por Odoo acredita que se obtuvo un valor. Para acreditar una modificación confirmada hay que vincular el importe con una actualización efectiva de la fila y con el desenlace de su transacción.** La comparación se hace contra la caché. Las marcas de actualización se extraen antes del SQL. Incluso un UPDATE exitoso puede revertirse.

Estudio por lectura de Odoo Enterprise 20.0+e.20261202 (P:2–3). Las letras y líneas remiten al [inventario de evidencias](Inventario.md). Se consultaron archivos locales y huellas anteriores. No se importó ni ejecutó Odoo, no se consultaron bases de datos y no se realizaron cálculos. Solo se crearon los documentos solicitados.

[Diagrama](Diagrama.md) · [Estructuras](Estructuras.md) · [Siete escenarios](Escenarios.md) · [Clasificación de efectos](Efectos.md) · [Preguntas abiertas](Preguntas.md)

## 1. Qué conserva Odoo

**Observación directa.** El cursor enlaza los entornos con una Transaction (E:70–90). Esta mantiene tres estructuras que responden a preguntas diferentes (E:633–649).

|Pregunta|Estructura|Contenido relevante|
|---|---|---|
|¿Qué valor está disponible?|field_data|Valor por campo e ID, con posible partición por contexto.|
|¿Qué debe volver a calcularse?|tocompute|Conjunto ordenado de IDs por campo.|
|¿Qué debe enviarse para actualización?|field_dirty|Conjunto ordenado de IDs por campo. El importe sigue en field_data.|

El mapa de valores se elige con Field._get_cache y _get_cache_impl (F:1700–1721). Una misma transacción puede ofrecer vistas distintas por contexto. La caché débil SHARED_FIELD_CACHE de C:34,435–444 contiene objetos Field compuestos. El [inventario de estructuras](Estructuras.md) precisa propietarios, claves, vistas y limpieza.

## 2. Del resultado de venta a una marca de actualización

**Observación directa.** L:240–248 declara price_subtotal como Monetary almacenado y precomputable. Comparte _compute_amount con price_total y price_tax. L:1079–1089 obtiene el subtotal de base_line["tax_details"]["total_excluded_currency"] después de solicitar el redondeo de los detalles. El recorrido siguiente supone las definiciones originales, sin cambios de extensiones.

1. **Asignación protegida.** F:2084–2107 retira pendientes almacenados del grupo, protege sus pares campo/registro y llama al método a través de M:4452–4458. F:1994–2010 separa primero los protegidos y usa Field.write directamente. Un existente fuera de protección seguiría records.write (F:2026–2030).
2. **Conversión.** F:1682–1687 retira de nuevo el pendiente propio y convierte. N:271–290 obtiene un float, usando 0.0 para valor falso. Para valor no nulo en sentido lógico y validación activa, obtiene la moneda mediante sudo con precarga deshabilitada, vuelve al entorno de los registros y rechaza monedas múltiples. Con moneda aplica round y float_repr con sus decimales antes de volver a float.
3. **Comparación.** F:1750–1760 conserva los IDs para los que `field_cache.get(record_id, SENTINEL) != cache_value`. Compara el importe ya convertido con la entrada actual. Si no queda ninguno retorna sin llamar a _update_cache (F:1687–1692). No consulta la versión anterior de PostgreSQL para decidir esta igualdad.
4. **Actualización.** F:1783–1809 escribe el valor en el mapa y, con dirty=True, añade IDs verdaderos a env._field_dirty[self] solo si self.column_type y self.store son verdaderos. Para el campo monetario ordinario la columna esperada es numeric (N:198–202, F:889–891). Con dirty=False, actualizar un par ya marcado registra un error y no lo limpia.
5. **Casos excluidos.** El campo sin almacenamiento o sin columna puede tener un valor de caché sin generar esta marca. Un registro virtual tiene ID falso y queda fuera de los IDs de UPDATE. Durante la creación, M:4333–4344 puede incorporar el valor precomputado a los datos que se insertarán. Es una ruta diferente.

**Deducción.** Una asignación idéntica no cancela una marca anterior. Si el primer cambio difiere y el segundo devuelve el importe al valor original de la base, ambos pueden haber diferido del valor de caché que encontraron. La cola puede seguir conteniendo el ID aunque el importe final coincida con el inicial.

## 3. Consulta, recuperación, invalidación y recálculo

**Observación directa.** F:1816–1852 verifica acceso y cardinalidad. Si hay compute, store y pendientes para el campo, llama antes a recompute, que comprueba pertenencia del ID (F:2037–2082). Después intenta devolver el valor convertido. Una entrada con cero cuenta como disponible.

- **Recuperación.** Para un ID real almacenado sin valor utilizable, F:1872–1889 llama a _fetch_field. M:3077–3095,3111–3143 llega a _fetch_query. M:3243–3275 construye la selección de columnas, retira la propia referencia de sincronización del término no traducido y ejecuta la consulta. F:1769–1781 usa setdefault al insertar, preservando valores ya presentes. Si al final falta el registro solicitado puede aparecer MissingError.
- **Cálculo directo.** Un registro nuevo puede obtener el valor del origen salvo la combinación compute y readonly. Si procede calcular, F:1891–1951 distingue protección, lote y resultado ausente. El campo calculado no almacenado puede llegar aquí sin pasar por una cola almacenada.
- **Invalidación selectiva.** invalidate_model e invalidate_recordset solicitan por defecto sincronización antes de invalidar (M:6225–6252). M:6254–6273 delega en Field._invalidate_cache, contempla inversos y limpia estado de acceso. F:1723–1735 vacía mapas o elimina IDs en las variantes de contexto pertinentes. Esto por sí mismo no borra una fila ni añade un ID a tocompute.
- **Invalidación global.** Environment.invalidate_all solicita flush_all salvo indicación contraria (E:389–398). Transaction.invalidate_field_data vacía field_data y las referencias memoizadas. E:867–890 advierte del riesgo de perder el valor que una marca todavía necesita. Transaction.clear es más amplio y vacía también field_dirty y tocompute.
- **Notificación.** BaseModel.modified distingue dependientes calculados almacenados, cuyos IDs se marcan, de las otras ramas que invalidan entradas. Con before acumula antes de incorporar y en el otro caso toma la cola directamente (M:6275–6285,6308–6324,6346–6358). No se recorrió la construcción del grafo de dependencias.

## 4. Qué puede solicitar sincronización

|Entrada observada|Selección y posible ampliación|Fuente|
|---|---|---|
|flush_recordset(fnames)|Si hay registros, procesa pendientes de los campos solicitados para esos IDs. Si hay intersección con marcas llama a _flush.|M:5848–5866,6460–6486|
|flush_model(fnames)|Procesa pendientes del modelo para los campos indicados o todos. Sin lista llama a _flush. Con lista exige alguna clave marcada entre los campos.|M:5834–5845,6446–6458|
|Environment.flush_all|_recompute_all procesa campos con IDs verdaderos. Reúne modelos desde _field_dirty y llama a flush_model. Ambos bucles tienen límite de diez iteraciones y advertencia.|E:41,400–422|
|Environment.execute_query|Si el SQL contiene metadatos de campos a sincronizar, agrupa nombres por modelo y llama a flush_model antes de cr.execute.|E:550–564|
|Invalidaciones|Por defecto piden el alcance correspondiente antes de eliminar entradas. También puede intervenir el modelo de un inverso.|M:6225–6273, E:389–398|
|Cursor.flush, commit y savepoint predeterminado|El cursor alterna Transaction.flush y callbacks precommit hasta que no queden callbacks o se alcance el límite de diez rondas. Transaction.flush usa default_env.flush_all o, si falta el predeterminado y encuentra un entorno, recurre al usuario público.|Q:158–185,295–317,554–560, E:743–752|

**Deducción importante.** La selección inicial define cuándo entrar en _flush. Una vez dentro, la extracción recorre todos los campos del modelo y toma todos sus IDs marcados. Puede incluir otros campos y líneas. El lote de cálculo también puede ampliarse desde los pendientes (F:2073–2078). Una consulta SQL solo dispara el paso automático de E:556–562 si lleva los metadatos correspondientes.

## 5. Del trabajo pendiente al UPDATE

**Observación directa, en orden de llamada.**

1. M:5868–5893 extrae con pop los conjuntos de env._field_dirty hacia dirty_field_ids. Si no hay trabajo termina. Ordena la unión de IDs mediante una máscara de campos modificados para agrupar combinaciones similares.
2. M:5895–5913 forma lotes de hasta 1000 IDs. Para cada ID obtiene los parámetros de sus campos mediante get_column_update. Una ausencia que produce KeyError se transforma en AssertionError antes de enviar ese lote.
3. F:1148–1173 toma el valor del mapa por ID para la ruta ordinaria y llama a convert_to_column_insert con validate=False. Aunque el nombre incluye insert, se utiliza aquí para UPDATE. N:247–269 consulta la moneda y, si existe, formatea el importe redondeado con sus decimales. No presupone que el parámetro SQL sea idéntico en tipo al float de memoria.
4. M:3997–4026 comprueba la correspondencia entre registros y valores, activa _wrote__ y puede incorporar write_uid y write_date si _log_access. Agrupa filas por nombres de columnas ordenados y vuelve a dividir por UPDATE_BATCH_SIZE, que vale 100 (M:111). Son dos límites distintos.
5. M:4028–4037,4068–4081 exige campos almacenados con columna y prepara un UPDATE sobre self._table con asignaciones convertidas al tipo de columna, una tabla temporal de expresiones VALUES y correspondencia por id. La rama monetaria ordinaria no requiere la lógica de traducción o compañía.
6. E:550–564 pasa el objeto SQL a cr.execute. Q:398–422 separa consulta y parámetros y llega a `self._obj.execute(query, params)`. El controlador puede fallar y la excepción se propaga. Esta llamada es la frontera de ejecución examinada. Construir el SQL, entrar en execute o salir sin excepción no determina por sí solo cuántas filas coincidieron.

**Estado posterior.** La ruta normal no borra por ello los valores de field_data. Los conjuntos extraídos ya no están en la cola original. Pueden generarse marcas nuevas durante el proceso. No se aprecia una reposición automática de esos conjuntos en M:5868–5913 si falla la preparación. Esto difiere del manejo de errores de compute_value, que vuelve a encolar cálculos almacenados (F:2103–2107).

## 6. Fronteras transaccionales

**Observación directa.** Cursor.__exit__ solicita commit si no hay excepción y el cursor sigue abierto, y solicita cierre en finally (Q:331–337). La lectura de un campo no identifica por sí misma quién controla ese contexto.

- **Commit.** Q:554–569 solicita flush y entra en Transaction.committing. E:937–951 comprueba que no queden puntos gestionados pendientes y puede volver a sincronizar. El cuerpo de Q:559 ejecuta _cnx.commit(). Después del retorno normal se actualizan capas ORM, se reinicia la transacción y se limpia _wrote__ (E:977–1005,900–934). Los callbacks postcommit se ejecutan después. El rollback de Q:568–569, si se alcanza, no revierte la transacción ya confirmada.
- **Rollback total.** Q:571–589 limpia callbacks de confirmación, intenta prerollback y ejecuta _cnx.rollback() dentro de Transaction.rollbacking. Tras el retorno normal se restaura estado y se reinicia _wrote__. restore_state elige reset o clear y reconstrucción de capas según las condiciones del cursor, registro y pila (E:1008–1013,1050–1084). Los valores, marcas y pendientes se descartan con clear (E:880–898). Los efectos externos requieren comprobación propia.
- **Savepoint con flush.** Q:158–185,308–317 sincroniza antes de crear el punto. Transaction.save_state vuelve a solicitar sincronización, guarda metadatos y abre capas ORM (E:1022–1035). En salida normal vuelve a sincronizar antes de RELEASE. Ante excepción o fallo de esa sincronización final se solicita ROLLBACK TO, se limpia precommit y se restaura el estado. Al cerrar se libera el punto y se combinan capas (Q:132–185, E:1037–1084).
- **Savepoint con flush=False.** Se usa Savepoint básico. Q:132–155 no añade la gestión de caché y callbacks de _FlushingSavepoint. No cabe inferir que el retroceso SQL por sí solo reconstruya los mapas Python.

**Deducción.** En el punto predeterminado, el trabajo sincronizado al entrar precede al SAVEPOINT. Una reversión parcial conserva ese tramo anterior dentro de la transacción abierta. Ni la salida normal del punto ni la cola vacía acreditan confirmación. Un error posterior a _cnx.commit() tampoco prueba que se revirtiera la operación.

## 7. Implicaciones para Odoo Graph

**Hipótesis de producto.** La [matriz de efectos](Efectos.md) distingue eventos y estados coexistentes. Sería útil separar las siguientes necesidades de evidencia.

|Objetivo|Información necesaria|
|---|---|
|Clasificar la operación de un agente|Intención, identidad del solicitante, entorno efectivo, método, lote y límites de la transacción.|
|Detectar efectos de una lectura|Comparar llamadas, cambios de caché, invalidaciones, hermanos, consultas y callbacks con lo solicitado.|
|Mostrar trabajo pendiente|Presentar por separado pares en tocompute, pares en field_dirty y lotes ya extraídos en curso.|
|Distinguir cambios internos de confirmados|Correlacionar valor convertido, parámetro, fila afectada, versión vigente y desenlace transaccional.|
|Auditar una modificación|Conservar procedencia, orden de intentos, alcance ampliado, fallos y puntos de retorno.|
|Evaluar simulación y recuperación|Delimitar efectos anteriores al savepoint, cambios reversibles y sistemas externos que exigirían aislamiento o compensación.|
|Evitar falsas señales de éxito|Informar por separado valor obtenido, actualización ejecutada, cambio confirmado y verificación posterior. Mantener indeterminado lo que carezca de evidencia.|

Los [siete escenarios](Escenarios.md) y las [preguntas experimentales](Preguntas.md) separan estas predicciones de lo observado en el código. No se ha validado dinámicamente ninguna escritura.
