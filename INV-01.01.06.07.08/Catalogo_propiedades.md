# Catálogo consolidado de propiedades (06.07.08)

Cada propiedad lleva clase de evidencia (códigos en [Matriz de evidencias](Matriz_evidencias.md)), condición de validez y límite. **PC** = campo (común/específica), **PR** = relación. Los resultados `RL` son locales (esta instalación, datos sintéticos, superusuario, casos de venta y contactos).

|ID|Propiedad|Clase|Condición / límite|Fuentes|
|---|---|---|---|---|
|PC-01|Clase Python, nombre del modelo y clase de registro son identidades distintas|DC, CE|una instalación concreta (`sale.order`)|K01, K06|
|PC-02|Las propiedades de un campo proceden de declaración, compuesto compartido o registro propio|DC, CE|17 propiedades en dos registros|K09–K11|
|PC-03|`required` declarado no basta: el `NOT NULL` real se lee de PostgreSQL|DC, RF|0 divergencias en 2 294 Many2one de esta instalación|K76, K104|
|PC-04|La escritura de un campo calculado deja pendiente su recálculo; se resuelve en la lectura|RL|`salesman_id`, `show_sol_numbers`|K23, K67|
|PC-05|La copia almacenada puede quedar obsoleta ante SQL externo|RL|`precompute` + solo lectura|K68|
|PC-06|La búsqueda de un campo no se contrasta con su cálculo en el ORM|DC, RL|casos `is_expired`, `is_unfulfilled`|K37, K45–K49|
|PC-07|`filtered_domain` evalúa el valor, no invoca `Field.search`|DC, RL|123 pruebas|K42, K47|
|PC-08|La caché del valor puede quedar obsoleta por contexto o tiempo|RL|`is_expired`|K44, K48|
|PC-09|`@constrains` se evalúa sobre campos escritos, con la fila ya actualizada en la base y es puntual|RL; RE (momento previsto)|`parent_id` de contacto; causa del vaciado **hipótesis**|K102, K111, 07.07·H17a|
|PC-10|`_check_company` actúa tras escribir; con excepción capturada y commit, persiste el valor inválido|RL|un caso (`sale.order.line`)|K111, 07.07·H18|
|PC-11|`related` es un campo del mismo tipo con mecanismos sintetizados; sus permisos se separan por eslabón|DC|sin contraste de permisos|K53–K62|
|PC-12|Aislamiento: no visible desde otra conexión antes del commit; visible en la propia tras `flush`; rollback restaura|RL|90 ejecuciones con rollback (45 mínimas y 45 detalladas)|K15, K112, 07.07 H19 genérica|
|PR-01|Una relación es un `Field` relacional, no un objeto propio; `Reference` no lo es|DC|solo lectura de código|K70, K72|
|PR-02|Many2one: columna + FK; `ondelete` por defecto restrict si obligatorio, si no set null|DC, RF|2 286/2 294 con FK coincidente; 8 sin FK (`action_id`)|K71, K75, K98, K104|
|PR-03|One2many no tiene almacenamiento propio; sus conexiones son filas del comodelo|DC|rama real almacenada|K80, K81|
|PR-04|Many2many: terna `(relation, column1, column2)`; PK orientada por el campo creador, índice inverso|DC, RF|5 tablas; 1 terna compartida por varios campos de 610; 2 sin PK detectada|K86–K88, K105|
|PR-05|La colección omite registros archivados o fuera de dominio que siguen persistidos|RL|`child_ids`, `category_id`|K108, 07.07·H02|
|PR-06|Vincular un archivado falla en One2many y persiste en Many2many|RL|casos de contactos y categorías|K108, 07.07·H03|
|PR-07|Comandos One2many: UPDATE y UNLINK sin cascada inmediatos; el resto diferido; el orden efectivo ≠ solicitado|DC, RL|líneas de pedido y contactos|K93, K107|
|PR-08|Varios orígenes: One2many `LINK`/`SET` al último; Many2many a todos; `CREATE` uno por origen vs uno compartido|DC, RL|casos probados|K94, K95, K106|
|PR-09|`UPDATE` no comprueba que el registro esté vinculado|DC, RL|One2many y Many2many|K96, K107|
|PR-10|Tres canales de borrado; la cascada física no ejecuta métodos del hijo|DC, RL|`sale.order`→línea; categoría→pares|K79, K100, K109|
|PR-11|`set null` y `restrict` por FK, sin escritura ORM del hijo / con `ForeignKeyViolation`|RL|`res.partner.parent_id`; `product_id` de línea|K109|
|PR-12|Orden efectivo en `unlink`: `@api.ondelete` → `modified(before=True)` → DELETE → invalidación|RL|línea de pedido|K110|
|PR-13|Tras `set null` el dependiente almacenado se recalculó|RL|`commercial_partner_id`|K110|
|PR-14|Escribir un lado deja actualizada la colección del inverso ya leída|RL|contacto↔categoría|K78, 07.07·H11|
|PR-15|Dependencias físicas ocultas (SQL directo sobre tablas de relación en otros módulos)|DC|solo lectura de código; incompleto por naturaleza|K91, REQ-REL-13|
|PR-16|Autorización de la relación (quién ve/escribe cada conexión)|DC; **DE experimental**|permisos no evaluados|K62, K90|
|PR-17|Causa de que la fila ya esté actualizada al validar (`search` en `modified` fuerza vaciado)|HI|no contrastada|07.07·H17a|
