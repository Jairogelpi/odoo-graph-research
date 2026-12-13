# Informe · INV-01.01.08.01 · Correspondencia lógico–física (Odoo ↔ PostgreSQL)

13 de diciembre de 2026. Investigación **estática**; sin extracción nueva, sin modificar Odoo. Documentos: [Modelo lógico–físico](Modelo_logico_fisico.md) · [Matriz de correspondencias](Matriz_correspondencias.md) · [Catálogo de excepciones](Catalogo_excepciones.md) · [Inventario de fuentes](Inventario_fuentes.md) · [Protocolo de extracción propuesto](Protocolo_extraccion_propuesto.md) · [Preguntas](Preguntas.md) · [Requisitos candidatos](Requisitos_candidatos.md) · [Inventario](Inventario.md). Etiquetas: **[Ded]** deducido del código; **[Obs]** observado en las extracciones de 07.01 (reinterpretadas, sin nueva ejecución); **[Hip]** hipótesis.

## 0. Cierre de la fase 07
INV-01.01.07.01 se acepta con la [revisión de cierre](../INV-01.01.07.01/Cierre.md): densidad 0,984 %, componentes débiles 511/2/1, 690 modelos (356/158/158/18), 4 440 identidades coincidentes, 308/308 cascadas por identidad física, 3 577 vs 379 dependencias; P3, P4, P5 y P7 siguen refutadas; precisiones de solo lectura y atribución. Las extracciones se conservan como primer conjunto de referencia estructural.

## 1. Cómo construye Odoo lo físico [Ded]
1. **Modelo → tabla.** `_auto_init` crea la tabla solo si `_auto` (`orm_models.py:2506-2560`) con `id SERIAL` y `PRIMARY KEY(id)` (`tools_sql.py:267-290`). Los modelos abstractos no tienen tabla (`orm_models.py:406`).
2. **Campo → columna.** `Field.update_db` crea o convierte la columna según `column_type` (`orm_fields.py:1234-1297`); el tipo físico sale de una tabla fija por clase de campo (Matriz M03) y pasa a `jsonb` si es traducible o `company_dependent` (`orm_fields.py:889-891`).
3. **`required` → `NOT NULL`**: se añade tras inicializar valores y de forma diferida (`orm_fields.py:1255-1279`); Odoo lee el estado real (`orm_registry.py:880-906`).
4. **Many2one → FK** solo si ambas tablas son ordinarias, el comodelo es `_auto` y su tabla no es `ir_actions` (`orm_fields_relational.py:293-318`); las FK se crean o reemplazan al final (`orm_registry.py:1003-1050`).
5. **Many2many → tabla** con PK `(col1,col2)`, índice inverso y dos FK (`orm_fields_relational.py:1373-1430`).
6. **`Constraint`/`Index`** se aplican con un mecanismo que **tolera el fallo** (`orm_registry.py:790-822`) y guarda su definición en el comentario del objeto (`tools_sql.py:463-474,578-589,624-643`).
7. **Reflejo**: `ir_model_constraint`, `ir_model_relation`, `ir_model_inherit` (`addons_base_models_ir_model.py:2164-2300,1651-1700`).

## 2. Qué explican las extracciones de 07.01 [Obs, post hoc]
- Los **8 `action_id` sin FK** tienen todos comodelo `ir.actions.actions` (tabla `ir_actions`), que el código excluye expresamente (X04). Responde por qué faltan, por **deducción** coherente con el código; no es una prueba nueva.
- De las **4 FK sin campo relacional «ordinario»** (Q82): 2 son campos delegados almacenados con columna propia (`account_bank_statement_line.company_id`, `.journal_id`) y 2 pertenecen a modelos `_auto=False` con tabla propia (`auth_totp.device`, `res.users.apikeys`). Q82 queda **parcialmente respondida** (X05).
- La tabla Many2many ausente corresponde a un modelo abstracto (X02), ya registrada en K119.

## 3. Lo que NO se puede asumir
Modelo=tabla (X01, X03, `_auto=False`), campo=columna (X02, X06, no almacenados), relación=FK (X04, X05; Many2many no es FK), restricción declarada=existente (X08), nombre físico = concatenación (X10), FK = (tabla, columna) (X11), OID como identidad (X14).

## 4. Qué falta (extracción propuesta, no ejecutada)
Tipos reales, `NOT NULL` real en todos los tipos, definición completa de FK, existencia de constraints/índices declarados, secuencias, vistas y restos físicos. Ver [Protocolo propuesto](Protocolo_extraccion_propuesto.md) (F1–F12).

## 5. Límites
Una versión (20.0+e-20261202) y una instalación (176 módulos); lectura estática del código; ninguna medición física nueva. Las clases se mantienen: lo deducido no pasa a observado.
