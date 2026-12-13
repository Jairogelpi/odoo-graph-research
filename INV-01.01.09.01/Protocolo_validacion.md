# Protocolo de validación propuesto (09.01) — NO ejecutado
Evaluación acotada de los mecanismos de adquisición (observadores estructurales M-02/M-03/M-04 + normalización + reconciliación), **antes** de implementar el núcleo. Debe congelarse (con hashes) antes de ejecutarlo, en una investigación posterior autorizada.

## 1. Conjuntos
|Conjunto|Contenido|Uso|
|---|---|---|
|Desarrollo|capturas de [07.01](../INV-01.01.07.01/Extraccion_1.json) y [08.02](../INV-01.01.08.02/Inventario.md)|diseñar y depurar el extractor/normalizador|
|Reservado|otra instalación compatible (misma versión mayor de Odoo y PostgreSQL; distinto conjunto de módulos; sin artefactos del laboratorio)|evaluación independiente única|
**Condiciones del reservado:** el titular lo designa; se registra **solo** su descripción (versión, nº de módulos aproximado, autorización) y un hash del compromiso antes de cualquier acceso; **no se accede ahora**. Si no existe una instalación compatible, la validación independiente queda **no realizada** y se informa como límite. Con una sola instalación reservada, el resultado vale como un punto, no como generalización.

## 2. Dimensiones y criterios (a fijar en el protocolo congelado)
|Dimensión|Medida|Criterio propuesto (provisional)|
|---|---|---|
|Cobertura|fracción de propiedades de la matriz (modos D/C) obtenidas por modalidad; lista de las no observadas|toda propiedad D/C con estado explícito; ninguna «omisión silenciosa»|
|Reproducibilidad|dos extracciones independientes → inventario normalizado idéntico|huellas idénticas tras normalizar; **diferencias solo efímeras** documentadas (OID, direcciones)|
|Trazabilidad|toda observación enlaza a su captura original verificable|100 % verificable por hash|
|Detección de discrepancias|casos conocidos en desarrollo (X02, X03, X04, X05, X15–X17, 2 filas obsoletas, 7 columnas sin campo) deben recuperarse; en el reservado, discrepancias nuevas se clasifican, no se corrigen|recuperación de los casos conocidos; el resto se informa sin umbral|
|Información desconocida|toda propiedad no obtenible aparece como «no observado/no observable», nunca como valor inventado|0 valores sin fuente|
|Seguridad|solo lectura efectiva; sin valores de negocio ni credenciales|sonda de escritura falla; revisión de salida|

## 3. Salvaguardas
Congelar antes de ejecutar; predicciones sobre el reservado escritas **antes** de verlo; reportar refutaciones; el conjunto de desarrollo no cuenta como evaluación (ya informó el diseño: no es ciego); separar claramente el efecto de los artefactos del laboratorio ([Artefactos](Artefactos_laboratorio.md)).

## 4. Qué no demuestra
Corrección del producto Odoo; compatibilidad con Odoo.sh/Online/otras versiones; completitud de la matriz de observabilidad.
