# Decisión GO / NO-GO para la fase 10 (INV-00.04)
## Lista de preparación (las siete condiciones)
|#|Condición|Estado|Motivo|
|---|---|---|---|
|1|Repositorio reproducible dentro de su alcance público|**parcial**|corrección local (H-01) sin publicar; ver BL-02|
|2|Seguridad de publicación y recuperación verificadas|**no**|el escaneo de patrones y del historial no halló hallazgos, pero la copia cifrada y el aislamiento efectivo son bloqueos del titular|
|3|Requisitos históricos relevantes reconciliados|**parcial**|catálogo unificado de 80 REQ provisional; 122 históricos no localizados; series L/Rebind/VC/RC1/OBS sin revisar|
|4|Cobertura real de los extractores documentada|**sí**|[Matriz_extractores](Matriz_extractores.md)|
|5|Verificadores con pruebas negativas|**sí**|v2 detecta 8 de 8 mutaciones; los verificadores históricos 2 de 5 (3 defectos documentados, corregidos solo en v2); analizador congelado evaluado: 8 de 20 casos no detectados (7 de definición/esquema y la normalización hexadecimal)|
|6|Benchmark definido y congelado|**sí (propuesto)**|18 problemas con hash; falta aprobación y conjunto reservado (BL-01)|
|7|Alcance de v0.1 y criterios de aceptación|**parcial**|alcance propuesto en 09.01; criterios por requisito pendientes (AUD-05)|
Resultado: 3 sí, 3 parciales, 1 no. **Esta lista no certifica el cierre**: ninguna condición se declara cumplida por obtener cero fallos documentales.
## Decisión
- **Fase 10 (comparación de representaciones): GO CONDICIONADO.** No requiere estudiar de nuevo el ORM. Puede comenzar cuando el titular (a) apruebe o ajuste el benchmark y registre el compromiso del conjunto reservado (BL-01) y (b) autorice publicar la corrección de reproducibilidad (BL-02). Hasta entonces, **no iniciar**.
- **Implementar Odoo Graph Core v0.1: NO-GO.** Bloqueos BL-03 a BL-09 (reconciliación por definición efectiva, consistencia temporal, identidad de revisión, cobertura real del extractor, requisitos históricos, licencia, recuperación y aislamiento).
- **Ejecutar operaciones empresariales: NO-GO** (BL-10, BL-11).
**Justificación.** La fase 10 compara representaciones con problemas fijos: ya existe el conjunto de problemas y las capturas; los fallos hallados limitan sobre todo **cómo se mide** (verificadores y reconciliador) y **qué se publica**, no el conocimiento fundacional. Pero el benchmark no puede declararse independiente sin el conjunto reservado, y la evidencia pública sin la corrección H-01 no es reproducible por terceros.
