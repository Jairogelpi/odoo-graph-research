# Matriz de cobertura del producto

[Producto](PRODUCT.md) · [Mapa](RESEARCH_MAP.md) · [Conocimiento](KNOWLEDGE_REGISTER.md) · [Cobertura](COVERAGE_MATRIX.md) · [Preguntas](OPEN_QUESTIONS.md) · [Auditoría](INV-00.03/Informe.md)

Cada fila enlaza una funcionalidad de PRODUCT con los dominios D de RESEARCH_MAP, los conocimientos K y sus evidencias en KNOWLEDGE_REGISTER y las pruebas Q de OPEN_QUESTIONS. El estado describe el límite actual de la funcionalidad completa. Los niveles numéricos se aplican a afirmaciones individuales.

|Funcionalidad|Dominios D|Conocimiento y evidencia|Cobertura y bloqueo|Pruebas pendientes|
|---|---|---|---|---|
|Explicar un importe|01, 02, 03|K11–15|Origen y frontera transaccional validados en una línea|Q01, Q04|
|Editar un nodo|01, 04, 08, 09|K01–11, K16|Identidad y composición observadas. Autoridad y conflicto pendientes|Q02, Q08|
|Proponer un campo calculado|01, 07, 08|K12–15, K17|Ejecución parcial comprobada. Falta creación segura de una regla nueva|Q03, Q04|
|Modificar una vista|08, 11|K16–17|Catálogo histórico limitado. Falta comprobar interfaz efectiva|Q10|
|Crear una automatización|02, 05, 06, 08|K13–16|No se han acotado ciclos, duplicados ni reintentos|Q05, Q08, Q10|
|Visualizar y detener un agente|03, 06, 11|K15, K20|Eventos parciales. Falta correlación de operación y control humano|Q01, Q13|
|Analizar impacto|02, 04, 05|K09, K12–15|Hay efectos indirectos observados y rutas posibles. Falta medir predicción|Q05–07|
|Generar un programa|04, 07, 09|K16–18|Resultados mixtos fuera del catálogo. Falta contrato empresarial externo|Q06, Q09|
|Aprobar y desplegar|06, 08, 09|K16, K19|Antecedentes de separación de funciones. Falta revocación en curso|Q08, Q11|
|Simular un cambio|05, 09|K14–15|Rollback de una fila comprobado. Falta compensación externa|Q07, Q11|
|Reparar una capacidad|08, 10|K17–19|Versionado parcial. Falta detectar cambios semánticos|Q12|
|Transferir capacidades|02, 10|K18|Reutilización incorrecta documentada. Falta equivalencia entre empresas|Q09, Q12|
|Auditar la ejecución|03, 06, 09|K14–15, K20|Hay confirmación independiente. Faltan identidad y causalidad completas|Q01, Q08, Q11|
|Evaluar una entrega integral|09, 11, 12|K15–20|Sin evaluación conjunta acreditada en empresa externa|Q13, Q14|

## Ejemplo de trazabilidad y criterio de suficiencia

Para auditar un descuento, [K15](INV-01.01.06.05.03.01/Efectos.md) aporta eventos de cálculo, cambios de memoria, SQL y la verificación independiente. Para sostener que un agente concreto causó cada cambio faltan Q01 y Q08. Para prometer recuperación completa falta Q11. La situación permite explicar el ensayo delimitado, pero todavía no justificar despliegue autónomo.

Una fila estará cubierta dentro de un alcance cuando estén documentados su intención, contrato, autoridad, configuración, invariantes, pruebas positivas y negativas, recuperación y condiciones de abstención. Deben constar versiones, responsables y evidencia independiente para los efectos críticos. No se asigna un porcentaje de completitud a partir del número de informes.

## Detalle de causalidad · [INV-01.01.06.05.03.02](INV-01.01.06.05.03.02/Informe.md)

|Función y requisito|Conocimiento|Hipótesis y controles propuestos|Criterio pendiente|
|---|---|---|---|
|Agent Live · REQ-CAU-01|K21–22|HIP-5302-01/02 · EXP-5302-00, 01, 04, 06–11, 15|Separar trabajo previo, actor, línea y momento de sincronización.|
|Auditoría · REQ-CAU-02|K15, K21|HIP-5302-03/05 · EXP-5302-02–05|Comprobar línea y pedido antes y después del cierre con lectores independientes.|
|Impact Engine · REQ-CAU-03|K22|HIP-5302-04/06/07 · EXP-5302-03, 04, 12–14 y modalidades de observación|Distinguir consulta agregada de vaciado general y detectar perturbación del observador.|

Las filas son criterios de aceptación candidatos. Ninguna prueba del [diseño](INV-01.01.06.05.03.02/Diseno.md) se ha ejecutado.

## EXP-5302 · Validación del 12 de diciembre de 2026

[Informe experimental](INV-01.01.06.05.03.02/Validacion/Informe.md) · [Matriz de resultados](INV-01.01.06.05.03.02/Validacion/Matriz.md) · [Evidencias](INV-01.01.06.05.03.02/Validacion/Inventario.md)

Esta actualización sustituye el estado de pruebas pendientes del corte de diseño.

|Requisito|Evidencia|Cobertura experimental|Límite|
|---|---|---|---|
|REQ-CAU-01|K23 · HIP-5302-01/02/04|00–12 separan origen, cálculo y disparo, incluido lote compartido.|Sin atribución histórica completa.|
|REQ-CAU-02|K24 · HIP-5302-03/05|02–05 y 15 verifican ambos modelos, cierre y segundo escritor.|Sin carrera simultánea ni efectos externos.|
|REQ-CAU-03|K23–24 · HIP-5302-04/06/07|12–14, controles de variantes y 60 parejas de observación.|Sin equivalencia de todos los eventos internos ni capacidad entregada.|

## INV-01.01.06.05.04.01 · Funciones inversas · 12 de diciembre de 2026

[Informe estático](INV-01.01.06.05.04.01/Informe.md) · [Inventario](INV-01.01.06.05.04.01/Inventario.md)

|Requisito candidato|Conocimiento|Cobertura alcanzada|Pendiente|
|---|---|---|---|
|REQ-INV-01|K25, Q02–03|Composición, referencia por nombre o función y enlace en el código.|Comprobar MRO, descriptor y método alcanzado en una instalación.|
|REQ-INV-02|K26–27, Q03|Anticipo, total cero, límite de porcentaje, condición de vista y posibilidad de destinos múltiples.|Distinguir petición, caché, asignaciones, validación y valor final en ejecución.|

EXP-5302 conserva su cobertura experimental local sobre el descuento. Ningún brazo de esa matriz se contabiliza como validación de funciones inversas.

## INV-01.01.06.05.04.02 · Ciclo de las inversas · 12 de diciembre de 2026

[Informe](INV-01.01.06.05.04.02/Informe.md) · [Diagrama](INV-01.01.06.05.04.02/Diagrama.md) · [Matriz](INV-01.01.06.05.04.02/Matriz.md) · [Protocolo](INV-01.01.06.05.04.02/Protocolo.md) · [Inventario](INV-01.01.06.05.04.02/Inventario.md)

|Requisito|Base estática|Contrastes diseñados|Estado|
|---|---|---|---|
|REQ-INV-01|K25, K28|Método efectivo y agrupación. Inversa compartida y extensión solo como contraste de fuentes.|Pendiente de contrastar en registro.|
|REQ-INV-02|K26–27, K30|HIP-5402-01,03,04,07 sobre dependencia, igualdad, total cero y reconstrucción posterior.|Sin ejecutar.|
|REQ-INV-03|K28–30|HIP-5402-02,05,06,08 sobre protección, validación, creación y perturbación de lectura.|Sin ejecutar.|

No se atribuye cobertura experimental a usuarios ordinarios, al cliente web ni a extensiones por esta entrega.

## INV-01.01.06.05.04.03 · Validación de anticipos · 12 de diciembre de 2026

[Informe](INV-01.01.06.05.04.03/Informe.md) · [Matriz](INV-01.01.06.05.04.03/Matriz.md) · [Inventario](INV-01.01.06.05.04.03/Inventario.md)

|Requisito|Contraste local|Límite|
|---|---|---|
|REQ-INV-01|K31 · 69 invocaciones detalladas de la inversa nativa.|No se sustituyó el método.|
|REQ-INV-02|K33 · igualdad, conversión monetaria y total cero.|Sin interacción de cliente web.|
|REQ-INV-03|K31–32 · protección, preparación de create y secuencia de control.|HIP-05 y 06 incompletas.|
|REQ-INV-04|K32–34 · valor examinado, asignación posterior y oráculo externo.|Dos perfiles, una configuración. Sin capacidad de producto implementada.|

La actualización corresponde al protocolo ampliado EXP-5403. El diseño anterior se mantiene como documento previo.

## INV-01.01.06.05.05.01 · Métodos personalizados de búsqueda · 12 de diciembre de 2026

[Informe](INV-01.01.06.05.05.01/Informe.md) · [Diagrama](INV-01.01.06.05.05.01/Diagrama.md) · [Inventario](INV-01.01.06.05.05.01/Inventario.md) · [Preguntas](INV-01.01.06.05.05.01/Preguntas.md)

|ID|Cubre|Sin cubrir|
|---|---|---|
|REQ-SRCH-01|K35 · buscabilidad de un campo y causa de rechazo.|Otros módulos e instalaciones.|
|REQ-SRCH-02|K36 · traducción condición → dominio y operadores.|Compilador completo, `compute_sql`, `_search_related`.|
|REQ-SRCH-03|K37–39 · ausencia de garantía y dos casos nativos.|Cualquier verificación experimental.|

Solo lectura de código. Ninguna cobertura es de ejecución.

## INV-01.01.06.05.05.02 · Ejecución y equivalencia de la búsqueda · 12 de diciembre de 2026

[Informe](INV-01.01.06.05.05.02/Informe.md) · [Diagrama](INV-01.01.06.05.05.02/Diagrama.md) · [Matriz](INV-01.01.06.05.05.02/Matriz.md) · [Protocolo](INV-01.01.06.05.05.02/Protocolo.md) · [Inventario](INV-01.01.06.05.05.02/Inventario.md) · [Preguntas](INV-01.01.06.05.05.02/Preguntas.md)

|ID|Cubre|Sin cubrir|
|---|---|---|
|REQ-SRCH-04|K40 · operadores y valores que llegan al método tras normalizar.|Ejecución: H1.|
|REQ-SRCH-05|K41–42 · garantía expresa del ORM y rutas A/B.|Comparación empírica: H2, H3, H6.|
|REQ-SRCH-06|K43–44 · `is_unfulfilled`, caché y contexto.|H7, H8, H11.|

Solo lectura de código. Ninguna cobertura es de ejecución.

## INV-01.01.06.05.05.03 · Validación experimental de búsqueda · 12 de diciembre de 2026

[Informe](INV-01.01.06.05.05.03/Informe.md) · [Protocolo (depurado)](INV-01.01.06.05.05.03/Protocolo_depurado.md) · [Matriz](INV-01.01.06.05.05.03/Matriz.md) · [Inventario](INV-01.01.06.05.05.03/Inventario.md)

|ID|Cubre|Sin cubrir|
|---|---|---|
|REQ-SRCH-04|K46, K49 · operadores recibidos y alcanzados por compatibilidad (experimental).|Otros campos con `search`.|
|REQ-SRCH-05|K45, K47, K49 · equivalencia como evidencia con universo, operador, contexto y momento.|Concurrencia, otros modelos, otras versiones.|
|REQ-SRCH-06|K48, K50 · estrategias de resolución: búsqueda, filtrado, lectura (con caché y universo).|Rendimiento a escala; `compute_sql`.|
|REQ-SRCH-07|K48 · validez temporal del conocimiento (tiempo, contexto, caché).|Invalidación por cambios de código, permisos o sistemas externos.|
|REQ-SRCH-08|K52 · universo autorizado explícito.|Mecanismo (Q-S15).|

## INV-01.01.06.05.05.04 · Cobertura de requisitos de seguridad · 12 de diciembre de 2026

|ID|Evidencia|Sin cubrir|
|---|---|---|
|REQ-SEC-01|K52 (hallazgo restringido, Q-S15).|Sin diseño ni validación.|
|REQ-SEC-02|K45 (resultados por usuario, P01–P03).|Sin proyecciones implementadas.|
|REQ-SEC-03|K48 (caché y vigencia).|Caché de acceso no estudiada (Q-S15).|
|REQ-SEC-04|K45, REQ-SRCH-08.|Sin verificador de autorización.|
|REQ-SEC-05|—|No estudiado.|
|REQ-SEC-06|—|No estudiado.|
|REQ-SEC-07|K48, K49.|Sin criterios formales de abstención.|

## INV-01.01.06.06.01 · Campos `related` · 12 de diciembre de 2026

[Informe](INV-01.01.06.06.01/Informe.md) · [Inventario](INV-01.01.06.06.01/Inventario.md) · [Preguntas](INV-01.01.06.06.01/Preguntas.md)

|ID|Cubre|Sin cubrir|
|---|---|---|
|REQ-REL-01|K53–K55 · representar la cadena, el tipo y los mecanismos sintetizados con su condición.|Contraste experimental.|
|REQ-REL-02|K56 · distinguir propiedades heredadas de las declaradas.|Herencia real (Q19).|
|REQ-REL-03|K57–K58 · dependencias, disparadores y puntos ciegos de recálculo.|Invalidación real (Q17, Q21).|
|REQ-REL-04|K54 · la cadena como autorizaciones separables (`compute_sudo`).|Seguridad no estudiada.|

## INV-01.01.06.06.02 · `related` · 12 de diciembre de 2026

[Informe](INV-01.01.06.06.02/Informe.md) · [Diagrama](INV-01.01.06.06.02/Diagrama.md) · [Matriz](INV-01.01.06.06.02/Matriz.md) · [Protocolo propuesto](INV-01.01.06.06.02/Protocolo_propuesto.md) · [Inventario](INV-01.01.06.06.02/Inventario.md)

|ID|Cubre|Sin cubrir|
|---|---|---|
|REQ-REL-01|K53–K55, Matriz §1.|Contraste (HR2).|
|REQ-REL-02|K56, Matriz §2.|Herencia real (Q19).|
|REQ-REL-03|K60, K61, K63.|Invalidación real (HR3, HR4).|
|REQ-REL-04|K62, Matriz §4.|Permisos reales (HR5); seguridad no estudiada.|

## INV-01.01.06.06.03 · E-REL-1 ejecutado · 12 de diciembre de 2026

[Informe](INV-01.01.06.06.03/Informe.md) · [Matriz](INV-01.01.06.06.03/Matriz.md) · [Protocolo](INV-01.01.06.06.03/Protocolo.md) · [Inventario](INV-01.01.06.06.03/Inventario.md)

|ID|Cubre|Sin cubrir|
|---|---|---|
|E-REL-1|`sale.order.show_sol_numbers` y `sale.order.line.salesman_id`: búsqueda, lectura, propagación, almacenamiento, NULL, commit/rollback, SQL externo|x2many, `_inherits`, cambio de definición de un campo intermedio, concurrencia, seguridad|

## INV-01.01.06.07.01 · Naturaleza e identidad de los campos relacionales · 12 de diciembre de 2026

[Informe](INV-01.01.06.07.01/Informe.md) · [Jerarquía](INV-01.01.06.07.01/Jerarquia.md) · [Diagrama](INV-01.01.06.07.01/Diagrama.md) · [Tabla](INV-01.01.06.07.01/Tabla.md) · [Inventario](INV-01.01.06.07.01/Inventario.md) · [Preguntas](INV-01.01.06.07.01/Preguntas.md)

|ID|Cubre|Sin cubrir|
|---|---|---|
|06.07.01|jerarquía de clases, identidad, almacenamiento, vacío, pseudorrelacionales, 4 modelos nativos|lectura/escritura/borrado, comandos, `_inherits`, `Properties`, registro real|

## INV-01.01.06.07.02 · Many2one · 12 de diciembre de 2026

[Informe](INV-01.01.06.07.02/Informe.md) · [Matriz](INV-01.01.06.07.02/Matriz.md) · [Diagrama](INV-01.01.06.07.02/Diagrama.md) · [Inventario](INV-01.01.06.07.02/Inventario.md) · [Preguntas](INV-01.01.06.07.02/Preguntas.md)

|ID|Cubre|Sin cubrir|
|---|---|---|
|06.07.02|declaración, atributos efectivos, FK/NOT NULL, conversiones, escritura e inversos, búsqueda/join, borrado|lectura masiva/flush, `_check_company`, `_inherits` en create/write, índices, registro real|

## INV-01.01.06.07.03 · One2many · 12 de diciembre de 2026

[Informe](INV-01.01.06.07.03/Informe.md) · [Diagrama](INV-01.01.06.07.03/Diagrama.md) · [Matriz](INV-01.01.06.07.03/Matriz.md) · [Correcciones](INV-01.01.06.07.03/Correcciones.md) · [Inventario](INV-01.01.06.07.03/Inventario.md) · [Preguntas](INV-01.01.06.07.03/Preguntas.md)

|ID|Cubre|Sin cubrir|
|---|---|---|
|06.07.03|construcción, lectura (tres conjuntos), caché y registros nuevos, propagación por el inverso, 4 casos|comandos completos, `_inherits`, orden efectivo, acceso, One2many `related`, ejecución|

## INV-01.01.06.07.04 · Many2many · 12 de diciembre de 2026

[Informe](INV-01.01.06.07.04/Informe.md) · [Diagrama](INV-01.01.06.07.04/Diagrama.md) · [Matriz](INV-01.01.06.07.04/Matriz.md) · [Inventario](INV-01.01.06.07.04/Inventario.md) · [Preguntas](INV-01.01.06.07.04/Preguntas.md) · [Requisitos candidatos](INV-01.01.06.07.04/Requisitos_candidatos.md) · [Verificación de referencias](INV-01.01.06.07.04/Verificacion_referencias.md)

|ID|Cubre|Sin cubrir|
|---|---|---|
|06.07.04|identidad (campo/tabla/dirección/conexión), construcción y colisiones, materialización, lectura, escritura, hermanos e inversos, 5 casos|`Command` completo, `_check_model_extension`, `modified`, estado real de tablas e índices, seguridad|

## INV-01.01.06.07.05 · Comandos relacionales · 12 de diciembre de 2026

[Informe](INV-01.01.06.07.05/Informe.md) · [Matriz de comandos](INV-01.01.06.07.05/Matriz_comandos.md) · [Matriz de condiciones](INV-01.01.06.07.05/Matriz_condiciones.md) · [Diagramas](INV-01.01.06.07.05/Diagramas.md) · [Inventario](INV-01.01.06.07.05/Inventario.md) · [Preguntas](INV-01.01.06.07.05/Preguntas.md) · [Requisitos candidatos](INV-01.01.06.07.05/Requisitos_candidatos.md) · [Verificación de referencias](INV-01.01.06.07.05/Verificacion_referencias.md)

|ID|Cubre|Sin cubrir|
|---|---|---|
|06.07.05|`Command`, siete comandos en One2many y Many2many reales/nuevos/no almacenados, composición, contexto y restricciones, cuatro casos nativos|`create`/`unlink`/`modified` del comodelo, NOT NULL real, compañías, interfaz web y RPC, ejecución|

## INV-01.01.06.07.06 · Integridad, eliminación y propagación · 12 de diciembre de 2026

[Informe](INV-01.01.06.07.06/Informe.md) · [Matriz de integridad](INV-01.01.06.07.06/Matriz_integridad.md) · [Matriz de efectos](INV-01.01.06.07.06/Matriz_efectos.md) · [Diagramas](INV-01.01.06.07.06/Diagramas.md) · [Inventario](INV-01.01.06.07.06/Inventario.md) · [Preguntas](INV-01.01.06.07.06/Preguntas.md) · [Requisitos candidatos](INV-01.01.06.07.06/Requisitos_candidatos.md) · [Protocolo propuesto](INV-01.01.06.07.06/Protocolo_propuesto.md) · [Verificación de referencias](INV-01.01.06.07.06/Verificacion_referencias.md)

|ID|Cubre|Sin cubrir|
|---|---|---|
|06.07.06|integridad física esperada, restricciones lógicas, `unlink`, canales de eliminación, `modified` y árbol de disparadores, cinco casos nativos|catálogo real de PostgreSQL, traducción de errores de FK, `invalidate_all`, `_recompute_field`, `unlink` contables, ejecución|

## INV-01.01.06.07.07 · Validación experimental integrada · 12 de diciembre de 2026

[Informe](INV-01.01.06.07.07/Informe.md) · [Protocolo congelado](INV-01.01.06.07.07/Protocolo.md) · [Matriz de hipótesis](INV-01.01.06.07.07/Matriz.md) · [Operaciones y efectos](INV-01.01.06.07.07/Matriz_operaciones.md) · [ORM–PostgreSQL](INV-01.01.06.07.07/Comparacion_ORM_PG.md) · [Cobertura de preguntas](INV-01.01.06.07.07/Cobertura_preguntas.md) · [Inventario](INV-01.01.06.07.07/Inventario.md) · [Preguntas](INV-01.01.06.07.07/Preguntas.md) · [Requisitos candidatos](INV-01.01.06.07.07/Requisitos_candidatos.md)

|ID|Cubre|Sin cubrir|
|---|---|---|
|06.07.07|48 celdas, 22 hipótesis (21 respaldadas, 1 refutada), 378 ejecuciones con commit/rollback y observación mínima/detallada|interfaz web y RPC, identidades no autorizadas, contabilidad, Many2many `restrict`, `_inherits`, campos personalizados|

## INV-01.01.06.07.08 · Síntesis formal de campos y relaciones · 12 de diciembre de 2026

[Informe](INV-01.01.06.07.08/Informe.md) · [Modelo de campo](INV-01.01.06.07.08/Modelo_campo.md) · [Modelo de relación](INV-01.01.06.07.08/Modelo_relacion.md) · [Catálogo operacional](INV-01.01.06.07.08/Catalogo_operacional.md) · [Catálogo de propiedades](INV-01.01.06.07.08/Catalogo_propiedades.md) · [Matriz de evidencias](INV-01.01.06.07.08/Matriz_evidencias.md) · [Matriz de requisitos](INV-01.01.06.07.08/Matriz_requisitos.md) · [Contradicciones y límites](INV-01.01.06.07.08/Contradicciones_limitaciones.md) · [Cobertura fase 06](INV-01.01.06.07.08/Cobertura_fase06.md) · [Propuesta fase 07](INV-01.01.06.07.08/Propuesta_fase07.md)

|ID|Cubre|Sin cubrir|
|---|---|---|
|06.07.08|modelo de campo (16 dimensiones), modelo de relación (5 estados, 15 dimensiones), catálogo operacional (13 familias), matriz de evidencias (112 afirmaciones), matriz de requisitos, cobertura de la fase 06|nueva evidencia (no es su objeto), evaluación ciega, web/RPC, permisos|

## INV-01.01.07.01 · Topología global de una instalación · 12 de diciembre de 2026

[Informe](INV-01.01.07.01/Informe.md) · [Protocolo](INV-01.01.07.01/Protocolo.md) · [Resultados](INV-01.01.07.01/Resultados.json) · [Post hoc](INV-01.01.07.01/Posthoc.json) · [Inventario](INV-01.01.07.01/Inventario.md) · [Preguntas](INV-01.01.07.01/Preguntas.md) · [Requisitos candidatos](INV-01.01.07.01/Requisitos_candidatos.md)

|ID|Cubre|Sin cubrir|
|---|---|---|
|07.01|grafo de modelos, cascada física, tres fuentes, módulos, delegación, pseudorrelacionales; una instalación|aristas no basadas en campos (vistas, acciones, reglas), otras instalaciones, datos (filas), autorización|

## INV-01.01.08.01 · Correspondencia lógico–física (Odoo ↔ PostgreSQL) · 13 de diciembre de 2026

[Informe](INV-01.01.08.01/Informe.md) · [Modelo lógico–físico](INV-01.01.08.01/Modelo_logico_fisico.md) · [Matriz de correspondencias](INV-01.01.08.01/Matriz_correspondencias.md) · [Catálogo de excepciones](INV-01.01.08.01/Catalogo_excepciones.md) · [Inventario de fuentes](INV-01.01.08.01/Inventario_fuentes.md) · [Protocolo de extracción propuesto](INV-01.01.08.01/Protocolo_extraccion_propuesto.md) · [Preguntas](INV-01.01.08.01/Preguntas.md) · [Requisitos candidatos](INV-01.01.08.01/Requisitos_candidatos.md)

|ID|Cubre|Sin cubrir|
|---|---|---|
|08.01|mecanismos de tabla, columna, tipo, FK, Many2many, restricciones, índices, secuencias; catálogo de 14 excepciones; identidad física; protocolo propuesto|observación del catálogo físico (tipos, NOT NULL, PK, índices, secuencias, vistas, restos)|
|07.01 (cierre)|revisión de cierre: densidad, componentes, 690 modelos, 4 440 identidades, 308/308 cascadas, 3 577/379 dependencias|otras instalaciones, aristas no basadas en campos|

## INV-01.01.08.02 · Extracción y reconciliación física de PostgreSQL · 13 de diciembre de 2026

[Informe](INV-01.01.08.02/Informe.md) · [Protocolo](INV-01.01.08.02/Protocolo.md) · [Matriz de predicciones](INV-01.01.08.02/Matriz_predicciones.md) · [Matriz de correspondencias](INV-01.01.08.02/Matriz_correspondencias_fisicas.md) · [Catálogo de discrepancias](INV-01.01.08.02/Catalogo_discrepancias.md) · [Cobertura](INV-01.01.08.02/Cobertura_preguntas.md) · [Cierre fase 08](INV-01.01.08.02/Cierre_fase08.md) · [Propuesta fase 09](INV-01.01.08.02/Propuesta_fase09.md) · [Preguntas](INV-01.01.08.02/Preguntas.md) · [Requisitos candidatos](INV-01.01.08.02/Requisitos_candidatos.md)

|ID|Cubre|Sin cubrir|
|---|---|---|
|08.02|inventarios A/B/C, tipos, NOT NULL, FK, Many2many, constraints, índices, secuencias, vistas, 14+4 excepciones, determinismo entre dos laboratorios|otras instalaciones/versiones, rendimiento, estadísticas, permisos de aplicación, extracción por otros canales (fase 09)|

## INV-01.01.09.01 · Naturaleza, cobertura y adquisición automática del conocimiento · 13 de diciembre de 2026

[Informe](INV-01.01.09.01/Informe.md) · [Mecanismos](INV-01.01.09.01/Inventario_mecanismos.md) · [Matriz de observabilidad](INV-01.01.09.01/Matriz_observabilidad.md) · [Cobertura por modalidad](INV-01.01.09.01/Matriz_cobertura_instalacion.md) · [Contrato](INV-01.01.09.01/Contrato_observacion.md) · [Arquitectura](INV-01.01.09.01/Arquitectura_adquisicion.md) · [Protocolo de validación](INV-01.01.09.01/Protocolo_validacion.md) · [Propuesta de cierre](INV-01.01.09.01/Propuesta_cierre_fase09.md) · [Preguntas](INV-01.01.09.01/Preguntas.md) · [Requisitos](INV-01.01.09.01/Requisitos_candidatos.md)

|ID|Cubre|Sin cubrir|
|---|---|---|
|09.01|inventario de 12 mecanismos, 35 propiedades de observabilidad, 5 modalidades (1 con evidencia), contrato, arquitectura, protocolo de validación|extracción automática de código (AST) y XML, interfaces externas, permisos, Odoo.sh/Online, segunda instalación|

## INV-00.04 · Auditoría de suficiencia científica, reproducibilidad y preparación · 13 de diciembre de 2026

[Informe](INV-00.04/Informe.md) · [Hallazgos](INV-00.04/Registro_hallazgos.md) · [Reproducibilidad](INV-00.04/Matriz_reproducibilidad.md) · [Verificadores](INV-00.04/Revision_verificadores.md) · [Analizador](INV-00.04/Evaluacion_analizador.md) · [Extractores](INV-00.04/Matriz_extractores.md) · [Antecedentes](INV-00.04/Reconciliacion_historica.md) · [Requisitos](INV-00.04/Catalogo_requisitos.md) · [Benchmark](INV-00.04/Benchmark_representacion.md) · [Bloqueos](INV-00.04/Matriz_bloqueos.md) · [Decisión](INV-00.04/Decision_GO_NOGO.md)

|ID|Cubre|Sin cubrir|
|---|---|---|
|00.04|inventario y conciliación de 385 archivos; reproducibilidad por niveles; verificadores con pruebas negativas; evaluación del analizador; cobertura efectiva de extractores; 80 REQ catalogados; benchmark de 18 problemas|reconciliación individual de requisitos (AUD-01), series L/Rebind/VC/RC1/OBS/GEN-01/CMP-01, 122 requisitos históricos, validez científica afirmación-por-afirmación, conjunto reservado|

## INV-00.04.01 · Cierre de la auditoría y preparación de la fase 10 · 13 de diciembre de 2026

[Informe](INV-00.04.01/Informe.md) · [Reproducción remota](INV-00.04.01/Reproduccion_remoto.md) · [Benchmark rev.2](INV-00.04.01/Benchmark_representacion_rev2.md) · [Cambios](INV-00.04.01/Registro_cambios_benchmark.md) · [Criterios](INV-00.04.01/Criterios_evaluacion.md) · [Requisitos históricos](INV-00.04.01/Requisitos_historicos_estado.md) · [Licencia](INV-00.04.01/Revision_licencia.md) · [Bloqueos](INV-00.04.01/Matriz_bloqueos_rev2.md) · [Decisión](INV-00.04.01/Decision_GO_NOGO_rev2.md)

|ID|Cubre|Sin cubrir|
|---|---|---|
|00.04.01|clon remoto verificado; benchmark rev.2 con esperados calculados; búsqueda acotada de los 122 requisitos; revisión de licencia; procedimientos del titular|conjunto reservado, copia cifrada, aislamiento, licencia definitiva, pruebas en Linux|

## INV-01.01.10.01 · Formalización del problema de representación · 13 de diciembre de 2026

[Informe](INV-01.01.10.01/Informe.md)

|ID|Cubre|Sin cubrir|
|---|---|---|
|10.01|universo, identidad, conocimiento, relaciones, operaciones, propiedades, consultas y criterios (conceptual)|teoremas, análisis de familias candidatas, mediciones, conjunto reservado|

## INV-01.01.10.02 · Axiomatización y análisis comparativo · 13 de diciembre de 2026

[Informe](INV-01.01.10.02/Informe.md) · [Bibliografía](INV-01.01.10.02/Revision_bibliografica.md) · [Correcciones](INV-01.01.10.02/Correcciones_formalizacion.md) · [Axiomatización](INV-01.01.10.02/Axiomatizacion_minima.md) · [Propiedades](INV-01.01.10.02/Propiedades_contraejemplos.md) · [Expresividad](INV-01.01.10.02/Matriz_expresividad.md) · [Complejidad](INV-01.01.10.02/Analisis_complejidad.md) · [Arquitecturas](INV-01.01.10.02/Arquitecturas_candidatas.md) · [Protocolo 10.03](INV-01.01.10.02/Protocolo_prototipado_10_03.md)

|ID|Cubre|Sin cubrir|
|---|---|---|
|10.02|9 correcciones; bibliografía verificada por metadatos; axiomatización; 20 comprobaciones finitas; expresividad; complejidad; 4 candidatas; protocolo|textos completos de las fuentes; hipergrafos, tipos, IR sin fuente; mediciones; prototipos|

## INV-01.01.10.03 · Prototipos comparables de representación · 13 de diciembre de 2026

[Informe](INV-01.01.10.03/Informe.md) · [Addendum 10.02](INV-01.01.10.03/Addendum_10_02.md) · [Contrato común](INV-01.01.10.03/Contrato_comun.md) · [Candidatas](INV-01.01.10.03/Especificacion_candidatas.md) · [Resultados](INV-01.01.10.03/Resultados_desarrollo.md) · [Estructuras](INV-01.01.10.03/Inventario_estructuras.md) · [Protocolo 10.04](INV-01.01.10.03/Protocolo_10_04_propuesto.md)

|ID|Cubre|Sin cubrir|
|---|---|---|
|10.03|contrato común; 3 prototipos; 15 pruebas V y 7 futuras; fidelidad; 20 mutaciones; mediciones piloto (5 repeticiones, 3 tamaños)|evaluación reservada; A1 relacional clásica; Linux; volúmenes mayores; inferencia estadística; re-medición de v2|

## INV-01.01.10.03.01 · Revisión técnica v3 y preparación de la evaluación formal · 13 de diciembre de 2026

[Informe](INV-01.01.10.03.01/Informe.md) · [Defectos](INV-01.01.10.03.01/Registro_defectos.md) · [Especificación v3](INV-01.01.10.03.01/Especificacion_v3.md) · [Resultados](INV-01.01.10.03.01/Resultados_desarrollo_v3.md) · [Oráculo](INV-01.01.10.03.01/Defectos_del_oraculo.md) · [Protocolo 10.04 v2](INV-01.01.10.03.01/Protocolo_formal_v2_10_04.md) · [Diferencias](INV-01.01.10.03.01/Informe_diferencias_v1_v2_v3.md)

|ID|Cubre|Sin cubrir|
|---|---|---|
|10.03.01|D01–D10; diferencial contra referencia (60 semillas); evaluador estricto; reconciliación en 4 criterios; arnés de mediciones y piloto de 2 repeticiones|evaluación reservada; formal de mediciones; ventana temporal; A1 relacional clásica|
|10.04 A|Identidad/ámbito/orden de capturas; diferencial 3 instalaciones; oráculo B06a suplementario; benchmark rev.2 y fidelidad desde clon limpio; 270 mediciones de tiempo y 45 de memoria en un equipo; análisis predeclarado|conjunto reservado (bloque B); segundo equipo; tiempos sin deriva; ventana temporal|
|10.05|Síntesis de 01–10.04; ADR; especificación formal; 8 componentes; modelo de datos; API; estrategia de incorporación; protocolo de aceptación; plan incremental; matriz de trazabilidad|implementación; validación independiente; escala de producción; conteo/longitud de recorridos, puntos fijos, renombrados, borrado incremental|
|10.06|Incremento 1 del Core: esquema PostgreSQL, identidad estructurada, ingesta determinista, exportación y reconstrucción desde PostgreSQL con las capturas públicas 07.01/08.02; auditoría de cierre|API de ocho estados, Belnap, proyecciones, reconciliación; concurrencia y escala; inmutabilidad frente a superusuario; aislamiento efectivo de material confidencial; copia cifrada; licencia|
