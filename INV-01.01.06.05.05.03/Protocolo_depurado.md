> **Versión depurada.** Derivada del protocolo congelado `Protocolo.md` (SHA-256 `69c064ac6c11b4ebc1e2a48d338e89820711dbf0aaa07a323a5fdeb6425a25c6`), conservado íntegro en el repositorio confidencial. Solo se sustituyeron los párrafos de las sondas de acceso (líneas 13, 55, 63, 80 y 88 del original). No sustituye al original ni a su huella.

# EXP-5502 · Protocolo congelado de validación experimental de búsqueda y equivalencia

12 de diciembre de 2026 · Odoo Enterprise 20.0+e-20261202 · laboratorio aislado sin red · registros sintéticos

Este documento se congela **antes de la serie**. Su huella y la de `experimento.py` están en `Congelado.sha256`; `laboratorio.py` se niega a ejecutar la serie si cualquiera de las dos cambia. El protocolo propuesto de [INV-01.01.06.05.05.02/Protocolo.md](../INV-01.01.06.05.05.02/Protocolo.md) se conserva: sus **doce hipótesis y sus criterios de refutación** se mantienen tal cual (H1–H12, §4). Las matrices de condiciones están en [05.02/Matriz.md](../INV-01.01.06.05.05.02/Matriz.md).

## 1. Revisión previa y piloto (declaración)

Antes de congelar se ejecutó un **piloto** (carpeta `Piloto/`, no es evidencia, se conserva por transparencia) para depurar el montaje. **Se vieron resultados cualitativos del piloto antes de congelar.** Cambios hechos tras el piloto, todos de instrumento o de control, ninguno sobre una hipótesis ni un criterio previo:

1. `sale.order.state` solo admite `draft`, `sent`, `sale`, `cancel` en esta versión (`addons/sale/models/sale_order.py:26-31`); se quitó `done` del universo (64 pedidos en lugar de 80).
2. Se añadieron los marcadores de ruta en el registro de eventos.
3. *[Párrafo omitido en la versión general: sondas de acceso bajo evaluación confidencial.]*
4. Para `is_unfulfilled = False` se añadió un segundo oráculo (`esperado_alt`, §3.4), porque «no pendiente de entrega» admite dos lecturas empresariales.
5. El registro de dominios abrevia las listas largas de ids.

## 2. Universo, datos y referencia temporal

- **Usuarios** (compañía única): administrador (uid 1, `sudo`), `ord` (grupo vendedor, solo documentos propios), `all` (vendedor con todos los documentos). Creados en la copia desechable, sin grupos de administración.
- **Pedidos de vencimiento (64):** propietario `ord` o `adm` × estado {draft, sent, sale, cancel} × `validity_date` ∈ {nula, D0−30, D0−2, D0−1, D0, D0+1, D0+2, D0+30}, con D0 = fecha UTC al crear. Sin líneas. Verificados por SQL tras crearlos (el montaje se aborta si algo no coincide).
- **Pedidos de anticipo (8):** (total, %) ∈ {(0; 10 %), (200; 10 %), (4000; 10 %), (5000; 10 %), (5010; 10 %), (6000; 10 %), (1200; 50 %), (1000; 50 %)}; una línea de servicio; moneda y redondeo registrados.
- **Pedidos de entrega (7):** `a` venta con bien sin entregar; `b` venta solo servicio; `c` borrador con bien; `d` venta con bien entregado por completo; `e` venta sin líneas; `f` venta con bien sin entregar y servicio; `g` venta con bien entregado a la mitad (la entrega se fija por SQL en la copia).
- **Universo autorizado `U`**: lo fija el montaje (ids guardados en `Preparacion.json`), no una búsqueda. Para `ord` (sin `wide`) son los 32 pedidos propios. Para `adm` y `all` son los 64.
- **Referencia temporal**: contexto `tz` explícito en cada entorno. Zonas: `UTC`, `Pacific/Kiritimati` (+14) y `Pacific/Pago_Pago` (−11). El oráculo calcula «hoy» de la zona **desde el reloj del sistema con `zoneinfo`**, sin usar Odoo. Cada brazo registra la fecha local al empezar y al terminar; si difieren, el brazo se marca **inconcluso por reloj**.
- **Cambio controlado de fecha (TA1)**: dentro del proceso de prueba y solo durante el brazo, se sustituye `datetime` del módulo `odoo.orm.fields_temporal` por una subclase cuyo `now()` suma un día. No se modifica ningún archivo de Odoo. Es una intervención de la prueba y se registra en el brazo.

## 3. Rutas, oráculo, controles

### 3.1 Rutas

| Ruta | Descripción |
|---|---|
| R1 | `search(['&', ('id','in',U)] + dominio)` en entorno nuevo |
| R2c | `browse(U).filtered_domain(dominio)` en entorno nuevo (caché fría) |
| R3c | Lectura del campo registro a registro y predicado en Python, caché fría |
| R3h | Igual que R3c repetida en el mismo entorno (caché caliente) |
| R2h | `filtered_domain` en el mismo entorno tras R3c (caché caliente) |

Cada ruta fría usa un cursor y una transacción nuevos. Se mide tiempo y `cr.sql_log_count` por ruta.

### 3.2 Oráculo independiente

`O(r) = estado ∈ {draft, sent} ∧ validity_date no nula ∧ validity_date < hoy(zona)`, calculado en Python desde la especificación del dato. Se valida cada vez con una consulta SQL directa (`sql_oraculo`); si no coincide, el brazo se marca **inconcluso por oráculo**. Para anticipos: `round_half_up(Decimal(%) × Decimal(total), 0,01)`. Para entregas: `estado = sale ∧ existe línea de bien con entregado < pedido`, validado con SQL. Los valores booleanos se interpretan con `coerce` (verdadero para `true`, `1`, `t`, `yes`, `y`; falso para el resto).

### 3.3 Modos

`min`: sin instrumentación (solo resultados, tiempos y contador SQL). `det`: se envuelven, durante el brazo, `Field.determine_domain`, `_compute_is_expired`, `Domain.optimize_full` y `Cursor.execute`, y se restauran al terminar. Cada brazo se ejecuta en ambos modos y en tres bloques con orden distinto (semillas 5501–5503). **282 pruebas** = 47 brazos × 3 bloques × 2 modos.

### 3.4 Brazos

- **S1 (C01–C11):** `is_expired` con `=`, `!=`, `in`, `not in` sobre `[True]`, `[False]`, `[True, False]`, `[]`. Usuario `adm`, zona UTC.
- **S2 (C12–C15):** `=1`, `=None`, `='False'` (exploratorios; el oráculo sigue `coerce`) y `<`, `like` (solo se registra error o resultado: sin oráculo).
- **S3 (D01–D04):** `!`, `&`, `|` y `!&` con otras condiciones. R1, R2c, R2h.
- **S4 (Z01–Z04):** C01 y C02 en Kiritimati y Pago Pago.
- **S5 (P01–P03):** usuario ordinario (`ord`) y `all`. Otras sondas del bloque S5 se omiten en esta versión (restringidas).
- **S6 (SC1–SC3):** campos almacenados (control positivo): `state = 'sent'`, `validity_date < 'today'`, `validity_date = False`.
- **S7 (UF1–UF5):** `is_unfulfilled` con `= True`, `= False`, `!= True`, `in [True]`, `not in [True]`. Segundo oráculo `esperado_alt`: para valores que casan con «falso», solo pedidos en `sale` sin líneas pendientes.
- **S8 (PP1–PP5):** `prepayment_amount` con `>`, `>=`, `<`, `=`, `!=` frente a 500.
- **S9 (TA1–TA4):** TA1 vigencia con caché caliente y reloj +1 día; TA2 `write` de `validity_date` con caché caliente y sesión independiente; TA3 cambio de `tz` por contexto en la misma transacción; TA4 `write` de `state` sin confirmar y sesión independiente. Cada paso se compara con su oráculo del paso y con una lectura fría y una lectura tras `invalidate_recordset`.

### 3.5 Sondas de acceso (caracterización)

*[Párrafo omitido en la versión general: sondas de acceso bajo evaluación confidencial.]*

## 4. Hipótesis y criterios de refutación

H1–H12 son las de [05.02/Protocolo.md §7](../INV-01.01.06.05.05.02/Protocolo.md), sin cambios. Su evaluación operativa es la siguiente (decidida antes de medir):

| ID | Hipótesis | Se **respalda** si | Se **refuta** si |
|---|---|---|---|
| H1 | El método solo recibe `in`/`not in` con `[True]` | En C01–C14 (det), toda llamada de `determine_domain` sobre `is_expired` tiene `(op,valor)` ∈ {`in`,`not in`} × `OrderedSet([True])` | Cualquier otra combinación |
| H2 | R1 = O en C01–C11 | R1 sin FP ni FN en todos los bloques y modos | Algún FP o FN |
| H3 | R1 = R2c = R3c = R3h = R2h con caché limpia | Mismas listas de ids en S1 | Alguna diferencia (controles K1–K3 cumplidos) |
| H4 | La negación incluye pedidos de fecha nula | En C02, R1 incluye todos los pedidos draft/sent de fecha nula; en C01 ninguno | Lo contrario |
| H5 | Fecha = hoy no caduca en ninguna ruta | Pedidos draft/sent con fecha D0 ∉ R1, R2c, R3c en C01/UTC | Alguno incluido |
| H6 | `filtered_domain` no invoca `Field.search` | En det, ninguna llamada a `determine_domain` sobre `is_expired` entre los marcadores R2c y el siguiente | Alguna llamada |
| H7 | Sin invalidación, `is_expired` queda obsoleto tras un `write` (TA2) | `write_lectura_caliente` ≠ oráculo del paso y `write_tras_invalidar` = oráculo | `write_lectura_caliente` = oráculo |
| H8 | Cambiar `tz` por contexto devuelve el valor cacheado con la zona anterior (TA3) | `kiri_lectura_misma_transaccion` ≠ oráculo y `kiri_lectura_fria` = oráculo | Lectura caliente = oráculo |
| H9 | R1 = R3c con ±14 h y fecha local ≠ UTC | Z01–Z04 sin FP ni FN en R1 y R3c, con reloj estable | Alguna diferencia |
| H10 | Con usuario ordinario, R1 ⊆ U_autorizado y R1 = O ∩ U | P01–P03: R1 sin FP ni FN respecto al oráculo restringido | R1 con ids fuera del universo, o faltan |
| H11 | `is_unfulfilled = True` se resuelve por la ruta de compatibilidad | En UF1 (det), la primera llamada del método recibe `in` y devuelve `NotImplemented`, y una posterior recibe `=` | La primera llamada recibe `=` |
| H12 | `prepayment_amount > 500` falla en R1 y funciona en R2/R3 | PP1: R1 con error de «no stored», R2c y R3c = oráculo | R1 devuelve ids, o R2/R3 fallan |
| H13 | Control positivo almacenado: R1 = R2c = R2h = O | SC1–SC3 sin diferencias | Alguna diferencia (invalida el montaje) |
| H14 | La instrumentación no cambia los resultados | Para cada (brazo, bloque), ids de min = ids de det en todas las rutas | Alguna ruta con ids distintos |
| H15 | Vigencia: tras avanzar un día, la lectura caliente no cambia y `search` sí (TA1) | `d1_lectura_caliente` ≠ oráculo del paso y `d1_search_misma_sesion` = oráculo | Lectura caliente = oráculo |
| H16 | Sesión independiente: no ve lo no confirmado; la propia sí (TA2, TA4) | `sesion_indep_*` = oráculo previo (TA2); `s1_*` = [] y `s2_*` = oráculo (TA4) | Alguna diferencia |

**Caracterización restringida (E-H17):** omitida en esta versión. **Descriptivo:** `esperado` y `esperado_alt` de UF1–UF5; C12–C15; rendimiento (tiempos, consultas SQL, número de cálculos) sin conclusiones generales.

Clasificación: **respaldada**, **refutada** o **inconclusa** (reloj, oráculo o montaje fallidos, o evidencia ausente). Coincidir en ids no basta si falta la llamada necesaria para el criterio.

## 5. Interpretación de discrepancias

Toda diferencia entre rutas o con el oráculo se clasifica antes de interpretarse como **montaje, universo, permisos, caché, contexto, momento, oráculo o semántica**. Solo «semántica» apunta a una diferencia entre búsqueda y cálculo y se documenta como **hallazgo local para revisión**, nunca como defecto. A = B no demuestra corrección frente a C (oráculo). No se generaliza a otras versiones ni instalaciones.

## 6. Límites

`compute_sql`, `Domain.custom`, `ir.access` y la seguridad no se estudian. No se modifica Odoo. No se generaliza el rendimiento. Todo el código es de prueba; no se implementa ningún componente de producto. Cualquier hallazgo relacionado con permisos se documenta con la evidencia local y queda para revisión responsable del responsable de la investigación.
