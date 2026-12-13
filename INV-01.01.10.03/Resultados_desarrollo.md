# Resultados de desarrollo · INV-01.01.10.03
**Piloto sobre el benchmark rev.2 (no ciego), no la evaluación formal de 10.04.** Datos brutos: [Resultados_desarrollo.json](Resultados_desarrollo.json) (código v2), [Resultados_desarrollo_v1.json](Resultados_desarrollo_v1.json) (código v1; **mismas respuestas**), [Mediciones_desarrollo.json](Mediciones_desarrollo.json) (45 ejecuciones individuales, código v1 congelado), [Mediciones_v2_consultas.json](Mediciones_v2_consultas.json) (suplemento v2). Ninguna candidata se selecciona.
## 1. Pruebas del benchmark rev.2 (resultados idénticos en A1, A2 y A4)
|Prueba|Alcance|A1|A2|A4|Observación|
|---|---|---|---|---|---|
|B01 identidades de un campo|V|✔|✔|✔|6 observadas + 2 `no observado` (clase Python, fuente)|
|B02 almacenamiento compartido|V|✔|✔|✔|`ir_actions` ↔ 2 modelos; 1 entidad física; todas las tablas compartidas|
|B03 Many2many sobre tabla de modelo|V|✔|✔|✔|2 tablas, 3 campos con columnas|
|B04 heredados de `res.users`|V|✔|✔|✔|51|
|B05 inversa|V|✔|✔|✔|`sale.order.order_line`|
|B06a Many2one sin FK|V|✔|✔|✔|48 (40 `company_dependent`, 8 otros)|
|B06b pseudorrelaciones|V|✔|✔|✔|32|
|B08 metadato sin respaldo físico|V|✔|✔|✔|2; «discrepancia no explicada»; no afirma existencia actual|
|B09 desconocido|V|✔|✔|✔|7 `no observado` + control positivo; **648** columnas sin correspondencia en el contrato (las de tablas de relación no se enlazan: ver límites)|
|B12 definición de índice|V|✔|✔|✔|btree, no único, válido, no parcial, `account_type`|
|B14 procedencia|V|✔|✔|✔|catálogo `c`; registro y relaciones `cascade`; declaración `no observado`; integridad (SHA-256 del archivo) verificada|
|B18 colisión de nombres|V|✔|✔|✔|4 entidades distintas|
|B19 conservación|V|✔|✔|✔|observaciones reconstruidas = originales; inventario normalizado reconstruido con hash **igual** a `Inventario_fisico_normalizado.json`|
|B20 determinismo|V|✔|✔|✔|1 serialización distinta en 3 construcciones (original y 2 permutaciones)|
|B23 serialización|V|✔|✔|✔|respuestas idénticas tras serializar→deserializar; reserialización estable|
|B11 alcanzabilidad por cascada|F|✔|✔|✔|897 FK `c`; 324 Many2one `cascade`; efecto real `no observable`|
|B13 autorización|F|✔|✔|✔|`no observable`|
|B07 dependencias (sintético)|F|✔|✔|✔|3 cierres exactos en orden topológico; argumentos y disparo como relaciones separadas|
|B10 cambios entre revisiones|F|✔|✔|✔|6 cambios exactos, 0 espurios, 0 omitidos|
|B15 operaciones (sintético)|F|✔|✔|✔|4 estados; reversión no demostrada|
|B16 extensibilidad (sintético)|F|✔|✔|✔|`vista:1`; 0 pruebas previas rotas; estructuras nuevas por candidata (§4)|
|B17 consistencia temporal (sintético)|F|✔|✔|✔|a: contradicción en la misma instantánea; b: explicado por evento; c: indeterminado|
**Equivalencia entre candidatas:** observada en pruebas (13/13 respuestas idénticas, ida y vuelta A1→A2→A4→A1 con serialización final idéntica). **No es equivalencia demostrada** para un fragmento de consultas: la demostración corresponde a 10.04/10.05.
## 2. Fidelidad
Multiplicidad y acto de captura propio (segunda extracción: 7 actos, mismas entidades, soportes dobles, sin contradicciones nuevas) ✔; valores y tipos conservados (JSON canónico) ✔; estabilidad ante permutaciones ✔; contradicción y desconocimiento (pruebas unitarias: `respaldo = B`, abstención sin valor nulo) ✔; correspondencias múltiples ✔ (B02, B03).
## 3. Pruebas negativas (20 mutaciones de INV-00.04)
**20/20 detectadas por las tres candidatas** (frente a 12/20 del analizador histórico: no detectaba A01–A04, C01, C02, E01 y G01). **Lectura prudente:** la prueba comprueba que la representación **conserva** las definiciones (índice con otra columna, método, validez, WHERE; definición física distinta con comentario intacto; tabla homónima en otro esquema; nombre con forma hexadecimal) para que una diferencia sea visible; **no** demuestra un reconciliador, y cualquier representación que guarde todas las propiedades las detecta. Clasificación de defectos: el fallo histórico era **de reconciliación** (comparaba nombres), no de representación.
## 4. Extensibilidad (B16) con una incorporación sintética concreta (tipo `vista`)
|Candidata|Pruebas previas rotas|Estructuras nuevas|
|---|---|---|
|A1|0|1 tabla de relación, 4 índices por rol, 2 entidades, 5 entradas de índice|
|A2|0|2 aristas, 4 listas de adyacencia, 2 entidades, 5 entradas de índice|
|A4|0|2 hiperaristas, 2 nodos incidentes, 4 entradas de incidencia|
«Definiciones de identidad/procedencia modificadas = 0» y «líneas de código de candidata modificadas = 0» se cumplen **por construcción** (el almacén es genérico y no se tocó ningún módulo); lo medido es el coste de adaptación de la fuente nueva (~6 líneas en el contrato) y los efectos en las estructuras. Una candidata con esquema declarativo rígido (A1 real) pagaría DDL; aquí A1 solo crea una tabla de relación.
## 5. Mediciones (piloto; mediana [mín–máx] de 5 repeticiones; protocolo congelado, código v1)
|Tamaño|Observaciones / entidades|Contrato común (s)|Construcción A1 (s)|A2|A4|
|---|---|---|---|---|---|
|25 %|287 729 / 19 692|0,78|0,54 [0,47–0,63]|0,52 [0,51–0,57]|0,52 [0,50–0,56]|
|50 %|425 892 / 29 247|1,72|1,38 [0,80–2,31]|1,48 [0,75–2,31]|1,47 [0,90–2,78]|
|100 %|624 671 / 42 960|2,47|2,66 [1,53–3,42]|2,07 [1,42–3,15]|2,08 [1,68–2,95]|
Desglose al 100 % (mediana): común 2,13 / 1,51 / 1,41 s y particular 0,49 / 0,45 / 0,71 s (A1 / A2 / A4). **El «común» difiere 50 % entre candidatas con código idéntico**: es una medida del ruido, y es mayor que casi cualquier diferencia entre candidatas.
|100 %|A1|A2|A4|
|---|---|---|---|
|Consultas Q, suma de 12 (s, mediana [mín–máx])|0,120 [0,066–0,201]|0,128 [0,077–0,133]|0,116 [0,066–0,139]|
|Serializar (s) / deserializar (s)|2,92 / 4,67|1,91 / 5,13|2,54 / 5,87|
|Tamaño serializado (KB)|70 278|70 998|72 460|
|Actualizar con un 2.º acto (s)|0,19|0,13|0,17|
|Memoria retenida tras construir (MB, `tracemalloc`, 1 ejecución)|251|263|279|
Línea base común (entidades y propiedades): 222 MB; **particular**: +29 / +41 / +57 MB; al 50 %: 174 / 182 / 193 (base 155); al 25 %: 115 / 120 / 127 (base 101). Pico durante consultas: +≈4 MB en las tres.
**Latencia por consulta (ms, mediana, 100 %)** v1: B06a 62/52/56 (domina), B09 22/17/16, B08 15/14/10, B14 15/16/14, B03 3,8/10,6/10,4, B02 2,2/9,4/11,6. Las diferencias de B02/B03 en A2/A4 (3–5×) se debieron a que `instancias(tipo)` recorría todas las aristas (**defecto de implementación**, sin índice por tipo); corregido en v2: B02 2,3/1,9/1,7 ms y B03 3,9/2,9/3,1 ms (suplemento). **Ruido entre ejecuciones:** el mismo código de A1 midió B06a en 62 ms (protocolo) y 99 ms (suplemento); en la repetición 1 la primera candidata (A1) tardó 3,4 s frente a 1,4–1,7 s de las otras (calentamiento); el efecto no se repite en todas las repeticiones.
## 6. Hipótesis preregistradas
H1 ✔ (todas pasan las pruebas V). H2 **parcialmente**: los nodos reificados son 359 de 60 275 aristas; el sobrecoste de memoria de A2 viene sobre todo de la doble lista de adyacencia. H3 **no concluyente** en tiempo (rangos solapados); sí en memoria (A4 la mayor, +57 MB). H4 **no respaldada**: las latencias de `vecinos` son submilisegundo en las tres. H5 **violada en v1** (B02/B03 hasta 5×) por el defecto de implementación citado; **cumplida en v2**.
## 7. Resultados negativos y defectos (conservados)
|Defecto|Dónde|Clasificación|Estado|
|---|---|---|---|
|1.ª ejecución de mediciones: `KeyError` por selección de subconjunto con fuente parcial|contrato|implementación|corregido y vuelto a congelar **antes** de medir|
|La reconstrucción del inventario omitía entidades sin propiedades (`esquemas`)|evaluador (vista de B19)|traducción|corregido antes de los resultados finales|
|`instancias(tipo)` O(total) en A2 y A4|candidatas|implementación (no del formalismo)|corregido en v2|
|`valores(rev=None)` mezclaba revisiones y producía B|capa común|conocimiento (Addendum 9)|corregido en v2 + prueba unitaria; los datos medidos tienen una sola revisión, así que no afectó a v1|
|Oráculo B09 lista 7 columnas pero 648 carecen de correspondencia en el contrato|oráculo / contrato|límite|documentado; el contrato no enlaza columnas de tablas de relación|
Ningún fallo de un prototipo se toma como prueba de incapacidad del formalismo.
## 8. Clasificación de B11 y B16 entre documentos
La tabla de [rev.2](../INV-00.04.01/Benchmark_representacion_rev2.md) las marca **F** (futuras) y prevalece. Las otras apariciones **no** las contradicen: (a) [Consultas_fundamentales](../INV-01.01.10.01/Consultas_fundamentales.md) y [Criterios_evaluacion](../INV-00.04.01/Criterios_evaluacion.md) hablan de una **capacidad mínima** de v0.1 —alcanzabilidad estructural etiquetada «posible» (B11) y la **condición** «0 definiciones de identidad y procedencia modificadas» (B16)—, no de que las **pruebas** B11/B16 sean obligatorias. Resolución: B11 y B16 siguen siendo pruebas futuras; esas dos capacidades mínimas se verifican en desarrollo mediante los conteos de B11 y la incorporación sintética de B16, sin convertirlas en requisito de v0.1 ni cambiar retrospectivamente criterios.
## 9. Límites
Piloto de desarrollo no ciego; contrato diseñado conociendo las preguntas; propiedades comunes a las tres; una instalación, un equipo, 5 repeticiones (sin inferencia estadística); memoria con una sola ejecución; no se ha implementado una A1 relacional clásica con tablas tipadas, claves y restricciones; no se han probado Linux ni datos mayores.
