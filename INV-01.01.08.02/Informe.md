# Informe · INV-01.01.08.02 · Extracción y reconciliación física de PostgreSQL

13 de diciembre de 2026 · Odoo 20.0+e-20261202 · PostgreSQL 17.12 · Python 3.12.3 · psycopg2 2.9.9 · Docker 29.9.3 · una instalación (176 módulos) en copias desechables y aisladas. Documentos: [Protocolo (congelado)](Protocolo.md) · [Matriz de predicciones](Matriz_predicciones.md) · [Matriz de correspondencias](Matriz_correspondencias_fisicas.md) · [Catálogo de discrepancias](Catalogo_discrepancias.md) · [Cobertura de preguntas](Cobertura_preguntas.md) · [Cierre de la fase 08](Cierre_fase08.md) · [Propuesta de fase 09](Propuesta_fase09.md) · [Inventario](Inventario.md) · [Preguntas](Preguntas.md) · [Requisitos candidatos](Requisitos_candidatos.md). Etiquetas: **[Obs]** observado; **[Ded]** deducido; **[Hip]** hipótesis; **[PH]** post hoc (no congelado).

## 1. Qué se hizo
- Protocolo, tres extractores, analizador y lanzador **congelados antes de ejecutar** (`Congelado.sha256`, 6 archivos), con versiones de herramientas registradas.
- **Dos extracciones independientes** en dos laboratorios (sin red, sistema de archivos de solo lectura, módulos iguales antes y después), cada una con tres capturas: A registro efectivo, B metadatos persistidos, C catálogo físico (solo estructura; sin filas de negocio, credenciales ni valores).
- **Permisos de lectura verificados [Obs]:** el extractor físico usó el rol `lector` (no superusuario, sin `CREATE` en `public`, transacciones de solo lectura); la sonda de escritura falló con `ReadOnlySqlTransaction`. El registro se cargó con otro rol (`ensayo`, con escritura sobre la copia); solo se comprobó que el inventario de módulos no cambió.
- Un **piloto** previo (`Pilotos/`, no es evidencia) corrigió definiciones del analizador y reveló hechos que contradecían F1 y F6; las predicciones se conservaron sin cambios (Protocolo §8). **No es una evaluación ciega.**

## 2. Resultado de las predicciones
|ID|Resultado|Cifras|
|---|---|---|
|F1|**refutada**|509/514 modelos con tabla, PK y secuencia; 5 `ir.actions.*` sin secuencia propia (X15); 3 abstractos con una vista homónima (X17)|
|F2|respaldada|7 188 columnas con tipo base coincidente; 10 no comparables (`bytea`, `vector`)|
|F3|respaldada|1 099 campos `required` almacenados, todos `NOT NULL`; 0 `NOT NULL` sin `required`|
|F4|respaldada|2 889 FK: todas de una columna, `ON UPDATE NO ACTION`, coincidencia simple, no diferibles y validadas; 0 duplicadas por columna|
|F5|respaldada|2 887 coincidencias; 2 diferencias esperadas (X05: FK en tablas de modelos `_auto=False`); 0 inexplicadas|
|F6|**refutada**|354 ternas Many2many conformes, 1 sin tabla (X02), 3 cuya «tabla relacional» es la de un modelo (X16: `discuss_channel_member` ×2, `mail_notification`)|
|F7|respaldada|291/291 `Constraint`/`Index`/`UniqueIndex` declarados existen y coinciden; 0 ausentes (X08), 0 sin comentario (X09)|
|F8|**refutada**|762 índices de campo esperados existen; 2 índices con patrón de campo no esperados (`payment_data__errored_index`, `product_product__qty_available_index`) — X18 **[Hip]**|
|F9|**refutada**|3 480 filas reflejadas con objeto físico; 2 filas obsoletas de `ir_model_constraint` (módulo `inv00_lab`, FK de campos que el modelo ya no declara)|
|F10|respaldada|293 nombres coinciden con `make_identifier`; los 2 nombres de más de 63 caracteres existen|
|F11|exploratoria|ver §4|
|F12|**refutada** (definición congelada)|catálogo físico y metadatos idénticos; el registro difiere solo en direcciones de memoria de funciones Python (3 campos Selection, `ondelete`); **[PH]** iguales al normalizarlas|

**Resumen:** 6 respaldadas, 5 refutadas, 1 exploratoria. Las refutaciones señalan hechos reales del sistema (X15–X18 y metadatos obsoletos), no errores del analizador, salvo F12, donde la causa es una normalización que el análisis congelado omitió. El 50 % de respaldo describe las predicciones de este protocolo, no la corrección de Odoo.

## 3. Contraste de las excepciones X01–X14 [Obs]
|ID|Contraste en esta instalación|
|---|---|
|X01|158 abstractos; 155 sin relación física, 3 con vista homónima (X17)|
|X02|1 terna sin tabla: `ir_attachment_spreadsheet_mixin_rel` (Many2many de un abstracto)|
|X03|1 tabla compartida por dos modelos: `ir_actions`|
|X04|48 Many2one almacenados sin FK: 8 con comodelo `ir_actions` y 40 `company_dependent`; 0 sin explicar|
|X05|2 FK en tablas de modelos `_auto=False` (`auth_totp_device`, `res_users_apikeys`)|
|X06|241 campos traducibles o `company_dependent`, todos `jsonb`|
|X07|354 ternas con PK ordenada: 301 `(col1,col2)` y 53 `(col2,col1)`|
|X08|0 restricciones o índices declarados ausentes (el riesgo es real en el código, no observado aquí)|
|X09|0 índices declarados sin comentario|
|X10|2 nombres de más de 63 caracteres; ambos existen y coinciden|
|X11|0 FK compuestas, 0 duplicadas por (tabla, columna)|
|X12|7 columnas físicas sin campo almacenado en la extracción del registro|
|X13|10 vistas (`v`), 0 vistas materializadas; 12 tablas y 7 secuencias sin modelo|
|X14|OID idénticos en las dos restauraciones de esta instalación (no garantizado en general)|
Nuevas, a partir del piloto: **X15** subtablas de `ir_actions` con PK `id` sin secuencia ni valor por defecto; **X16** Many2many sobre la tabla de un modelo; **X17** abstracto con vista homónima; **X18** (hipótesis) índices con patrón de campo creados fuera de `index=`.

## 4. Objetos físicos sin correspondencia ORM directa [Obs]
12 tablas sin modelo ni Many2many: 7 `orm_signaling_*` (infraestructura de Odoo) y 5 `odoograph_*` (instrumentación de **nuestro** laboratorio); 10 vistas; 7 secuencias `orm_signaling_*_id_seq`; 28 `ir_sequence_*` (secuencias de `ir.sequence`); extensiones `pg_trgm`, `vector`, `plpgsql`. Ninguno se descartó: se clasificaron.

## 5. Reproducibilidad
Dos laboratorios distintos: catálogo físico y metadatos **idénticos byte a byte**; inventario físico normalizado (sin OID) con la misma huella; registro igual salvo direcciones de memoria. Es reproducibilidad sobre la **misma** instalación y la misma versión de herramientas; no es generalización.

## 6. Cuatro niveles de realidad [Obs]
Declarado (código) → efectivo (registro) → reflejado (`ir_model_*`) → existente (catálogo). En esta instalación el nivel «reflejado» puede quedar obsoleto (2 filas) y el «existente» incluye objetos sin nivel «declarado» (12 tablas, 10 vistas, 2 índices). La inversa, declarado sin existir, no se observó (X08 = 0). Un sistema que audite instalaciones debe comparar los cuatro niveles y clasificar las diferencias.

## 7. Límites
Una instalación y versión; copia lógica (sin filestore); la lectura del catálogo no evalúa estadísticas, rendimiento ni permisos de aplicación; el módulo `inv00_lab` y las tablas `odoograph_*` son artefactos de nuestras investigaciones previas; el análisis post hoc no está congelado. Persisten las obligaciones del titular (copia cifrada de recuperación; comprobación del aislamiento con una identidad no autorizada).
