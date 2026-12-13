# Diferencias entre v1, v2 y v3 · INV-01.01.10.03.01
|Aspecto|v1 (commit 85c7c6b, medido)|v2 (mismo commit)|v3 (esta revisión)|
|---|---|---|---|
|Estado|prototipos medidos con el protocolo congelado|índice por tipo en A2/A4; revisiones distintas no se mezclan|corrige D01–D10; evaluador estricto; referencia independiente|
|Roles de relaciones binarias|A2 los perdía|igual|conservados en las tres|
|Navegación n-aria|A2 mezclaba tipos|igual|filtrada por tipo; participantes repetidos y orden conservados|
|Alcanzabilidad|A2 devolvía vacío fuera de `origen→destino`|igual|genérica sobre roles; `NoSoportado` definido|
|Identidad|sujeto sin instalación|igual|(instalación, sujeto); esquema en la clave|
|Respaldo|`B` por valores distintos|igual|Belnap por valor; `I` para incompatibles; hipótesis y abstención separadas|
|Cobertura|global|global|por revisión/instalación; «no comparable»|
|Comparación entre representaciones|entidades y propiedades|igual|+ relaciones, clase, justificación, comparabilidad|
|Reconciliación de existencia|por nombre|por nombre|identidad física (esquema, tabla, nombre)|
|Evaluador|recuentos en B06a, B09, B18; B02 sin lista; B12 sin copia mutada|igual|verificación completa; 44 pruebas negativas del evaluador|
|Verificación frente a referencia|ninguna (las tres coincidían entre sí)|ninguna|diferencial contra implementación simple (60 semillas)|
|Mediciones|columnas común/particular leídas tras actualizar; 25 % y 50 % sin oráculo; 1 proceso|igual (suplemento de consultas)|un proceso por medida; calentamiento; RSS y asignaciones separadas; oráculos de subconjunto; verificación fuera de la latencia|
**Qué se conserva intacto:** `INV-01.01.10.03/` (código v1/v2, manifiestos, mediciones y resultados), el benchmark rev.2, su hash y los documentos históricos.
**Qué conclusiones de 10.03 siguen en pie:** las tres implementaciones pasan las pruebas obligatorias y las futuras; la reconstrucción exacta del inventario; la serialización estable. **Cuáles se matizan:** «equivalentes observadas» solo tenía fuerza porque no se comparaban con una referencia; «las 20 mutaciones se detectan» pasa a ser una afirmación de **visibilidad** en el reconciliador v3, con identificación, clasificación y justificación evaluadas por separado; las latencias de v1/v2 incluyen una comparación de evaluador que no distingue consulta de verificación y **no deben citarse** como latencia de consulta.
