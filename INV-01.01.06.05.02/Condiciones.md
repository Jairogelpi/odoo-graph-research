# Cuándo puede iniciarse un cálculo

[Informe](Informe.md) · [Inventario y claves](Inventario.md)

**Observación directa.** Las filas 1–11 siguen el orden del descriptor base. Se aplica a Monetary en el caso estudiado. La columna de cálculo indica el paso directo de esta rama. Una función llamada puede provocar otras lecturas.

|Paso|Condición evaluada|Acción y posibilidad de cálculo|Fuente|
|---|---|---|---|
|1|record is None|Acceso por clase. Devuelve el objeto Field y termina.|F:1816–1819|
|2|Hay conjunto de registros|Si env.su es falso y el campo no figura en _field_access_memo, llama a check_field_access(self, 'read'). Si se deniega, AccessError antes de calcular.|F:1821–1823, M:2737–2754|
|3|len(record._ids) distinto de 1|Con varios, ensure_one lanza ValueError. Vacío devuelve False convertido a caché y después a formato de registro, 0.0 para Monetary.|F:1825–1833, M:5417–5428, N:271–273,290–293|
|4|compute y store verdaderos y env.transaction.tocompute.get(self) no vacío|Llama a recompute(record) **antes** de consultar el valor. Solo entra al cálculo si el ID considerado sigue pendiente. Después continúa al paso 5.|F:1835–1837,2037–2043,2062–2082|
|5|El valor se obtiene y convierte sin KeyError|Devuelve convert_to_record. Un cero también puede estar disponible. El primer KeyError al buscar el mapa se resuelve con _get_cache. Un KeyError de la entrada o su conversión abre las alternativas siguientes.|F:1839–1852|
|6|Fallo anterior, store y record_id verdadero|_to_prefetch y _fetch_field. Con AccessError en lote intenta el registro solo. Si ya era uno, relanza. Si falta la entrada tras recuperar, MissingError. Aquí no se llama directamente a compute_value.|F:1872–1889, M:3077–3095|
|7|No se tomó 6, store, record._origin y no (compute y readonly)|Lee rec_origin[self.name] y actualiza la copia. Si el lote falla por AccessError, KeyError o MissingError, reintenta individualmente salvo que ya fuera uno. El origen tiene su propio descriptor.|F:1891–1910, M:6201–6203|
|8|No se tomó 6 ni 7, compute verdadero y par campo/registro protegido|Convierte False sin validar y actualiza la caché. Evita volver a entrar por esta rama.|F:1912–1916|
|9|Como 8, sin protección|compute_value sobre el registro si recursive, en otro caso sobre _to_prefetch. Incluye calculados no almacenados y nuevos almacenados sin origen utilizable.|F:1917–1925|
|10|Tras éxito de 9|Comprueba ausencias del campo solicitado en el lote final. Si readonly y no store, una ausencia lanza ValueError. En otro caso cubre ausencias con False convertido. Recupera el mapa de nuevo.|F:1939–1951|
|11|Sin compute y sin ruta anterior|Caso especial de padre many2one delegado nuevo o valor por defecto mediante default_get. Las rutas que llegan al final devuelven convert_to_record.|F:1953–1992|

## Entradas distintas de una lectura explícita del usuario

|Entrada|Condición y recorrido observado|Fuente|
|---|---|---|
|Preparación de creación|_prepare_create_values completa valores, retira precomputados de solo lectura y llama a _add_precomputed_values. Para claves precomputables presentes se completan hermanos ausentes con False. Si faltan campos, crea registros virtuales y lee cada clave aún ausente. Usa record.sudo()[fname] si compute_sudo. Convierte el resultado y anota el campo en __precomputed__. La lectura pasa por __get__.|M:4258–4264,4275–4303,4307–4344,6201–6203|
|flush_model o flush_recordset|_recompute_model o _recompute_recordset elige campos compute y store, todos o los nombrados. _recompute_field toma pendientes o los cruza con los IDs pedidos, descarta IDs falsos y llama a field.recompute. La ampliación posterior del lote puede incluir otros pendientes.|M:5834–5845,5848–5858,6446–6486, F:2073–2078|
|flush_all|_recompute_all selecciona campos con algún ID verdadero y llama a _recompute_field. flush_all revisa después modelos con campos sucios. Ambos bucles tienen límite de 10 iteraciones y aviso al agotarse.|E:41,400–422|

**Deducción.** Una solicitud de lectura, la ausencia de una entrada y el estado pendiente son hechos distintos. El indicador precompute tampoco ordena recalcular en cada acceso. La creación del conjunto inicial de pendientes queda fuera de esta fase.
