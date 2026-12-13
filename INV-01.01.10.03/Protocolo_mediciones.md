# Protocolo de mediciones de desarrollo (CONGELADO antes de medir) · INV-01.01.10.03
Congelado el 13-12-2026 **antes** de ejecutar `prototipos/mediciones.py`. El código que mide está fijado por [Manifiesto_prototipos.sha256](Manifiesto_prototipos.sha256). **Historial de congelación:** un primer manifiesto se generó y la primera ejecución falló nada más empezar (la selección del subconjunto exigía la captura de registro cuando solo se pedía el catálogo físico; `KeyError`); **no se tomó ninguna medida**; se corrigió `contrato.py` (línea de `sel`) y se volvió a congelar antes de medir. El manifiesto vigente es el segundo. Son **mediciones de desarrollo (piloto)**, no la evaluación formal de 10.04.
## Entorno
Windows 11 Pro (10.0.26300), Intel64 Family 6 Model 186 (10 núcleos físicos / 12 lógicos), 15 GiB de RAM, Python 3.14.10 (CPython), `psutil` presente (solo se registra el entorno). Un único proceso; sin otras cargas intencionadas durante la medición; sin GPU ni paralelismo.
## Qué se mide
|Medida|Definición|Cómo|
|---|---|---|
|Coste común de contrato|generar las observaciones desde las capturas|`time.perf_counter()` por tamaño y repetición|
|Construcción|`construir(K, O)` de cada candidata|total, y desglose **común** (entidades, propiedades, índice propiedad-valor: `t_comun`) y **particular** (relaciones: `t_particular`)|
|Latencia de consultas|las 12 consultas Q = B01–B06b, B08, B09, B12, B14, B11 (su ejecución completa, incluida la adaptación común)|una medida por consulta y repetición (5 repeticiones)|
|Serialización|`serializar()`, tamaño en bytes (canónico, JSON sin comprimir), `deserializar()`|una medida por repetición|
|Actualización|`agregar()` de un segundo acto de captura del catálogo físico (mismo contenido, otro acto)|una medida por repetición|
|Memoria|`tracemalloc`: retenido y pico tras construir; pico durante las consultas; incluye una línea base «común» (solo entidades y propiedades)|**una** ejecución por tamaño y candidata en un pase aparte (tracemalloc distorsiona el tiempo y por eso no se usa en las medidas de tiempo)|
|Coste total|contrato común + construcción (+ consultas) por candidata|suma de las medidas individuales|
## Tamaños 25 % / 50 % / 100 %
Subconjunto **coherente**: las tablas físicas se ordenan por SHA-256 de su nombre; se toma el prefijo más corto cuyo cierre a **un salto de FK** (destinos de las claves foráneas) alcanza la fracción pedida de las 838 tablas. Se conservan **todas** las observaciones de esas tablas y de los modelos que se almacenan en ellas (campos, columnas, restricciones, índices, filas de metadatos y relaciones lógicas); no se conservan objetos cuyas referencias salgan del subconjunto sin destino. El mismo subconjunto sirve para las cuatro fuentes y para las tres candidatas. Las observaciones resultantes **no** son proporcionales (el cierre por FK arrastra tablas centrales): se registran el nº de observaciones y de entidades reales de cada tamaño.
## Algoritmos e índices (iguales en lo común; ver [Especificacion_candidatas.md](Especificacion_candidatas.md))
Común: dict sujeto→propiedades→valor→soportes y dict (tipo, propiedad, valor)→conjunto de sujetos (hash). Particular: A1 tablas por tipo de relación con índice hash por rol y punto fijo semi-ingenuo; A2 listas de adyacencia entrante/saliente por tipo de arista y BFS, instancias reificadas solo para aridad ≠ 2; A4 índice de incidencia nodo→tipo→(hiperarista, rol) y BFS por incidencia.
## Política de caché y orden
Sin caché de resultados entre consultas ni entre repeticiones; cada repetición construye instancias nuevas; el contrato se genera de nuevo en cada repetición; `gc.collect()` antes de cada medida; la caché del sistema de archivos queda activa (las capturas se leen al generar el contrato). **Orden:** las tres candidatas se ejecutan en orden **rotado** por repetición (A1·A2·A4, A2·A4·A1, A4·A1·A2, A1·A4·A2, A2·A1·A4) para repartir los efectos de orden y de calentamiento.
## Estadísticos y límites
Se registran **todas** las medidas individuales; los agregados (mediana, mínimo, máximo) se calculan sobre 5 repeticiones. 5 repeticiones no permiten intervalos de confianza fiables ni detectar diferencias pequeñas; los resultados son **orientativos**. Un solo equipo, un solo sistema operativo, un único valor de memoria por celda, tiempos de ~10⁻³ s afectados por la resolución del temporizador y por el planificador del sistema. No se mide el consumo del contrato común como memoria.
## Qué NO se compara
Latencias entre candidatas **no** se interpretan como propiedades de los formalismos: miden estas implementaciones en Python con estos índices.
