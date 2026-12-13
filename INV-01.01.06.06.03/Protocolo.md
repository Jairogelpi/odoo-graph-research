# Protocolo E-REL-1 · Validación experimental de los campos `related` (INV-01.01.06.06.03)

12 de diciembre de 2026 · Se congela con `Congelado.sha256` (protocolo + `experimento.py`) antes de la serie. Casos: `sale.order.show_sol_numbers` (no almacenado) y `sale.order.line.salesman_id` (almacenado). Derivado de [06.02](../INV-01.01.06.06.02/Informe.md) y sus [correcciones](../INV-01.01.06.06.02/Correcciones.md). **No toca Q-S15**: no hay recordsets que mezclen usuarios con y sin acceso; la caracterización de acceso son lecturas individuales sin predicción.

## 1. Declaraciones previas

1. **Pilotos:** antes de congelar se ejecutaron tres pilotos (no son evidencia; el último está en `Piloto/`, los anteriores se sobrescribieron o, el segundo, se conserva en el repositorio confidencial). Descubrieron: crear una compañía crea secuencias (DDL) y exige `CREATE` sobre el esquema para el rol de ensayo en la copia desechable (concedido solo ahí); `Boolean` no tiene `comodel_name`; las comparaciones de tuplas; y que las **predicciones de A5 estaban bien en este protocolo pero mal codificadas**, y la sonda U1 **no estaba restringida a registros propios del usuario ordinario**: se corrigió para que solo toque registros autorizados. Los resultados cualitativos de los pilotos se vieron antes de congelar; por tanto E-REL-1 es una validación sobre condiciones previamente exploradas, no ciega.
2. **Ampliaciones sobre las seis hipótesis de 06.02** (registradas antes de ejecutar): H7 (escritura SQL fuera del ORM), H8 (alcance de `precompute` en la creación), H9 (destino con valor NULL), H10 (la instrumentación no cambia los resultados), H11 (sesión independiente, commit y rollback). Las seis originales (HR1–HR6) se renombran H1–H6 sin cambiar su contenido.
3. Las **predicciones** de §5 se fijan por lectura estática, antes de ejecutar.

## 2. Universo (laboratorio aislado: copia desechable, sin red, Odoo sin modificar)

3 compañías: `c1` (la principal; `show_sol_numbers` = verdadero), `c2` (falso), `c3` (**NULL** en la base). 2 usuarios: comercial A y el ordinario B (`ord`, vendedor interno con acceso solo a su compañía c1 y a sus propios documentos). 10 pedidos (3 compañías × propietarios A, B, ninguno; más un pedido `B2` de c1 con propietario B), 2 líneas por pedido (20). Todos los pedidos en borrador; el valor `state` no interviene. Cada prueba parte de un estado canónico restablecido por SQL y confirmado; las escrituras de cada brazo se revierten salvo las que se confirman a propósito (P1, A1).

## 3. Oráculo: semántica fijada antes de medir

- `show_sol_numbers(pedido)` = valor de `res_company.show_sol_numbers` de la compañía del pedido; **NULL cuenta como falso**. Oráculo por SQL independiente (`JOIN` con `COALESCE`) y por un modelo de estado en Python que se actualiza con cada escritura del brazo.
- `salesman_id(línea)` = `sale_order.user_id` del pedido de la línea; **sin usuario → vacío (falso)**. Oráculo de procedencia por SQL (`JOIN` línea–pedido) y oráculo de la columna almacenada `sale_order_line.salesman_id` por SQL.
- Operadores sobre el valor: `=`, `!=`, `in`, `not in` con la semántica de Python sobre el valor del oráculo (`!= v` incluye los falsos/NULL cuando `v` es verdadero/un usuario).
- **Coincidencia no es corrección**: las rutas se comparan entre sí y con el oráculo; el oráculo no usa ninguna ruta evaluada.

## 4. Rutas y observación

R1 `search`; R2c/R2h `filtered_domain` (caché fría / caliente); R3c/R3h lectura por registro (fría / caliente). Estados de la transacción: antes y después de `flush_all`, tras `commit`, tras `rollback`, y lectura por una **sesión independiente** (cursor nuevo). Modos: `min` (sin instrumentación) y `det` (sustituye temporalmente el `compute` y el `search` de los dos campos y `Cursor.execute`, registra llamadas, ids y SQL, y restaura). Se registra: cadena efectiva, identidades del destino y del intermedio, dependencias declaradas y efectivas, invalidaciones (contenido de la caché del campo), trabajo pendiente (`transaction.tocompute`), cálculos, SQL y desenlace transaccional. 13 brazos × 3 bloques × 2 modos = 78 pruebas.

## 5. Brazos, hipótesis y predicciones

|Brazo|Contenido|Hipótesis|Predicción [fijada antes]|
|---|---|---|---|
|M0|atributos internos `_fields[...]` frente a `fields_get` y `ir_model_fields`; cadena; dependientes y árbol de disparadores del destino y del intermedio|H2|`so`: `compute`=`_compute_related`, sin `inverse`, con `search` y `compute_sql`, `store` falso, `readonly` verdadero, `compute_sudo` verdadero, `depends`=`['company_id.show_sol_numbers']`; `ln`: `store`, `precompute`, `readonly`, sin `inverse`, sin `search` ni `compute_sql`, `depends`=`['order_id.user_id']`; `fields_get` no expone `compute`, `inverse`, `compute_sudo`, `precompute`|
|S1|9 condiciones sobre `show_sol_numbers` (R1, R2c, R3c, R2h, R3h)|H1, H9|todas iguales al oráculo, también con c3 = NULL|
|S2|6 condiciones sobre `salesman_id` (R1, R2c, R3c)|H1|todas iguales al oráculo y a la columna|
|P1|cambiar el destino (c2 falso→verdadero): lectura caliente, búsqueda, `filtered_domain`, SQL antes/después de flush, sesión independiente antes/después de commit|H3, H11|lectura caliente = nuevo valor (la dependencia invalida); SQL antes del flush = viejo; sesión independiente: viejo antes del commit, nuevo después|
|P2|ídem con rollback|H11|la base y la lectura vuelven al valor previo|
|P3|cambio de relación intermedia (`company_id`), antiguo y nuevo destino, testigos|H3|el pedido sigue al destino actual; modificar el antiguo no lo cambia; modificar el nuevo sí; los testigos no cambian|
|P4|destino NULL: lectura, búsqueda, paso a verdadero|H9|`= False` y `!= True` incluyen a los pedidos de c3; `= True` no|
|A1|cambiar el origen (`order.user_id`): pendiente, caché, columna antes/después de flush, sesión independiente, testigos|H4, H11|trabajo pendiente tras el `write` (líneas del pedido); lectura = nuevo valor; columna = viejo antes del flush, nuevo después|
|A2|ídem con rollback|H11|columna y lectura vuelven al valor previo|
|A3|mover una línea (`order_id`), antiguo y nuevo destino, testigos|H4|la línea sigue al pedido actual; el antiguo no la altera; el nuevo sí; testigos sin cambio|
|A4|línea de pedido sin usuario; asignar/vaciar; **creación** con `salesman_id` explícito distinto y sin él|H6, H8|vacía→vacía; sigue la asignación; en la creación el valor aportado se **descarta** y se calcula (`readonly` + `precompute`)|
|A5|`UPDATE` SQL de `sale_order.user_id` fuera del ORM|H7|la lectura y la columna **no** se actualizan (copia) hasta recalcular por el ORM; `search` sobre `salesman_id` coincide con la columna, no con el origen|
|U1|**caracterización sin predicción** (H5): usuario ordinario; lecturas individuales de `show_sol_numbers`, de la compañía por el pedido y directa, de otra compañía, de `salesman_id`; una escritura al destino y otra a la proyección (revertidas); `fields_get`|H5|se registra valor o excepción; sin criterio de refutación|

H10: para cada brazo y paso, los ids/valores en `min` y `det` son idénticos. H11: P1/P2/A1/A2 (commit, rollback, sesión independiente).

## 6. Criterios de clasificación (fijados antes)

H1, H2, H3, H4, H6, H7, H8, H9, H11: **respaldada** si cada paso con predicción cumple (`ok` verdadero) en las tres repeticiones y en ambos modos; **refutada** si algún paso con predicción falla de forma reproducible (en las 3 repeticiones); **inconclusa** si hay errores de montaje o resultados inestables. Los pasos sin predicción se describen. H5: caracterización. H10: respaldada si la comparación min/det no difiere. Las tres repeticiones son pseudo-réplicas del mismo proceso (limitación EXP-5502).

## 7. Si una modificación exige alterar reglas empresariales o dependencias ajenas

Se registra como **no evaluada**: no se estudian restricciones de `sale.order` (estados, confirmación, facturación), cambios de compañía con líneas confirmadas, ni otros módulos que enlacen estos campos.

## 8. Límites

Un modelo y dos campos; datos sintéticos; 3 repeticiones deterministas del mismo proceso; instante único; el estado canónico se restablece por SQL (no por el ORM); sin x2many ni `_inherits`; sin `compute_sql` más allá de su disponibilidad (M0); sin concurrencia real; sin seguridad más allá de U1. No se modifica Odoo.

## 9. Resultado del piloto (no es evidencia)

Con las correcciones de §1 el tercer piloto (26 pruebas, un bloque) cumplió todas las predicciones de §5 y la comparación `min`/`det` solo difirió en los ids de líneas creadas (secuencias no transaccionales); esa comparación se reformuló por valores. No se cambió ninguna hipótesis ni predicción.
