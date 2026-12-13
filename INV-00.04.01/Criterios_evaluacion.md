# Criterios de evaluación de las representaciones
Mismas entradas y consultas para todas; resultados y herramientas con versión registradas; **ninguna representación se selecciona aquí**. Las dimensiones sin umbral absoluto se comparan entre candidatas (para no favorecer a ninguna).
|Dimensión|Qué mide|Medida y unidad|Método|¿Aprueba/suspende en v0.1?|
|---|---|---|---|---|
|Conservación de información|¿Se puede reconstruir lo observado?|B19: igualdad de SHA-256 de la serialización canónica del inventario|reconstrucción desde la representación|**Sí** (exacta)|
|Exactitud de consultas|¿Responde correctamente?|% de aciertos exactos en las pruebas V|comparación con `Benchmark_esperados.json`|**Sí** (100 %)|
|Trazabilidad|¿Cada afirmación remite a su captura?|% de respuestas con archivo + hash verificable|B14 y comprobación automática|**Sí** (100 %)|
|Determinismo|¿Mismo resultado con mismas entradas, y con entradas permutadas?|B20: nº de hashes distintos (debe ser 1)|3 construcciones|**Sí**|
|Complejidad de implementación|¿Cuánto cuesta construirla y entenderla?|líneas de código del cargador y de la capa de consulta; nº de conceptos de tipo/relación; nº de dependencias externas|conteo automático + lista de conceptos|No (comparativa; se publica)|
|Latencia|Tiempo de respuesta|p50 y p95 en ms del conjunto Q, por tamaño (25 %, 50 %, 100 %)|5 repeticiones, mismo equipo|No (B21)|
|Consumo de memoria|Pico al construir y consultar|MiB de pico de memoria residente|misma herramienta de medida para todas|No (B22)|
|Extensibilidad|Coste de añadir un tipo de entidad|B16: definiciones modificadas, pruebas rotas, líneas y conceptos nuevos|antes/después|**Sí** solo la condición «0 definiciones de identidad y procedencia modificadas»|
|Serialización y reconstrucción|¿Sobrevive a ida y vuelta?|B23: diferencias en respuestas antes/después|12 consultas|**Sí** (0 diferencias)|
**Informe de cada candidata:** tabla por dimensión + lista de consultas que **no** puede expresar + coste de implementación. **Desempate:** ninguna dimensión pondera por sí sola; la decisión final es humana y se documenta con los resultados completos. **Medidas y umbrales** no se modifican tras ver resultados.
