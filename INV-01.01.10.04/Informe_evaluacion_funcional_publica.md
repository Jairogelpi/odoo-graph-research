# INV-01.01.10.04 · Bloque A · Informe de la evaluación pública
Alcance: solo bloque A. **No se ha abierto el conjunto reservado, no se selecciona arquitectura y no se implementa Odoo Graph Core.** Código congelado: commit `9175500` (manifiesto [Manifiesto_congelacion.sha256](Manifiesto_congelacion.sha256)); ejecución desde un **clon limpio** de ese commit.
## 1. Comprobaciones previas a la congelación (solicitud §1)
|#|Cuestión|Resolución|Evidencia|
|---|---|---|---|
|a|Identidad independiente del orden de capturas|Identidad **siempre** `(instalación, tipo, clave)` = `tipo:clave` + U+001F + instalación; sin instalación por defecto ligada a la primera captura; U+001F prohibido en nombres (sin colisiones por concatenación; se prueba con `x@y`)|E01, E02 (14/14 pasan en v4; fallan en v3)|
|b|Aislamiento de instalación y revisión|Ámbito explícito o instalación única; si no, **`Abstencion`**. Cobertura, selección, correspondencias, constituyentes y reconciliación respetan ámbito y revisión|E03, E04|
|c|Determinismo permutando observaciones **y** capturas de varias instalaciones|Diferencial con 3 instalaciones y permutación aleatoria e inversa de ambas listas: 60 semillas, 0 discrepancias en A1, A2, A4|[Diferencial_v4.json](resultados/Diferencial_v4.json)|
|d|G01 como post hoc|19 con criterio previo + 1 post hoc, informados por separado (campo `criterio_previo`)|reconciliación §3|
|e|Oráculo suplementario B06a|[Oraculo_suplementario_B06a.json](Oraculo_suplementario_B06a.json): 48 campos con motivo (40 `company_dependent`, 8 `ir.actions.actions`), calculado por [procedimiento independiente](oraculo_B06a_independiente.py) desde las capturas; cruza con el oráculo congelado (48, muestra de 5, 8+40). El evaluador lo exige y **rechaza la permutación de motivos** que el oráculo original no podía rechazar (44/44 pruebas negativas correctas)|[Evaluador_negativas_v4.json](resultados/Evaluador_negativas_v4.json)|
|f|Dirigida vs descubrimiento|Cada prueba lleva campo `modalidad` (dirigida / descubrimiento / mixta); B09 recibe las 7 columnas del oráculo (dirigida)|[Resultados_desarrollo_v4.json](resultados/Resultados_desarrollo_v4.json)|
|g|Evidencia vs latencia|La verificación de hashes de B14 (re-hash de archivos) se hace en `ver_B14`, fuera de `calc`; se mide por separado (`evidencia_B14_s`)|mediciones|
## 2. Resultados funcionales (ejecutados en el clon limpio, sin parchear)
|Prueba|Resultado|
|---|---|
|Unitarias|14/14|
|Reproducción de defectos (D01–D10 + E01–E04)|14/14 en v4 (en v3: fallan las 4 E y D05, D09 bajo las nuevas pruebas)|
|Diferencial contra referencia independiente|60 semillas × 3 candidatas, 0 discrepancias|
|Evaluador, pruebas negativas|44/44|
|Benchmark rev.2 completo, verificación estricta (A1, A2, A4)|todas las pruebas obligatorias y de medición pasan (B01–B06b, B08, B09, B12, B14, B18, B11, B13) · futuras sintéticas B07, B15, B16, B17: pasan · B10 (comparación entre capturas con adición/eliminación/modificación): pasa tras corregir el arnés (§5)|
|Fidelidad (B19, B20, B23)|pasa en las tres; hashes iguales; ida y vuelta de respuestas y reserialización estables|
|Determinismo|20 reconstrucciones equivalentes; permutación de observaciones y capturas (§1c)|
|Incorporación de observaciones|`agregar` equivale a construir de una vez (diferencial)|
|Extensibilidad (B16)|consulta nueva OK; 0 pruebas previas rotas; 0 líneas de candidata modificadas|
|Reconciliación de mutaciones históricas|**19/19 con criterio previo + 1/1 post hoc (G01)** en visibilidad, identificación, clasificación y justificación, en A1, A2 y A4|
|`no comparable`|cobertura parcial, revisiones distintas sin indicar y revisión indicada: correcto en las tres|
**Clases:** obligatorio v0.1 (B01–B06b, B08, B09, B12, B14, B18, B19, B20, B23); futuro (B07, B10, B11, B13, B15, B16, B17); exploratorio (diferencial, extensibilidad, reconciliación en cuatro criterios); post hoc (G01). La equivalencia observada entre candidatas es **evidencia finita sobre estas entradas, no una demostración general**; la reconciliación **no discrimina** entre candidatas.
## 3. Rendimiento formal (un solo equipo)
Equipo: Windows 11, 10 núcleos físicos/12 lógicos, 15,7 GiB, Python 3.14.10. **Una sola máquina; no se afirma una evaluación en dos equipos** (enmienda del protocolo antes de medir: [Protocolo_formal_v3.md](Protocolo_formal_v3.md)). 270 mediciones de tiempo (30 repeticiones × 3 tamaños × 3 candidatas, 6 permutaciones × 5) y 45 de memoria (5 ejecuciones independientes por combinación), todas conservadas en [Mediciones_formal.json](resultados/Mediciones_formal.json). Todas las respuestas medidas coincidieron con el oráculo del subconjunto; ida y vuelta correcta en las 270.
**Aviso fundamental:** las mediciones de **tiempo** muestran **deriva del entorno** ([Deriva_temporal.md](resultados/Deriva_temporal.md)): la mediana de construcción cambia abruptamente por bloques e igual en las tres candidatas (p. ej. 50 %: 3,4 s → 1,3 s; 100 %: 2,1 s → 5,9 s), y el 50 % sale más rápido que el 25 %. Es consistente con cambios de estado del equipo (frecuencia/energía/carga ajena), cuya causa no se ha comprobado. Por tanto **los tiempos absolutos y su comparación entre tamaños no son interpretables**; las diferencias **emparejadas dentro de cada repetición** son más robustas, pero también están afectadas. Los datos no se han depurado ni descartado.
**Memoria** (menos sensible a esa deriva), medianas: RSS tras construir 25/50/100 %: A1 256/375/541 MB, A2 266/389/562 MB, A4 265/388/562 MB. Asignaciones de Python retenidas al 100 %: A1 320 MB, A2 347 MB, A4 350 MB (n = 5 por combinación). Tamaño serializado al 100 %: A1 82,2 MB, A2 84,3 MB, A4 84,4 MB.
**Análisis predeclarado** ([Analisis_comparativo.md](resultados/Analisis_comparativo.md)): de 135 comparaciones emparejadas, 4 son significativas **y** prácticamente relevantes: construcción particular al 25 % (A1 ≈ 50 % más rápida que A2 y A4, esperable porque A2/A4 construyen más estructuras) y serialización al 100 % (A1 ≈ 10–13 % más lenta que A2/A4, afectada por la deriva); 29 significativas no relevantes; 102 ni lo uno ni lo otro. Con n = 5 las asignaciones no pueden alcanzar significación (p mínima 0,0625). **No se selecciona ganadora**, no se crean ponderaciones ni umbrales posteriores, y nada se atribuye a los formalismos en general (se comparan tres implementaciones concretas sobre una capa común).
## 4. Desviaciones declaradas
1. Primera congelación `6da2e26` descartada: su ensayo rápido mostró B10 falso por un defecto **del arnés** (identificadores con sufijo de instalación sin `ext()`); corregido y recongelado (`9175500`) antes de medir. Ver [Registro_refreeze.md](Registro_refreeze.md).
2. La ejecución completa **no salió de un único guion**: el paso de oráculos terminó, pero detuve por error el orquestador al empezar las mediciones; se reanudaron solo las mediciones y el análisis con el mismo código congelado ([nota](resultados/nota_reanudacion.txt)). El cálculo de oráculos duró 10 978 s de reloj porque el equipo estuvo suspendido durante horas (no afecta a su contenido).
3. Los resultados se copiaron del clon al repositorio **sin modificación**; el clon se ejecutó con Python 3.14.10 sobre el equipo descrito.
## 5. Para el evaluador independiente
Paquete en [Paquete_evaluador_reservado](Paquete_evaluador_reservado/README.md) (código congelado, interfaz pública, formato de resultados, ejemplo mínimo, manifiesto; sin material reservado).
