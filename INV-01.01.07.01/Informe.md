# Informe · INV-01.01.07.01 · Topología global de una instalación (fase 07 original)

12 de diciembre de 2026 · Odoo 20.0+e-20261202 · copia desechable y aislada de la instalación del laboratorio. Documentos: [Protocolo (congelado, Rev. 2)](Protocolo.md) · [Resultados](Resultados.json) · [Topología](Topologia.md) · [Post hoc](Posthoc.json) · [Inventario](Inventario.md) · [Preguntas](Preguntas.md) · [Requisitos candidatos](Requisitos_candidatos.md). Etiquetas: **[Obs]** observado; **[Ded]** deducido; **[Hip]** hipótesis; **[PH]** post hoc (no congelado).

## 1. Qué se hizo
- **Extracción de solo lectura** (no experimento), dos veces en dos laboratorios distintos: Extraccion_1 y Extraccion_2 son **idénticas byte a byte** (P9 respaldada). Módulos de la base iguales al cierre.
- Fuentes cruzadas: registro en ejecución, metadatos persistidos y catálogo de PostgreSQL.
- Protocolo congelado antes de ejecutar. **Revisión 2:** la Revisión 1 falló en la primera consulta (`ir_model_fields.modules` no es columna almacenada) sin producir datos; solo se cambió esa columna. La Revisión 1 se conserva.
- No se repitió ningún experimento de Many2one/One2many/Many2many/comandos. Sin Q-S15 ni Q44.

## 2. Resultado de las predicciones congeladas
|ID|Predicción|Resultado|
|---|---|---|
|P1|2 294 Many2one almacenados|respaldada|
|P2|0 divergencias registro–metadatos|respaldada (4 198 campos comunes)|
|P3|conjuntos de campos iguales|**refutada**|
|P4|solo los 8 `action_id` sin FK; toda tabla Many2many existe|**refutada**|
|P5|cascada de PostgreSQL = cascada del registro|**refutada**|
|P6|≥ 99 % de campos con módulo declarante coherente|respaldada (3 957/3 957)|
|P7|pares `_inherits` del registro = `ir_model_inherit`|**refutada**|
|P8|`delegate=True` = campos de `_inherits`|respaldada (12/12)|
|P9|dos extracciones idénticas|respaldada|

**Las cuatro refutaciones se deben a definiciones mal especificadas por mí, no a incoherencias de Odoo** **[PH]**; se conservan como refutadas y se explican sin cambiar el resultado:
- **P3:** las 242 filas «solo persistidas» son exactamente los 242 campos relacionales heredados por delegación; la tabla `ir_model_fields` persiste también los campos delegados, que el registro marca como `inherited`.
- **P4:** el único Many2many sin tabla ni FK es `spreadsheet.mixin.spreadsheet_image_ids`, campo almacenado de un **modelo abstracto**; su tabla `ir_attachment_spreadsheet_mixin_rel` no existe. Esto **corrige** la nota de 06.07.07 («dos relaciones sin clave primaria»): no era ausencia de PK, sino ausencia de tabla. Los 8 `action_id` sin FK se confirmaron.
- **P5:** 309 cascadas del registro frente a 308 de PostgreSQL: dos modelos comparten la tabla `ir_actions` (`ir.actions.actions` y `ir.actions.act_window_close`) y mi asignación tabla→modelo tomó el primero. Es una limitación de la definición, no una discrepancia de la FK.
- **P7:** `ir_model_inherit` guarda también las relaciones `_inherit` (544 filas sin campo padre); las 12 filas con campo padre coinciden exactamente con `_inherits`.

## 3. Topología observada (esta instalación)

**T1 · grafo a nivel de modelo [Obs].** 514 modelos concretos (158 transitorios); 3 958 campos relacionales (sin heredados) que forman 2 658 pares distintos de modelos (64 autoaristas). Por mecanismo: Many2one 2 334 almacenados y 486 no; One2many 461 y 66; Many2many 358 y 253. **Tres componentes débilmente conexas**: una de 511 modelos, un modelo aislado y otra pequeña. **Una componente fuertemente conexa gigante de 275 modelos** (53 %); 23 SCC no triviales. Centros: `res.users` recibe aristas de 505 modelos, `res.company` 154, `res.partner` 112, `res.currency` 73.

**Cascada física [Obs].** 308 aristas `cascade`, 226 `restrict` y 1 751 `set null` entre modelos concretos. Cierres de cascada (modelos alcanzables borrando uno): `ir.model` 44, `res.users` 19, `res.partner` 19, `product.template` 19, `product.product` 15, `res.company` 14. El único ciclo de cascada entre dos modelos distintos es `mail.activity` ↔ `studio.approval.request`; el resto son autorreferencias. Los destinos con más aristas `restrict`: `res.company` 44, `res.partner` 18, `stock.location` 17. **[Ded]** La cascada es un grafo de posibilidades: no dice si hay filas conectadas.

**T2 · tres fuentes [Obs].** 4 198 campos relacionales del registro no heredados; 4 440 filas persistidas (242 delegados); 0 divergencias en tipo, comodelo, `ondelete`, tabla, columnas y `store`. 358 ternas Many2many almacenadas; 2 294 Many2one con tabla propia. Las 4 FK de PostgreSQL no atribuibles a un campo relacional del registro (`account_bank_statement_line.company_id`/`journal_id`, `auth_totp_device.user_id`, `res_users_apikeys.user_id`) corresponden a campos que el registro trata como heredados o no relacionales **[Hip]** (no investigado).

**T3 · módulos [Obs].** 1 637 módulos (176 instalados), 3 577 dependencias directas. De 3 957 campos relacionales con atribución, **todos** son coherentes (el módulo declarante es el propietario del destino o depende de él); 909 (23 %) los declara un módulo distinto del que posee el destino; 224 modelos tienen varios propietarios; 1 campo sin atribución. **[Ded]** El grafo de módulos explica la procedencia, pero atribuir una arista a un módulo exige `_modules` (no `ir_model_fields.modules`, que no es una columna almacenada).

**T4 · delegación [Obs].** 12 modelos con `_inherits`; 12 campos `delegate`, todos obligatorios (7 `cascade`, 5 `restrict`); el registro añade 242 campos relacionales heredados que se persisten como filas.

**T5 · aristas sin FK y pseudorrelacionales [Obs].** 15 `Reference` y 17 `Many2oneReference` (24 almacenados; sus campos de modelo: `model`, `res_model`, `trg_field_ref_model_name`); 40 Many2one `company_dependent` (sin FK por columna); 8 `action_id` sin FK. Many2one no almacenados: 392 `related`, 239 calculados, 12 otros.

## 4. Implicaciones para Odoo Graph (sin fijar ontología)
- El grafo de modelos es **disperso (densidad ≈ 0,984 %, sin autoaristas) pero altamente conectado**: sin nodos centrales (`res.users`, `res.company`, `res.partner`) el análisis de impacto pierde casi toda su capacidad de partición. Un impacto necesita distinguir **tipo de arista** (cascada, restrict, set null, solo lógica) y no solo alcanzabilidad.
- El **cierre de cascada** por modelo es pequeño (≤ 44) frente a la conectividad total; la cascada es la arista de mayor consecuencia física y se puede enumerar.
- Las tres fuentes coinciden donde pueden compararse; las diferencias se explican por **definiciones de extracción** (delegación, abstractos, tablas compartidas). Un extractor debe modelar: campos delegados, campos de modelos abstractos sin tabla y tablas compartidas por varios modelos.
- La atribución por módulo debe salir del registro (`_modules`), no del catálogo persistido.

## 5. Revisión de cierre (tras la revisión independiente)
Detalle y cálculos en [Cierre](Cierre.md) y [Adicional.json](Adicional.json) (post hoc, no congelados; resultados originales intactos).
- «Denso» sustituido por «disperso y altamente conectado» (0,984 %).
- Los 514 modelos son la **definición operacional** del protocolo (`_auto` y no abstractos, incluidos 158 transitorios); el registro tiene 690 (356 ordinarios, 158 transitorios, 158 abstractos, 18 no abstractos con `_auto=False`).
- «0 divergencias en 4 198 campos» es un contraste **registro–metadatos en los atributos seleccionados**, no una equivalencia completa con PostgreSQL.
- Cascadas: P5 se conserva refutada; comparando identidades físicas (tabla origen, columna, tabla destino) los conjuntos coinciden: 308/308.
- Con los 242 delegados, las 4 440 identidades de campo del registro y de `ir_model_fields` coinciden exactamente.
- Dependencias: 3 577 del catálogo completo (1 637 módulos), 379 entre los 176 instalados.
- El primer elemento de `_modules` es una **convención del protocolo**, no garantía de autoría.
- «Solo lectura»: las consultas SQL usan el rol `lector`; el registro lo carga el rol `ensayo`, con permisos de escritura sobre la copia desechable. Solo se verificó que el inventario de módulos no cambió; no se verificó la ausencia absoluta de cambios durante la carga.

## 6. Límites
Una instalación y un conjunto de módulos (176 instalados); grafo de posibilidades declaradas, no de datos; aristas no basadas en campos (vistas, acciones, reglas, automatizaciones) fuera de alcance; las cifras no se generalizan a otras instalaciones. El análisis post hoc no está congelado. Persisten las obligaciones del titular (copia cifrada; comprobación del aislamiento).
