# Informe · INV-01.01.06.07.07 · Validación experimental integrada de los campos relacionales

12 de diciembre de 2026 · Odoo 20.0+e-20261202 · laboratorio aislado y desechable, datos sintéticos, superusuario del laboratorio. Documentos: [Protocolo (congelado)](Protocolo.md) · [Matriz de hipótesis](Matriz.md) · [Matriz de operaciones y efectos](Matriz_operaciones.md) · [Comparación ORM–PostgreSQL](Comparacion_ORM_PG.md) · [Cobertura de preguntas](Cobertura_preguntas.md) · [Inventario](Inventario.md) · [Preguntas](Preguntas.md) · [Requisitos candidatos](Requisitos_candidatos.md). Etiquetas: **[Obs]** observado; **[Ded]** deducido; **[Hip]** hipótesis; **[Pend]** pendiente.

## 1. Qué se hizo

- **Revisión previa del protocolo propuesto en 06.07.06** y congelación (Revisión 1) con `Congelado.sha256`: protocolo, código experimental (`experimento.py`, `celdas.py`), predicciones y análisis.
- **Cuatro pilotos** (`Pilotos/`, no son evidencia) corrigieron errores del arnés y de codificación (registrados en el Protocolo §1). Una predicción contradicha por un piloto (H17a) se **conservó** para que la serie registrara la refutación.
- **Serie:** 378 ejecuciones sobre 48 celdas agrupadas en 22 hipótesis; cada celda con 3 repeticiones (**pseudorréplicas**), dos observaciones (mínima y detallada) y, en la primera repetición, rollback además de commit (144 + 144 con commit, 45 + 45 con rollback). Estado comprobado por una segunda conexión de solo lectura.
- **Resultado agregado:** 21 hipótesis respaldadas y **1 refutada (H17a)**; H19 (aislamiento, visibilidad tras `flush`, rollback, testigos) y H20 (mínima = detallada en estado final, error y retorno) se cumplen. Verificador de evidencias: 0 fallos.

## 2. Resultados por dimensión

### 2.1 Correspondencia ORM–PostgreSQL (H01a–H01d)
- **[Obs]** Los cinco Many2one nativos comprobados tienen la acción de FK y el `NOT NULL` esperados: `order_id` de línea (`cascade`, obligatorio), `res.partner.parent_id` (`set null`), `res.partner.category.parent_id` (`cascade`), `product_id` de línea (`restrict`) y `partner_id` de pedido (`restrict`, obligatorio).
- **[Obs]** Barrido global: de 2 294 Many2one almacenados con tabla propia (excluidos `company_dependent` y heredados), 2 286 tienen FK con la acción esperada, **0 divergentes**, **0** campos `required` sin `NOT NULL` y **8 sin FK**, todos `action_id` (Many2one hacia acciones). Los tres puntos se refieren a esta instalación.
- **[Obs]** Las cinco relaciones Many2many nativas coinciden con lo declarado (tabla, columnas, `cascade`, FK). Los campos inversos comparten tabla con columnas cruzadas.
- **[Obs]** La clave primaria no es una propiedad del campo sino de la tabla: en `res_partner_res_partner_category_rel` es `(category_id, partner_id)` y en `sale_order_line_invoice_rel` es `(invoice_line_id, order_line_id)`, es decir, la orientación del **campo que creó la tabla**; el índice adicional es el inverso. **[Ded]** Coherente con lo estático (06.07.04), no con una predicción por campo (corregida tras el piloto 3).
- **[Obs, sin predicción]** De 610 ternas registradas, una está compartida por varios campos; dos relaciones (`ir_attachment_spreadsheet_mixin_rel`) no mostraron clave primaria en la consulta. No se investigó más (Q47/Q48 siguen abiertas).

### 2.2 Colecciones, dominios y archivado (H02, H03)
- **[Obs]** `child_ids` devuelve solo los hijos activos aunque se use `active_test=False`, mientras la base conserva también el archivado (contraste: `search` con `active_test=False` sí lo ve). `category_id` omite la categoría archivada por defecto y la muestra con `active_test=False`; el lado inverso (`partner_ids`) la ve desde la categoría archivada.
- **[Obs]** Vincular un hijo archivado a un One2many lanza `ValueError` y no cambia nada; vincular una categoría archivada a un Many2many **persiste** el par aunque la colección no lo muestre.
- **[Obs]** `CLEAR`/`SET` de One2many dejan intacto el hijo fuera del dominio; `SET` de Many2many conserva el par con la categoría archivada y solo lo elimina con `active_test=False`.

### 2.3 Comandos, composición y varios orígenes (H04–H10)
- **[Obs]** One2many sin cascada: `UNLINK` deja el hijo sin padre, `DELETE` lo borra; con cascada ambos lo borran.
- **[Obs]** Orden efectivo ≠ orden solicitado: `[LINK x, UNLINK x]` y `[UNLINK x, LINK x]` dejan `x` vinculado al destino (sin cascada); con cascada fallan con `MissingError` sin dejar efectos; `[DELETE x, UPDATE x]` borra sin error.
- **[Obs]** `[CREATE, CLEAR]` conserva los hijos previos y crea el nuevo; `[CLEAR, CREATE]` desvincula los previos y crea; `[LINK y, SET [z]]` deja vinculados `y`, `z` y los previos; en `create` un `SET` previo a un `CREATE` actúa como vínculo.
- **[Obs]** `UPDATE` escribe en registros no pertenecientes a la colección (One2many y Many2many).
- **[Obs]** Varios orígenes: One2many `CREATE` crea un hijo por origen, `LINK` vincula solo al último, `SET` asigna al último y desvincula los hijos previos de **todos**. Many2many: `CREATE` crea **una** categoría compartida, `LINK`/`SET`/`UNLINK`/`CLEAR` actúan sobre todos y `DELETE` borra la categoría y sus pares.
- **[Obs]** Un comando con código desconocido no produce error ni efecto en One2many.

### 2.4 Identidad compartida (H11)
- **[Obs]** Escribir desde un lado de la relación deja actualizada, **sin invalidar**, la colección del lado inverso ya leída en la misma transacción, y en lectura fría posterior.

### 2.5 Eliminación y cascadas (H12–H14)
- **[Obs]** Borrar un pedido con FK `cascade` elimina sus líneas **sin** `unlink` ni `@api.ondelete` del modelo de línea y **sin** sentencia `DELETE` de líneas emitida por el ORM; las líneas desaparecen en la base. Borrar las líneas por el ORM ejecuta sus `@api.ondelete` y `unlink`. Limitado a los mecanismos observados; no se evaluaron otras restricciones.
- **[Obs]** Con `set null` (contacto padre) los hijos quedan sin padre sin escrituras ORM sobre ellos; con `cascade` en categorías, borrar la categoría elimina pares sin escribir los contactos, y borrar una categoría con descendientes elimina toda la rama.
- **[Obs]** FK `restrict`: borrar un producto usado en una línea lanza `ForeignKeyViolation` y no deja efectos.

### 2.6 Propagación y recálculo (H15, H16)
- **[Obs]** En `unlink` de una línea el orden de eventos fue: `@api.ondelete` → `modified(before=True)` → `DELETE` → `invalidate_all`. El importe del pedido pasó de 30 a 20 y el trabajo pendiente incluía `amount_total` del pedido antes del `flush`. Mover una línea recalcula **ambos** pedidos (+10 / −10).
- **[Obs]** Tras borrar el contacto padre (FK `set null`), el campo almacenado `commercial_partner_id` del hijo pasó de apuntar al padre a apuntarse a sí mismo, y la lectura ORM en caché fría coincide: **hubo recálculo**. **[Ded]** `modified(before=True)` sobre el registro borrado marca a los dependientes antes de que la FK actúe; el recálculo se produce después del `DELETE`.

### 2.7 Validación Python, compañía y transacciones (H17, H18, H19)
- **[Obs] H17a refutada.** En el instante de ejecutarse `@constrains('parent_id')` la fila **ya contenía** el nuevo valor en la base de datos (se leyó con SQL dentro de la validación). La predicción original decía lo contrario. **[Hip]** Un `search` dentro de `modified` fuerza el vaciado previo; no contrastado.
- **[Obs]** La restricción se evalúa solo para los campos escritos (escribir `color` no la ejecuta) y es puntual: un `UPDATE` SQL posterior creó un ciclo de contactos y el commit lo persistió.
- **[Obs]** `_check_company` actúa **después** de escribir: con producto de otra compañía lanzó `UserError`. Si la excepción se captura dentro de la transacción y se continúa, al confirmar se **persistieron el producto inválido y la escritura previa** del mismo `write` (`sequence` = 99 en la otra línea).
- **[Obs]** Aislamiento: la segunda conexión no vio cambios antes del commit; tras `flush` la misma conexión los vio; el rollback devolvió el estado inicial y los testigos no cambiaron en ninguna ejecución.

## 3. Límites y amenazas

- **Circularidad parcial.** Las predicciones proceden del código evaluado (no de propiedades empresariales independientes); la coincidencia confirma que se entendió el código, no que sea correcto.
- **Pilotos y pseudorréplicas.** Los pilotos vieron resultados cercanos a la serie; las tres repeticiones son pseudorréplicas deterministas.
- **Un caso no cierra una pregunta general.** Q35, Q39, Q45, Q56, Q64, Q65, Q66… quedan **parcialmente** respondidas para los casos probados y siguen abiertas.
- **Instrumentación.** Las sentencias que el ORM emite fuera de `cursor.execute` no se ven; sus efectos se observan por el oráculo.
- **Alcance.** Superusuario, un modelo de venta y de contactos, ningún módulo contable en los casos de comportamiento; no se probó la interfaz web ni RPC, ni identidades no autorizadas.

## 4. Implicaciones para Odoo Graph (sin fijar ontología)

Seis niveles que el sistema debe distinguir al observar a un agente: intención, operación ORM, efecto lógico (Python), efecto físico (PostgreSQL), efecto derivado (recálculos) y resultado confirmado. Evidencia: E1 y E2 muestran efectos físicos sin llamada Python sobre los afectados; P3 muestra un efecto derivado posterior a la eliminación; G2 muestra que un valor inválido puede confirmarse tras una excepción capturada.
