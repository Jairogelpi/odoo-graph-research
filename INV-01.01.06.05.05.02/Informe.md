# INV-01.01.06.05.05.02 · Ejecución y equivalencia semántica de los métodos de búsqueda

12 de diciembre de 2026 · Odoo Enterprise 20.0+e-20261202 · **Investigación exclusivamente estática. No se ejecutó ningún experimento.**

[Diagrama](Diagrama.md) · [Matriz de condiciones](Matriz.md) · [Protocolo propuesto](Protocolo.md) · [Inventario](Inventario.md) · [Preguntas](Preguntas.md) · Fase previa: [INV-01.01.06.05.05.01](../INV-01.01.06.05.05.01/Informe.md)

Convención: **[O]** observación del código local, **[D]** deducción, **[H]** hipótesis, **[G]** garantía expresa en el código. Las referencias `fichero:línea` apuntan a [05.01/Fuentes](../INV-01.01.06.05.05.01/Fuentes) y a [Fuentes](Fuentes). Q15, Q-S01 y Q-S02 **siguen abiertas**.

## 1. Planteamiento formal

Para una condición `φ` sobre un campo `f`, un contexto `c` y el universo autorizado `U`:

- Búsqueda: `R_s = Search(D, c)`, con `D = [(f, op, v)]`.
- Evaluación individual: `R_e = { r ∈ U : φ(f(r, c)) }`.
- Propiedad a contrastar: `R_s = R_e`.

El informe previo concluyó que el ORM no compara ambas. Este estudio añade una precisión: **el propio ORM declara la intención de equivalencia en un punto de la transacción, pero no la comprueba.** `optimize_full` dice que las optimizaciones avanzadas «pueden depender de sobreescrituras del modelo (métodos de búsqueda de campos, etc.) y la equivalencia semántica solo se garantiza en el punto dado de la transacción» (`domains.py:461-470`, [G]). Esa garantía alcanza a la reescritura del dominio, no demuestra que `search` y `compute` coincidan para un campo concreto. [D]

Hay además un tercer término que la formulación no recoge: el **universo** `U`. `Search` aplica el dominio de acceso en la consulta (`models.py:4889-4919`) y `R_e` solo evalúa lo que se le entrega. Una diferencia de universo puede parecer una diferencia semántica. El protocolo la separa mediante controles.

## 2. Recorrido de una condición (reconstrucción)

Cada paso con su referencia. La figura está en [Diagrama.md](Diagrama.md).

1. **Entrada.** `Model.search` → `_search` convierte a `Domain`, añade el filtro `active` si procede y llama a `optimize_full` (`models.py:4895-4909`). [O]
2. **Representación.** Una condición es `DomainCondition(field_expr, operator, value)`. El nivel de optimización avanza por `BASIC → DYNAMIC_VALUES → FULL` hasta un punto fijo (`domains.py:173-178`, `478-495`). [O]
3. **Normalización básica.** `=`/`!=` → `in`/`not in` con conjunto. `in []` → `FALSE`, `not in []` → `TRUE` (`domains.py:1372-1384`). En booleanos, `_optimize_boolean_in` (`1557-1577`):
   - exige `in`/`not in` con colección (otro operador lanza error «Cannot compare…»);
   - convierte valores no booleanos (con `DeprecationWarning`) por `str2bool`/`bool`;
   - si el valor es `[False]`, **invierte el operador y usa `[True]`**. Su comentario: «it eases the implementation of search methods». [O]
4. **Tautología booleana.** `in [True, False]` → `TRUE`, `not in [True, False]` → `FALSE`, antes de llamar al método (`domains.py:1010`). [O]
5. **Resolución del campo.** `_field(model)` toma `model._fields[nombre]`, el campo efectivo del registro de modelos. El método se resuelve con `getattr(records, nombre)` (`fields.py:67-84`), por la MRO. [O]
6. **Invocación de `Field.search`.** Solo en nivel `FULL` y si `field.search` (`domains.py:1009`). Pasos en `_optimize_field_search_method` (`1041-1115`): permiso de lectura del campo, `sudo` si `compute_sudo`, llamada, reintento con operador inverso y negación, compatibilidad `in`/`not in` por valores, error final. [O]
7. **Interpretación del dominio devuelto.** `Domain(computed_domain, internal=True)`, que acepta notación polaca con `!` y `&`. Se vuelve a optimizar (`1017`) y continúa hasta `FULL`. [O]
8. **Negación.** `DomainNot._optimize_step` optimiza el hijo y después aplica `_negate` (`domains.py:585`). Para desigualdades, `_negate` añade «o es nulo» cuando el campo no tiene valor falsy (`897-909`, `_INVERSE_INEQUALITY` en `160`). [O]
9. **Permisos.** `sec_domain = self._access_domain('read')` se optimiza y se añade a la consulta (`models.py:4889-4919`). [O] `_access_domain` usa `ir.access` (`models.py:3603`), no se estudia aquí.
10. **SQL.** `domain._to_sql` → `Field.condition_to_sql` (`fields.py:1432`). Para desigualdades en `date`, el valor falsy es `None`, así que **un valor nulo no cumple `<` ni `>=`** (`fields.py:1509-1520`). [O]

## 3. Comparación de rutas

| Aspecto | `search` (A) | `filtered_domain` | Lectura individual |
|---|---|---|---|
| Entrada | `models.py:4861` | `models.py:5732-5741` | `Field.__get__` (`fields.py:1816`) |
| Nivel de optimización | `FULL` | `DYNAMIC_VALUES` (`domains.py:1123`) | no aplica |
| ¿Consulta `Field.search`? | **Sí** (`1009`) | **No** [D] (la rama está bajo `FULL`) | No |
| ¿Consulta `compute`? | No directamente. Solo si el dominio devuelto lo hace | **Sí**, por `filter_function` → `Field.__get__` (`domains.py:1168`, `fields.py:1558-1567`) | Sí, en caché fallida |
| Caché | No usa el valor cacheado del campo | Usa y llena la caché | Usa y llena la caché |
| Permisos | `ir.access` en la consulta | Ninguno sobre la lista recibida; `__get__` comprueba acceso al campo (`1823`) | Acceso al campo |
| Contexto | `env` del `search` | `env` del recordset | `env` del recordset |
| Campo almacenado | SQL sobre la columna (o `search` si lo declara) | Valor cacheado/leído | Idem |
| No almacenado sin SQL (`prepayment_amount`) | **Error** (`domains.py:1021-1022`) | **Funcionaría** por el valor calculado [D] | Idem |

Consecuencia [D]: la ruta B existe incluso donde A es imposible. Responder «anticipo mayor de 500» por B es posible en principio, con su coste: evalúa todo `U` en memoria y depende del cálculo.

Comportamiento de `__get__` ante caché fallida (`fields.py:1853`, comentario de casos): campo real **no almacenado y calculado → se calcula**; **no almacenado y no calculado → valor por defecto**. [O]

## 4. `sale.order.is_expired`

### 4.1 Definiciones

- Cálculo (`sale_order.py:1114-1121`): `state in ("draft","sent") and validity_date and validity_date < today`, con `today = fields.Date.context_today(self)`.
- Búsqueda (`1123-1127`): si `operator == "in"` devuelve `[state in (draft,sent), validity_date < "today"]`; en otro caso, `["!","&"] + eso`. No usa `value`.
- Sin `@api.depends` ni `@api.depends_context`. Sin `store`. [O]

### 4.2 Qué recibe el método

Por 3 y 4 de §2, **solo puede recibir `in` o `not in` con `[True]`**: [D]

| Condición original | Tras normalizar | ¿Llega al método? |
|---|---|---|
| `= True`, `!= False`, `in [True]` | `in [True]` | Sí → rama `expired_domain` |
| `= False`, `!= True`, `in [False]`, `not in [True]` | `not in [True]` | Sí → rama negada |
| `in [True,False]`, `not in [True,False]` | `TRUE` / `FALSE` | No |
| `in []`, `not in []` | `FALSE` / `TRUE` | No |
| `= 1`, `= 'False'`, `= None` | convertidos a booleano | Sí, con aviso de obsolescencia |
| `<`, `like`… | error de comparación | No (por confirmar, Q-S12) |

El método **nunca devuelve `NotImplemented`**, así que las ramas de reintento no intervienen.

### 4.3 ¿Cuándo es correcto ignorar `value`?

[D] Es correcto **si y solo si** el valor es siempre `[True]`: el operador contiene toda la información. Esa condición la impone la normalización del ORM (§2.3), no el método. Dejaría de serlo si:
- otro código llamara a `Field.determine_domain` o al método directamente con valores no normalizados (en lo leído, solo `domains.py` llama a `determine_domain`; no se revisaron otros addons);
- una versión posterior del ORM cambiara la normalización;
- un módulo redefiniera `search` conservando el nombre.

No se clasifica como defecto: dentro del recorrido leído no hay entrada que lo active. [D]

### 4.4 Condiciones del cálculo y de la búsqueda

Oráculo empresarial propuesto: `O(r) = estado ∈ {draft, sent} ∧ validity_date ≠ nulo ∧ validity_date < hoy(tz)`.

| Caso | Cálculo (B) | Búsqueda (A), deducida |
|---|---|---|
| `validity_date` nula | `False` | `True`: nula no cumple `<`. `False`: la negación aporta «o nula» (`897-909`) |
| `validity_date` anterior a hoy, estado draft/sent | `True` | `True` |
| `validity_date` igual a hoy | `False` (`<` estricto) | `False` (`<` estricto) |
| `validity_date` posterior | `False` | `False` |
| Estado `sale`, `done`, `cancel` | `False` | `False` |
| Negación | complemento de B | complemento en SQL con nulos incluidos [D] |
| Zona horaria | `env.tz` (`environments.py:317-325`) | `parse_date` con `env.tz` (`date_utils.py:176-181`) |

Todas las filas coinciden **en la lectura**. Es una deducción coherente, no una demostración: Q-S01.

### 4.5 Diferencias posibles no excluidas por la lectura

1. **Instante de referencia.** A resuelve `"today"` al optimizar (nivel `DYNAMIC_VALUES`, `domains.py:1631-1642`). B lo resuelve al calcular y lo deja en caché. Son momentos distintos. [D]
2. **Caché obsoleta.** Sin dependencias, `modified` no encuentra disparadores para invalidar `is_expired` al cambiar `state` o `validity_date` (`models.py:6276-6300`, [H] sobre ausencia de disparadores). Solo `invalidate_all`/`invalidate_model` o el fin de transacción lo limpian (`environments.py:389-410`).
3. **Caché independiente del contexto.** `_get_cache_impl` separa la caché por contexto solo si el campo declara `depends_context` (`fields.py:1714-1721`). `is_expired` no lo declara, aunque su valor depende de `tz`. [D] Un cambio de zona dentro de la misma transacción podría devolver un valor calculado con otra. [H]
4. **Permisos.** A aplica `ir.access` a `U`; B opera sobre lo que se le pasa. Si `U_B ≠ U_A` aparecen falsos positivos/negativos que no son semánticos. [D]

## 5. Contrastes

### 5.1 `prepayment_amount` (sin representación de búsqueda)

`compute` + `inverse`, sin `search`/`store`/`compute_sql` (`sale_order.py:154-160`). **Capacidad de lectura: sí. Capacidad de búsqueda: no** (`domains.py:1021-1022`). Capacidad de filtrado en memoria: sí por valor calculado [D]. El significado empresarial («importe exigido») no cambia entre rutas; sí cambia lo que cada una puede *responder*.

### 5.2 `is_unfulfilled` (búsqueda sin cálculo)

Declara `search` y ningún `compute` (`sale_order.py:468-470`). **Hallazgo nuevo de esta lectura [D]:** el método comprueba `operator not in {"=", "!="}` → `NotImplemented` (`1130-1131`). Pero el ORM ya normalizó `=` a `in [True]`, así que **la primera llamada recibe `in`/`not in` y devuelve `NotImplemented`**. Lo que lo hace funcionar es la compatibilidad de `domains.py:1100-1106`: descompone `in [True]` en `determine_domain(model, '=', True)` y `not in [True]` en `'!='`. Es decir, las ramas `=`/`!=` del método se alcanzan solo por la ruta de compatibilidad. Si esa ruta desapareciera, el campo dejaría de ser buscable sin cambiar su código. No es un defecto observado; es una dependencia no evidente. Q-S11.

Lectura individual: no almacenado y no calculado → valor por defecto (§3). [O] Una búsqueda `= True` puede devolver pedidos que al leerlos muestran `is_unfulfilled = False`. [D] Capacidad de búsqueda ≠ capacidad de lectura ≠ significado empresarial.

### 5.3 Capacidad de búsqueda, lectura y significado

| Campo | Buscar | Leer | Significado empresarial |
|---|---|---|---|
| `prepayment_amount` | No | Sí (calculado) | Importe exigido |
| `is_expired` | Sí (método) | Sí (calculado) | Pedido caducado; búsqueda y lectura **deducidas** coherentes |
| `is_unfulfilled` | Sí (método, por compatibilidad) | Solo el valor por defecto | «Pedido con entregas pendientes»; solo expresado por la búsqueda |

## 6. Estrategias de resolución para una petición empresarial

Para «pedidos con anticipo superior a 500 €» o «pedidos caducados»:

| Estrategia | Condición necesaria | Estado según este estudio |
|---|---|---|
| Búsqueda nativa | El campo es buscable y su método equivale al significado | `is_expired`: plausible, sin demostrar. `prepayment_amount`: imposible |
| Reformular el dominio | Equivalencia demostrada con campos con SQL | Requiere evidencia por experimento. No existe un dominio simple para `P × T` |
| Calcular y filtrar (`filtered_domain`/lectura) | Permisos, contexto y coste | Posible incluso donde A falla [D] |
| Extensión nativa (`search` o `compute_sql`) | Verificación y mantenimiento | Fuera de alcance |
| Aclarar o abstenerse | Sin evidencia suficiente | Opción por defecto cuando falten pruebas |

## 7. Implicaciones para Odoo Graph

La unidad «campo» necesita, además de identidad y estructura, **capacidades operativas con evidencia**:

1. **Capacidad de búsqueda.** `store`, `compute_sql`, `search` efectivo, origen (declarado o `_search_related`) y motivo del rechazo.
2. **Operadores soportados.** Tres niveles distintos: *los que acepta el método*, *los que llegan tras normalizar*, *los que funcionan por compatibilidad* (§5.2). No son lo mismo.
3. **Transformaciones.** Registrar la cadena de §2 y qué paso reescribe cada valor.
4. **Semántica.** Una regla empresarial independiente del código (el oráculo), con vínculo a las dos implementaciones.
5. **Dependencias temporales y de contexto.** `today`, zona, usuario, compañía; y si la caché las respeta (`depends_context`).
6. **Evidencias de equivalencia.** Por campo, universo, operador, contexto y momento. Con tres estados: *demostrada localmente*, *refutada*, *sin evidencia*.
7. **Estrategias alternativas** (§6) con precondiciones comprobables.
8. **Abstención.** Cuando: el campo carezca de `compute` o de `search`; no tenga `depends`/`depends_context` y dependa del tiempo; el método use SQL directo o ignore valores sin garantía local; o la equivalencia esté sin evidencia.

## 8. Límites

Solo lectura de código. No se instaló ni ejecutó nada nuevo. No se leyeron `ir.access`, `compute_sql` ni el resto de `Domain.custom`. Nada de lo anterior autoriza a llamar defecto a ninguna discrepancia. K35–K39 siguen en comprensión estática hasta que se ejecute el protocolo.
