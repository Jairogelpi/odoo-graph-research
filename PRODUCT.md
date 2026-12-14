# Odoo Graph · Visión y criterios de aceptación

[Producto](PRODUCT.md) · [Mapa](RESEARCH_MAP.md) · [Conocimiento](KNOWLEDGE_REGISTER.md) · [Cobertura](COVERAGE_MATRIX.md) · [Preguntas](OPEN_QUESTIONS.md) · [Auditoría](INV-00.03/Informe.md)

Corte inicial del 12 de diciembre de 2026. **Una persona responsable de una empresa debería poder pedir un cambio en lenguaje empresarial, entender sus consecuencias, decidir si autorizarlo y verificar el resultado.** Odoo 20 Enterprise es el primer ámbito de estudio. La transferencia a otros ERP sigue siendo una hipótesis.

## Recorrido de referencia

Una responsable comercial pregunta por qué una línea pasó de 200 a 180 USD. El sistema debería identificar el descuento, la moneda, la regla fiscal y la versión de la línea. Debería explicar si está mostrando una simulación, un valor calculado o uno confirmado. Si propone automatizar ese descuento, necesitaría acotar productos, compañías, excepciones, vigencia y autoridad, mostrar casos afectados, probarlos y ofrecer una vía de recuperación antes de solicitar aprobación.

Solo se ha observado una parte de ese recorrido en un laboratorio. Los importes proceden del [ensayo transaccional](INV-01.01.06.05.03.01/Informe.md). La interfaz y la automatización son objetivos.

## Capacidades previstas

|Área|Qué podrá decidir o hacer la persona|Qué debería poder verificar|
|---|---|---|
|Living Graph|Explorar modelos, relaciones, procesos, indicadores y origen de un importe.|Instalación, versión, procedencia por propiedad, entradas, evidencia y lagunas.|
|Vibe Studio|Crear o modificar campos, modelos, vistas, informes, métodos y automatizaciones mediante una propuesta revisable.|Diferencia entre versiones, punto de extensión nativo, conflictos y pruebas de aceptación.|
|Agent Live|Supervisar agentes, autorizar operaciones concretas y solicitar su interrupción.|Identidad, permisos, llamadas internas, estado de la transacción y efectos que ya no pueden detenerse.|
|Impact Engine|Comparar escenarios y consecuencias potenciales para ventas, compras, inventario, facturación y comunicaciones.|Alcance de la predicción, incertidumbre, efectos externos y divergencias con la ejecución.|
|Biblioteca de capacidades|Convertir una necesidad recurrente en un programa parametrizable, versionarlo, componerlo y retirarlo.|Contrato, casos correctos e incorrectos, coste por resultado válido y caducidad de la evidencia.|
|Verificación y recuperación|Aprobar, desplegar, auditar, restaurar o compensar un cambio.|Estado anterior, aprobador, postcondición independiente, acciones irreversibles y responsable.|

## Qué debe distinguir cada explicación

|Perspectiva|Pregunta que debe contestarse|
|---|---|
|Declarado|¿Qué aporta exactamente el código o la personalización?|
|Registrado|¿Qué se incorporó al registro de la base concreta?|
|Efectivo|¿Qué clase, campo o método resulta de la composición?|
|Configurado|¿Qué compañía, datos y reglas rigen este caso?|
|Posible|¿Qué rutas y efectos admite la evidencia bajo condiciones expresas?|
|Observado|¿Qué ocurrió en una ejecución identificable?|
|Confirmado|¿Qué resultado se verificó y en qué frontera transaccional o externa?|
|Autorizado|¿Quién permitió qué acción, para qué ámbito y durante cuánto tiempo?|

Estas perspectivas son independientes. Una autorización no acredita un resultado. Una lectura privilegiada no autoriza a divulgar sus entradas. Una aprobación de una versión no cubre automáticamente otra.

## Condiciones para el éxito empresarial

Antes de actuar se deben definir los invariantes con la persona responsable. Son candidatos el equilibrio de asientos, la separación entre compañías, la conciliación de movimientos y existencias, el redondeo fiscal de ventas, la integridad de relaciones y la ausencia de duplicados en automatizaciones. Cada uno necesita un caso válido, un contraejemplo y un criterio de aceptación independiente del método que se evalúa.

Si faltan identidad, alcance, evidencia de permisos o una condición crítica verificable, el producto debería abstenerse de ejecutar, explicar la incertidumbre y proponer cómo resolverla. Para efectos externos debe distinguir entre cancelar, revertir en base y compensar fuera de ella.

## Decisiones pendientes

Grafo, ontología, representación intermedia, almacenamiento temporal y compilador son alternativas por justificar. El criterio de elección será su capacidad para reconstruir, predecir y verificar casos delimitados con costes y errores medidos. Las experiencias anteriores de compilación y reutilización incluyen resultados negativos. Véase [registro](KNOWLEDGE_REGISTER.md).

## Atribución de efectos · requisitos candidatos de [INV-01.01.06.05.03.02](INV-01.01.06.05.03.02/Informe.md)

- **REQ-CAU-01** · Diferenciar la operación que origina un cambio, la que dispara un cálculo y la que envía una escritura acumulada. Como prueba de aceptación, dado un segundo pedido con trabajo previo, la vista de agente debe separar ambas operaciones aunque compartan sentencia.
- **REQ-CAU-02** · Mostrar por separado la fila afectada y el valor posteriormente verificado. Si falta el identificador de cabecera, debe aparecer como desconocido. Una lectura de la línea no debe acreditar los importes de cabecera.
- **REQ-CAU-03** · Mantener la incertidumbre cuando existan rutas alternativas. La explicación debe indicar el control y la evidencia que faltan para discriminar entre ellas.

Estos identificadores permanecen independientes de R-001 a R-122 hasta reconciliar el historial. No acreditan capacidades entregadas.

## EXP-5302 · Validación del 12 de diciembre de 2026

[Informe experimental](INV-01.01.06.05.03.02/Validacion/Informe.md) · [Matriz de resultados](INV-01.01.06.05.03.02/Validacion/Matriz.md) · [Evidencias](INV-01.01.06.05.03.02/Validacion/Inventario.md)

REQ-CAU-01 debe admitir varios orígenes en una misma escritura por lotes (10) y diferentes escrituras para un efecto equivalente (04/12). REQ-CAU-02 debe separar el valor interior del confirmado por fila y sesión (04/05/15). REQ-CAU-03 debe conservar las alternativas discriminadas y las limitaciones de la réplica (13/14 y F). Son requisitos candidatos, sin implementación.

## INV-01.01.06.05.04.01 · Funciones inversas · 12 de diciembre de 2026

[Informe estático](INV-01.01.06.05.04.01/Informe.md) · [Inventario](INV-01.01.06.05.04.01/Inventario.md)

**REQ-INV-01 · Explicar la vinculación.** Identificar por separado qué declaración aporta la referencia de inverse, cómo queda configurado el campo y qué implementación se seleccionaría. Mostrar la incertidumbre si falta el registro efectivo.

**REQ-INV-02 · Explicar una edición.** Distinguir valores introducidos y convertidos, cálculo, inversa, onchange, restricciones, autorizaciones y condiciones de vista. Mostrar qué campos pueden cambiar, en qué ramas y con qué pérdida posible de información. Una predicción estática debe seguir diferenciada del efecto observado. Son requisitos candidatos, sin implementación.

## INV-01.01.06.05.04.02 · Ciclo de las inversas · 12 de diciembre de 2026

[Informe](INV-01.01.06.05.04.02/Informe.md) · [Diagrama](INV-01.01.06.05.04.02/Diagrama.md) · [Matriz](INV-01.01.06.05.04.02/Matriz.md) · [Protocolo](INV-01.01.06.05.04.02/Protocolo.md) · [Inventario](INV-01.01.06.05.04.02/Inventario.md)

**REQ-INV-03 · Explicar la ruta de escritura.** Distinguir la petición original de los valores preparados por el ORM. Conservar por campo y registro la protección, el valor asignado, el valor visto por cada restricción y si hubo otra llamada de modelo. Separar un dato confirmado de otro calculado posteriormente a partir de él. Requisito candidato basado en K28–30, sin implementación.

## INV-01.01.06.05.04.03 · Validación de anticipos · 12 de diciembre de 2026

[Informe](INV-01.01.06.05.04.03/Informe.md) · [Matriz](INV-01.01.06.05.04.03/Matriz.md) · [Inventario](INV-01.01.06.05.04.03/Inventario.md)

**REQ-INV-04 · Acreditar qué valor se comprobó.** Vincular cada lectura de restricción a campo, registro, usuario efectivo y orden. Indicar si hay una asignación posterior y si se verificó el invariante independientemente. Cuando el importe pedido difiere del reconstruido, mostrar ambos y la regla que los separa. Evidencia local K31–34. Requisito candidato, sin implementación.

## INV-01.01.06.05.05.01 · Métodos personalizados de búsqueda · 12 de diciembre de 2026

[Informe](INV-01.01.06.05.05.01/Informe.md) · [Diagrama](INV-01.01.06.05.05.01/Diagrama.md) · [Inventario](INV-01.01.06.05.05.01/Inventario.md) · [Preguntas](INV-01.01.06.05.05.01/Preguntas.md)

**REQ-SRCH-01 · Decidir si una condición puede ser una búsqueda.** Resolver, por campo y sobre la MRO real, `store`, `compute_sql`, `search` efectivo y `related`. Explicar el rechazo cuando no haya representación SQL (K35). **REQ-SRCH-02 · Explicar la traducción** condición → normalización → método → dominio. **REQ-SRCH-03 · Abstenerse** cuando no exista evidencia de equivalencia entre búsqueda y valor calculado (K37–39), y cuando el método ignore valores, falte `compute` o no haya dependencias. Requisitos candidatos, sin implementación ni esquema de grafo.

## INV-01.01.06.05.05.02 · Ejecución y equivalencia de la búsqueda · 12 de diciembre de 2026

[Informe](INV-01.01.06.05.05.02/Informe.md) · [Diagrama](INV-01.01.06.05.05.02/Diagrama.md) · [Matriz](INV-01.01.06.05.05.02/Matriz.md) · [Protocolo](INV-01.01.06.05.05.02/Protocolo.md) · [Inventario](INV-01.01.06.05.05.02/Inventario.md) · [Preguntas](INV-01.01.06.05.05.02/Preguntas.md)

**REQ-SRCH-04 · Describir capacidades operativas de un campo.** Para cada campo: capacidad de leer, buscar, escribir y persistir, con operadores *aceptados por el método*, *recibidos tras normalizar* y *resueltos por compatibilidad* (K40, K43), y con su evidencia. **REQ-SRCH-05 · Registrar equivalencia como evidencia, no como supuesto:** por campo, universo, operador, contexto y momento; estados *demostrada*, *refutada* o *sin evidencia* (K41–42). **REQ-SRCH-06 · Seleccionar estrategia de resolución** (búsqueda nativa, dominio reformulado, cálculo y filtrado, extensión, aclaración o abstención) con sus precondiciones, y abstenerse cuando falten dependencias, contexto o evidencia (K44). Requisitos candidatos, sin implementación ni esquema de grafo.

## INV-01.01.06.05.05.03 · Validación experimental de búsqueda · 12 de diciembre de 2026

[Informe](INV-01.01.06.05.05.03/Informe.md) · [Protocolo (depurado)](INV-01.01.06.05.05.03/Protocolo_depurado.md) · [Matriz](INV-01.01.06.05.05.03/Matriz.md) · [Inventario](INV-01.01.06.05.05.03/Inventario.md)

**REQ-SRCH-07 · Validez temporal de la evidencia.** Toda equivalencia o propiedad verificada debe guardar fecha, zona, contexto, si la caché estaba fría y la transacción, y marcar su caducidad: se demostró que una lectura correcta deja de serlo sin cambio de datos, código ni configuración (K48). **REQ-SRCH-08 · Universo autorizado explícito.** Una resolución por lectura o filtrado en memoria debe partir de un universo obtenido con `search` o `_filtered_access`, no del acceso por atributo (K52, restringido). **REQ-SRCH-06 · ampliado:** seleccionar la ruta (`search`, `filtered_domain`, lectura) registrando su caché y su cobertura; no derivar el complemento de una búsqueda a partir de su afirmación (K49). Requisitos candidatos, sin implementación ni esquema de grafo.

## INV-01.01.06.05.05.04 · Requisitos candidatos de seguridad · 12 de diciembre de 2026

|ID|Requisito candidato|
|---|---|
|REQ-SEC-01|Separación entre conocimiento y autoridad: que un registro exista en el grafo no autoriza a conocer su contenido.|
|REQ-SEC-02|Proyecciones del grafo según la identidad efectiva: toda consulta se resuelve para un usuario y un contexto concretos.|
|REQ-SEC-03|Aislamiento y vigencia de las cachés (campos, acceso, resultados, programas compilados) por identidad, contexto y momento; invalidación ante cambios (K48).|
|REQ-SEC-04|Verificación de autorización de los resultados antes de entregarlos, con universo autorizado explícito (REQ-SRCH-08).|
|REQ-SEC-05|Prevención de divulgación indirecta: agregaciones, recuentos, relaciones, trazas de agentes y evidencias no deben permitir inferir datos no autorizados.|
|REQ-SEC-06|Reevaluación ante cambios de permisos, grupos, reglas o compañías.|
|REQ-SEC-07|Abstención ante operaciones cuya seguridad no pueda justificarse con evidencia.|

Son requisitos candidatos derivados de la investigación (K48, K52, Q-S15), no mecanismos de seguridad implementados ni validados. No diseñan el motor de autorización.

## INV-01.01.06.06.01 · Requisitos candidatos de campos `related` · 12 de diciembre de 2026

[Informe](INV-01.01.06.06.01/Informe.md) · [Inventario](INV-01.01.06.06.01/Inventario.md) · [Preguntas](INV-01.01.06.06.01/Preguntas.md)

**REQ-REL-01** representar un `related` como cadena de eslabones con su destino y los mecanismos sintetizados y la condición de cada uno; **REQ-REL-02** distinguir propiedades heredadas del destino de las declaradas; **REQ-REL-03** registrar dependencias, disparadores y eslabones no buscables; **REQ-REL-04** tratar el camino como cadena de autorizaciones separables, no asumir acceso a cada eslabón. Son requisitos candidatos derivados de lectura estática, sin esquema de grafo definido.

## INV-01.01.06.06.02 · Información para representar `related` · 12 de diciembre de 2026

[Informe](INV-01.01.06.06.02/Informe.md) · [Diagrama](INV-01.01.06.06.02/Diagrama.md) · [Matriz](INV-01.01.06.06.02/Matriz.md) · [Protocolo propuesto](INV-01.01.06.06.02/Protocolo_propuesto.md) · [Inventario](INV-01.01.06.06.02/Inventario.md)

**REQ-REL-01..04 ampliados.** Para explicar procedencia, destinos de modificación, impactos e inconsistencias: cadena de eslabones con tipo y cardinalidad; mecanismos sintetizados y su condición; dependencias por prefijo, explícitas o generadas; ventana de divergencia (caché, recálculo, copia almacenada); y, separadas, identidad del lector, `groups` del campo, `compute_sudo`, reglas de registro de cada eslabón y permisos de escritura del destino. Requisitos candidatos; sin esquema de grafo.

**REQ-REL-05..06 (E-REL-1).** REQ-REL-05: para un `related` almacenado, mostrar el estado de la copia (pendiente de recálculo, desactualizada si se modificó fuera del ORM) además de la procedencia. REQ-REL-06: distinguir los atributos que expone `fields_get` de los internos del registro (`compute`, `inverse`, `search`, `compute_sql`, `precompute`). Fuente: [Informe](INV-01.01.06.06.03/Informe.md).

**REQ-CONS-01 (candidato, E-REL-1/06.07.01).** Detectar divergencias entre cuatro estados de un valor: de origen, derivado esperado, efectivo observado y persistido («Enterprise Consistency Engine»). No se implementa; condición previa: distinguir mecanismo de almacenamiento (columna / ninguno / tabla). **REQ-REL-07.** Representar una relación con modelo y campo de origen, clase, comodelo (fijo o por valor), almacenamiento, inverso, cardinalidad y representación de lo vacío, política de borrado, parámetros declarados frente a efectivos y evidencia ([Informe](INV-01.01.06.07.01/Informe.md) §3).

**REQ-REL-08.** Un Many2one se describe con: vacío permitido (`required` declarado y `NOT NULL` real), `ondelete` declarado y efectivo, existencia real de FK, `delegate`, `bypass_search_access`, `check_company`, índices, inversos con su dominio. Fuente: [Informe](INV-01.01.06.07.02/Informe.md) §9.

**REQ-REL-09.** Una arista One2many se describe con: campo e inverso, almacenamiento (columna del inverso / ninguno), conjunto persistido, dominio y contexto efectivos, acceso (`bypass_search_access`), regla de enlace por dominio, origen (almacenada/calculada/related) y evidencia; no es un Many2one invertido. Fuente: [Informe](INV-01.01.06.07.03/Informe.md) §9.

**REQ-REL-10..14 (candidatos, 06.07.04).** Cuatro niveles de identidad de un Many2many (campo, tabla, dirección, conexión física); detección de hermanos, inversos y unidireccionales; marcado de colecciones derivadas sin almacenamiento; registro de dependencias físicas ocultas (SQL directo, personalizaciones `x_`); P/D/V para el caso ordinario. Ver [Requisitos candidatos](INV-01.01.06.07.04/Requisitos_candidatos.md).

**REQ-REL-15..20 (candidatos, 06.07.05).** Compilar ediciones a listas de comandos con tipo, `ondelete` y estado del origen; etiquetar desvincular/eliminar/mover/sustituir; marcar irreversibles; orden significativo; precondiciones y abstención; dependencias físicas en el análisis de impacto (REQ-REL-20 amplía REQ-REL-13; no es un requisito distinto). Ver [Requisitos candidatos](INV-01.01.06.07.05/Requisitos_candidatos.md).

**REQ-REL-21..26 (candidatos, 06.07.06).** Tres canales de eliminación; acción física de FK con estado de evidencia; clausura transitiva de cascadas; validación durante la operación frente a estado resultante; ruta de propagación; cobertura del conocimiento y abstención. Ver [Requisitos candidatos](INV-01.01.06.07.06/Requisitos_candidatos.md). REQ-REL-20 amplía REQ-REL-13.

**REQ-REL-27..31 (candidatos, 06.07.07).** Seis niveles de efecto al observar agentes; PK y orientación de tablas Many2many; operaciones dependientes del orden; no capturar excepciones antes de confirmar; visibilidad transaccional. Ver [Requisitos candidatos](INV-01.01.06.07.07/Requisitos_candidatos.md).

## INV-01.01.06.07.08 · Consolidación de requisitos

[Matriz consolidada](INV-01.01.06.07.08/Matriz_requisitos.md) agrupa REQ-REL-01..32 por finalidad con referencias cruzadas. **REQ-REL-32 (candidato):** siete estados de una operación; una excepción capturada no prueba reversión (amplía REQ-REL-27 y REQ-REL-30).

## INV-01.01.07.01 · Requisitos topológicos candidatos

REQ-TOP-01..05 ([Requisitos candidatos](INV-01.01.07.01/Requisitos_candidatos.md)): distinguir delegados, abstractos y tablas compartidas; grafo de impacto con tipo de arista; atribución desde el registro; cierre de cascada; cifras con instalación y fuente.

## INV-01.01.08.01 · Requisitos físicos candidatos

REQ-FIS-01..06 ([Requisitos candidatos](INV-01.01.08.01/Requisitos_candidatos.md)): identidades lógica y física independientes; identidad completa de FK; sin OID; reconciliación de tres fuentes en cuatro clases; declarado ≠ existente; extracción solo del catálogo.

## INV-01.01.08.02 · Requisitos físicos candidatos (ampliación)

REQ-FIS-07..11 ([Requisitos candidatos](INV-01.01.08.02/Requisitos_candidatos.md)): capas de identidad física, clasificación de diferencias, comparación de cuatro niveles, normalización de identificadores efímeros, no asumir `id` con secuencia ni Many2many sobre tablas puras.

## INV-01.01.09.01 · Requisitos de observación candidatos

REQ-OBS-01..09 ([Requisitos](INV-01.01.09.01/Requisitos_candidatos.md)): contrato de observación, separación de etapas, estados de ausencia, conservación de contradicciones, exclusión de identificadores efímeros, marca de artefactos, alcance explícito, solo lectura efectiva, informe de cobertura.

## INV-00.04 · Requisitos propuestos por la auditoría

REQ-AUD-01..06 ([Catálogo](INV-00.04/Catalogo_requisitos.md)): consistencia temporal de capturas, revisión como tupla, comparación de definiciones efectivas, verificaciones con tipo y estado «no comprobado», propiedad efectiva frente a declarada, extensibilidad hacia vistas, automatizaciones y agentes. Clasificación provisional de los 80 REQ por familia: 28 obligatorios v0.1, 35 de extensibilidad, 9 posteriores, 8 pendientes de validación.

## INV-01.01.10.01 · Formalización del problema de representación · 13 de diciembre de 2026

[Informe](INV-01.01.10.01/Informe.md)

Sin nuevos requisitos. Se añaden **criterios de aceptación candidatos** para v0.1 derivados de las 15 pruebas V del benchmark rev.2 y de las [propiedades exigibles](INV-01.01.10.01/Propiedades_exigibles.md); no alteran el catálogo de 80 REQ.

## INV-01.01.10.02 · Axiomatización y análisis comparativo · 13 de diciembre de 2026

[Informe](INV-01.01.10.02/Informe.md) · [Bibliografía](INV-01.01.10.02/Revision_bibliografica.md) · [Correcciones](INV-01.01.10.02/Correcciones_formalizacion.md) · [Axiomatización](INV-01.01.10.02/Axiomatizacion_minima.md) · [Propiedades](INV-01.01.10.02/Propiedades_contraejemplos.md) · [Expresividad](INV-01.01.10.02/Matriz_expresividad.md) · [Complejidad](INV-01.01.10.02/Analisis_complejidad.md) · [Arquitecturas](INV-01.01.10.02/Arquitecturas_candidatas.md) · [Protocolo 10.03](INV-01.01.10.02/Protocolo_prototipado_10_03.md)

Sin requisitos nuevos. Se precisan criterios para v0.1: estado persistente = conjunto de observaciones inmutables; derivaciones y reconciliaciones como vistas recalculables; continuidad entre revisiones registrada como hipótesis.

## INV-01.01.10.03 · Prototipos comparables de representación · 13 de diciembre de 2026

[Informe](INV-01.01.10.03/Informe.md) · [Addendum 10.02](INV-01.01.10.03/Addendum_10_02.md) · [Contrato común](INV-01.01.10.03/Contrato_comun.md) · [Candidatas](INV-01.01.10.03/Especificacion_candidatas.md) · [Resultados](INV-01.01.10.03/Resultados_desarrollo.md) · [Estructuras](INV-01.01.10.03/Inventario_estructuras.md) · [Protocolo 10.04](INV-01.01.10.03/Protocolo_10_04_propuesto.md)

Sin requisitos nuevos. Criterios candidatos para v0.1 reforzados por el piloto: estado persistente = observaciones inmutables con soportes; reconstrucción exacta del inventario; serialización canónica estable; abstención explícita; comparabilidad por revisión; incorporación de un tipo nuevo sin tocar el almacén.

## INV-01.01.10.03.01 · Revisión técnica v3 y preparación de la evaluación formal · 13 de diciembre de 2026

[Informe](INV-01.01.10.03.01/Informe.md) · [Defectos](INV-01.01.10.03.01/Registro_defectos.md) · [Especificación v3](INV-01.01.10.03.01/Especificacion_v3.md) · [Resultados](INV-01.01.10.03.01/Resultados_desarrollo_v3.md) · [Oráculo](INV-01.01.10.03.01/Defectos_del_oraculo.md) · [Protocolo 10.04 v2](INV-01.01.10.03.01/Protocolo_formal_v2_10_04.md) · [Diferencias](INV-01.01.10.03.01/Informe_diferencias_v1_v2_v3.md)

Criterios candidatos reforzados (sin requisitos nuevos): identidad = (instalación, esquema, nombre); observaciones negativas explícitas distintas de la incompatibilidad de valores; comparabilidad por revisión y cobertura; toda correspondencia derivada con regla, premisas y versión; operaciones no soportadas = abstención o `NoSoportado`, nunca vacío.

Tras 10.04 A: identidad siempre cualificada por instalación (`tipo:clave` + U+001F + instalación), ámbito explícito o abstención, y verificación de evidencia separada de la latencia son criterios candidatos adicionales (sin requisitos nuevos). Sin arquitectura seleccionada; ver [Informe 10.04 A](INV-01.01.10.04/Informe_evaluacion_funcional_publica.md).

**Tras 10.05:** la decisión de representación queda tomada para Core v0.1 (ver [ADR-0001](INV-01.01.10.05/ADR_0001_Arquitectura.md)): almacén relacional canónico append-only, relaciones n-arias con roles, proyección de multigrafo reconstruible y ocho estados de respuesta explícitos. No se ha implementado ni validado de forma independiente; las capacidades del producto de arriba siguen siendo objetivos.

**Tras el Incremento 1 (10.06):** el almacén relacional canónico append-only, la identidad estructurada y la ingesta determinista están implementados en un repositorio de producto **local, privado y sin licencia**, y verificados con datos públicos (ver [informe de cierre](INV-01.01.10.06/Informe_cierre_Incremento1.md)). Siguen sin implementar los ocho estados de respuesta, el soporte Belnap y las proyecciones (Incremento 2). Las capacidades del producto de arriba siguen siendo objetivos; no hay despliegue empresarial ni licencia concedida.
