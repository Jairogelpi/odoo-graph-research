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
