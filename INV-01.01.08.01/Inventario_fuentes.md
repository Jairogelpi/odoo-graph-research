# Inventario de fuentes (08.01)
|Fuente|Qué aporta|Estado|
|---|---|---|
|`Fuentes/*.py` + `Fuentes.sha256`|código de Odoo leído (15 archivos), con hash|verificado contra el contenedor|
|`../INV-01.01.07.01/Extraccion_1.json`, `Extraccion_2.json`|registro, metadatos y FK (de 07.01); no incluyen tipos de columna, PK completas ni índices|reinterpretadas, no modificadas|
|`../INV-01.01.07.01/Resultados.json`, `Posthoc.json`, `Adicional.json`|análisis de 07.01|sin cambios|
|Catálogo de PostgreSQL (tipos, `NOT NULL`, PK, índices, secuencias, vistas)|**no observado en esta fase**|a extraer (protocolo propuesto)|
