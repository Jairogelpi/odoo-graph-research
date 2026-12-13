# Preguntas abiertas y pruebas propuestas

[Producto](PRODUCT.md) · [Mapa](RESEARCH_MAP.md) · [Conocimiento](KNOWLEDGE_REGISTER.md) · [Cobertura](COVERAGE_MATRIX.md) · [Preguntas](OPEN_QUESTIONS.md) · [Auditoría](INV-00.03/Informe.md)

Las pruebas de esta lista son propuestas. No hay autorización implícita para ejecutarlas. K remite al registro. Una dependencia de otra pregunta indica qué debe resolverse para interpretar el resultado.

## Prioridad de decisión

1. **Q01** limita qué puede atribuirse a una lectura o agente. La evidencia actual llega a la transacción y solo a parte de las causas.
2. **Q04, Q08 y Q11** limitan respectivamente la corrección empresarial, la autoridad y la recuperación. Ninguna sustituye a las otras.
3. **Q03** conserva el hilo del ORM. La ruta de inversas y búsquedas sigue pendiente. **Q06 y Q09** condicionan decisiones de representación y compilación.

|ID y objetivo|Depende de|Pregunta|Prueba discriminante propuesta|Criterio para avanzar|
|---|---|---|---|---|
|Q01 · Explicar efectos adicionales de una lectura|K13–15|¿Qué provocó los UPDATE F.41 y F.47?|Comparar precarga sola, cambio sin lectura y cambio con lectura. Mantener el cierre equivalente. Capturar entradas, invalidaciones, grupos y sentencias.|Identificar qué efectos se repiten en controles y qué tramo queda sin atribución.|
|Q02 · Modificar extensiones nativas|K04–06, K09|¿Qué cambia cuando dos módulos actúan sobre la misma propiedad o método?|Comparar base, cada extensión aislada y ambas en una copia. Contrastar MRO y llamadas, incluido retorno anticipado.|Predecir valores, orden y omisiones antes de cargar cada variante.|
|Q03 · Delimitar el cálculo|K12–15|¿Cómo afectan inversas, búsqueda, lotes y campos no almacenados?|Estudiar primero la ruta de inversa y búsqueda. Diseñar pares con distinto almacenamiento y dos líneas.|Distinguir rama alcanzada, valores, hermanos y persistencia sin extrapolar del subtotal.|
|Q04 · Validar intención económica|K15|¿Qué invariantes de ventas se conservan con impuestos, devoluciones y monedas?|Acordar con negocio ejemplos y contraejemplos con redondeos y descuentos. Usar un cálculo independiente.|Detectar toda infracción del conjunto definido, incluidos errores de un céntimo relevantes para esa regla.|
|Q05 · Seguir un proceso de extremo a extremo|K06, K15|¿Dónde se propagan efectos de confirmar un pedido y qué corta un ciclo?|Comparar servicio y producto almacenable. Introducir reintentos y automatizaciones encadenadas en aislamiento, con límite de pasos y destinos simulados.|Conciliar pedidos, movimientos, facturas, mensajes y duplicados previstos.|
|Q06 · Elegir una representación|K09–11, K14, K17|¿Qué información permite reconstruir y predecir sin perder historia?|Comparar representaciones alternativas sobre las mismas consultas y cambios reservados.|Recuperar autoría por propiedad, versiones y estados coexistentes. Medir errores, coste y pérdida de información.|
|Q07 · Predecir impacto|Q01, Q04, Q05|¿Qué efectos se pueden anticipar y dónde abstenerse?|Congelar predicciones por configuración y reservar casos con extensiones desconocidas.|Medir omisiones, falsos avisos y abstenciones separando riesgos críticos.|
|Q08 · Autorizar operaciones|K16, K20|¿Qué ocurre si cambia la compañía o se revoca un permiso en ejecución?|Usar dos empresas, permisos ordinarios y funciones separadas. Cambiar autorización entre propuesta y aplicación.|Bloquear lo revocado y comprobar que la explicación tampoco revela datos ajenos.|
|Q09 · Compilar y reutilizar capacidades|K16–18|¿Es correcto reutilizar una capacidad cuando dos intenciones parecen similares?|Comparar generación directa, catálogo y composición en tareas externas reservadas con oráculo y costes completos.|Superar criterios fijados antes de medir. Conservar errores y coste por resultado válido.|
|Q10 · Editar una vista y automatización|Q02, Q08|¿Cómo interactúan herencia XML, contexto, permisos, Studio y cliente OWL?|Probar una vista heredada y una regla con dos perfiles y conflictos. Comparar resultado visible y operación del servidor.|Aceptar solo la diferencia prevista y verificar restauración en ambos perfiles.|
|Q11 · Simular y recuperar|K14–15, K19|¿Qué sobrevive a un savepoint o a un fallo posterior al commit?|Comparar cambios antes y después del punto y un receptor externo simulado. Inyectar fallos antes y después de confirmar.|Conciliar lo revertido, lo confirmado y lo que necesita compensación.|
|Q12 · Reparar y transferir|K18–19, Q06|¿Cuándo deja de ser válida una capacidad tras una actualización?|Variar versión, compañía, módulos y significado de datos en dos instalaciones. Reservar un cambio incompatible.|Invalidar la revisión afectada y exigir nueva prueba antes de reutilizar.|
|Q13 · Supervisar agentes|K20, Q01, Q08|¿Puede una persona entender y detener una operación a tiempo?|Presentar trazas con espera, actualización pendiente y efecto ya confirmado. Medir interpretación y decisiones humanas.|Distinguir cancelar, revertir y compensar en los casos acordados sin ocultar incertidumbre.|
|Q14 · Evaluar el producto completo|Q04, Q07–13|¿Qué alcance tiene viabilidad técnica, jurídica, económica y empresarial?|Piloto autorizado con datos sintéticos, presupuesto, revisión de privacidad y licencias, carga y pruebas con usuarios.|Documentar límites de coste, latencia, seguridad y comprensión acordados previamente y causas de rechazo.|

## Tensiones documentales

- La revisión inicial daba por pendiente la validación transaccional. K15 ya comprobó seis escenarios. La validación empresarial integrada de Q04 y Q05 sigue abierta.
- K06 vio tres candidatos de action_confirm. No existe en esa prueba una traza de confirmación de pedido. K15 confirmó una transacción manteniendo el pedido en borrador.
- K14 y K15 permiten separar valor y persistencia. La cola vacía precedió al SQL. No puede emplearse como veredicto de éxito.
- La reutilización dentro del catálogo de K16 y los fallos fuera de él en K17–18 se refieren a poblaciones diferentes. Deben conservarse ambos resultados.
- Queda pendiente reconciliar los 122 requisitos candidatos mencionados en el historial con sus textos originales, versiones, duplicados y criterios. El número comunicado no constituye un inventario individual verificado.

## Regla de cierre

Conservar la pregunta si solo existe evidencia parcial. Registrar la respuesta y el alcance en KNOWLEDGE_REGISTER, enlazar el experimento y actualizar la fila de cobertura. Reabrir al cambiar una versión, una dependencia, un permiso relevante o el invariante exigido.

## Q01 · Atribución parcial y pendientes de auditoría

[INV-01.01.06.05.03.02](INV-01.01.06.05.03.02/Informe.md) acota el momento y los campos de los UPDATE. Queda abierta la causa de cada modificación y del momento de envío a PostgreSQL. El [diseño](INV-01.01.06.05.03.02/Diseno.md) distingue la hipótesis del margen agregado de la sincronización general. Q01 alimenta Q07 y Q13. Sus controles de autoridad y reversibilidad se relacionan con Q08 y Q11.

|ID|Prioridad|Pendiente de INV-00.03|Condición de cierre|
|---|---|---|---|
|AUD-01|Crítica|Reconciliar requisitos históricos con PRODUCT.|Trazar cada texto original, duplicado, evolución y decisión. Mantener REQ-CAU separado hasta entonces.|
|AUD-02|Alta|Clasificar GEN-01 y CMP-01.|Identificar si son estudios, mediciones o material auxiliar y registrar evidencia y alcance.|
|AUD-03|Alta|Detectar duplicidades históricas y actuales.|Comparar pregunta, población, versión, método y resultado. Conservar réplicas independientes.|
|AUD-04|Crítica|Acordar invariantes con responsables empresariales.|Identificar responsables y obtener criterio explícito de ventas, fiscalidad, contabilidad, inventario y seguridad. Sin asignaciones supuestas.|
|AUD-05|Crítica|Completar criterios de aceptación por funcionalidad.|Caso positivo, contraejemplo, autoridad y recuperación acordados por función. Depende de AUD-01 y AUD-04.|
|AUD-06|Alta|Completar dependencias entre preguntas.|Revisar Q01–14, distinguir prerrequisitos de relaciones útiles y resolver ciclos o ambigüedades.|
|AUD-07|Alta|Diferenciar mecanismos generales de particularidades de Odoo.|Etiquetar por alcance y documentar evidencia independiente antes de afirmar universalidad.|

**Identificadores estables.** Se mantienen K y Q. Se reservan REQ para requisitos nuevos, EV para evidencia, HIP para hipótesis y EXP para experimentos, con ámbito de estudio y número local. No reciclar identificadores ni cambiarlos al mover un archivo. Queda pendiente su asignación retrospectiva sin colisiones.

## EXP-5302 · Validación del 12 de diciembre de 2026

[Informe experimental](INV-01.01.06.05.03.02/Validacion/Informe.md) · [Matriz de resultados](INV-01.01.06.05.03.02/Validacion/Matriz.md) · [Evidencias](INV-01.01.06.05.03.02/Validacion/Inventario.md)

**Q01 · Resuelta en la réplica y abierta para F.** K23–24 distinguen W, R, sincronización solicitada por la suma y barrido de cabecera. La necesidad de R queda refutada en 06 y 08. Para cerrar la atribución histórica harían falta evidencia original de la pila y claves y valores ausentes de F.47 y F.55. Otra réplica no recupera esos datos. Q07 y Q13 pueden usar el resultado acotado sin asumir generalidad. Se mantienen los pendientes de auditoría.

## INV-01.01.06.05.04.01 · Funciones inversas · 12 de diciembre de 2026

[Informe estático](INV-01.01.06.05.04.01/Informe.md) · [Inventario](INV-01.01.06.05.04.01/Inventario.md)

### Q01 · Cierre local de EXP-5302

Se cierra el experimento dentro de las condiciones de la réplica. La atribución histórica incompleta de F.41 y F.47 permanece delimitada. No se repite el ensayo. Se conservan el [informe](INV-01.01.06.05.03.02/Validacion/Informe.md), el [incidente](INV-01.01.06.05.03.02/Validacion/Errata.md) y el [inventario](INV-01.01.06.05.03.02/Validacion/Inventario.md).

|Límite pendiente|Pregunta que se conserva|
|---|---|
|Reproducibilidad independiente|¿Puede un tercero verificar el protocolo, las capturas y el código, y reproducir los contrastes? La revisión documental no lo certifica.|
|Generalización|¿Qué cambia con otros módulos, instalaciones, tipos de pedido, monedas y cargas iniciales?|
|Seguridad|¿Qué lecturas y efectos se permiten a usuarios ordinarios bajo permisos, reglas de registro y compañía distintos?|
|Concurrencia|¿Qué sucede con escrituras realmente simultáneas? X ordenó los escritores mediante una barrera.|
|Integraciones|¿Qué efectos salen de PostgreSQL y cuáles sobreviven a un rollback?|
|Observabilidad|¿Qué eventos omite el perfil de funciones seleccionadas y cómo altera tiempos o rutas? La igualdad de resultados compartidos no demuestra ausencia de perturbación.|
|Integridad del expediente|¿Cómo conservar capturas parciales y acreditar el orden temporal de forma independiente? Se perdió la salida del cliente de la primera serie por el recuento erróneo. Se preservaron registro y SQL. La segunda serie completa se analizó separadamente. La preparación carece de sello temporal independiente.|

### Q03 · Vinculación comprendida, ejecución abierta

K25–27 cubren la declaración y los puntos de despacho. ¿Qué método alcanza el registro efectivo? ¿Qué recibe write desde el formulario frente a una edición directa? ¿Qué ocurre si llegan importe y porcentaje juntos, el total es cero o la moneda redondea? ¿Qué queda protegido, qué se valida y qué valor sobrevive a una nueva lectura? La ejecución, los lotes y la búsqueda personalizada siguen pendientes.

## INV-01.01.06.05.04.02 · Ciclo de las inversas · 12 de diciembre de 2026

[Informe](INV-01.01.06.05.04.02/Informe.md) · [Diagrama](INV-01.01.06.05.04.02/Diagrama.md) · [Matriz](INV-01.01.06.05.04.02/Matriz.md) · [Protocolo](INV-01.01.06.05.04.02/Protocolo.md) · [Inventario](INV-01.01.06.05.04.02/Inventario.md)

**Q03 · Ciclo reconstruido estáticamente.** Queda por contrastar el método efectivo de sale.order, el T que ve la inversa durante create, si P aparece ya protegido y qué valor recibe cada comprobación. Separar el caso de A solo del envío simultáneo de P y A. Registrar la igualdad en caché, el total cero, el redondeo, la selección de filas de un lote y la lectura derivada después de confirmar. El [protocolo EXP-5402](INV-01.01.06.05.04.02/Protocolo.md) está propuesto, sin ejecutar.

Q02 conserva la extensión efectiva y las inversas compartidas. Q08 conserva la autorización del usuario ordinario y Q10 la petición real de la vista. Las búsquedas personalizadas siguen pendientes. Los límites de Q01 y el cierre local de EXP-5302 permanecen sin cambios.
