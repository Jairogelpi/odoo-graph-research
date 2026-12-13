# Matriz de bloqueos actualizada (INV-00.04.01)
Clases: **F10** fase 10 · **V01** implementar v0.1 · **OP** operaciones empresariales · **LIM** limitación aceptable · **POST** investigación posterior. Sustituye al estado de [Matriz_bloqueos.md](../INV-00.04/Matriz_bloqueos.md) (que se conserva).
|ID|Clase|Estado|Cambio respecto a INV-00.04|Responsable|Acción restante|Criterio de resolución|
|---|---|---|---|---|---|---|
|BL-01|F10|**resuelto (rev.3)**|benchmark **rev.2** preparado con esperados calculados e instrucciones del evaluador|titular|aprobar la rev.2 (hash en `Benchmark_rev2.sha256`) y registrar el compromiso del conjunto reservado, o declarar que no existirá|aprobación escrita + hash de compromiso, o declaración de límite|
|BL-02|F10|**resuelto**|corrección publicada (commit `2934fb8`); clon remoto verificado: 0 FALLO, 0 archivos modificados|—|(opcional) repetir en Linux|—|
|BL-03|V01|abierto|—|diseño|reconciliador por definición efectiva|negativas A01–A04, C01–C02, E01 detectadas (B12)|
|BL-04|V01|abierto|B17 define la prueba de consistencia temporal|diseño|modos de captura|B17 a/b/c exactas|
|BL-05|V01|abierto|—|fase 10|revisión como tupla|REQ-AUD-02|
|BL-06|V01|abierto|—|diseño|extractor completo o v0.1 acotado|cobertura declarada = implementada|
|BL-07|V01|**reclasificado: LIM para la fase 10; parcial para v0.1**|122 requisitos **formalmente no disponibles**; decisiones condicionadas identificadas|titular|aportar el original si existe|[estado](Requisitos_historicos_estado.md)|
|BL-08|V01|**provisional**|derechos reservados; revisión realizada ([Revision_licencia.md](Revision_licencia.md))|titular|decidir licencia y política de citas de código|decisión escrita|
|BL-09|V01|**bloqueo del titular**|procedimiento redactado ([Procedimiento_pendientes_titular.md](Procedimiento_pendientes_titular.md))|titular|copia cifrada con restauración comprobada; prueba de aislamiento con archivo testigo|registro del titular|
|BL-10|OP|abierto|—|titular + responsables|invariantes por dominio|AUD-04|
|BL-11|OP|abierto|—|diseño|no reutilizar `inv0303_trust` ni el sandbox|prueba de abuso deliberado|
|LIM-01|LIM|—|—|—|—|declarar el alcance|
|POST-01|POST|—|—|—|AST, XML, interfaces externas, Odoo.sh/Online, observadores dinámicos|—|
|POST-02|POST|—|—|—|Q-S15 y Q44: no se investigan|—|

**Actualización:** BL-01 resuelto: rev.2 aprobada y compromiso del conjunto reservado registrado ([decisión](Decision_GO_NOGO_rev3.md)).
