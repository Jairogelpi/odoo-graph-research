# Inventario de la reorganización de evidencias · INV-01.01.06.05.05.04

12 de diciembre de 2026 · general (sin contenido sensible).

## 1. Antes de los cambios

Se calculó el manifiesto SHA-256 de los 49 ficheros de 05.03 y 05.04 (`Confidencial/Manifiesto_previo_reorganizacion.sha256`) **antes** de mover nada.

## 2. Clasificación y destino

|Conjunto|Contenido|Destino|
|---|---|---|
|Capturas originales|`Observaciones.jsonl`, `Original.jsonl`, `Preparacion.json`, `Resultados.csv`, `Hipotesis.json`, `Piloto/`|`Confidencial/Capturas_05.03/`|
|Código y protocolo íntegros|`experimento.py`, `Protocolo.md`, `analisis.py`, `matriz.py`, `verificar_evidencias.py`, `Bloques.sha256`, `Congelado.sha256`, `laboratorio.py` (copias idénticas)|`Confidencial/EXP-5502_integro/` (los cinco primeros y `Bloques.sha256` ya no están en 05.03)|
|Seguridad|revisión íntegra, contexto de autorización, protocolo de reproducción, borrador al proveedor, evidencia extraída, originales previos a la depuración|`Confidencial/`|
|Herramientas confidenciales|`verificar_confidencial.py`, `generar_matriz.py`, `preservar_evidencia.py`, `crear_copia_cifrada.sh`|`Confidencial/herramientas/`, `Confidencial/`|
|General depurado|Informe, Matriz, Inventario, `Protocolo_depurado.md`, `Bloques_general.sha256`, `Revision_general.md`, `Cierre.md`, `verificar_general.py`|05.03 y 05.04|

Versiones depuradas **independientes**: ninguna captura se modificó. Los originales de Informe y Matriz previos a la depuración están en `Confidencial/Originales/`.

## 3. Fuentes de referencia de dependencias

`laboratorio.py` y `verificar_*` dependían de rutas de 05.03: adaptadas por herramientas nuevas, sin tocar los originales. `matriz.py` regeneró `Matriz.md` idéntica.

## 4. Verificadores

|Verificador|Ámbito|Resultado de esta sesión|
|---|---|---|
|`verificar_general.py`|documentación general, enlaces, términos sensibles, exclusión, ACL|ver [Cierre](Cierre.md)|
|`verificar_confidencial.py`|integridad de originales, capturas, fuentes, reproducción de resultados|ver [Cierre](Cierre.md)|
