# Protocolo · INV-01.01.06.07.07 · Validación experimental integrada de los campos relacionales

12 de diciembre de 2026 · **Revisión 1.** Se congela con `Congelado.sha256` (este protocolo, `experimento.py`, `celdas.py`, `predicciones.py`, `analisis.py`) antes de la serie. Si hiciera falta modificar algo se crea una Revisión 2 y se conserva esta.

## 1. Declaraciones previas

1. **Pilotos.** Antes de congelar se ejecutaron cuatro pilotos completos (`Pilotos/piloto1..4`). **No son evidencia.** Sirvieron para corregir el arnés y errores de codificación, sin cambiar el contenido de las predicciones salvo lo registrado aquí:
   - piloto 1: consulta de categorías mal formada (el nombre es `jsonb` traducido); cuenta de partners con nombre no resuelto en `F`.
   - piloto 2: error de ordenación en A1 (`None` frente a `str`); la celda Co3 original creaba un ciclo de contactos que provoca `RecursionError` en cualquier escritura posterior: se **rediseñó** (ahora escribe un campo no relacionado sobre un contacto sin ciclo y observa qué restricciones se evalúan).
   - piloto 3: la predicción de PK e índice de las tablas Many2many se había codificado **por campo**, pero el código estático dice que la tabla la crea el primer campo que llega; se re-codificó como «la PK es una permutación de las columnas y el índice es la permutación contraria» (H01d). Es un error de codificación, no un cambio de hipótesis.
   - **Predicción conservada pese al piloto:** la de H17a (Co1) esperaba que, en el momento de validar `@constrains`, la base de datos todavía no tuviera la escritura. El piloto mostró lo contrario (la fila ya estaba actualizada). Se mantiene la predicción original para que la serie registre la refutación con su evidencia; la causa probable (un `search` dentro de `modified` fuerza el vaciado previo) es una **hipótesis** que no se contrasta aquí.
2. **Precisiones exigidas tras 06.07.06.**
   - Orden entre `modified(before=True)`, `DELETE` e invalidación: se mide por orden de eventos en la observación detallada (P1) y se limita a la ruta `unlink` de una línea.
   - Momento y cobertura de las restricciones Python: H17a (momento) y H17b (cobertura y puntualidad). Ninguna garantiza el estado final confirmado.
   - «La protección efectiva es la del pedido» se limita a los mecanismos observados: métodos `@api.ondelete` de `sale.order.line` y `unlink` Python del modelo hijo (H12). No se afirma nada sobre otras restricciones, extensiones o módulos no instalados.
3. **Predicciones.** Se fijan en `predicciones.py` por lectura estática (06.07.01–06.07.06), antes de la serie. Las celdas sin predicción son caracterizaciones y se clasifican como *inconclusa* si no hay criterio de refutación.

## 2. Universo y laboratorio

Copia lógica desechable de `inv00_lab` (sin red, sistema de archivos del cliente de solo lectura, sin filestore). Datos sintéticos creados por la serie: una compañía adicional `c2`, productos de servicio (uno de `c2`), un cliente, partners, categorías, pedidos de venta con líneas. **Identidad única: superusuario del laboratorio.** No se prueban identidades no autorizadas, ni `bypass_search_access` (Q44), ni Q-S15. La instrumentación se instala en memoria dentro del proceso del laboratorio (no se modifican archivos de Odoo).

**Testigos.** Cada ejecución crea un conjunto no relacionado (contacto padre e hijo con categoría, un pedido con una línea) y exige que no cambie.

## 3. Oráculos

- **Independiente:** consultas SQL directas por una segunda conexión (`lector`, solo lectura) sobre la base confirmada: existencia, relaciones físicas (`parent_id`, pares de tablas relacionales, `order_id`), importes y catálogo (`pg_constraint`, `pg_attribute`, `pg_index`). Antes de commit se lee también desde esa segunda conexión (aislamiento).
- **Misma conexión tras `flush`:** estado SQL dentro de la transacción.
- **Lectura ORM en caché fría** tras el commit, donde se pide.
- **Registro ORM** para A1 (atributos de los campos), contrastado con el catálogo.
- Las expectativas proceden del código evaluado (06.07.01–06.07.06); **no** son propiedades empresariales especificadas independientemente, salvo la semántica obvia de borrado y de importes (suma de líneas).

## 4. Registro por ejecución

Operación solicitada (celda); resultado del retorno y excepción; estado antes, tras `flush` en la misma conexión, desde otra conexión antes del commit y tras commit/rollback; trabajo pendiente de recálculo antes del `flush`; en observación **detallada** eventos ordenados: llamadas a `unlink`, `write`, `create`, `modified` (con `before`), `_validate_fields` (con el valor de la base en ese instante para H17a), `_check_company`, métodos `@api.ondelete` y `invalidate_all`, y sentencias `DELETE`/`UPDATE`/`INSERT` emitidas con `cursor.execute`. **Limitación declarada:** las escrituras que el ORM vacía con rutas por lotes distintas de `cursor.execute` no aparecen como sentencias; sus efectos se observan con el oráculo. Nunca se infiere ausencia de efecto por falta de llamada Python.

## 5. Diseño

- 8 grupos (los de 06.07.06): G1 correspondencia ORM–PostgreSQL; G2 colecciones, dominios y archivado; G3 comandos y varios orígenes; G4 composición y orden; G5 identidad compartida; G6 eliminación; G7 propagación; G8 validación, compañía y transacciones (también transversal: cada celda se ejecuta con commit y, en la primera réplica, con rollback).
- **Réplicas.** 3 repeticiones por celda con fixtures nuevos en el mismo proceso: son **pseudorréplicas** (mismo código, base, versión y proceso; no son réplicas independientes). Dos modos de observación: **mínima** (sin instrumentación) y **detallada**; su coincidencia en el estado final **no descarta** toda interferencia.
- **Orden de ejecución** fijo: repetición 1, 2, 3; dentro de cada una, celdas en el orden de `celdas.py`; por celda, mínima y detallada; commit y, en la repetición 1, rollback. El orden consta en `Preparacion.json`.
- **Aislamiento entre ejecuciones:** cada ejecución crea sus propios registros y no reutiliza ids.

## 6. Hipótesis, celdas y criterios

Clasificación por hipótesis: **respaldada** si todas sus comprobaciones se cumplen en todas las ejecuciones y la observación mínima coincide con la detallada; **refutada** si alguna comprobación falla en todas las ejecuciones en que se evalúa; **inconclusa** si hay resultados mixtos o sin criterio; **no evaluada** si no tiene celda. Generales: H19 (aislamiento, visibilidad tras `flush`, rollback sin efecto, testigos) y H20 (mínima = detallada).

|ID|Hipótesis (predicción congelada)|Celdas|
|---|---|---|
|H01a|El `ondelete` esperado por el ORM, `required` y `NOT NULL` y la FK real coinciden en cinco Many2one nativos|A1|
|H01b|Ningún Many2one almacenado de la instalación tiene una FK con acción distinta de la esperada ni `required` sin `NOT NULL`|A1|
|H01c|Relación, columnas, `ondelete` y FK de cinco Many2many coinciden con lo declarado; los campos inversos comparten la tabla con columnas cruzadas|A1|
|H01d|La PK de cada tabla es una permutación de sus dos columnas y existe un índice con la permutación contraria|A1|
|H02|La colección devuelta por `child_ids` y `category_id` omite los registros archivados (o fuera de dominio) que siguen persistidos|D1, D2|
|H03|Vincular un archivado falla en One2many (dominio) y se persiste en Many2many; `CLEAR`/`SET` de One2many no tocan los fuera de dominio; `SET` de Many2many conserva archivados salvo con `active_test=False`|D3a, D3b, D4a–D4d|
|H04|`UNLINK` de One2many sin cascada desvincula y con `DELETE` borra; con cascada ambos borran|C1, C2|
|H05|Orden efectivo de One2many: UNLINK diferido o inmediato según cascada (`[LINK x, UNLINK x]` y su inverso dejan `x` vinculado sin cascada; fallan con `MissingError` con cascada); `[DELETE x, UPDATE x]` borra sin error|C3a, C3b, C4, C5|
|H06|`CLEAR` y `SET` dependen de comandos anteriores y del modo creación|C6a, C6b, C6c, C10|
|H07|`UPDATE` escribe el registro aunque no pertenezca a la colección (One2many y Many2many)|C7a, C7b|
|H08|Con varios orígenes en One2many: `CREATE` uno por origen; `LINK` solo el último; `SET` asigna al último y desvincula lo anterior de todos|C8a, C8b, C8c|
|H09|Con varios orígenes en Many2many: `CREATE` un único registro compartido; `LINK`, `SET`, `UNLINK`, `CLEAR` a todos; `DELETE` borra el destino y sus pares|C9a–C9f|
|H10|Un código de comando desconocido se ignora sin error en One2many|C11|
|H11|Escribir desde un lado de un Many2many actualiza en caché la colección del lado inverso sin invalidación|I1, I2|
|H12|Borrar el padre con FK `cascade` elimina los hijos y las filas relacionales sin `unlink` ni `@api.ondelete` de los hijos (solo del padre); borrarlos mediante ORM sí los ejecuta|E1, E1b, E3, E3b, E5|
|H13|FK `set null`: los hijos quedan sin padre sin escrituras ORM sobre ellos|E2|
|H14|FK `restrict` rechaza el borrado con `ForeignKeyViolation` y no deja efectos|E4|
|H15|Orden de eventos en `unlink` de una línea: `@api.ondelete` → `modified(before=True)` → `DELETE` → `invalidate_all`; el importe del pedido se recalcula; mover una línea recalcula ambos pedidos|P1, P2|
|H16|Tras `set null` por FK, el campo almacenado dependiente del padre (`commercial_partner_id`) se recalcula|P3|
|H17a|`@constrains` se evalúa antes de que la escritura llegue a la base (predicción conservada; ver §1.1)|Co1|
|H17b|`@constrains` solo se evalúa para los campos escritos y no impide persistir un estado violado por SQL posterior|Co2, Co3|
|H18|`_check_company` falla tras escribir el campo; si la excepción se captura y se continúa, el valor inválido y las escrituras previas del mismo `write` se persisten|G1, G2|

**Criterios de refutación:** cada predicción de `predicciones.py` es un criterio; una diferencia con la observación en todas las ejecuciones refuta.

## 7. Preguntas que no se evaluarán (registro explícito)

- **Por decisión:** Q-S15 y Q44; toda prueba de identidades no autorizadas (parte de Q51 sobre destinos ilegibles).
- **Por alcance o sin celda:** Q23, Q24, Q27–Q29, Q36, Q38, Q40–Q43, Q46, Q49, Q50, Q52–Q55, Q57, Q58 (inverso obligatorio), Q60 (Many2many `restrict`), Q61 (`account.move.line`), Q63 (interfaz web/RPC), Q67, Q69, Q70.
- **Evaluadas solo en parte:** Q30–Q32 (cinco campos y barrido global de Many2one), Q35, Q39, Q45, Q56 (casos concretos, no conteo global), Q47 y Q48 (tablas y campos con varios campos; no recorrido completo), Q33 (tipo de error de una FK), Q37 y Q62 (`_check_company` en `write` y creación mediante comandos), Q59 (secuencias concretas), Q64–Q66 y Q68 (casos concretos).

## 8. Límites de generalización

Una instalación y versión; datos sintéticos; superusuario; pseudorréplicas; un modelo de venta y de contactos; sin `_inherits` ni campos personalizados; sin módulos contables en los casos de comportamiento; el SQL dinámico y las rutas por interfaz o RPC no se evalúan. Un caso particular no cierra una pregunta general.
