# INV-01.01.06.05.05.03 · Validación experimental de búsqueda y equivalencia semántica

12 de diciembre de 2026 · EXP-5502 · Odoo Enterprise 20.0+e-20261202 · laboratorio aislado sin red, registros sintéticos

[Protocolo (depurado)](Protocolo_depurado.md) · [Matriz de resultados](Matriz.md) · Resultados por ruta e hipótesis: repositorio confidencial · [Inventario y verificador](Inventario.md) · Fases previas: [05.01](../INV-01.01.06.05.05.01/Informe.md), [05.02](../INV-01.01.06.05.05.02/Informe.md)

Convención: **[O]** observado, **[D]** deducido, **[H]** hipótesis pendiente. Todos los resultados valen **solo** para esta versión, estos módulos (176), estos datos y estas condiciones. Ninguno se extrapola.

## 1. Respuesta

**Para `sale.order.is_expired`, en las 66 pruebas de C01–C11 y en las demás condiciones booleanas ensayadas, `search`, `filtered_domain` y la evaluación individual devolvieron exactamente los registros que prescribe el oráculo empresarial independiente**, con caché fría, un instante fijo y tres zonas horarias, **para los usuarios y universos de P01–P03**. Las sondas de acceso con el universo completo se excluyen de esta afirmación (E-H17, restringido). El oráculo transcribe la definición de caducidad del código evaluado (independiente del mecanismo, no de la especificación): coincidir con él prueba coherencia entre rutas, no que el negocio quiera esa definición. Esa coincidencia es local y no es una prueba de equivalencia universal. El mismo experimento muestra que **la equivalencia depende de condiciones que el ORM no controla**:

- **Caché y tiempo.** Con la caché caliente, la lectura de `is_expired` quedó obsoleta en los tres cambios ensayados (avanzar un día, modificar `validity_date`, cambiar la zona horaria por contexto). `search` acertó siempre. `filtered_domain` con caché caliente heredó el error de la lectura. Invalidar el campo lo corrigió. [O]
- **`is_unfulfilled` no es equivalente a su lectura:** su lectura devuelve siempre el valor por defecto, así que `filtered_domain` y el filtrado por lectura fallan frente al oráculo (tres omisiones con `= True`; tres falsos positivos con `= False`). `search` acierta con `= True`. Con `= False` devuelve «pedidos en venta sin líneas pendientes», que no es el complemento de `= True`: un borrador con un bien queda fuera de ambas búsquedas. [O]
- **`prepayment_amount` no es buscable,** pero `filtered_domain` y la lectura dieron el conjunto correcto en los cinco operadores y en los dos límites exactos de 500. [O]

Además se observó un comportamiento de acceso que **sin predicción asignada** (el piloto ya lo había mostrado) y que se trata como hallazgo restringido, fuera de este documento (E-H17; ver [05.04](../INV-01.01.06.05.05.04/Cierre.md)).

## 2. Procedencia y desviaciones

- **Protocolo y código congelados** antes de la serie (`Congelado.sha256`). `laboratorio.py` comprueba esas huellas, las 13 + 2 fuentes del contenedor ([05.01](../INV-01.01.06.05.05.01/Inventario.md), [05.02](../INV-01.01.06.05.05.02/Inventario.md)) y que los módulos instalados no cambian. Contenedores sin red, copia lógica desechable de `inv00_lab`, sistema de archivos de solo lectura. Eliminados al terminar.
- **Piloto previo (no es evidencia).** Se ejecutó antes de congelar; se vieron resultados cualitativos. Descubrió que `done` no es un estado válido de `sale.order` en 20.0 (el primer intento falló al crear el universo), llevó a añadir marcadores de ruta y las sondas de acceso, el segundo oráculo para `is_unfulfilled` y la abreviatura del registro de dominios. **No se cambió ninguna hipótesis ni criterio.** Está en `Piloto/` por transparencia. Las sondas de acceso se tratan como caracterización porque el piloto ya había mostrado su resultado.
- **Serie:** 282 pruebas (47 brazos × 3 bloques × 2 modos), 64 + 8 + 7 pedidos, 3 usuarios. Reloj estable en 282/282 (la fecha local no cambió durante ningún brazo). Oráculo validado por SQL en las 174 pruebas donde se aplica. Módulos iguales al cierre.
- **Instrumentación (modo `det`):** se envolvieron durante cada brazo `Field.determine_domain`, `_compute_is_expired`, `Domain.optimize_full` y `Cursor.execute`, y se restauraron al salir. El reloj se desplazó dentro del proceso de prueba solo en TA1. No se modificó ningún archivo de Odoo.
- **Análisis:** `analisis.py` aplica los criterios del protocolo (escrito después de la captura, con los criterios ya fijados en `Protocolo.md §4`).

- **Revisión independiente** (agente distinto del autor, solo lectura): [Revision_general.md](../INV-01.01.06.05.05.04/Revision_general.md). Aclaraciones aceptadas: el piloto conservado en `Piloto/` es un ensayo general del código ya modificado y los pilotos anteriores se sobrescribieron; los criterios de §4 del protocolo se redactaron después de ver resultados cualitativos, por lo que EXP-5502 es una validación sobre condiciones previamente exploradas, no una evaluación ciega; la validación SQL del oráculo cubre 174 de 282 pruebas (S1, S2, S4, S5, S7), no «cada vez»; las 3 repeticiones por bloque son pseudo-réplicas deterministas del mismo proceso.

## 3. Hipótesis (resumen; detalle en [Matriz.md](Matriz.md))

| ID | Resultado | Lo que se observó |
|---|---|---|
| H1 | **Respaldada** | En 30 llamadas al método de `is_expired` (C01–C07, C12–C14, modo det) los argumentos fueron solo `in` (12) o `not in` (18) con `OrderedSet([True])`. [O] |
| H2 | **Respaldada** | `search` = oráculo en las 66 pruebas de C01–C11. |
| H3 | **Respaldada** | `search`, `filtered_domain` y la lectura (fría y caliente, sin cambios de datos) devolvieron los mismos ids en C01–C11. |
| H4 | **Respaldada** | Con `= False`, `search` incluyó los 4 pedidos draft/sent de fecha nula; con `= True`, ninguno. |
| H5 | **Respaldada** | Ningún pedido draft/sent con fecha = hoy apareció como caducado en `search`, `filtered_domain` ni en la lectura. |
| H6 | **Respaldada** | 0 llamadas a `determine_domain` dentro de las rutas `filtered_domain` y lectura, en 123 pruebas `det`. |
| H7 | **Respaldada** | Tras `write` de `validity_date`, la lectura caliente quedó obsoleta (6/6), la búsqueda de la misma sesión acertó (6/6) y invalidar el campo corrigió la lectura (6/6). |
| H8 | **Respaldada** | Cambiar `tz` por contexto en la misma transacción devolvió el valor calculado con la zona anterior (6/6). `search` y la lectura fría acertaron. |
| H9 | **Respaldada solo con +14 h (Kiritimati)** | Con Kiritimati (+14 h) la fecha local fue 2026-12-13 y la UTC 2026-12-12, y el conjunto esperado difirió. `search` y la lectura coincidieron con el oráculo en ambas. Con Pago Pago (−11 h) la fecha local coincidía con la UTC en el momento del experimento: **no discrimina**. |
| H10 | **Respaldada** | Con usuario ordinario, `search` devolvió el oráculo restringido a sus pedidos (P01, P02), con el usuario `all`, el oráculo completo (P03) y, con el universo completo, solo los 6 propios. |
| H11 | **Respaldada** | `is_unfulfilled`: la primera llamada recibió `in`/`not in`, devolvió `NotImplemented`, y solo después se alcanzó `=`/`!=`. Idéntico en los tres bloques. |
| H12 | **Respaldada** | `search` falló con «Field has no SQL representation because it is not stored». `filtered_domain` y la lectura coincidieron con el oráculo en los cinco operadores. |
| H13 | **Respaldada** | Control positivo almacenado (`state`, `validity_date`): `search` = `filtered_domain` = oráculo. |
| H14 | **Respaldada (con matiz)** | Los ids y errores fueron idénticos en 141/141 pares min/det. El recuento SQL difirió en una ruta (P03, bloque 1: 3 consultas sin instrumentación, 1 con ella). Es coherente con el primer uso del usuario `all` en el proceso; la prueba ocupa la posición 72 del orden de ejecución y es la primera con el usuario `all` (revisión independiente); los recuentos SQL y tiempos de `min` dependen de cachés de registro que no se aislaron entre brazos. |
| H15 | **Respaldada** | Con el reloj +1 día, la lectura caliente no cambió (2 de 4 esperados), `search` acertó (6/6) y la lectura fría y la invalidación corrigieron. |
| H16 | **Respaldada** | Una sesión independiente no vio la modificación sin confirmar (TA2) ni la cancelación (TA4); la sesión propia sí la vio al buscar tras escribir. |
| E-H17 | **Caracterización** | Ver §4. |

«Respaldada» significa que se cumplió el criterio fijado, no que la propiedad valga en general.

## 4. Hallazgos locales

### 4.1 Condiciones no booleanas y normalización

`('is_expired', '<', True)` y `('is_expired', 'like', 'x')` lanzaron `ValueError: Cannot compare 'is_expired' to <class …> which is not a collection of length 1` en `search` y en `filtered_domain` por igual: el error nace en la normalización de tipo (`domains.py:1557-1564`) y el método de búsqueda no llegó a invocarse. `= 1`, `= None` y `= 'False'` se normalizaron a booleanos y coincidieron con el oráculo (el aviso de obsolescencia no se capturó). [O]

### 4.2 Caché y vigencia temporal

El valor de `is_expired` se conserva en la caché de la transacción sin dependencias que lo invaliden (§2.5 de [05.01](../INV-01.01.06.05.05.01/Informe.md)). Los tres escenarios coinciden en el patrón siguiente [O]:

| Paso | Lectura caliente | `search` misma sesión | `filtered_domain` caliente | Lectura fría | Tras invalidar |
|---|---|---|---|---|---|
| TA1 +1 día | obsoleta | correcta | obsoleta | correcta | correcta |
| TA2 `write` de fecha | obsoleta | correcta | obsoleta | n/a (sin confirmar) | correcta |
| TA3 cambio de `tz` | obsoleta | correcta | obsoleta | correcta | n/a |

[D] La obsolescencia procede de la caché del campo calculado, no de la búsqueda. Una afirmación verificada antes sobre `is_expired` pierde vigencia sin cambiar ningún dato, código ni configuración: basta el paso del tiempo o un cambio de contexto dentro de la misma transacción. Esto vale para una sola transacción; no se estudió el comportamiento entre transacciones largas ni entre trabajadores.

### 4.3 `is_unfulfilled`

[O] `search` con `= True` devolvió `{a, f, g}` (los pedidos en venta con algún bien sin entregar por completo); con `= False`, `{b, d, e}` (en venta sin líneas pendientes). Quedó fuera de ambos el pedido `c` (borrador con un bien). Con el oráculo «complemento de `= True`» `search(False)` falla en un pedido; con el oráculo «en venta y sin pendientes» acierta. **`esperado_alt` se definió después de ver el comportamiento de `search` en el piloto, de modo que su «acierto» no es validación independiente.** La definición del complemento es una decisión empresarial, no del experimento: no se clasifica como defecto. La lectura del campo devolvió siempre `False` (valor por defecto de un campo no almacenado y no calculado), de modo que `filtered_domain` y R3 omiten los 3 pedidos pendientes con `= True` y devuelven los 7 con `= False`.

### 4.4 E-H17 · Hallazgo restringido

Se observó una discrepancia de aislamiento entre rutas de acceso que se evalúa de forma confidencial. Su descripción, evidencia, protocolo y borrador de comunicación se han trasladado a un directorio de acceso restringido, fuera de los documentos de publicación (versión original conservada). No se afirma defecto ni vulnerabilidad ni gravedad. Estado: Q-S15 abierta.

### 4.5 Rendimiento (exploratorio)

Solo 64 registros. En C01–C11, modo `min`, mediana: `search` 4,6 ms; `filtered_domain` frío 4,9 ms; lectura fría 6,0 ms; rutas calientes ≤ 0,3 ms. Una consulta SQL por ruta fría (0 cuando el dominio se reduce a constante); lectura caliente 0. En modo `det`, `_compute_is_expired` calculó los 64 registros en una sola llamada en `filtered_domain` frío y en la lectura fría, y ninguna en `search`. No se extraen conclusiones de rendimiento.

## 5. Preguntas

**Cerradas por la evidencia (dentro del alcance):** Q-S01 (nulos en la negación), Q-S02 (`filtered_domain` no invoca `Field.search`; H6 mide `determine_domain`, no la invocación directa del método de búsqueda), Q-S03 (caché obsoleta en los tres escenarios), Q-S11 (`is_unfulfilled` por compatibilidad), Q-S12 (operadores no booleanos fallan antes del método), Q-S06 (instante y zona para `is_expired`; Pago Pago no discrimina).

**Cerrada parcialmente:** Q-S10 (universo autorizado): `search` respeta el universo; el resto, restringido (E-H17).

**Siguen abiertas:** **Q15** (no se ha demostrado equivalencia general: se demostró localmente para `is_expired`, se refutó para `is_unfulfilled` como lectura y no existe `search` para `prepayment_amount`), Q-S13 (`ir.access`, `compute_sql`, `Domain.custom`), Q-S14 y **Q-S15** (restringida).

## 6. Implicaciones para Odoo Graph

1. **La validez temporal del conocimiento** es una dimensión propia. Una afirmación como «`is_expired` coincide con su búsqueda» debe llevar fecha de verificación, universo, contexto (zona) y si lo observado dependía de caché fría. Aquí se demostró que un valor correcto un día deja de serlo sin que cambie nada registrado.
2. **Rutas de resolución:** `search` refleja la base de datos y el reloj actuales; `filtered_domain` y la lectura reflejan el valor cacheado. El compilador debe elegir y registrar la ruta, y fijar la caché (o invalidar) cuando use la lectura.
3. **Universo autorizado explícito.** La ruta B necesita un universo autorizado explícito, no supuesto.
4. **Capacidades distintas:** buscar, leer y significar son tres capacidades por campo (`is_unfulfilled`: búsqueda sí, lectura no significativa; `prepayment_amount`: lectura sí, búsqueda no). El grafo debe guardarlas por separado y con su evidencia.
5. **Operadores en tres niveles** (aceptados por el método, recibidos tras normalizar, alcanzados por compatibilidad): H1 y H11 los separaron.
6. **Complemento:** `search(False)` no tiene por qué ser el complemento de `search(True)`. Un compilador no debe derivar la negación de la afirmación sin una comprobación.
7. **Abstención:** ante falta de dependencias, dependencia temporal con caché caliente, ausencia de `compute` o de universo autorizado verificado.
8. **Coincidencia no es corrección:** el oráculo independiente fue necesario; en `is_unfulfilled`, `filtered_domain` y R3 coincidieron entre sí (7 de 7 en `= False`) y ambas estaban equivocadas frente al oráculo.

## 7. Límites

Un solo modelo (`sale.order`), tres campos y un control almacenado; 64 + 8 + 7 pedidos; un solo instante y una sola transacción por brazo. Solo se ensayaron tres zonas (una no discriminó). No se estudiaron `compute_sql`, `Domain.custom`, `ir.access`, escritura, transacciones concurrentes ni otros módulos. Los resultados de rendimiento son exploratorios. La instrumentación pudo alterar el recuento SQL en una ruta (H14). El oráculo y la serie los escribió quien ejecutó el experimento; la revisión independiente del código experimental queda pendiente.
