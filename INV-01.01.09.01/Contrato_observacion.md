# Contrato conceptual de observación (09.01)
**No es el esquema definitivo del núcleo** (la identidad y la representación se formalizan en la fase 10). Define qué debe conservar una observación para ser **trazable, comparable y reconciliable**, y separa cuatro etapas.

## 1. Etapas separadas
|Etapa|Qué hace|Conserva|No debe|
|---|---|---|---|
|1 Captura original|guarda lo que devolvió la fuente, tal cual|bytes originales, hash, herramienta y versión|alterarse nunca|
|2 Normalización|quita lo efímero (OID, direcciones de memoria, orden) y unifica formas|regla aplicada y versión de la regla|decidir significado|
|3 Interpretación|asigna sujeto y propiedad con un vocabulario|regla de interpretación y versión|descartar la captura|
|4 Reconciliación|compara observaciones de fuentes distintas|ambas observaciones y la clase (coincide / diferencia explicada / no explicada / no comparable / no observado)|elegir «la correcta» ni borrar|

## 2. Campos de una observación
|Campo|Contenido|Ejemplo (`sale.order.line.order_id`, FK)|
|---|---|---|
|Sujeto|referencia a la entidad observada, con su identidad **local provisional** (instalación, esquema, tabla/columna o nombre) y, si procede, la identidad lógica|`inst:X / public.sale_order_line.order_id` y `sale.order.line.order_id`|
|Propiedad|vocabulario controlado (ver matriz de observabilidad)|`política de borrado física`|
|Valor|valor observado (y su tipo); puede ser **«desconocido»**|`cascade`|
|Estado de la observación|`observado` · `observado ausente` · `no observado` · `no observable por este método`|`observado`|
|Fuente|M-xx|catálogo PostgreSQL|
|Método|consulta/algoritmo y su versión|consulta de restricciones físicas, extractor v…|
|Contexto|usuario/rol, compañía, idioma, modo (lectura, copia), parámetros relevantes|rol `lector`, solo lectura|
|Alcance|instalación y revisión (módulos instalados + digest + versión de Odoo y PostgreSQL)|instalación X, revisión R|
|Revisión|identificador de la revisión observada|digest de módulos + versiones|
|Momento|instante de la captura|marca de tiempo|
|Evidencia original|referencia verificable a la captura (archivo, hash, posición)|`Extraccion_1_fisico.json` + SHA-256|
|Limitaciones|lo que la observación **no** demuestra|no demuestra qué registros resultarían afectados|
|Condiciones de comparabilidad|qué debe coincidir para comparar con otra observación (misma propiedad, mismo alcance, misma normalización)|misma versión de PostgreSQL y esquema|
|Procedencia derivada|si no es directa: las observaciones de que depende|—|

## 3. Reglas
1. **Ausencia ≠ inexistencia:** «no observado» y «no observable» son estados, no valores.
2. **Una observación no se sobrescribe**; un cambio crea otra observación de otra revisión.
3. **Contradicciones se conservan** como observaciones distintas con su fuente; la reconciliación es una capa aparte.
4. Lo efímero (OID, direcciones de memoria, orden de enumeración) se excluye de las huellas semánticas **pero se conserva en la captura original**.
5. Los artefactos del laboratorio llevan una marca de **origen** (`laboratorio`) para poder ofrecer recuentos con y sin ellos.
6. Una observación derivada (p. ej., un par de modelos) cita las observaciones base.
7. Nada de valores de datos de negocio ni de credenciales.
