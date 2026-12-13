# Inventario de evidencias (06.07.07)

|Archivo|Contenido|
|---|---|
|`Protocolo.md`, `experimento.py`, `celdas.py`, `predicciones.py`, `analisis.py`|congelados (`Congelado.sha256`)|
|`laboratorio.py`|crea y destruye el laboratorio efímero; verifica el protocolo congelado y las fuentes|
|`Original.jsonl`|captura original de la serie (línea 1: preparación; 378 ejecuciones)|
|`Observaciones.jsonl`, `Preparacion.json`, `Bloques.sha256`|derivados de `Original.jsonl` con hash por ejecución|
|`Resultados.csv`, `Hipotesis.json`, `Matriz.md`|análisis (reproducible con `PYTHONHASHSEED=0`)|
|`Matriz_operaciones.md`, `Comparacion_ORM_PG.md`|generadas por `matriz.py`|
|`Pilotos/piloto1..4`|pilotos separados, no son evidencia|
|`Ejecucion.log`|registro de la serie|
|`Fuentes/`, `Fuentes.sha256`|copia de las fuentes de 06.07.06 (hash verificado contra el contenedor antes de ejecutar)|
|`verificar_evidencias.py`|0 fallos (hashes, orden, reproducción del análisis, pilotos)|
