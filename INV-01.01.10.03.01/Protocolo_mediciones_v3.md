# Protocolo de las mediciones piloto v3 (congelado antes de medir) · INV-01.01.10.03.01
**Objetivo único:** comprobar que el arnés mide lo que dice medir. Estas mediciones **no** son resultados comparativos ni sirven para elegir arquitectura.
|Aspecto|Decisión|
|---|---|
|Código|fijado en [Manifiesto_prototipos_v3.sha256](Manifiesto_prototipos_v3.sha256) (se generó antes de medir); si algún archivo cambia, se regenera y se repite la medida|
|Equipo|el mismo de [Protocolo_mediciones](../INV-01.01.10.03/Protocolo_mediciones.md) (Windows 11 Pro, 10 núcleos físicos / 12 lógicos, 15 GiB RAM, Python 3.14.10); se registran de nuevo en cada ejecución|
|Aislamiento|**un proceso nuevo por (tamaño, candidata, repetición, modo)** lanzado por `mediciones_v3.py`; no comparten memoria ni estado|
|Calentamiento|una pasada de consultas **descartada** antes de la pasada medida; la construcción se mide en frío (proceso nuevo)|
|Caché|las candidatas no tienen caché propia; `gc.collect()` antes de cada medida|
|Orden|rotación por repetición: (A1,A2,A4) y (A4,A2,A1); el formal exige las 6 permutaciones|
|Tamaños|25 % y 100 % (subconjuntos coherentes por cierre de FK a un salto, como en 10.03); los oráculos de 25/50/100 % están preparados en [Oraculos_subconjuntos.json](Oraculos_subconjuntos.json)|
|Repeticiones|2 (suficientes para ver que el arnés separa y repite; **no** para inferir)|
|Fases separadas|lectura de capturas · lectura+contrato · construcción total · construcción común/particular (**capturadas antes de cualquier actualización**) · consulta (solo `calc_Bxx`) · verificación (aparte, no entra en la latencia) · serialización · deserialización · actualización|
|Memoria|**RSS** y **pico del conjunto de trabajo** (psutil, proceso hijo) como una métrica; **asignaciones de Python** (`tracemalloc`) como otra, en una ejecución aparte sin medir tiempos|
|Corrección|cada respuesta de cada candidata se compara por SHA-256 con el oráculo del subconjunto (referencia independiente) fuera de la medición|
|Valores|se guardan sin redondear; agregados: mediana, mínimo y máximo|
**Limitaciones declaradas:** 2 repeticiones; un equipo; el RSS incluye el intérprete y los datos del contrato; tracemalloc no ve asignaciones fuera del asignador de Python.
