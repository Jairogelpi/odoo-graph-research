# Protocolo experimental propuesto · EXP-5502 (sin ejecutar)

12 de diciembre de 2026. **Propuesta para revisión.** No se ha ejecutado nada. Debe aprobarse antes de medir y registrarse sin cambios (huella) antes del primer experimento. Reutiliza el procedimiento de EXP-5403: laboratorio aislado sin red, copia desechable, usuarios y registros sintéticos, sin modificar el código de Odoo.

## 1. Pregunta

¿Bajo qué condiciones `search([('is_expired', op, v)])` devuelve el mismo conjunto que evaluar `is_expired` sobre cada registro del mismo universo y aplicar `op, v`? Con control de universo, permisos, caché, contexto y momento.

## 2. Registro previo (antes de medir)

Versión y huellas de las fuentes ([Inventario](Inventario.md)), módulos instalados, MRO efectiva de `sale.order`, propiedades efectivas de `is_expired`, `is_unfulfilled`, `prepayment_amount`, `state`, `validity_date`, métodos efectivos de cálculo y búsqueda (con fichero y línea), usuarios, compañías, zona horaria, reloj y datos. Se guarda una huella del registro.

## 3. Universo y datos sintéticos

- Compañía A (autorizada) y compañía B (no autorizada para el usuario ordinario).
- Por compañía: 5 estados (`draft`, `sent`, `sale`, `done`, `cancel`) × 6 fechas (nula, T−30, T−1, T, T+1, T+30) = 30 pedidos mínimos, 60 en total. Sin líneas ni efectos externos (sin correo, sin red, sin pagos).
- Usuarios: administrador (`sudo`), ordinario de ventas con acceso solo a A, y ordinario con acceso a A y B.
- **Universo autorizado `U` definido por el montaje**, no por una búsqueda: lista de ids según compañía y usuario, guardada antes de medir. Se verifica con una búsqueda por `id in` sin `is_expired` (K1).
- Referencia temporal `T`: la fecha local de la zona, capturada una vez. Las fechas del universo se derivan de `T`. Zonas: UTC, `Pacific/Kiritimati` (+14) y `Pacific/Pago_Pago` (−11), elegidas para que fecha local y UTC difieran. El experimento se aborta si la fecha local cambia durante la medición. El reloj controlado (K6) se aplica mediante una intervención de la prueba, documentada aparte, nunca en el código de Odoo.

## 4. Oráculo independiente

`O(r) = estado ∈ {draft, sent} ∧ validity_date ≠ nulo ∧ validity_date < T`, calculado en Python **desde la especificación del dato** (la tabla de §3), sin leer `is_expired`, sin llamar a `_search_is_expired` ni a `_compute_is_expired`. Se valida con R5 (búsqueda sobre `state` y `validity_date` almacenados, sin el método). Si R5 ≠ O, el defecto está en el oráculo o en el montaje y se detiene la serie.

## 5. Rutas, condiciones y controles

Las de [Matriz.md](Matriz.md): condiciones C01–C15, composiciones D01–D04, datos V01–V07, rutas R1–R6, controles K1–K7 y contrastes X01–X04. Un factor por vez. Cada brazo se repite en tres bloques con orden distinto y en modo mínimo (solo fronteras) y detallado (instrumentado), con un entorno nuevo por repetición.

## 6. Instrumentación

Registrar, por brazo: operador y valor originales, operador y valor **recibidos por `_search_is_expired`** (envolviendo la llamada desde la prueba, sin modificar el método), dominio devuelto, dominio optimizado final, SQL ejecutado, ids de R1–R4, accesos a `Field.__get__` y a `_compute_is_expired`, lecturas de caché, usuario efectivo, zona, y desenlace transaccional. Las lecturas añadidas por la observación se marcan y no se cuentan como cómputo del experimento.

## 7. Hipótesis y criterios de refutación

| ID | Hipótesis | Refutada si |
|---|---|---|
| H1 | El método solo recibe `in`/`not in` con `[True]` | Cualquier otra combinación llega al método en C01–C14 |
| H2 | R1 = O para C01–C11 sobre `U` | Cualquier registro de `U` en R1 △ O |
| H3 | R1 = R2 = R3 = R4 con caché limpia | Alguna diferencia con K1–K3 cumplidos |
| H4 | La negación incluye `validity_date` nula (V01) | V01 ∈ R1 para C01 o V01 ∉ R1 para C02 |
| H5 | V03 (fecha = T) no caduca en ninguna ruta | V03 ∈ R1, R2 o R3 en C01 |
| H6 | `filtered_domain` no invoca `Field.search` | Se registra una llamada a `_search_is_expired` en R2 |
| H7 | Una modificación de `state`/`validity_date` sin invalidación deja `is_expired` obsoleto en la misma transacción (K4) | El valor releído coincide con O tras el cambio |
| H8 | Cambiar `tz` por contexto en la misma transacción devuelve el valor cacheado con la zona anterior (K5) | El valor releído coincide con O en la zona nueva |
| H9 | R1 y R3 coinciden con zona ±14 h y fecha local ≠ UTC | V07 difiere entre rutas |
| H10 | Con usuario ordinario, R1 ⊆ U_autorizado y R1 = O ∩ U | R1 contiene ids fuera de U o falta alguno de O ∩ U |
| H11 | `is_unfulfilled = True` se resuelve por la ruta de compatibilidad (X01) | El método recibe `=` en la primera llamada |
| H12 | `prepayment_amount > 500` falla en R1 y funciona en R2/R3 (X03–X04) | R1 devuelve resultados, o R2/R3 fallan |

Clasificación final: **respaldada**, **refutada** o **inconclusa**. Una hipótesis con evidencia insuficiente es inconclusa aunque los valores coincidan.

## 8. Métricas

Por brazo y ruta frente a O y entre rutas: **VP, FP, FN, VN**, precisión y exhaustividad, y la lista de ids discrepantes con su dato (estado, fecha, compañía, usuario, zona). Una discrepancia se clasifica antes de interpretarla: *montaje*, *universo*, *permisos*, *caché*, *contexto*, *momento* o *semántica*. Solo la última puede apuntar a una diferencia entre búsqueda y cálculo, y se documenta como hallazgo local para revisión, no como defecto.

## 9. Criterios de parada y límites

Se detiene ante cualquier efecto fuera del contenedor, fallo del oráculo (R5 ≠ O), cambio de fecha local durante un brazo o diferencia en `U` entre rutas. Los resultados valen solo para esta versión, módulos y datos. No se implementa ningún componente de producto.

## 10. Entregables previstos

Protocolo con huella, código reproducible, observaciones originales, matriz de resultados, informe, inventario de evidencias y verificador de huellas (como `verificar_huellas.py` de INV-01.01.06.05.04.03).
