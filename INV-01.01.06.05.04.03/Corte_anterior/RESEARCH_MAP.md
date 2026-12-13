# Mapa maestro de investigación

[Producto](PRODUCT.md) · [Mapa](RESEARCH_MAP.md) · [Conocimiento](KNOWLEDGE_REGISTER.md) · [Cobertura](COVERAGE_MATRIX.md) · [Preguntas](OPEN_QUESTIONS.md) · [Auditoría](INV-00.03/Informe.md)

## Doce dominios de cobertura

D identifica dominios, B bloques temáticos y K afirmaciones del registro. La relación es de muchos a muchos. Las dependencias indican qué conocimiento se necesita para evaluar una pregunta. El orden numérico no impone un calendario.

|Dominio|Alcance propuesto|Bloques B|Preguntas|
|---|---|---|---|
|D01 · Anatomía computacional de Odoo|ORM, modelos, campos, registro, herencia, módulos, métodos, caché y transacciones.|01, 02, 03, 04|Q01–03|
|D02 · Anatomía empresarial|Procesos, significado económico, reglas empresariales, indicadores, objetivos e invariantes.|06, 08, 14|Q04|
|D03 · Observación y adquisición de conocimiento|Análisis estático y dinámico, instrumentación, introspección, eventos y límites de observabilidad.|09, 12, 13|Q01, Q05|
|D04 · Representación computacional|Grafos, ontologías, identidad, procedencia, temporalidad, lógica formal y representaciones intermedias.|02, 16|Q06|
|D05 · Razonamiento sobre el sistema|Dependencias, causalidad, planificación, análisis de impacto, incertidumbre y resolución de restricciones.|03, 09, 14, 16|Q01, Q07|
|D06 · Operación y ejecución|Herramientas, APIs, ORM, contratos, permisos, efectos, concurrencia e idempotencia.|05, 08, 09, 13|Q05, Q08|
|D07 · Compilación de inteligencia|Transformar necesidades empresariales en programas verificables, parametrizables, componibles y reutilizables.|17|Q09|
|D08 · Transformación nativa de Odoo|Creación de modelos, vistas, campos, automatizaciones, informes, módulos, lógica y procesos empresariales.|07, 10, 11, 18|Q02, Q10|
|D09 · Seguridad y verificación|Políticas, aislamiento, pruebas, simulaciones, invariantes, aprobación, despliegue y recuperación.|05, 14, 15|Q04, Q08, Q11|
|D10 · Aprendizaje y evolución|Extracción de capacidades, transferencia, detección de cambios, invalidación y reparación.|11, 19|Q09, Q12|
|D11 · Interacción humano-empresa-IA|Living Graph, Vibe Studio, Agent Live, control visual, experiencia de usuario y supervisión humana.|07, 12, 13, 20|Q13|
|D12 · Ingeniería del producto|Arquitectura, rendimiento, infraestructura, escalabilidad, compatibilidad, licencias, privacidad y viabilidad económica.|11, 20|Q14|

## Serie actual · anatomía computacional

[INV-00.03](INV-00.03/Informe.md) es la auditoría transversal. Se mantienen los identificadores de los quince informes anteriores. Las dependencias de lectura son una propuesta editorial. Los capítulos de campos se agrupan bajo INV-01.01.06 y los de cálculo bajo INV-01.01.06.05.

|Investigación|Objeto|Método|Base previa|Registro|
|---|---|---|---|---|
|[INV-01.01.01](INV-01.01.01/Informe.md)|Identidad del modelo|Estático|Base|K01|
|[INV-01.01.02](INV-01.01.02/Informe.md)|MetaModel|Estático|K01|K02|
|[INV-01.01.03](INV-01.01.03/Informe.md)|Selección de módulos|Estático|K02|K03|
|[INV-01.01.04](INV-01.01.04/Informe.md)|Clase de registro|Estático|K03|K04|
|[INV-01.01.05](INV-01.01.05/Informe.md)|Herencia y métodos|Código y Python aislado|K04|K05|
|[INV-01.01.05.01](INV-01.01.05.01/Informe.md)|Composición de sale.order|Laboratorio Odoo|K05|K06|
|[INV-01.01.06.01](INV-01.01.06.01/Informe.md)|Descriptor Field|Código y Python aislado|K01–K02|K07|
|[INV-01.01.06.02](INV-01.01.06.02/Informe.md)|Preparación de atributos|Estático|K07|K08|
|[INV-01.01.06.03](INV-01.01.06.03/Informe.md)|Composición de campos|Estático|K04, K08|K09|
|[INV-01.01.06.04](INV-01.01.06.04/Informe.md)|Ciclo de vida efectivo|Estático|K09|K10|
|[INV-01.01.06.04.01](INV-01.01.06.04.01/Informe.md)|Identidad y procedencia|Laboratorio Odoo|K06, K10|K11|
|[INV-01.01.06.05.01](INV-01.01.06.05.01/Informe.md)|Vínculo con compute|Estático|K05, K08|K12|
|[INV-01.01.06.05.02](INV-01.01.06.05.02/Informe.md)|Ejecución|Estático|K12|K13|
|[INV-01.01.06.05.03](INV-01.01.06.05.03/Informe.md)|Caché y persistencia|Estático|K13|K14|
|[INV-01.01.06.05.03.01](INV-01.01.06.05.03.01/Informe.md)|Validación transaccional|Laboratorio Odoo|K11, K14|K15|

## Veinte bloques temáticos

|Bloque|Área|Evidencia inicial o vacío|
|---|---|---|
|B01|Arranque, módulos, registro y ORM.|K01–06|
|B02|Identidad, modelos, campos y relaciones.|K07–11, relaciones parciales|
|B03|Métodos, dependencias y comportamiento.|K05, K12–13|
|B04|Persistencia, caché y transacciones.|K14–15|
|B05|Seguridad, permisos y contexto multiempresa.|K16, Q08|
|B06|Semántica y conocimiento empresarial.|Q04, Q09|
|B07|Vistas, interfaz, OWL y componentes nativos.|K17, Q10|
|B08|Acciones, automatizaciones y procesos.|Q05, Q10|
|B09|Eventos, concurrencia y efectos externos.|K15, Q05, Q11|
|B10|Extensibilidad, personalizaciones y Studio.|K17, Q02|
|B11|Instalación, actualización y migraciones.|K19, Q12|
|B12|Observabilidad e instrumentación.|K06, K11, K15, K20|
|B13|Agentes nativos, herramientas y ejecución.|K16, K20|
|B14|Invariantes y verificación empresarial.|Q04, Q08|
|B15|Simulación, recuperación y reversibilidad.|K14–16, Q11|
|B16|Representación matemática y computacional.|Q06|
|B17|Compilación de capacidades y programas.|K17–18|
|B18|Compilación de modificaciones empresariales.|K16–17, Q10|
|B19|Aprendizaje y transferencia entre instalaciones.|K18, Q12|
|B20|Integración y evaluación del producto completo.|Q13–14|

## Series anteriores y trabajo pendiente

El [índice de antecedentes](INV-00.03/Antecedentes.md) conserva por separado Proyecto Odoo (INV-00 a INV-03, H12, OBS, VC y RC1), L, NV, especificaciones y Rebind. Por ejemplo, Proyecto Odoo INV-01.01 estudia un interceptor. La serie actual INV-01.01.01 estudia la identidad de un modelo. Los números de ambas no forman una sola secuencia.

Quedan propuestas INV-01.01.06.05.04 (inversas y búsquedas), 06.06 (dependencias y recálculo), 06.07 (personalizaciones), 06.08 (límites de modificación) y 06.09 (validación integral). La prioridad transversal sugerida es Q01 antes de atribuir efectos a agentes. No se inició ninguna de estas fases.

## Actualización transversal · 12 de diciembre de 2026

[INV-01.01.06.05.03.02](INV-01.01.06.05.03.02/Informe.md) · D01, D03, D05, D06 y D09 · B03, B04, B09 y B12. Depende de K13–15. Aporta K21–22, EV-05302-41/47/55 y el [diseño](INV-01.01.06.05.03.02/Diseno.md) de EXP-5302-00 a EXP-5302-15. **Reconstrucción terminada, ensayos pendientes de revisión.** Q01 continúa abierta y condiciona Q07 y Q13.

El corte de INV-00.03 sigue describiendo quince estudios anteriores. Esta entrega se registra aparte y no aumenta el número de experimentos ejecutados. La auditoría permanece abierta con los siete pendientes de [seguimiento](OPEN_QUESTIONS.md).

## EXP-5302 · Validación del 12 de diciembre de 2026

[Informe experimental](INV-01.01.06.05.03.02/Validacion/Informe.md) · [Matriz de resultados](INV-01.01.06.05.03.02/Validacion/Matriz.md) · [Evidencias](INV-01.01.06.05.03.02/Validacion/Inventario.md)

Actualización del mismo estudio en D01, D03, D05, D06 y D09. La validación sustituye el estado de ensayos pendientes del corte anterior. EXP-5302-00–15 y cuatro controles complementarios se ejecutaron en tres bloques y dos modos. K21–22 se conservan con su alcance original. K23–24 delimitan la réplica. Q01 queda parcialmente resuelta. La auditoría y sus pendientes siguen separados.

## INV-01.01.06.05.04.01 · Funciones inversas · 12 de diciembre de 2026

[Informe estático](INV-01.01.06.05.04.01/Informe.md) · [Inventario](INV-01.01.06.05.04.01/Inventario.md)

**EXP-5302 queda cerrado dentro de su alcance local.** No se repitió. Las limitaciones se mantienen en [Q01](OPEN_QUESTIONS.md).

INV-01.01.06.05.04.01 retoma Q03 en D01, bloques B02 y B03, con conexiones a B04, B06 y B07. Parte de K07–13 y añade K25–27. Queda terminada la identificación estática de las inversas. Ejecución, experimentación y búsquedas siguen pendientes. Esta entrada actualiza la planificación anterior de 06.05.04.

## INV-01.01.06.05.04.02 · Ciclo de las inversas · 12 de diciembre de 2026

[Informe](INV-01.01.06.05.04.02/Informe.md) · [Diagrama](INV-01.01.06.05.04.02/Diagrama.md) · [Matriz](INV-01.01.06.05.04.02/Matriz.md) · [Protocolo](INV-01.01.06.05.04.02/Protocolo.md) · [Inventario](INV-01.01.06.05.04.02/Inventario.md)

D01 · B02–04 · Q03. El estudio anterior identificó la referencia y el método. Esta fase reconstruye write, create y el ciclo hasta el cierre transaccional. Añade K28–30 en nivel 2. EXP-5402 es un diseño de 26 condiciones, con cero ensayos realizados. EXP-5302 sigue cerrado en sus condiciones originales. No se inició la validación ni la investigación de búsquedas.
