# Inventario de componentes reutilizables (09.01)
|Componente|Origen|Estado|Qué falta antes de usarlo en el núcleo|
|---|---|---|---|
|Extractor del catálogo físico|[extraer_fisico.py](../INV-01.01.08.02/extraer_fisico.py)|**reutilizable**|salida con contrato de observación; parametrizar esquemas; manejo de versiones de PostgreSQL ≠ 17|
|Extractor de metadatos|[extraer_metadatos.py](../INV-01.01.08.02/extraer_metadatos.py)|**reutilizable**|ídem; filas por observación|
|Extractor del registro|[extraer_registro.py](../INV-01.01.08.02/extraer_registro.py)|reutilizable con reservas|rol de solo lectura; normalizar direcciones de memoria en origen; revisar dependencias del código de Odoo cargado|
|Extractor topológico (07.01)|[extraer.py](../INV-01.01.07.01/extraer.py)|reutilizable|unificar con el extractor del registro (comparten la carga del registro)|
|Analizador/reconciliador|[analizar.py](../INV-01.01.08.02/analizar.py)|**rediseño parcial**|las reglas de reconciliación (F1–F12) están acopladas a las predicciones y a una instalación; extraer reglas como datos|
|Clasificación en cinco clases|08.02|**reutilizable como concepto**|añadir «observado ausente» frente a «no observado»|
|Normalización (sin OID, sin direcciones de memoria, orden estable)|08.02 + post hoc|reutilizable|integrar en el normalizador, no en el análisis|
|Verificadores y manifiestos|`verificar_*.py`|reutilizable|—|
|Laboratorio desechable|`laboratorio.py`|**del laboratorio**|se conserva como arnés de pruebas, no como parte del producto|
|Módulos `odoograph_*` / `inv00_lab`|fases previas|**artefactos del laboratorio**|identificar siempre; excluir de recuentos «sin instrumentación» ([Artefactos](Artefactos_laboratorio.json))|
|Matriz de excepciones X01–X18|08.01/08.02|reutilizable como casos de prueba|—|
