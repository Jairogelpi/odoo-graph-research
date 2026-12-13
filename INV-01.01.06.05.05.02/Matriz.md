# Matriz de condiciones · `sale.order.is_expired` (INV-01.01.06.05.05.02)

Predicción **estática**, por deducción del código. Ninguna fila está ejecutada. «Recibe» es lo que `_search_is_expired` obtendría según [Informe §2-4](Informe.md). «Esperado» es la salida del oráculo independiente `O(r)` (estado ∈ {draft, sent} ∧ fecha no nula ∧ fecha < hoy(tz)).

## A. Condiciones sobre el campo

| ID | Condición original | Normalizada (deducción) | Recibe el método | Dominio devuelto | Esperado | Experimento |
|---|---|---|---|---|---|---|
| C01 | `= True` | `in [True]` | `in`, `[True]` | `expired_domain` | O(r) | E-S1 |
| C02 | `= False` | `not in [True]` | `not in`, `[True]` | `!(expired_domain)` | ¬O(r) | E-S1 |
| C03 | `!= True` | `not in [True]` | igual que C02 | igual que C02 | ¬O(r) | E-S1 |
| C04 | `!= False` | `in [True]` | igual que C01 | igual que C01 | O(r) | E-S1 |
| C05 | `in [True]` | sin cambio | igual que C01 | igual que C01 | O(r) | E-S1 |
| C06 | `not in [True]` | sin cambio | igual que C02 | igual que C02 | ¬O(r) | E-S1 |
| C07 | `in [False]` | `not in [True]` | igual que C02 | igual que C02 | ¬O(r) | E-S1 |
| C08 | `in [True, False]` | `TRUE` | no se llama | — | todos | E-S1 |
| C09 | `not in [True, False]` | `FALSE` | no se llama | — | ninguno | E-S1 |
| C10 | `in []` | `FALSE` | no se llama | — | ninguno | E-S1 |
| C11 | `not in []` | `TRUE` | no se llama | — | todos | E-S1 |
| C12 | `= 1` | `in [True]` + aviso | igual que C01 | igual que C01 | O(r) | E-S2 |
| C13 | `= None` | `= False` → C02 | igual que C02 | igual que C02 | ¬O(r) | E-S2 |
| C14 | `= 'False'` | `str2bool` → False | igual que C02 | igual que C02 | ¬O(r) | E-S2 |
| C15 | `< True`, `like` | error de comparación (por confirmar) | no se llama | error | n/a | E-S2 |

## B. Composición

| ID | Dominio | Qué se contrasta | Experimento |
|---|---|---|---|
| D01 | `['!', ('is_expired','=',True)]` | Negación aplicada tras reescribir (`domains.py:585`) frente a C02 | E-S3 |
| D02 | `['&', C01, ('company_id','=',X)]` | Composición con condición almacenada | E-S3 |
| D03 | `['|', C01, ('state','=','sale')]` | Disyunción | E-S3 |
| D04 | `['!', '&', C01, ('state','=','sent')]` | Negación de conjunción (nulos y De Morgan) | E-S3 |

## C. Datos límite (universo sintético, hoy = T en la zona de prueba)

| ID | Estado | `validity_date` | `O(r)` | Riesgo contrastado |
|---|---|---|---|---|
| V01 | draft | nula | falso | Nulos en A y en la negación |
| V02 | sent | T−1 | verdadero | Caso base |
| V03 | draft | T | falso | Día de vencimiento (`<` estricto) |
| V04 | sent | T+1 | falso | Posterior |
| V05 | draft | T−30 / T+30 | verdadero / falso | Lejanas |
| V06 | sale, done, cancel | T−1 | falso | Estados irrelevantes |
| V07 | cualquiera | T−1 con zona +14 / −11 | según la zona | Fecha local ≠ UTC |

## D. Rutas comparadas por condición

| Ruta | Descripción | Qué consulta |
|---|---|---|
| R1 | `search(D)` con usuario autorizado | `Field.search`, SQL, `ir.access` |
| R2 | `U.filtered_domain(D)` | Valor calculado y caché (deducido) |
| R3 | `[r for r in U if φ(r.is_expired)]` | `compute` y caché |
| R4 | Igual que R3 en entorno nuevo (sin caché) | `compute` |
| R5 | `search` sobre campos almacenados literales (`state in (...)`, `validity_date < T`) | SQL puro, sin método |
| R6 | Oráculo `O(r)` calculado en Python desde la especificación del dato | Independiente de Odoo |

## E. Controles de confusión

| Control | Qué aísla |
|---|---|
| K1 · mismo `U` para R1–R4 (ids fijados por el montaje) | Permisos frente a semántica |
| K2 · usuario con acceso total frente a usuario ordinario | Efecto de `ir.access` |
| K3 · R3 y R4 | Caché frente a cálculo |
| K4 · cambiar `validity_date` por ORM y releer sin invalidar | Caché obsoleta (Q-S03) |
| K5 · cambiar `tz` por contexto en la misma transacción | Caché independiente del contexto |
| K6 · reloj fijado antes y después de medianoche local | Instante de referencia |
| K7 · R5 frente a R6 | Verifica el oráculo con SQL ajeno al método |

## F. Contrastes

| ID | Campo | Condición | Qué se espera de la lectura estática | Experimento |
|---|---|---|---|---|
| X01 | `is_unfulfilled` | `= True` y `= False` | El método recibe `in`/`not in` y devuelve `NotImplemented`; la compatibilidad lo rescata (Q-S11) | E-S4 |
| X02 | `is_unfulfilled` | R2 / R3 | Lectura = valor por defecto; R2/R3 vacíos o uniformes | E-S4 |
| X03 | `prepayment_amount` | `> 500` por R1 | Error «no stored» | E-S5 |
| X04 | `prepayment_amount` | `> 500` por R2/R3 | Funciona por valor calculado | E-S5 |
