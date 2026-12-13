# Informe · E-REL-1 · Validación experimental de los campos `related` (INV-01.01.06.06.03)

12 de diciembre de 2026 · [Protocolo congelado](Protocolo.md) · [Matriz](Matriz.md) · [Inventario](Inventario.md) · Capturas originales: `Original.jsonl`, `Observaciones.jsonl`, `Preparacion.json`, `Bloques.sha256`, `Ejecucion.log`. Parte de [06.02](../INV-01.01.06.06.02/Informe.md) y sus [correcciones](../INV-01.01.06.06.02/Correcciones.md).

## 1. Qué se hizo

78 pruebas (13 brazos × 3 bloques × modos `min`/`det`) en el laboratorio efímero aislado de EXP-5502 (copia desechable, sin red, Odoo 20.0+e-20261202 sin modificar), sobre `sale.order.show_sol_numbers` (`company_id.show_sol_numbers`, no almacenado) y `sale.order.line.salesman_id` (`order_id.user_id`, almacenado y precalculado). Oráculos: SQL independiente (procedencia y columna almacenada) y un modelo de estado con la semántica fijada antes (NULL cuenta como falso; sin comercial, vacío). Se hizo antes un piloto (3 iteraciones) que corrigió el montaje; el último está en `Piloto/`. Ver §6 sobre sus limitaciones.

## 2. Resultados

|Hipótesis|Resultado|Evidencia|
|---|---|---|
|H1 búsqueda ≡ lectura|**respaldada**|504 pasos (9 condiciones en `show_sol_numbers`, 6 en `salesman_id`; rutas R1, R2 fría/caliente, R3 fría/caliente) coinciden con el oráculo SQL|
|H2 metadatos efectivos|**respaldada**|23/23 comprobaciones: `show_sol_numbers` tiene `search` y `compute_sql` y no `inverse`; `salesman_id` no tiene `search`, `compute_sql` ni `inverse`; `precompute` y `store`; `fields_get` no expone `compute`, `inverse`, `compute_sudo`, `precompute`|
|H3 propagación no almacenada|**respaldada**|90 pasos: lectura caliente refleja el cambio del destino; el cambio del antiguo destino no afecta; el del nuevo sí; testigos intactos|
|H4 propagación almacenada|**respaldada**|102 pasos: trabajo pendiente de 2 líneas tras escribir el origen, recálculo en la lectura, columna antigua hasta el flush|
|H5 acceso (usuario ordinario)|caracterización|ver §4|
|H6 relación vacía|**respaldada**|18 pasos|
|H7 escritura SQL fuera del ORM|**respaldada**|30 pasos: la copia almacenada queda obsoleta (también tras `invalidate_all`) y la búsqueda sigue a la columna, no al origen|
|H8 `precompute` en la creación|**respaldada**|18 pasos: el valor aportado en `create` se descarta y se usa el del pedido|
|H9 destino NULL|**respaldada**|354 pasos: NULL se comporta como falso en lectura y búsqueda (`= False` y `!= True` lo incluyen)|
|H10 instrumentación sin interferencia|**respaldada**|36 pares `min`/`det` idénticos por valores|
|H11 commit, rollback, sesión independiente|**respaldada**|72 pasos: la sesión independiente ve el valor antiguo hasta el `commit`; el rollback restaura base y lectura|

## 3. Observaciones descriptivas (sin predicción de criterio)

- Al escribir el destino (P1) solo salen de la caché del campo los pedidos de la compañía modificada; los demás permanecen. No queda trabajo pendiente (no almacenado).
- Al escribir `order.user_id` (A1) quedan **2 recálculos pendientes** (las líneas del pedido), que desaparecen al leer; la columna sigue con el valor antiguo hasta el flush.
- Una búsqueda sobre el campo no almacenado vuelca antes las escrituras pendientes del destino (P1, `sql_tras_search`).
- `sale.order.line.salesman_id` no es buscable con `compute_sql` ni `search` propios: la búsqueda se resuelve por la columna almacenada.

## 4. H5: caracterización de acceso (usuario ordinario, solo registros propios)

Lectura de `show_sol_numbers` del pedido propio y de `company_id.show_sol_numbers` por el pedido y directa a su compañía: devuelven valor. Escritura al destino (`res.company`): `AccessError`. Escritura al campo de proyección del pedido propio: devuelve verdadero (sin inversa: ver §5). Lectura de una compañía no permitida: `AccessError`. Lectura de `salesman_id` de la línea propia: valor. **Sin predicción ni criterio de refutación.** No se ampliaron estas sondas y no se estudian mecanismos de elusión.

## 5. Observación que requiere cautela

La escritura a `show_sol_numbers` del pedido propio devolvió verdadero aunque el campo es de solo lectura sin `inverse` (M0). El experimento no verificó qué efecto tuvo (no se leyó el estado resultante); queda **no evaluada**. No se investiga más (frontera con Q-S15).

## 6. Límites

Un modelo y dos campos; 3 repeticiones deterministas (pseudo-réplicas); las predicciones salen del mismo código que se contrasta, así que el acuerdo prueba consistencia con la lectura de 06.02, no corrección empresarial; el oráculo de estado usa la misma semántica que el SQL (NULL=falso), declarada de antemano; estado canónico restablecido por SQL; el piloto se vio antes de congelar; el segundo piloto tuvo una sonda mal acotada (detalle en el repositorio confidencial) y se descartó. No evaluado: cambios de compañía con líneas confirmadas, x2many, `_inherits`, concurrencia real, reglas de negocio que impidan modificar estados.

## 7. Qué cambia en el conocimiento

Solo para estos dos campos: **Q16** (búsqueda ≡ lectura) y **Q17** (invalidación/recálculo) contrastadas; **Q18** y **Q19** parcialmente (metadatos y `string`/`help`/`depends` observados en M0; no se probó la herencia de `groups` ni de dominio); **Q20** (x2many) y **Q21** (cambio de definición de un campo intermedio) **no evaluadas**; **Q22** solo con la caracterización H5. Ninguna se cierra. K60, K61, K63 y K64 pasan de lectura de código a contrastados en estos casos; K62 sin contrastar. Ver [KNOWLEDGE_REGISTER](../KNOWLEDGE_REGISTER.md) K65–K69. Q-S15 sigue abierta y confidencial; no se hizo ninguna prueba de seguridad adicional.
