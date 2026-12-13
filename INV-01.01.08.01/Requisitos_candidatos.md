# Requisitos candidatos (08.01)
|ID|Requisito candidato|Evidencia|
|---|---|---|
|REQ-FIS-01|Mantener identidades lógica y física independientes con correspondencias explícitas (cardinalidad, condición, evidencia); nunca identificar modelo=tabla, campo=columna, relación=FK.|X01–X06|
|REQ-FIS-02|Identificar una FK por (esquema, tabla, columnas origen, tabla destino, columnas destino, acción de borrado y de actualización, tipo de coincidencia, diferible, validada, nombre).|X11|
|REQ-FIS-03|No usar OID como identidad persistente; solo como clave de unión dentro de una extracción.|X14|
|REQ-FIS-04|Reconciliar registro, metadatos persistidos y catálogo físico clasificando correspondencia, diferencia esperada, discrepancia sin explicar y no comparable.|Protocolo §4|
|REQ-FIS-05|Tratar «declarado» y «existente» como estados distintos para restricciones e índices.|X08, X09|
|REQ-FIS-06|Extraer solo el catálogo, sin filas de negocio ni definiciones de vistas (hash), en un entorno de solo lectura.|Protocolo §1|
