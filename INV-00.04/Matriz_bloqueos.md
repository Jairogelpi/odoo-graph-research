# Matriz de bloqueos y puerta de salida (INV-00.04)
Clasificación: **F10** bloqueo para la fase 10 · **V01** bloqueo para implementar v0.1 · **OP** bloqueo para ejecutar operaciones empresariales · **LIM** limitación aceptable · **POST** investigación posterior.
|ID|Clase|Problema|Evidencia|Responsable|Acción necesaria|Criterio de resolución|
|---|---|---|---|---|---|---|
|BL-01|F10|El benchmark de representación no está aprobado ni tiene conjunto reservado comprometido|[Benchmark](Benchmark_representacion.md)|titular|aprobar (o ajustar) y registrar el hash de un conjunto reservado redactado por otra persona|`Benchmark_congelado.sha256` aprobado + hash del reservado registrado, o declaración explícita de que no existe|
|BL-02|F10|Corrección de reproducibilidad (H-01) sin publicar|H-01|titular (autoriza el push)|publicar `.gitattributes`, README y verificador v2|clon nuevo: `verificar_repositorio.py --reproducir` sin FALLO|
|BL-03|V01|Reconciliador compara nombres/comentarios, no definiciones efectivas|[Evaluacion_analizador](Evaluacion_analizador.md)|diseño|implementar comparación de definición efectiva y esquemas|negativas A01–A04, C01–C02, E01 detectadas|
|BL-04|V01|Consistencia temporal de capturas sin validar|H-16|diseño|definir modos (instantánea única/secuencial) y validarlos con una mutación concurrente|REQ-AUD-01 satisfecho en una prueba|
|BL-05|V01|Identidad de revisión insuficiente|H-17|fase 10|definir revisión como tupla (versión, módulos, huella de código, personalizaciones, estructura, momento)|REQ-AUD-02|
|BL-06|V01|Extractor del registro incompleto (`depends`, MRO, no almacenados, procedencia)|[Matriz_extractores](Matriz_extractores.md)|diseño|ampliar extractor o fijar v0.1 a lo extraído|cobertura declarada = cobertura implementada|
|BL-07|V01|Reconciliación de los 122 requisitos históricos y criterios de aceptación (AUD-01, AUD-05)|H-12, H-20|titular (aporta fuente)|localizar fuentes; reconciliar|inventario individual verificado|
|BL-08|V01|Licencia del proyecto y derechos de redistribución|H-15|titular|decidir licencia; revisar citas de código Enterprise|LICENSE o declaración «todos los derechos reservados»; revisión de citas|
|BL-09|V01|Copia cifrada de recuperación y aislamiento efectivo|H-18|titular|ejecutar el procedimiento y la prueba con identidad no autorizada|registro firmado por el titular|
|BL-10|OP|Invariantes empresariales sin responsables (AUD-04) y conocimiento ≠ autoridad|OPEN_QUESTIONS|titular + responsables|designar responsables y criterios|invariantes aprobados por dominio|
|BL-11|OP|Defectos de confianza/ejecución de antecedentes (`inv0303_trust`, sandbox no apto)|[Reconciliación](Reconciliacion_historica.md)|diseño|no reutilizar; rediseñar|prueba de abuso deliberado|
|LIM-01|LIM|Una sola instalación y versión|08.02|—|—|declarar el alcance siempre|
|LIM-02|LIM|X15–X18 abiertas; 427 enlaces históricos rotos; rutas locales (H-09)|08.02, v2|—|—|—|
|POST-01|POST|AST de código y XML (OB09, OB19, OB30, OB32); interfaces externas; Odoo.sh/Online; observadores dinámicos|09.01|—|investigación posterior|—|
|POST-02|POST|Q-S15 (confidencial) y Q44|—|—|no se investigan|—|
