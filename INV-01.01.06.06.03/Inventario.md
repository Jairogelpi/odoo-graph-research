# Inventario · INV-01.01.06.06.03

|Archivo|Papel|
|---|---|
|[Protocolo.md](Protocolo.md)|protocolo congelado (hash en `Congelado.sha256`)|
|`experimento.py`|código experimental congelado|
|`laboratorio.py`|orquestador del laboratorio efímero aislado|
|`Congelado.sha256`|hashes de protocolo y código|
|`Original.jsonl`, `Observaciones.jsonl`, `Preparacion.json`, `Bloques.sha256`, `Ejecucion.log`|capturas originales (no se modifican)|
|`analisis.py`|criterios del protocolo §6 sobre las capturas → `Resultados.csv`, `Hipotesis.json`|
|`matriz.py`|genera [Matriz.md](Matriz.md)|
|[Informe.md](Informe.md)|informe científico|
|`verificar_evidencias.py`|verifica hashes, orden, reproducibilidad del análisis y la matriz|
|`Piloto/`|piloto 3 (no es evidencia)|

Fuentes de Odoo: las de 06.01 (`Fuentes.sha256`, verificadas por `laboratorio.py`).
