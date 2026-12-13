# Preguntas abiertas · INV-01.01.06.05.05.01

Ninguna se cierra con esta fase: es estática. Cada una indica qué evidencia la cerraría.

| ID | Pregunta | Qué la cerraría |
|---|---|---|
| Q-S01 | ¿`['!','&', …]` devuelto por `_search_is_expired` se niega con `_negate` e incluye los pedidos con `validity_date` nulo, como hace el cálculo? | Ejecución en laboratorio aislado comparando `search` con `filtered_domain` y con el valor calculado, con y sin fecha nula. |
| Q-S02 | ¿`filtered_domain` sobre un campo con `search` evalúa realmente el valor calculado y no el método? (deducción de `domains.py:1009` frente a `1123`) | Traza de ejecución. |
| Q-S03 | ¿Qué ocurre con el valor cacheado de `is_expired` al cambiar `state` o `validity_date` en la misma transacción (sin `@api.depends`)? | Experimento de caché con registro de invalidaciones. |
| Q-S04 | ¿Qué recibe `_search_is_expired` con `('is_expired','=',False)` y con valores no booleanos? | Instrumentación del método. |
| Q-S05 | ¿Tiene `Domain.custom(to_sql=…)` predicado en memoria? ¿Qué hace `filtered_domain` con `is_unfulfilled`? | Lectura de `Domain.custom` y ejecución. |
| Q-S06 | Efecto del instante («today» en A frente a B), zona horaria y compañías. | Experimento con reloj controlado. |
| Q-S07 | ¿Cómo se buscaría «anticipo superior a 500»? ¿Existe forma sin `compute_sql` ni `search` para `prepayment_amount`? | Estudio de `compute_sql` y de dominios con `Domain.custom`. Otra investigación. |
| Q-S08 | Instalaciones con otros módulos: ¿redefiniciones de `search` o `compute` sobre los mismos campos? | Inventario de módulos y MRO por base. |
| Q-S09 | `_search_related` (`fields.py:815`) y su manejo de nulos, no estudiado aquí. | Lectura específica. |
| Q-S10 | Permisos: ¿el método de búsqueda se ejecuta con el mismo entorno que el cálculo cuando `compute_sudo` es falso? | Lectura de `compute_sudo` y experimento. |
