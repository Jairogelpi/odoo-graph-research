# Matriz de resultados · EXP-5502

282 pruebas (47 brazos × 3 bloques × 2 modos). Generada por `matriz.py` desde las capturas. Criterios en [Protocolo (depurado)](Protocolo_depurado.md) §4.

## 1. Hipótesis

|ID|Clasificación|Evidencia (resumen)|
|---|---|---|
|H1|respaldada|combinaciones recibidas {('in', 'OrderedSet([True])'): 12, ('not in', 'OrderedSet([True])'): 18}; fuera de lo previsto: []|
|H2|respaldada|66 pruebas; discrepancias: []|
|H3|respaldada|pruebas con rutas distintas: []|
|H4|respaldada|pedidos draft/sent con fecha nula: 4; en C01 R1 contiene []; en C02 R1 los contiene todos: True|
|H5|respaldada|pedidos con fecha = hoy en draft/sent: 4|
|H6|respaldada|123 pruebas det examinadas; llamadas a determine_domain dentro de R2/R3: 0|
|H7|respaldada|TA2 lectura caliente={False}, tras invalidar={True}, search misma sesión={True}, filtered_domain={False}|
|H8|respaldada|TA3 lectura misma transacción={False}, fría={True}, search={True}, filtered_domain={False}|
|H15|respaldada|TA1 lectura caliente={False}, search={True}, filtered_domain caliente={False}, fría={True}, tras invalidar={True}|
|H16|respaldada|TA2 sesión independiente y TA4 (sesión propia frente a independiente)|
|H9|respaldada|discrepancias: []; relojes inestables: []; T en Kiritimati=2026-12-13, Pago Pago=2026-12-12, UTC=2026-12-12; esperados distintos entre UTC y Kiritimati: True|
|H10|respaldada|discrepancias de R1: []|
|H11|respaldada|secuencia de UF1 (det): [('in', 'NotImplemented'), ('not in', 'NotImplemented'), ('=', "['&', ('state'")]|
|H12|respaldada|R1: {'clase': 'ValueError', 'msg': "Field has no SQL representation because it is not stored in condition ('prepayment_amount', '>', 500)"}; R2c/R3c iguales al oráculo; además PP2–PP5 R2c: [True, True, True, True]|
|H13|respaldada|discrepancias: []|
|H14|respaldada|141 pares min/det; rutas con ids o errores distintos: []; rutas con distinto recuento SQL: 1|
|E-H17|restringida|Ver 05.04 (acceso restringido).|

## 2. Brazos de comparación (R1 = search; R2c/R2h = filtered_domain frío/caliente; R3c/R3h = lectura y predicado frío/caliente)

Cada celda: pruebas con **igualdad con el oráculo** / pruebas realizadas. «err» = excepción en todas. Entre paréntesis, FP/FN de la primera prueba.

|Brazo|Condición|Esperados|R1|R2c|R3c|R3h|R2h|
|---|---|---|---|---|---|---|---|
|C14|`['is_expired', '=', 'False']`|52/64|6/6|6/6|6/6|6/6|6/6|
|C05|`['is_expired', 'in', [True]]`|12/64|6/6|6/6|6/6|6/6|6/6|
|PP4|`['prepayment_amount', '=', 500]`|2/8|err ValueError|6/6|6/6|6/6|6/6|
|C04|`['is_expired', '!=', False]`|12/64|6/6|6/6|6/6|6/6|6/6|
|D04|`['!', '&', ['is_expired', '=', True], ['state', '=', 'sent']]`|58/64|6/6|6/6|—|—|6/6|
|PP2|`['prepayment_amount', '>=', 500]`|5/8|err ValueError|6/6|6/6|6/6|6/6|
|C12|`['is_expired', '=', 1]`|12/64|6/6|6/6|6/6|6/6|6/6|
|UF5|`['is_unfulfilled', 'not in', [True]]`|4/7|0/6 (FP 0, FN 1)|0/6 (FP 3, FN 0)|0/6 (FP 3, FN 0)|0/6 (FP 3, FN 0)|0/6 (FP 3, FN 0)|
|D01|`['!', ['is_expired', '=', True]]`|52/64|6/6|6/6|—|—|6/6|
|C02|`['is_expired', '=', False]`|52/64|6/6|6/6|6/6|6/6|6/6|
|C11|`['is_expired', 'not in', []]`|64/64|6/6|6/6|6/6|6/6|6/6|
|D02|`['&', ['is_expired', '=', True], ['user_id', '=', 95]]`|6/64|6/6|6/6|—|—|6/6|
|C08|`['is_expired', 'in', [True, False]]`|64/64|6/6|6/6|6/6|6/6|6/6|
|D03|`['|', ['is_expired', '=', True], ['state', '=', 'sale']]`|28/64|6/6|6/6|—|—|6/6|
|SC3|`[['validity_date', '=', False]]`|8/64|6/6|6/6|—|—|6/6|
|C03|`['is_expired', '!=', True]`|52/64|6/6|6/6|6/6|6/6|6/6|
|SC2|`[['validity_date', '<', 'today']]`|24/64|6/6|6/6|—|—|6/6|
|PP5|`['prepayment_amount', '!=', 500]`|6/8|err ValueError|6/6|6/6|6/6|6/6|
|PP1|`['prepayment_amount', '>', 500]`|3/8|err ValueError|6/6|6/6|6/6|6/6|
|SC1|`[['state', '=', 'sent']]`|16/64|6/6|6/6|—|—|6/6|
|Z03|`['is_expired', '=', True]` · PAGO|12/64|6/6|6/6|6/6|6/6|6/6|
|Z04|`['is_expired', '=', False]` · PAGO|52/64|6/6|6/6|6/6|6/6|6/6|
|P02|`['is_expired', '=', False]` · ord|26/32|6/6|6/6|6/6|6/6|6/6|
|UF1|`['is_unfulfilled', '=', True]`|3/7|6/6|0/6 (FP 0, FN 3)|0/6 (FP 0, FN 3)|0/6 (FP 0, FN 3)|0/6 (FP 0, FN 3)|
|C06|`['is_expired', 'not in', [True]]`|52/64|6/6|6/6|6/6|6/6|6/6|
|UF3|`['is_unfulfilled', '!=', True]`|4/7|0/6 (FP 0, FN 1)|0/6 (FP 3, FN 0)|0/6 (FP 3, FN 0)|0/6 (FP 3, FN 0)|0/6 (FP 3, FN 0)|
|C10|`['is_expired', 'in', []]`|0/64|6/6|6/6|6/6|6/6|6/6|
|C13|`['is_expired', '=', None]`|52/64|6/6|6/6|6/6|6/6|6/6|
|C15a|`['is_expired', '<', True]`|—/64|err ValueError|err ValueError|sin oráculo|sin oráculo|err ValueError|
|UF2|`['is_unfulfilled', '=', False]`|4/7|0/6 (FP 0, FN 1)|0/6 (FP 3, FN 0)|0/6 (FP 3, FN 0)|0/6 (FP 3, FN 0)|0/6 (FP 3, FN 0)|
|Z02|`['is_expired', '=', False]` · KIRI|48/64|6/6|6/6|6/6|6/6|6/6|
|P03|`['is_expired', '=', True]` · all|12/64|6/6|6/6|6/6|6/6|6/6|
|C09|`['is_expired', 'not in', [True, False]]`|0/64|6/6|6/6|6/6|6/6|6/6|
|C01|`['is_expired', '=', True]`|12/64|6/6|6/6|6/6|6/6|6/6|
|Z01|`['is_expired', '=', True]` · KIRI|16/64|6/6|6/6|6/6|6/6|6/6|
|C07|`['is_expired', 'in', [False]]`|52/64|6/6|6/6|6/6|6/6|6/6|
|UF4|`['is_unfulfilled', 'in', [True]]`|3/7|6/6|0/6 (FP 0, FN 3)|0/6 (FP 0, FN 3)|0/6 (FP 0, FN 3)|0/6 (FP 0, FN 3)|
|PP3|`['prepayment_amount', '<', 500]`|3/8|err ValueError|6/6|6/6|6/6|6/6|
|C15b|`['is_expired', 'like', 'x']`|—/64|err ValueError|err ValueError|sin oráculo|sin oráculo|err ValueError|
|P01|`['is_expired', '=', True]` · ord|6/32|6/6|6/6|6/6|6/6|6/6|

## 3. Brazos temporales (S9): igualdad de cada paso con su oráculo (6 pruebas por paso)

|Brazo|Paso|Igual al oráculo|
|---|---|---|
|TA1|hoy_lectura|6/6|
|TA1|d1_lectura_caliente|0/6|
|TA1|d1_search_misma_sesion|6/6|
|TA1|d1_filtered_domain_caliente|0/6|
|TA1|d1_lectura_fria|6/6|
|TA1|d1_tras_invalidar|6/6|
|TA2|write_lectura_caliente|0/6|
|TA2|write_search_misma_sesion|6/6|
|TA2|write_filtered_domain_caliente|0/6|
|TA2|write_tras_invalidar|6/6|
|TA2|sesion_indep_search_sin_confirmar|6/6|
|TA2|sesion_indep_lectura_sin_confirmar|6/6|
|TA3|utc_lectura|6/6|
|TA3|kiri_lectura_misma_transaccion|0/6|
|TA3|kiri_search_misma_transaccion|6/6|
|TA3|kiri_filtered_domain_misma_transaccion|0/6|
|TA3|kiri_lectura_fria|6/6|
|TA4|s1_search_tras_write|6/6|
|TA4|s1_lectura_tras_write|6/6|
|TA4|s2_search|6/6|
|TA4|s2_lectura|6/6|

## 4. Complementariedad de `is_unfulfilled` (R1, primera prueba det de cada brazo)

`= True` → ['a', 'f', 'g']. `= False` → ['b', 'd', 'e']. Fuera de ambas: ['c']. Solapamiento: [].
