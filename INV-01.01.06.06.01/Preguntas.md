# Preguntas abiertas · INV-01.01.06.06.01

|ID|Pregunta|Para contrastar|
|---|---|---|
|Q16|¿`search` (reescritura `any`/`any!`) y lectura (`_compute_related`) coinciden para `show_sol_numbers`, también con valores nulos y con `any!`/`compute_sudo`?|Experimento posterior, protocolo congelado|
|Q17|Al cambiar el destino (`res.company.show_sol_numbers`), ¿se invalida la caché del `related` no almacenado y se recalcula el almacenado (`salesman_id`) en la misma transacción?|ídem|
|Q18|¿Qué eslabones del camino de `show_sol_numbers` cumplen la condición de `compute_sql` y de `search` en esta instalación (`store`, `column_type`, `_access_domain_heavy` de `res.company`)?|Consulta de metadatos del registro|
|Q19|¿Qué propiedades se heredan de verdad (cadena de `string`, `help`, `groups`, `aggregator`) y cuáles se pisan al declararlas?|Lectura de `fields_get` / experimento|
|Q20|¿Cómo se comporta el `related` con eslabones x2many (`[:1]`) y con registros nuevos (`inverse` «ambos reales o ambos nuevos»)?|Caso nativo adicional|
|Q21|¿Qué sucede con la definición de un `related` cuando cambia la de un campo intermedio (reconfiguración del registro, `field_setup_dependents`)?|Lectura de `setup_models` + experimento|
|Q22|¿Qué representa para la autorización que el camino se calcule con `compute_sudo`? (solo modelado; no se estudia seguridad en esta línea)|Requisito de modelado|
