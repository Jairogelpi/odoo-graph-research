# Protocolo del experimento M10 (memoria de la ingesta) — congelado antes de ejecutar

**Pregunta (M10).** ¿Cómo escala la memoria de `ingerir` (Odoo Graph Core, commit de producto `186af37`) con el tamaño de la captura, y un procesamiento por trozos conserva el resultado y reduce el pico sin coste de tiempo inaceptable?

**Sistema evaluado.** (i) **actual**: `odoo_graph_core.observation.ingesta.ingerir` sin modificar (entrada = lista materializada de observaciones validadas). (ii) **trozos**: `ingesta_trozos.ingerir_por_trozos` (variante experimental; mismas reglas de identidad/hash; entrada = iterador; trozos de 10 000 y 50 000; una transacción por captura). El Core no se modifica.

**Datos.** La captura pública mayor de 07.01/08.02 (`cap:93ee10e40478`, 202 152 observaciones, JSONL de 35 494 622 B, SHA-256 `5793240972a08d0bacb74ce63cf09f84210dfeeaed8121cbc8281dca65e9ffa6`). Tamaños N = prefijos de las N primeras observaciones: 10 000, 25 000, 50 000, 100 000, 202 152. Capturas con clave distinta por corrida y **base nueva por corrida** (copia de una plantilla migrada), de modo que no haya deduplicación entre corridas.

**Diseño.** actual: 5 N × 5 repeticiones = 25 corridas. trozos(10 000): N ∈ {25 000, 50 000, 100 000, 202 152} × 5 = 20. trozos(50 000): N ∈ {100 000, 202 152} × 5 = 10. Total 55 corridas + 2 de calentamiento descartadas. Orden aleatorizado con semilla 20261214. Cada corrida en un **proceso Python nuevo**. Se registran versiones (Python, psycopg, pydantic, PostgreSQL, imagen Docker), RAM total/libre, commit del producto.

**Métricas (por corrida).** RSS (conjunto de trabajo de Windows) inicial tras importar; RSS tras materializar la entrada; **pico RSS en la ventana de ingesta** (muestreo cada 20 ms); pico del proceso (PeakWorkingSetSize); RSS final tras `gc`; **pico incremental** = pico de ventana − RSS inicial; volumen procesado (observaciones recibidas/únicas, bytes de entrada, incremento del tamaño de la base); tiempo de entrada, de ingesta y total; memoria del contenedor PostgreSQL (`docker stats`, ~1 s, **secundaria y burda: sin criterio de decisión**); en la corrida 1 de cada celda: huella de equivalencia (hash del conjunto de `obs_hash`, recuentos de tablas) y verificación de integridad (divergencias = 0).

**Hipótesis (fijadas).**
- **H1 (crecimiento, variante actual):** el pico incremental crece linealmente con N: regresión lineal sobre las 25 corridas con **R² ≥ 0,95 y pendiente > 0**.
- **H2 (efecto de trozos):** para N ≥ 100 000, mediana del pico incremental de trozos(10 000) **≤ 50 %** de la de actual al mismo N, y pendiente de trozos(10 000) **≤ 25 %** de la de actual.
- **H3 (equivalencia):** para cada N con huella, trozos y actual dan el **mismo** hash de observaciones y los mismos recuentos; divergencias = 0 en todas.
- **H4 (tiempo):** para N ≥ 100 000, mediana del tiempo total de trozos **≤ 1,25 ×** la de actual.
- **H5 (variabilidad):** coeficiente de variación del pico por celda **< 10 %**; si ≥ 10 % se informa y no se interpretan diferencias menores que el rango (mín–máx) de la celda.

**Reglas de interpretación (fijadas antes).**
- Si H1 se cumple → se cuantifica el consumo de la variante actual (MB por 1 000 observaciones, con su incertidumbre) **solo dentro de N ≤ 202 152**.
- Si el pico total de actual a N = 202 152 es ≤ 2 GiB y H1 se cumple → «dentro de este alcance no se requiere límite ni lotes»; no se extrapola.
- Si H2, H3 y H4 se cumplen → trozos es una **alternativa equivalente con menor memoria** para considerar en el Incremento 2 (no se adopta automáticamente).
- Si **H3 falla** → la variante se descarta y se documenta el defecto. Si H1 falla, o H5 impide separar efectos → **M10 permanece como incertidumbre explícita**.
- **Prohibido** extrapolar a más de 202 152 observaciones, a otros contratos o datos, otras versiones, otras máquinas o Linux (la medida es el conjunto de trabajo de Windows).
- **Exclusiones:** calentamientos; corridas con error o omitidas por memoria libre < 1,5 GB (se listan con su causa; no se repiten selectivamente). Ninguna corrida se descarta por su valor.
- **Sin cambios al protocolo ni al código tras empezar.** Una corrida fallida de infraestructura se informa; si el fallo afecta a ≥ 3 corridas de una celda, la celda se declara no concluyente.

**Control.** Sin otras tareas pesadas durante la ejecución; se registra la RAM libre inicial; PostgreSQL en contenedor ya iniciado (misma instancia durante todo el experimento); una sola máquina (Windows 11, 15,7 GB). **Limitaciones declaradas:** una máquina, un contrato y una captura; RSS de Windows (incluye memoria compartida/asignador); n = 5 por celda; el pico del servidor solo se muestrea burdamente; el efecto del recolector y del asignador de Python puede introducir ruido.
