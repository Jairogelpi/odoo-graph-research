# Síntesis de cierre de la fase 08 (08.02)
**Estado:** estudio estático (08.01) y extracción física (08.02) completados dentro de su alcance. La fase 08 se cierra documentalmente, con las preguntas pendientes abiertas.

## Qué sabemos (con su clase de evidencia)
- **[Obs, local]** Odoo y PostgreSQL coinciden en tipos físicos (F2), `NOT NULL` (F3), propiedades de las FK (F4), FK esperadas (F5) y objetos declarados (F7) en esta instalación.
- **[Obs, local]** Las correspondencias lógico–físicas **no son uno a uno**: subtablas sin secuencia (X15), Many2many sobre tablas de modelos (X16), abstractos con vistas (X17), tablas compartidas (X03), Many2many sin tabla (X02), FK ausentes por regla (X04), objetos físicos sin modelo (F11).
- **[Obs, local]** Los metadatos persistidos pueden quedar **obsoletos** (2 filas de `ir_model_constraint`).
- **[Ded → no observado]** Un objeto declarado puede no existir (mecanismo tolerante a fallos): no se dio en esta instalación.
- **[Obs]** Catálogo físico y metadatos son reproducibles entre copias; el registro necesita normalizar direcciones de memoria.

## Conjunto de referencia
`Extraccion_*_registro/metadatos/fisico.json` + `Inventario_fisico_normalizado.json` se conservan, junto con las de 07.01, como **primer conjunto de referencia estructural** de Odoo Graph Core: registro, metadatos y catálogo de una instalación.

## Obligaciones pendientes
Copia cifrada de recuperación; comprobación del aislamiento con una identidad no autorizada. Q-S15 abierta y confidencial.
