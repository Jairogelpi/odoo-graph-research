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
