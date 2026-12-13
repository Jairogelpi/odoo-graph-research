# Matriz consolidada de requisitos candidatos de campos y relaciones (06.07.08)

Los identificadores históricos se conservan. Un requisito aparece una vez, bajo su finalidad principal; las demás relaciones se indican con referencias cruzadas. Son **candidatos**, no decisiones de diseño. Los requisitos de seguridad transversales (REQ-SEC-01..07), de búsqueda (REQ-SRCH-01..08) y de causalidad/invariantes (REQ-CAU, REQ-INV) permanecen en [PRODUCT](../PRODUCT.md) y no se reproducen aquí.

|Finalidad|ID|Requisito (resumen)|Evidencia|Referencias cruzadas|
|---|---|---|---|---|
|Comprensión|REQ-REL-07|Representar una relación con modelo y campo de origen, clase, comodelo, almacenamiento y evidencia|K70–K72|base de REQ-REL-08/09/10|
|Comprensión|REQ-REL-08|Many2one: vacío permitido (declarado y real), `ondelete` declarado y efectivo, FK real, `delegate`, inversos|K75, K76, K98, K104|REQ-REL-22 lo refina con estados de evidencia|
|Comprensión|REQ-REL-09|One2many: campo e inverso, almacenamiento, conjunto persistido, dominio efectivo; no es un Many2one invertido|K80, K81, K83|REQ-REL-14|
|Comprensión|REQ-REL-10|Many2many en cuatro niveles: campo, tabla, dirección, conexión física|K86, K105|REQ-REL-28 (PK por tabla)|
|Comprensión|REQ-REL-14|Distinguir persistido, devuelto y visible en una colección|K81, K108|REQ-REL-09|
|Extracción|REQ-REL-11|Detectar hermanos, inversos y unidireccionales, con origen por módulo|K87, K91, K104|REQ-REL-10|
|Extracción|REQ-REL-12|Marcar colecciones derivadas sin almacenamiento y su fuente|K80, K91|REQ-REL-09|
|Extracción|REQ-REL-13|Registrar dependencias físicas ocultas (SQL directo, `x_`)|K91|REQ-REL-20, REQ-REL-26|
|Extracción|REQ-REL-26|Medir la cobertura del conocimiento por fuente y abstenerse si es insuficiente|K103|REQ-REL-13, REQ-REL-20|
|Representación|REQ-REL-01|`related` como cadena de eslabones con destino y mecanismos|K53, K57|REQ-REL-02/03|
|Representación|REQ-REL-02|Distinguir propiedades heredadas del destino de las declaradas|K54–K56|REQ-REL-01|
|Representación|REQ-REL-05|`related` almacenado: estado de la copia (pendiente, obsoleta)|K67, K68|REQ-CONS-01|
|Representación|REQ-REL-06|Distinguir atributos de `fields_get` de los internos|K69|REQ-REL-01|
|Representación|REQ-REL-22|Acción de borrado de cada arista con estado: declarada, esperada, verificada, desconocida|K98, K104, K109|REQ-REL-08, REQ-REL-23|
|Representación|REQ-REL-28|PK y orientación de Many2many pertenecen a la tabla y a su campo creador|K105|REQ-REL-10|
|Consulta|REQ-REL-03|Registrar dependencias, disparadores y eslabones no buscables de un `related`|K58, K60|REQ-SRCH-*|
|Consulta|REQ-REL-25|Registrar la ruta de propagación y marcar las que dependen de dominio|K103, K110|REQ-REL-03|
|Transformación|REQ-REL-15|Compilar la edición de un x2many a comandos con tipo, `ondelete` y estado del origen|K92, K93|REQ-REL-18, REQ-REL-29|
|Transformación|REQ-REL-16|Etiquetar efectos: desvincular, eliminar, mover, sustituir|K84, K106|REQ-REL-17|
|Transformación|REQ-REL-17|Marcar como potencialmente irreversibles `DELETE` y desvinculaciones con inverso `cascade`|K84, K107|REQ-REL-16|
|Transformación|REQ-REL-18|El orden de los comandos es significativo: listas canónicas o abstención|K93, K107|REQ-REL-29 (lo amplía con evidencia experimental)|
|Transformación|REQ-REL-19|Precondiciones (vínculo, visibilidad, dominio) y abstención con varios orígenes|K94–K96, K106|REQ-REL-15|
|Transformación|REQ-REL-29|Operaciones dependientes del orden efectivo: no garantizadas; verificar el estado posterior|K107|REQ-REL-18|
|Impacto|REQ-REL-20|Impacto incorpora dependencias físicas de REQ-REL-13 y declara que lo estático no garantiza hallarlas todas|K91|amplía REQ-REL-13|
|Impacto|REQ-REL-21|Tres canales de eliminación y comprobaciones omitidas en cada uno|K100, K109|REQ-REL-23|
|Impacto|REQ-REL-23|Clausura transitiva de cascadas con control de ciclos; marcar `set null` y `restrict`|K109|REQ-REL-22|
|Verificación|REQ-REL-24|Separar validación durante la operación y del estado resultante; cobertura de `@constrains`/`_check_company`|K102, K111|REQ-REL-30|
|Verificación|REQ-REL-30|No capturar excepciones dentro de una transacción que luego confirma; verificar el estado final|K111|REQ-REL-24, REQ-REL-32|
|Verificación|REQ-CONS-01|Detectar divergencias entre estados de origen, derivado, efectivo y persistido|K65–K68, K108|REQ-REL-05, REQ-REL-14|
|Observabilidad|REQ-REL-27|Seis niveles de efecto: intención, operación ORM, lógico, físico, derivado, resultado confirmado|K109, K110, K111|REQ-REL-32|
|Observabilidad|REQ-REL-31|Visibilidad transaccional: misma conexión, otra conexión, confirmado|K15, K112|REQ-SEC-03|
|Observabilidad|REQ-REL-32 *(nuevo)*|Estados de una operación: solicitada, ejecutada, validada, excepción, pendientes, reversión efectiva, confirmado; una excepción no prueba reversión|K111, K112, 07.07·H18|amplía REQ-REL-27 y REQ-REL-30|
|Seguridad|REQ-REL-04|El camino de un `related` es una cadena de autorizaciones separables; no asumir acceso a cada eslabón|K62|REQ-SEC-01..07 (sin contraste experimental)|

**Redundancias resueltas por referencia (no por borrado):** REQ-REL-20 amplía REQ-REL-13 (ya registrado); REQ-REL-22 refina REQ-REL-08; REQ-REL-29 amplía REQ-REL-18; REQ-REL-28 particulariza REQ-REL-10; REQ-REL-32 amplía REQ-REL-27 y REQ-REL-30. Ningún identificador se reasigna.
