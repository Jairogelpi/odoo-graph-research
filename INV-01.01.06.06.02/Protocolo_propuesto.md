# Protocolo propuesto E-REL-1 (NO EJECUTADO · requiere revisión y congelación)

12 de diciembre de 2026 · Propuesta; no se ejecuta sin aprobación expresa. Independiente de Q-S15 y de EXP-5502.

## Objetivo

Contrastar HR1–HR6 ([Matriz](Matriz.md) §5) sobre `sale.order.show_sol_numbers` (principal) y `sale.order.line.salesman_id` (contraste almacenado), en el laboratorio aislado (copia desechable, sin red, datos sintéticos, Odoo sin modificar) con la infraestructura de 05.03 (controlador, congelación de protocolo y código por huella, captura original, verificador separado, análisis posterior con criterios fijados).

## Universo y fixtures

2 compañías con `show_sol_numbers` distinto; 8 pedidos (compañía × `user_id` con y sin valor); 8 líneas con un producto de servicio. Usuario administrador de laboratorio para el recorrido principal; **un único usuario ordinario adicional con acceso de lectura a `sale.order` pero sin acceso a `res.company`** solo para HR5 (lectura individual de un pedido propio; sin recordsets mixtos).

## Brazos

|ID|Contenido|Hipótesis|
|---|---|---|
|R-META|**atributos internos** vía `env[modelo]._fields[campo]` (`compute`, `inverse`, `search`, `compute_sql`, `compute_sudo`, `precompute`, `depends`) y, aparte, la **descripción** de `fields_get` (`store`, `readonly`, `related`, `searchable`, `string`, `help`, `groups`, `depends`); se comparan ambos, sin suponer que `fields_get` expone los internos|HR2|
|R-S|`search` con `=`, `!=`, `in`, `not in` sobre `show_sol_numbers` vs lectura y `filtered_domain` por pedido, caché fría|HR1|
|R-P|cambiar `show_sol_numbers` de una compañía: leer antes (caché caliente), cambiar con `write`, leer en la misma transacción, invalidar, leer de nuevo|HR3|
|R-A|igual con `salesman_id` y `order_id.user_id`: valor antes y después de `write`, antes y después de `flush_all`, lectura SQL de la columna|HR4|
|R-N|línea sin `user_id` en el pedido: valor de `salesman_id`|HR6|
|R-U|**caracterización sin predicción** (HR5): usuario ordinario; lecturas individuales de `show_sol_numbers` de un pedido propio y de `res.company` directamente, y escritura en el destino, registrando valor o excepción|HR5|

## Controles

Oráculo independiente: valor leído por SQL directo de `res_company.show_sol_numbers` unido al pedido (no la lectura ORM). Control de instrumentación: ejecutar cada brazo con y sin envoltorios de registro y comparar; recuento SQL registrado. Instante y zona irrelevantes (sin fechas).

## Criterios

HR1: conjuntos iguales entre `search`, lectura y oráculo. HR3/HR4: valor leído tras el cambio igual al oráculo en la ventana indicada; se registra en qué paso difiere. HR5: caracterización; sin criterio de refutación. Clasificación: respaldada, refutada o inconclusa con criterio fijado antes de ejecutar.

## Límites

Un solo modelo y campos; no cubre `_inherits`, x2many ni `compute_sql` más allá de su disponibilidad; las pseudo-réplicas del mismo proceso no son replicación independiente (lección de EXP-5502); no estudia seguridad. Salida: el análisis, la matriz y el informe de la fase siguiente. **Sin recordsets que mezclen usuarios con y sin acceso.**
