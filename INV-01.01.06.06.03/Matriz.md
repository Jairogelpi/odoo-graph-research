# Matriz de resultados · E-REL-1

78 pruebas (13 brazos × 3 bloques × 2 modos). Generada por `matriz.py`. Criterios: [Protocolo.md](Protocolo.md) §6.

## 1. Hipótesis

|ID|Clasificación|Evidencia|
|---|---|---|
|H1|respaldada|504 pasos con predicción, todos cumplen|
|H2|respaldada|23/23 comprobaciones; fallan: []; repeticiones idénticas: True|
|H3|respaldada|90 pasos con predicción, todos cumplen|
|H4|respaldada|102 pasos con predicción, todos cumplen; trabajo pendiente tras el write de origen: {2} líneas|
|H5|caracterización|ver §4|
|H6|respaldada|18 pasos con predicción, todos cumplen|
|H7|respaldada|30 pasos con predicción, todos cumplen|
|H8|respaldada|18 pasos con predicción, todos cumplen|
|H9|respaldada|354 pasos con predicción, todos cumplen|
|H10|respaldada|36 pares min/det; diferencias: []|
|H11|respaldada|72 pasos con predicción, todos cumplen|

## 2. Pasos con predicción por brazo (cumplen / totales, todas las repeticiones y modos)

|Brazo|Pasos con predicción|Cumplen|Pasos sin predicción (descriptivos)|
|---|---|---|---|
|A1|9|54/54|cache_lineas_tras_write, columna_tras_lectura_sin_flush, pendiente_tras_lectura, pendiente_tras_write|
|A2|3|18/18||
|A3|10|60/60|pendiente|
|A4|6|36/36||
|A5|5|30/30||
|M0|0|0/0|arbol_ln, arbol_so, cadena_ln, cadena_so, dependientes_intermedio_ln, dependientes_intermedio_so, dependientes_ln, dependientes_so, fields_g|
|P1|9|54/54|cache_antes, cache_tras_write, pendiente_tras_write, sql_tras_search|
|P2|4|24/24||
|P3|9|54/54|cache_testigos_antes, cache_testigos_tras_mover|
|P4|5|30/30|sql_columna_c3, sql_columna_tras_falso|
|S1|54|324/324||
|S2|30|180/180||
|U1|0|0/0|compania_directa_show_sol_numbers, compania_via_pedido_show_sol_numbers, control_compania_no_permitida_lectura_directa, escritura_destino, e|

## 3. Observaciones descriptivas (bloque 1, modo `min`)

|Dato|Valor|
|---|---|
|P1 · caché del campo tras escribir el destino (ids en caché)|`[230, 231, 232, 236, 237, 238, 239]`|
|P1 · caché antes|`[230, 231, 232, 233, 234, 235, 236, 237, 238, 239]`|
|P1 · trabajo pendiente tras el write (no almacenado)|`{}`|
|A1 · trabajo pendiente tras el write de origen (almacenado)|`{'salesman_id@sale.order.line': 2}`|
|A1 · trabajo pendiente tras la lectura|`{}`|
|P3 · testigos en caché antes / tras mover|`[230, 231, 232, 234, 235, 236, 237, 238, 239]` / `[230, 231, 232, 234, 235, 236, 237, 238, 239]`|
|P4 · columna del destino NULL|`[[None]]`|

## 4. U1 · caracterización sin predicción (H5; las 6 pruebas dieron lo mismo)

|Operación (usuario ordinario, registros propios salvo el control)|Resultado|
|---|---|
|grupos_efectivos|['Basic Pricelists', 'Is regular user', 'Manage your manufacturing orders from t|
|pedido_propio_show_sol_numbers|True|
|compania_via_pedido_show_sol_numbers|True|
|compania_directa_show_sol_numbers|True|
|control_compania_no_permitida_lectura_directa|AccessError|
|linea_propia_salesman_id|96|
|escritura_destino|AccessError|
|escritura_proyeccion|True|
|fields_get_so|True|
