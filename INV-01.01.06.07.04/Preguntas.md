# Preguntas abiertas · INV-01.01.06.07.04

|ID|Pregunta|Para contrastar|
|---|---|---|
|Q47|En esta instalación, ¿qué tablas de relación existen realmente, con qué PK, índices y FK, frente a lo declarado?|Consulta a `pg_catalog`/`ir_model_relation` (experimento posterior)|
|Q48|¿Hay campos hermanos (misma terna) en la instalación? ¿Cuántos pares de inversos y cuántas relaciones unidireccionales?|Recorrido del registro|
|Q49|¿Qué campo recibe el `TypeError` de colisión cuando dos módulos reusan una terna, y depende del orden de carga?|Estático + experimento|
|Q50|¿Qué orden devuelve la colección y es estable frente al de la tabla?|Experimento|
|Q51|¿Qué conjunto final resulta de `SET`/`CLEAR` con destinos archivados o ilegibles (semántica de conjuntos, sin estudiar seguridad)?|06.07.05 + validación integrada|
|Q52|¿Qué integridad física existe cuando el modelo o el comodelo no son tablas ordinarias?|Estático + consulta|
|Q53|¿Cómo se escribe y se busca un Many2many no almacenado (`invoice_ids`, `duplicated_order_ids`) y qué papel tiene su `inverse`?|Estático/experimento|
|Q54|¿Qué ocurre con campos personalizados `x_` que reutilizan la tabla de un campo nativo?|ir.model.fields + experimento|
|Q55|¿Cuántos módulos acceden por SQL directo a tablas de relación (dependencias ocultas)?|Búsqueda estática en `addons`|
|Q56|¿Cuántas conexiones materializadas dejan de aparecer en la colección (dominio, destino inexistente, archivado, acceso)?|Consulta SQL frente a ORM|
