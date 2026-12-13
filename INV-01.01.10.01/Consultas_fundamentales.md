# Catálogo de consultas fundamentales (INV-01.01.10.01)
Una consulta es *q* : estado → respuesta ∪ abstención, con soporte σ(*q*) (observaciones y evidencias). Toda respuesta declara alcance (instalación, revisión, contexto) y, cuando procede, estado epistémico. Fuente de casos: [benchmark rev.2](../INV-00.04.01/Benchmark_representacion_rev2.md). **v0.1** = obligatoria; **F** = extensibilidad futura.
|Familia|Forma general|Ejemplos del benchmark|Respuestas posibles|v0.1|
|---|---|---|---|---|
|**C1 Estructural**|propiedades y vecindad de una entidad; enumeraciones exactas por criterio|B03 (tablas modelo+M2M), B04 (heredados), B05 (inverso), B06a/b, B12 (definición de índice)|valor / conjunto exacto / abstención|**Sí**|
|**C2 Identidad**|¿a = b?, ¿a ≡ b?, ¿a ↔ b?; entidades constituyentes de un concepto|B01 (6+2), B02 (almacenamiento compartido), B18 (colisión)|igualdad, equivalencia, correspondencia (con cardinalidad), `no observado`|**Sí**|
|**C3 Procedencia**|¿quién afirma *p*? cadena afirmación → observación → captura → hash|B14|conjunto de fuentes con su valor; verificación de hash|**Sí**|
|**C4 Reconciliación**|clase de la comparación entre fuentes para (sujeto, propiedad)|B08 (discrepancia no explicada, sin afirmar existencia actual), B09 (no observado)|{coincidencia, diferencia esperada, discrepancia no explicada, no comparable, no observado}|**Sí**|
|**C5 Temporal**|diferencia entre revisiones; clasificación de un cambio|B10 (diff de 6), B17 (a/b/c)|conjunto de diferencias; contradicción / cambio explicado / indeterminado|**F** (en v0.1, cada revisión es un estado; el diff exacto es deseable)|
|**C6 Inferencia**|conclusión derivada con regla y premisas; abstención si falta una premisa|B11 (alcanzabilidad por cascada), B07 (cierre de recálculo)|conclusión + estado + validez; abstención|**F** (B11 *v0.1 como consulta estructural de alcanzabilidad etiquetada «posible»*)|
|**C7 Impacto potencial**|conjunto de entidades alcanzables por relaciones declaradas, clasificado posible/observado|B11|conjunto con clase «posible»; «efecto observado» = `no observable`|**F**|
|**C8 Estado operacional**|estado de una operación y de cada capa (intención, ejecución, efecto, resultado)|B15|estado de dominio finito; `indeterminada`|**F**|
|**C9 Autorización**|¿puede *x* hacer *a* sobre *r*?|B13|`no observable` hasta disponer de captura de permisos|**F**|
|**C10 Cobertura/abstención**|¿qué parte del universo fue observada?; ¿por qué no hay respuesta?|B09; matriz [cobertura](../INV-00.04/Matriz_extractores.md)|cobertura declarada, motivo|**Sí**|
## Propiedades comunes de toda consulta
1. **Exactitud:** igual a la referencia calculada fuera de la representación (B01–B18 con [esperados](../INV-00.04.01/Benchmark_esperados.json)).
2. **Abstención explícita**; nunca nulo ambiguo.
3. **Soporte verificable** (hash).
4. **Independencia del orden** de captura y de construcción.
5. **Conservación de consultas bajo reificación** (ver [relaciones](Relaciones_dependencias.md)).
## Qué no es una consulta de v0.1
Ejecución de operaciones, recálculo real, evaluación de permisos, recuperación semántica de lenguaje natural, análisis de código. Quedan para extensión.
## Necesarias para v0.1 (resumen)
C1, C2, C3, C4, C10 y la parte estructural de C6/C7 etiquetada «posible».
