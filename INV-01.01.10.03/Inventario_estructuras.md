# Inventario de estructuras e índices (100 %, código v2) · INV-01.01.10.03
|Estructura|A1|A2|A4|Compartida|
|---|---|---|---|---|
|Entidades|42 960|42 960|42 960|sí|
|Sujetos con propiedades|42 959|42 959|42 959|sí|
|Índice propiedad-valor (tipo, propiedad, valor)|29 521|29 521|29 521|sí|
|Tablas de relación|12|—|—||
|Filas de relación|59 198|—|—||
|Índices por rol (tablas hash sujeto→filas)|86 410|—|—||
|Aristas|—|60 275|—||
|Nodos de instancia reificados (aridad ≠ 2)|—|359|—||
|Listas de adyacencia (entrante+saliente por tipo)|—|87 846|—||
|Hiperaristas|—|—|59 198||
|Nodos incidentes|—|—|44 152||
|Entradas de incidencia (hiperarista, rol)|—|—|119 114||
|Índice por tipo de relación (v2)|—|sí|sí|(A1 lo es por construcción)|
Observaciones totales: 624 671 (518 081 propiedades, 59 198 relaciones, 47 391 declaraciones de entidad). Tipos de relación observados: `contiene`, `define`, `restringe`, `referencia`, `almacena_en`, `declarado_en`, `apunta_a`, `almacena_columna`, `relacion_m2m` (aridad 4), `reflejado_en`, `hereda`, `inversa_de`.
Algoritmos: ver [Especificacion_candidatas.md](Especificacion_candidatas.md). Memoria por estructura: [Resultados_desarrollo §5](Resultados_desarrollo.md).
