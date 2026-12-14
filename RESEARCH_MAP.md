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

## INV-01.01.06.05.04.03 · Validación de anticipos · 12 de diciembre de 2026

[Informe](INV-01.01.06.05.04.03/Informe.md) · [Matriz](INV-01.01.06.05.04.03/Matriz.md) · [Inventario](INV-01.01.06.05.04.03/Inventario.md)

D01 · B02–05 · Q03. EXP-5403 contrasta parte de K25–30 y añade K31–34. Se ejecutaron 31 condiciones en dos modos y tres bloques, 186 pruebas. La matriz de EXP-5402 se adaptó antes de medir. No se ejecutaron W12 ni C03 en el ORM. Quedan abiertas las partes no observadas de HIP-05 y 06. El cierre de EXP-5302 permanece limitado al descuento.

## INV-01.01.06.05.05.01 · Métodos personalizados de búsqueda · 12 de diciembre de 2026

[Informe](INV-01.01.06.05.05.01/Informe.md) · [Diagrama](INV-01.01.06.05.05.01/Diagrama.md) · [Inventario](INV-01.01.06.05.05.01/Inventario.md) · [Preguntas](INV-01.01.06.05.05.01/Preguntas.md)

Estudio estático de `Field.search`, su resolución en el compilador de dominios y el caso `sale.order.is_expired`. Aporta a Q09 y abre Q15. No se ejecutó ningún experimento. Cierre documental de la fase anterior en [Cierre.md](INV-01.01.06.05.04.03/Cierre.md).

## INV-01.01.06.05.05.02 · Ejecución y equivalencia de la búsqueda · 12 de diciembre de 2026

[Informe](INV-01.01.06.05.05.02/Informe.md) · [Diagrama](INV-01.01.06.05.05.02/Diagrama.md) · [Matriz](INV-01.01.06.05.05.02/Matriz.md) · [Protocolo](INV-01.01.06.05.05.02/Protocolo.md) · [Inventario](INV-01.01.06.05.05.02/Inventario.md) · [Preguntas](INV-01.01.06.05.05.02/Preguntas.md)

Estudio estático del recorrido de una condición desde `search` hasta SQL, comparación con `filtered_domain` y lectura individual, caso principal `sale.order.is_expired` y contrastes `prepayment_amount` e `is_unfulfilled`. Sigue Q15. Siguiente paso previsto: aprobar y ejecutar EXP-5502.

## INV-01.01.06.05.05.03 · Validación experimental de búsqueda · 12 de diciembre de 2026

[Informe](INV-01.01.06.05.05.03/Informe.md) · [Protocolo (depurado)](INV-01.01.06.05.05.03/Protocolo_depurado.md) · [Matriz](INV-01.01.06.05.05.03/Matriz.md) · [Inventario](INV-01.01.06.05.05.03/Inventario.md)

Se ejecutó EXP-5502 (282 pruebas) sobre `is_expired`, `is_unfulfilled`, `prepayment_amount` y un control almacenado. Aporta K45–K52 y cierra Q-S01, Q-S02, Q-S03, Q-S11 y Q-S12. Q15 sigue abierta; se abre Q-S15. Siguiente bloque previsto: campos `related`.

## INV-01.01.06.05.05.04 · Revisión independiente y línea de seguridad · 12 de diciembre de 2026

[Cierre](INV-01.01.06.05.05.04/Cierre.md). Abre una línea de seguridad paralela y confidencial (Q-S15) sin detener la anatomía del ORM; siguiente bloque: campos `related` (INV-01.01.06.06.01).

## INV-01.01.06.06.01 · Campos `related` · 12 de diciembre de 2026

[Informe](INV-01.01.06.06.01/Informe.md) · [Inventario](INV-01.01.06.06.01/Inventario.md) · [Preguntas](INV-01.01.06.06.01/Preguntas.md)

Primera pasada estática de `related` en paralelo a la revisión de 05.04. Caso nativo: `sale.order.show_sol_numbers`, con contraste `sale.order.line.salesman_id`. Siguiente: protocolo experimental (a fijar y congelar antes de ejecutar) o ampliación estática a x2many y `_inherits`.

## INV-01.01.06.06.02 · `related`: resolución, ejecución, propagación · 12 de diciembre de 2026

[Informe](INV-01.01.06.06.02/Informe.md) · [Diagrama](INV-01.01.06.06.02/Diagrama.md) · [Matriz](INV-01.01.06.06.02/Matriz.md) · [Protocolo propuesto](INV-01.01.06.06.02/Protocolo_propuesto.md) · [Inventario](INV-01.01.06.06.02/Inventario.md)

Segunda pasada estática; protocolo E-REL-1 propuesto, sin ejecutar. Siguiente: aprobar y congelar E-REL-1, o continuar con campos relacionales (x2many) y `_inherits`. Q-S15 sigue como línea confidencial paralela.

## INV-01.01.06.05.05.04 · Cierre documental · 12 de diciembre de 2026

[Cierre](INV-01.01.06.05.05.04/Cierre.md). Evidencias sensibles separadas en un repositorio confidencial con ACL restringida; documentación general depurada y verificable por separado. EXP-5502 cerrado dentro de su alcance. Q-S15 abierta y confidencial; comunicación al proveedor pendiente de revisión humana; copia cifrada pendiente de la frase de paso del propietario.

## INV-01.01.06.06.03 · E-REL-1 ejecutado · 12 de diciembre de 2026

[Informe](INV-01.01.06.06.03/Informe.md) · [Matriz](INV-01.01.06.06.03/Matriz.md) · [Protocolo](INV-01.01.06.06.03/Protocolo.md) · [Inventario](INV-01.01.06.06.03/Inventario.md)

Validación experimental de `related`: 78 pruebas, H1–H4 y H6–H11 respaldadas, H5 caracterizada. No se abre otra investigación hasta decisión del responsable.

## INV-01.01.06.07.01 · Naturaleza e identidad de los campos relacionales · 12 de diciembre de 2026

[Informe](INV-01.01.06.07.01/Informe.md) · [Jerarquía](INV-01.01.06.07.01/Jerarquia.md) · [Diagrama](INV-01.01.06.07.01/Diagrama.md) · [Tabla](INV-01.01.06.07.01/Tabla.md) · [Inventario](INV-01.01.06.07.01/Inventario.md) · [Preguntas](INV-01.01.06.07.01/Preguntas.md)

Primer paso del bloque de relaciones (06.07.01–08). Siguiente: 06.07.02 Many2one. Estático. Se detiene tras este informe.

## INV-01.01.06.07.02 · Many2one · 12 de diciembre de 2026

[Informe](INV-01.01.06.07.02/Informe.md) · [Matriz](INV-01.01.06.07.02/Matriz.md) · [Diagrama](INV-01.01.06.07.02/Diagrama.md) · [Inventario](INV-01.01.06.07.02/Inventario.md) · [Preguntas](INV-01.01.06.07.02/Preguntas.md)

Segundo paso del bloque de relaciones. Siguiente: 06.07.03 One2many. Estático; se detiene tras este informe.

## INV-01.01.06.07.03 · One2many · 12 de diciembre de 2026

[Informe](INV-01.01.06.07.03/Informe.md) · [Diagrama](INV-01.01.06.07.03/Diagrama.md) · [Matriz](INV-01.01.06.07.03/Matriz.md) · [Correcciones](INV-01.01.06.07.03/Correcciones.md) · [Inventario](INV-01.01.06.07.03/Inventario.md) · [Preguntas](INV-01.01.06.07.03/Preguntas.md)

Tercer paso del bloque de relaciones. Siguiente: 06.07.04 Many2many. Estático; se detiene tras este informe.

## INV-01.01.06.07.04 · Many2many · 12 de diciembre de 2026

[Informe](INV-01.01.06.07.04/Informe.md) · [Diagrama](INV-01.01.06.07.04/Diagrama.md) · [Matriz](INV-01.01.06.07.04/Matriz.md) · [Inventario](INV-01.01.06.07.04/Inventario.md) · [Preguntas](INV-01.01.06.07.04/Preguntas.md) · [Requisitos candidatos](INV-01.01.06.07.04/Requisitos_candidatos.md) · [Verificación de referencias](INV-01.01.06.07.04/Verificacion_referencias.md)

Cuarto paso del bloque de relaciones. Siguiente: 06.07.05 comandos relacionales. Estático; se detiene tras este informe.

## INV-01.01.06.07.05 · Comandos relacionales · 12 de diciembre de 2026

[Informe](INV-01.01.06.07.05/Informe.md) · [Matriz de comandos](INV-01.01.06.07.05/Matriz_comandos.md) · [Matriz de condiciones](INV-01.01.06.07.05/Matriz_condiciones.md) · [Diagramas](INV-01.01.06.07.05/Diagramas.md) · [Inventario](INV-01.01.06.07.05/Inventario.md) · [Preguntas](INV-01.01.06.07.05/Preguntas.md) · [Requisitos candidatos](INV-01.01.06.07.05/Requisitos_candidatos.md) · [Verificación de referencias](INV-01.01.06.07.05/Verificacion_referencias.md)

Quinto paso del bloque de relaciones. Siguiente: 06.07.06 integridad y propagación. Estático; se detiene tras este informe.

## INV-01.01.06.07.06 · Integridad, eliminación y propagación · 12 de diciembre de 2026

[Informe](INV-01.01.06.07.06/Informe.md) · [Matriz de integridad](INV-01.01.06.07.06/Matriz_integridad.md) · [Matriz de efectos](INV-01.01.06.07.06/Matriz_efectos.md) · [Diagramas](INV-01.01.06.07.06/Diagramas.md) · [Inventario](INV-01.01.06.07.06/Inventario.md) · [Preguntas](INV-01.01.06.07.06/Preguntas.md) · [Requisitos candidatos](INV-01.01.06.07.06/Requisitos_candidatos.md) · [Protocolo propuesto](INV-01.01.06.07.06/Protocolo_propuesto.md) · [Verificación de referencias](INV-01.01.06.07.06/Verificacion_referencias.md)

Sexto y último estudio estático del bloque relacional. Siguiente: 06.07.07 validación experimental integrada (protocolo propuesto, pendiente de aprobación). Estático; se detiene tras este informe.

## INV-01.01.06.07.07 · Validación experimental integrada · 12 de diciembre de 2026

[Informe](INV-01.01.06.07.07/Informe.md) · [Protocolo congelado](INV-01.01.06.07.07/Protocolo.md) · [Matriz de hipótesis](INV-01.01.06.07.07/Matriz.md) · [Operaciones y efectos](INV-01.01.06.07.07/Matriz_operaciones.md) · [ORM–PostgreSQL](INV-01.01.06.07.07/Comparacion_ORM_PG.md) · [Cobertura de preguntas](INV-01.01.06.07.07/Cobertura_preguntas.md) · [Inventario](INV-01.01.06.07.07/Inventario.md) · [Preguntas](INV-01.01.06.07.07/Preguntas.md) · [Requisitos candidatos](INV-01.01.06.07.07/Requisitos_candidatos.md)

Séptimo paso del bloque de relaciones (validación experimental). Siguiente: 06.07.08 síntesis formal (por indicar). Detenido tras este informe.

## INV-01.01.06.07.08 · Síntesis formal de campos y relaciones · 12 de diciembre de 2026

[Informe](INV-01.01.06.07.08/Informe.md) · [Modelo de campo](INV-01.01.06.07.08/Modelo_campo.md) · [Modelo de relación](INV-01.01.06.07.08/Modelo_relacion.md) · [Catálogo operacional](INV-01.01.06.07.08/Catalogo_operacional.md) · [Catálogo de propiedades](INV-01.01.06.07.08/Catalogo_propiedades.md) · [Matriz de evidencias](INV-01.01.06.07.08/Matriz_evidencias.md) · [Matriz de requisitos](INV-01.01.06.07.08/Matriz_requisitos.md) · [Contradicciones y límites](INV-01.01.06.07.08/Contradicciones_limitaciones.md) · [Cobertura fase 06](INV-01.01.06.07.08/Cobertura_fase06.md) · [Propuesta fase 07](INV-01.01.06.07.08/Propuesta_fase07.md)

Octavo paso del bloque de relaciones (síntesis, sin experimentos). Siguiente: fase 07 original (topología) con el alcance de [Propuesta](INV-01.01.06.07.08/Propuesta_fase07.md), pendiente de aprobación. Detenido tras este informe.

## INV-01.01.07.01 · Topología global de una instalación · 12 de diciembre de 2026

[Informe](INV-01.01.07.01/Informe.md) · [Protocolo](INV-01.01.07.01/Protocolo.md) · [Resultados](INV-01.01.07.01/Resultados.json) · [Post hoc](INV-01.01.07.01/Posthoc.json) · [Inventario](INV-01.01.07.01/Inventario.md) · [Preguntas](INV-01.01.07.01/Preguntas.md) · [Requisitos candidatos](INV-01.01.07.01/Requisitos_candidatos.md)

Fase 07 original, primer paso: extracción topológica (T1–T5 de la propuesta). Extracción de solo lectura, no experimento. Detenido tras este informe; siguiente paso por indicar.

## INV-01.01.08.01 · Correspondencia lógico–física (Odoo ↔ PostgreSQL) · 13 de diciembre de 2026

[Informe](INV-01.01.08.01/Informe.md) · [Modelo lógico–físico](INV-01.01.08.01/Modelo_logico_fisico.md) · [Matriz de correspondencias](INV-01.01.08.01/Matriz_correspondencias.md) · [Catálogo de excepciones](INV-01.01.08.01/Catalogo_excepciones.md) · [Inventario de fuentes](INV-01.01.08.01/Inventario_fuentes.md) · [Protocolo de extracción propuesto](INV-01.01.08.01/Protocolo_extraccion_propuesto.md) · [Preguntas](INV-01.01.08.01/Preguntas.md) · [Requisitos candidatos](INV-01.01.08.01/Requisitos_candidatos.md)

Fase 08 original, primer paso (estático): construcción física, identidad física, reconciliación de tres fuentes y protocolo de extracción **propuesto, no ejecutado**. Fase 07 cerrada con su [revisión de cierre](INV-01.01.07.01/Cierre.md). Detenido tras este informe.

## INV-01.01.08.02 · Extracción y reconciliación física de PostgreSQL · 13 de diciembre de 2026

[Informe](INV-01.01.08.02/Informe.md) · [Protocolo](INV-01.01.08.02/Protocolo.md) · [Matriz de predicciones](INV-01.01.08.02/Matriz_predicciones.md) · [Matriz de correspondencias](INV-01.01.08.02/Matriz_correspondencias_fisicas.md) · [Catálogo de discrepancias](INV-01.01.08.02/Catalogo_discrepancias.md) · [Cobertura](INV-01.01.08.02/Cobertura_preguntas.md) · [Cierre fase 08](INV-01.01.08.02/Cierre_fase08.md) · [Propuesta fase 09](INV-01.01.08.02/Propuesta_fase09.md) · [Preguntas](INV-01.01.08.02/Preguntas.md) · [Requisitos candidatos](INV-01.01.08.02/Requisitos_candidatos.md)

Fase 08 original completada dentro de su alcance (estático + extracción física); [cierre](INV-01.01.08.02/Cierre_fase08.md). Siguiente: fase 09 (Observación y extracción) con la [propuesta acotada](INV-01.01.08.02/Propuesta_fase09.md), **pendiente de aprobación**. Detenido tras este informe.

## INV-01.01.09.01 · Naturaleza, cobertura y adquisición automática del conocimiento · 13 de diciembre de 2026

[Informe](INV-01.01.09.01/Informe.md) · [Mecanismos](INV-01.01.09.01/Inventario_mecanismos.md) · [Matriz de observabilidad](INV-01.01.09.01/Matriz_observabilidad.md) · [Cobertura por modalidad](INV-01.01.09.01/Matriz_cobertura_instalacion.md) · [Contrato](INV-01.01.09.01/Contrato_observacion.md) · [Arquitectura](INV-01.01.09.01/Arquitectura_adquisicion.md) · [Protocolo de validación](INV-01.01.09.01/Protocolo_validacion.md) · [Propuesta de cierre](INV-01.01.09.01/Propuesta_cierre_fase09.md) · [Preguntas](INV-01.01.09.01/Preguntas.md) · [Requisitos](INV-01.01.09.01/Requisitos_candidatos.md)

Fase 09 estudiada documentalmente; [propuesta de cierre](INV-01.01.09.01/Propuesta_cierre_fase09.md) **pendiente de aprobación**. Siguiente: fase 10 (formalización), con la entrada de problemas listada en la propuesta. Odoo Graph Core v0.1 no iniciado.

## INV-00.04 · Auditoría de suficiencia científica, reproducibilidad y preparación · 13 de diciembre de 2026

[Informe](INV-00.04/Informe.md) · [Hallazgos](INV-00.04/Registro_hallazgos.md) · [Reproducibilidad](INV-00.04/Matriz_reproducibilidad.md) · [Verificadores](INV-00.04/Revision_verificadores.md) · [Analizador](INV-00.04/Evaluacion_analizador.md) · [Extractores](INV-00.04/Matriz_extractores.md) · [Antecedentes](INV-00.04/Reconciliacion_historica.md) · [Requisitos](INV-00.04/Catalogo_requisitos.md) · [Benchmark](INV-00.04/Benchmark_representacion.md) · [Bloqueos](INV-00.04/Matriz_bloqueos.md) · [Decisión](INV-00.04/Decision_GO_NOGO.md)

Puerta de control entre la fase 09 y la 10: **GO condicionado** a (a) aprobación del [benchmark](INV-00.04/Benchmark_representacion.md) y conjunto reservado, (b) publicación de la corrección de reproducibilidad. v0.1 y operaciones empresariales: NO-GO. La fase 10 **no se ha iniciado**.

## INV-00.04.01 · Cierre de la auditoría y preparación de la fase 10 · 13 de diciembre de 2026

[Informe](INV-00.04.01/Informe.md) · [Reproducción remota](INV-00.04.01/Reproduccion_remoto.md) · [Benchmark rev.2](INV-00.04.01/Benchmark_representacion_rev2.md) · [Cambios](INV-00.04.01/Registro_cambios_benchmark.md) · [Criterios](INV-00.04.01/Criterios_evaluacion.md) · [Requisitos históricos](INV-00.04.01/Requisitos_historicos_estado.md) · [Licencia](INV-00.04.01/Revision_licencia.md) · [Bloqueos](INV-00.04.01/Matriz_bloqueos_rev2.md) · [Decisión](INV-00.04.01/Decision_GO_NOGO_rev2.md)

Puerta de control: fase 10 **GO condicionado** a la aprobación de la [rev.2 del benchmark](INV-00.04.01/Benchmark_representacion_rev2.md) y al compromiso (o renuncia) del conjunto reservado. La fase 10 **no se ha iniciado**.

## INV-01.01.10.01 · Formalización del problema de representación · 13 de diciembre de 2026

[Informe](INV-01.01.10.01/Informe.md)

Fase 10 **iniciada y en 10.01 cerrada** (formalización). Siguiente propuesto: [10.02](INV-01.01.10.01/Alcance_10_02.md), pendiente de aprobación. Conjunto reservado: compromiso registrado, sin abrir.

## INV-01.01.10.02 · Axiomatización y análisis comparativo · 13 de diciembre de 2026

[Informe](INV-01.01.10.02/Informe.md) · [Bibliografía](INV-01.01.10.02/Revision_bibliografica.md) · [Correcciones](INV-01.01.10.02/Correcciones_formalizacion.md) · [Axiomatización](INV-01.01.10.02/Axiomatizacion_minima.md) · [Propiedades](INV-01.01.10.02/Propiedades_contraejemplos.md) · [Expresividad](INV-01.01.10.02/Matriz_expresividad.md) · [Complejidad](INV-01.01.10.02/Analisis_complejidad.md) · [Arquitecturas](INV-01.01.10.02/Arquitecturas_candidatas.md) · [Protocolo 10.03](INV-01.01.10.02/Protocolo_prototipado_10_03.md)

10.02 completada (formalización, bibliografía y cuatro candidatas **sin seleccionar**). Siguiente propuesto: 10.03 (prototipos comparables) según el [protocolo](INV-01.01.10.02/Protocolo_prototipado_10_03.md), a la espera de aprobación.

## INV-01.01.10.03 · Prototipos comparables de representación · 13 de diciembre de 2026

[Informe](INV-01.01.10.03/Informe.md) · [Addendum 10.02](INV-01.01.10.03/Addendum_10_02.md) · [Contrato común](INV-01.01.10.03/Contrato_comun.md) · [Candidatas](INV-01.01.10.03/Especificacion_candidatas.md) · [Resultados](INV-01.01.10.03/Resultados_desarrollo.md) · [Estructuras](INV-01.01.10.03/Inventario_estructuras.md) · [Protocolo 10.04](INV-01.01.10.03/Protocolo_10_04_propuesto.md)

10.03 completada como **piloto de desarrollo**. Siguiente propuesto: 10.04 (evaluación formal con código v2 y protocolo congelados, y conjunto reservado), pendiente de aprobación del [protocolo](INV-01.01.10.03/Protocolo_10_04_propuesto.md). Sin arquitectura seleccionada.

## INV-01.01.10.03.01 · Revisión técnica v3 y preparación de la evaluación formal · 13 de diciembre de 2026

[Informe](INV-01.01.10.03.01/Informe.md) · [Defectos](INV-01.01.10.03.01/Registro_defectos.md) · [Especificación v3](INV-01.01.10.03.01/Especificacion_v3.md) · [Resultados](INV-01.01.10.03.01/Resultados_desarrollo_v3.md) · [Oráculo](INV-01.01.10.03.01/Defectos_del_oraculo.md) · [Protocolo 10.04 v2](INV-01.01.10.03.01/Protocolo_formal_v2_10_04.md) · [Diferencias](INV-01.01.10.03.01/Informe_diferencias_v1_v2_v3.md)

Revisión técnica de 10.03 completada (v3). Siguiente propuesto: 10.04 con el [protocolo formal v2](INV-01.01.10.03.01/Protocolo_formal_v2_10_04.md), pendiente de aprobación. Sin arquitectura seleccionada; el experimento compara implementaciones de relaciones sobre una infraestructura común.

**INV-01.01.10.04 · Bloque A (evaluación formal pública)** completado: [Informe](INV-01.01.10.04/Informe_evaluacion_funcional_publica.md) · [Limitaciones](INV-01.01.10.04/Registro_limitaciones.md) · [Protocolo v3](INV-01.01.10.04/Protocolo_formal_v3.md) · [Resultados](INV-01.01.10.04/resultados/Analisis_comparativo.md) · [Paquete evaluador](INV-01.01.10.04/Paquete_evaluador_reservado/README.md). Detenido antes del bloque B (reservado) y de 10.05; sin arquitectura seleccionada.

## INV-01.01.10.05 · Selección arquitectónica y especificación definitiva · 13 de diciembre de 2026

[Informe](INV-01.01.10.05/Informe.md) · [ADR](INV-01.01.10.05/ADR_0001_Arquitectura.md) · [Síntesis](INV-01.01.10.05/Sintesis_cientifica_fase10.md) · [Especificación](INV-01.01.10.05/Especificacion_formal_definitiva.md) · [Contratos](INV-01.01.10.05/Contratos_de_componentes.md) · [API](INV-01.01.10.05/Especificacion_API.md) · [Plan](INV-01.01.10.05/Plan_incremental.md) · [Cierre](INV-01.01.10.05/Propuesta_cierre_fase_fundacional.md)

Arquitectura híbrida seleccionada **por razones de ingeniería, sin superioridad experimental demostrada**; Core v0.1 **especificado, no implementado**. Siguiente propuesto: Incremento 1 del [plan](INV-01.01.10.05/Plan_incremental.md), pendiente de autorización.

## INV-01.01.10.06 · Cierre del Incremento 1 del Core · 14 de diciembre de 2026

[Decisión de cierre](INV-01.01.10.06/Decision_cierre_Incremento1.md) · [Informe de cierre y dictamen](INV-01.01.10.06/Informe_cierre_Incremento1.md) · [Modificaciones a 10.05](INV-01.01.10.06/Modificaciones_especificacion_10_05.md) · [Procedimiento de copia cifrada](INV-01.01.10.06/Procedimiento_copia_recuperacion.md)

Incremento 1 (esquema, identidad e ingesta determinista) **implementado en repositorio de producto local y privado**, no publicado, sin licencia; verificado con datos públicos. Supera el «especificado, no implementado» de 10.05 solo para ese incremento; el Incremento 2 **no está iniciado**.
