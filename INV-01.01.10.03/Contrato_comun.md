# Contrato común de observaciones (capa A3) · INV-01.01.10.03
Implementación: [prototipos/contrato.py](prototipos/contrato.py). La capa común **traduce capturas a observaciones** y aporta la semántica de conocimiento (respaldo de Belnap, abstención, cobertura, reconciliación) en [prototipos/consultas.py](prototipos/consultas.py). **No** resuelve ninguna consulta del benchmark, no lee `Benchmark_esperados.json` y no conserva resultados.
## Forma canónica
|Tipo|Tupla|
|---|---|
|Captura (acto)|`dict(id, fuente, orden, archivo, sha256, herramienta, contexto, ventana, revision, instalacion, cobertura)`|
|Entidad|`('E', sujeto, cap, loc)`|
|Propiedad|`('P', sujeto, prop, valor_json, cap, loc)`|
|Relación|`('R', rtipo, ((rol, sujeto), …), attrs_json, cap, loc)`|
## Requisitos del contrato (INV-01.01.10.03 §3)
|Requisito|Cómo se conserva|
|---|---|
|Identidad|sujeto local `tipo:clave` (esquema, tabla, nombre…); sin OID ni direcciones; acto de captura con id propio = H(fuente, huella, herramienta, orden)|
|Alcance|instalación (`inst:lab20`), revisión y cobertura por captura|
|Contexto|`contexto` (laboratorio, base de datos `inv00_lab`) y `ventana` (**no disponible** en las capturas históricas: `None`)|
|Revisión|`revision` por captura («A», «B», «S»)|
|Valor y tipo|valor en JSON canónico (conserva entero, texto, booleano, lista, nulo)|
|Procedencia|(captura, localizador `tabla[índice]`) por observación; archivo y SHA-256 en la captura|
|Respaldo|derivado: nº de valores distintos y fuentes por (sujeto, propiedad); B si hay valores distintos. **No existe observación negativa explícita** en esta versión; la negación llega por cobertura (ausencia observada)|
|Cobertura|nivel declarado por fuente y tipo (`completa`/`parcial`) tomado de [Matriz_extractores](../INV-00.04/Matriz_extractores.md)|
|Comparabilidad|misma revisión (o filtro explícito de revisión); no se mezclan revisiones sin declararlo (ver Addendum 9)|
|Evidencia original|archivo + SHA-256 + localizador; la integridad se comprueba recalculando el hash del archivo|
## Entradas y hashes
Entradas: 4 capturas de desarrollo (registro, metadatos y catálogo de 08.02 y relaciones de 07.01, `Extraccion_1`) + segundo acto de 08.02 (`Extraccion_2`) para multiplicidad y actualización + datos sintéticos de B07, B15, B16, B17 y B18. Hashes en [Manifiesto_entradas.sha256](Manifiesto_entradas.sha256) y [Hash_observaciones.json](Hash_observaciones.json).
**Decisiones de contrato (aplican a las tres candidatas por igual):** (1) solo se extraen las propiedades presentes en las capturas; (2) la relación `almacena_columna` supone que la columna se llama como el campo y está en la tabla del modelo (regla del ORM; no observada); (3) las columnas de tablas de relación Many2many **no** se enlazan con campos (648 columnas sin correspondencia); (4) las filas de metadatos de restricción se asocian por nombre; (5) los modelos abstractos no tienen `almacena_en` si su tabla es `_unknown`.
## Coste común frente a particular
Común: contrato (generación) + almacén de entidades/propiedades + índice propiedad-valor + consultas generales + reglas de conocimiento. Particular: almacenamiento y navegación de **relaciones** y su serialización. Las mediciones separan `t_contrato_comun`, `t_comun` y `t_particular`.
## Cumplimiento de las prohibiciones (§5)
|Prohibido|Salvaguarda|
|---|---|
|Valores esperados codificados|prueba unitaria: ningún módulo de candidata, consultas ni contrato contiene «esperad…» ni literales del benchmark (`sale_order_line`, `ir_actions`, `res.users`, `account_account__`, `password`, `discuss_channel`)|
|Resultados almacenados del oráculo|`Benchmark_esperados.json` solo lo importa el evaluador|
|Consultas alternativas sobre las capturas|las candidatas solo reciben observaciones (`construir(K, O)`); el evaluador no pasa los JSON originales|
|Copia opaca del inventario|la reconstrucción B19 se hace desde propiedades escalares por entidad (regla general por tipo); no se almacena el JSON|
|Condiciones específicas del benchmark|las consultas generales (`seleccion`, `vecinos`, `alcanzables`, `anti_join`, `correspondencias`…) reciben parámetros; los adaptadores de cada prueba están en el evaluador, común a las tres|
**Límite:** el contrato fue diseñado conociendo el benchmark de desarrollo (no ciego): sus decisiones (p. ej. nombrar relaciones `almacena_columna`, `restringe`) responden a preguntas que ya se conocían.
