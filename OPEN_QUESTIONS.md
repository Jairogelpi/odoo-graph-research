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

## INV-01.01.06.05.04.03 · Validación de anticipos · 12 de diciembre de 2026

[Informe](INV-01.01.06.05.04.03/Informe.md) · [Matriz](INV-01.01.06.05.04.03/Matriz.md) · [Inventario](INV-01.01.06.05.04.03/Inventario.md)

**Q03 · Cierre parcial.** Resueltos localmente el método de A, la preparación de P, el momento de lectura de T, el filtro de igualdad, el lote C05, el redondeo ensayado y la diferencia entre lectura inmediata y reconstrucción con total cero. K31–34 delimitan las respuestas. Se documenta para revisión que una restricción puede haber examinado un valor válido anterior a otra asignación válida. No se observó un estado confirmado fuera de rango.

Siguen sin resolverse W12 y C03 en el ORM, la cobertura de otras capas o configuraciones, las inversas compartidas y sustituidas, la petición efectiva de la vista, el efecto de otros permisos y la reproducción independiente. Q08 solo incorpora la comparación de un comercial autorizado con el usuario 1. No se cierran Q02, Q08 ni Q10 en conjunto. No se inicia el estudio de búsquedas.

## INV-01.01.06.05.05.01 · Búsqueda sobre campos no almacenados · 12 de diciembre de 2026

[Informe](INV-01.01.06.05.05.01/Informe.md) · [Diagrama](INV-01.01.06.05.05.01/Diagrama.md) · [Inventario](INV-01.01.06.05.05.01/Inventario.md) · [Preguntas](INV-01.01.06.05.05.01/Preguntas.md)

**Q15 · Equivalencia entre búsqueda y cálculo** (aporta a Q09). Código estático: no existe garantía general (K37). Abiertas Q-S01 a Q-S10 (nulos, caché sin dependencias, `filtered_domain`, instante, compañías, `prepayment_amount` con `compute_sql`). Hace falta una fase experimental aislada. Hasta entonces, no afirmar que una búsqueda sea equivalente al valor calculado.

**Q03 · Sin cambios.** Parcialmente abierta: W12 y C03 no se ejecutaron en el ORM ([Cierre.md](INV-01.01.06.05.04.03/Cierre.md)).

## INV-01.01.06.05.05.02 · Equivalencia de búsqueda · 12 de diciembre de 2026

[Informe](INV-01.01.06.05.05.02/Informe.md) · [Diagrama](INV-01.01.06.05.05.02/Diagrama.md) · [Matriz](INV-01.01.06.05.05.02/Matriz.md) · [Protocolo](INV-01.01.06.05.05.02/Protocolo.md) · [Inventario](INV-01.01.06.05.05.02/Inventario.md) · [Preguntas](INV-01.01.06.05.05.02/Preguntas.md)

**Q15 · Sin cerrar.** Q-S01 (nulos en la negación) y Q-S02 (`filtered_domain`) permanecen abiertas. Se añaden Q-S03 (caché), Q-S06 (instante y zona), Q-S10 (universo autorizado), Q-S11 (`is_unfulfilled` por compatibilidad), Q-S12 (operadores no booleanos), Q-S13 y Q-S14. Existe un protocolo propuesto (EXP-5502) con 12 hipótesis y criterios de refutación, **sin aprobar ni ejecutar**.

## INV-01.01.06.05.05.03 · Equivalencia de búsqueda · 12 de diciembre de 2026

[Informe](INV-01.01.06.05.05.03/Informe.md) · [Protocolo (depurado)](INV-01.01.06.05.05.03/Protocolo_depurado.md) · [Matriz](INV-01.01.06.05.05.03/Matriz.md) · [Inventario](INV-01.01.06.05.05.03/Inventario.md)

**Cerradas (dentro del alcance experimental):** Q-S01, Q-S02, Q-S03, Q-S11, Q-S12 y Q-S06 (para `is_expired`, con la salvedad de que Pago Pago no discriminó). **Parcial:** Q-S10 (universo autorizado: `search` lo respeta; el acceso por atributo en recordsets mixtos no, K52).

**Q15 · Sigue abierta.** Se demostró coincidencia local para `is_expired` (K45), se refutó la equivalencia lectura/búsqueda para `is_unfulfilled` (K49) y `prepayment_amount` no es buscable (K50). No existe garantía general (K37, K48). Faltan otros modelos, módulos, concurrencia y transacciones largas.

**Abiertas:** Q-S13 (`ir.access`, `compute_sql`, `Domain.custom`), Q-S14 y **Q-S15** (mecanismo de K52: comprobar en instalación estándar limpia y valorar su comunicación responsable al proveedor), **Q-S16** (revisión independiente del código experimental y de los oráculos).

## INV-01.01.06.05.05.04 · Revisión de EXP-5502 · 12 de diciembre de 2026

[Cierre](INV-01.01.06.05.05.04/Cierre.md) · [Revisión](INV-01.01.06.05.05.04/Revision_general.md)

Q15, Q-S10, Q-S13, Q-S14, Q-S15 y Q-S16 se conservan abiertas (Q-S10 parcial). **Q-S15** queda en evaluación confidencial: evidencia preservada, protocolo de reproducción en instalación limpia propuesto y no ejecutado, comunicación preliminar a `security@odoo.com` en borrador, sin enviar. **Q-S16:** revisión independiente realizada; faltan una especificación empresarial no transcrita del código y la validación SQL de S3, S6, S8.

## INV-01.01.06.06.01 · Campos `related` · 12 de diciembre de 2026

[Informe](INV-01.01.06.06.01/Informe.md) · [Inventario](INV-01.01.06.06.01/Inventario.md) · [Preguntas](INV-01.01.06.06.01/Preguntas.md)

Se abren **Q16** (equivalencia búsqueda/lectura en `show_sol_numbers`), **Q17** (invalidación y recálculo al cambiar el destino), **Q18** (condiciones reales de `compute_sql`/`search` en esta instalación), **Q19** (herencia real de propiedades), **Q20** (eslabones x2many y registros nuevos), **Q21** (cambio de definición de un campo intermedio) y **Q22** (modelado del privilegio `compute_sudo`, sin estudiar seguridad). Todas abiertas; la fase es estática.

## INV-01.01.06.06.02 · Resolución y propagación de `related` · 12 de diciembre de 2026

[Informe](INV-01.01.06.06.02/Informe.md) · [Diagrama](INV-01.01.06.06.02/Diagrama.md) · [Matriz](INV-01.01.06.06.02/Matriz.md) · [Protocolo propuesto](INV-01.01.06.06.02/Protocolo_propuesto.md) · [Inventario](INV-01.01.06.06.02/Inventario.md)

Q16, Q18, Q19 y Q20 siguen abiertas. **Q17 y Q21** quedan respondidas solo en lectura de código (K60, K61, K63), sin contraste. **Q22** respondida estáticamente (K62); su evaluación de seguridad queda fuera. Ninguna se cierra. Se mantienen abiertas Q15, Q-S10 (parcial), Q-S13, Q-S14, Q-S15 (confidencial) y Q-S16.

**Estado tras el cierre de 05.04:** Q15, Q-S10 (parcial), Q-S13, Q-S14, Q-S15 (confidencial) y Q-S16 permanecen abiertas; EXP-5502 cerrado dentro de su alcance ([Cierre](INV-01.01.06.05.05.04/Cierre.md)).

## INV-01.01.06.06.03 · E-REL-1 ejecutado · 12 de diciembre de 2026

[Informe](INV-01.01.06.06.03/Informe.md) · [Matriz](INV-01.01.06.06.03/Matriz.md) · [Protocolo](INV-01.01.06.06.03/Protocolo.md) · [Inventario](INV-01.01.06.06.03/Inventario.md)

Q16 y Q17 contrastadas en los dos casos (K65–K68); Q18 y Q19 parcialmente (K69); Q20 y Q21 no evaluadas; Q22 solo caracterizada. Ninguna se cierra. Q-S15 sigue abierta y confidencial.

## INV-01.01.06.07.01 · Naturaleza e identidad de los campos relacionales · 12 de diciembre de 2026

[Informe](INV-01.01.06.07.01/Informe.md) · [Jerarquía](INV-01.01.06.07.01/Jerarquia.md) · [Diagrama](INV-01.01.06.07.01/Diagrama.md) · [Tabla](INV-01.01.06.07.01/Tabla.md) · [Inventario](INV-01.01.06.07.01/Inventario.md) · [Preguntas](INV-01.01.06.07.01/Preguntas.md)

Se abren **Q23–Q30** ([Preguntas](INV-01.01.06.07.01/Preguntas.md)); Q23 viene de E-REL-1 (significado de una escritura exitosa sobre un `related` sin `inverse`, estado resultante no observado). Q16–Q22 mantienen sus estados. Q-S15 sigue abierta y confidencial (se vincula el piloto U1 como observación adicional no confirmatoria; sin ampliar pruebas).

## INV-01.01.06.07.02 · Many2one · 12 de diciembre de 2026

[Informe](INV-01.01.06.07.02/Informe.md) · [Matriz](INV-01.01.06.07.02/Matriz.md) · [Diagrama](INV-01.01.06.07.02/Diagrama.md) · [Inventario](INV-01.01.06.07.02/Inventario.md) · [Preguntas](INV-01.01.06.07.02/Preguntas.md)

Se abren **Q31–Q38** ([Preguntas](INV-01.01.06.07.02/Preguntas.md)). Q23–Q30 y Q16–Q22 mantienen su estado. Q-S15 sigue abierta y confidencial.

## INV-01.01.06.07.03 · One2many · 12 de diciembre de 2026

[Informe](INV-01.01.06.07.03/Informe.md) · [Diagrama](INV-01.01.06.07.03/Diagrama.md) · [Matriz](INV-01.01.06.07.03/Matriz.md) · [Correcciones](INV-01.01.06.07.03/Correcciones.md) · [Inventario](INV-01.01.06.07.03/Inventario.md) · [Preguntas](INV-01.01.06.07.03/Preguntas.md)

Se abren **Q39–Q46**. Q23–Q38 y Q16–Q22 mantienen su estado. Q-S15 sigue abierta y confidencial.

## INV-01.01.06.07.04 · Many2many · 12 de diciembre de 2026

[Informe](INV-01.01.06.07.04/Informe.md) · [Diagrama](INV-01.01.06.07.04/Diagrama.md) · [Matriz](INV-01.01.06.07.04/Matriz.md) · [Inventario](INV-01.01.06.07.04/Inventario.md) · [Preguntas](INV-01.01.06.07.04/Preguntas.md) · [Requisitos candidatos](INV-01.01.06.07.04/Requisitos_candidatos.md) · [Verificación de referencias](INV-01.01.06.07.04/Verificacion_referencias.md)

Se abren **Q47–Q56**. Q16–Q46 mantienen su estado. Q-S15 sigue abierta y confidencial.

## INV-01.01.06.07.05 · Comandos relacionales · 12 de diciembre de 2026

[Informe](INV-01.01.06.07.05/Informe.md) · [Matriz de comandos](INV-01.01.06.07.05/Matriz_comandos.md) · [Matriz de condiciones](INV-01.01.06.07.05/Matriz_condiciones.md) · [Diagramas](INV-01.01.06.07.05/Diagramas.md) · [Inventario](INV-01.01.06.07.05/Inventario.md) · [Preguntas](INV-01.01.06.07.05/Preguntas.md) · [Requisitos candidatos](INV-01.01.06.07.05/Requisitos_candidatos.md) · [Verificación de referencias](INV-01.01.06.07.05/Verificacion_referencias.md)

Se abren **Q57–Q63**. Q16–Q56 mantienen su estado. Q-S15 sigue abierta y confidencial. La hipótesis sobre el orden de carga de módulos queda no respaldada (Q49).

## INV-01.01.06.07.06 · Integridad, eliminación y propagación · 12 de diciembre de 2026

[Informe](INV-01.01.06.07.06/Informe.md) · [Matriz de integridad](INV-01.01.06.07.06/Matriz_integridad.md) · [Matriz de efectos](INV-01.01.06.07.06/Matriz_efectos.md) · [Diagramas](INV-01.01.06.07.06/Diagramas.md) · [Inventario](INV-01.01.06.07.06/Inventario.md) · [Preguntas](INV-01.01.06.07.06/Preguntas.md) · [Requisitos candidatos](INV-01.01.06.07.06/Requisitos_candidatos.md) · [Protocolo propuesto](INV-01.01.06.07.06/Protocolo_propuesto.md) · [Verificación de referencias](INV-01.01.06.07.06/Verificacion_referencias.md)

Se abren **Q64–Q70**. Q23–Q63 mantienen su estado. Q-S15 sigue abierta y confidencial. Q44 queda excluida del protocolo propuesto.

## INV-01.01.06.07.07 · Validación experimental integrada · 12 de diciembre de 2026

[Informe](INV-01.01.06.07.07/Informe.md) · [Protocolo congelado](INV-01.01.06.07.07/Protocolo.md) · [Matriz de hipótesis](INV-01.01.06.07.07/Matriz.md) · [Operaciones y efectos](INV-01.01.06.07.07/Matriz_operaciones.md) · [ORM–PostgreSQL](INV-01.01.06.07.07/Comparacion_ORM_PG.md) · [Cobertura de preguntas](INV-01.01.06.07.07/Cobertura_preguntas.md) · [Inventario](INV-01.01.06.07.07/Inventario.md) · [Preguntas](INV-01.01.06.07.07/Preguntas.md) · [Requisitos candidatos](INV-01.01.06.07.07/Requisitos_candidatos.md)

Se abren **Q71–Q75**. Q23–Q70 mantienen su estado abierto; el estado parcial de cada una consta en la [Cobertura](INV-01.01.06.07.07/Cobertura_preguntas.md). Q-S15 sigue abierta y confidencial; Q44 no se evaluó.

## INV-01.01.06.07.08 · Síntesis formal de campos y relaciones · 12 de diciembre de 2026

[Informe](INV-01.01.06.07.08/Informe.md) · [Modelo de campo](INV-01.01.06.07.08/Modelo_campo.md) · [Modelo de relación](INV-01.01.06.07.08/Modelo_relacion.md) · [Catálogo operacional](INV-01.01.06.07.08/Catalogo_operacional.md) · [Catálogo de propiedades](INV-01.01.06.07.08/Catalogo_propiedades.md) · [Matriz de evidencias](INV-01.01.06.07.08/Matriz_evidencias.md) · [Matriz de requisitos](INV-01.01.06.07.08/Matriz_requisitos.md) · [Contradicciones y límites](INV-01.01.06.07.08/Contradicciones_limitaciones.md) · [Cobertura fase 06](INV-01.01.06.07.08/Cobertura_fase06.md) · [Propuesta fase 07](INV-01.01.06.07.08/Propuesta_fase07.md)

Se abren **Q76–Q78** ([Preguntas](INV-01.01.06.07.08/Preguntas.md)). Q23–Q75 mantienen su estado abierto. Q-S15 sigue abierta y confidencial; Q44 no evaluada.

## INV-01.01.07.01 · Topología global de una instalación · 12 de diciembre de 2026

[Informe](INV-01.01.07.01/Informe.md) · [Protocolo](INV-01.01.07.01/Protocolo.md) · [Resultados](INV-01.01.07.01/Resultados.json) · [Post hoc](INV-01.01.07.01/Posthoc.json) · [Inventario](INV-01.01.07.01/Inventario.md) · [Preguntas](INV-01.01.07.01/Preguntas.md) · [Requisitos candidatos](INV-01.01.07.01/Requisitos_candidatos.md)

Se abren **Q79–Q82**. Q23–Q78 mantienen su estado abierto. Q-S15 sigue abierta y confidencial; Q44 no evaluada.

## INV-01.01.08.01 · Correspondencia lógico–física (Odoo ↔ PostgreSQL) · 13 de diciembre de 2026

[Informe](INV-01.01.08.01/Informe.md) · [Modelo lógico–físico](INV-01.01.08.01/Modelo_logico_fisico.md) · [Matriz de correspondencias](INV-01.01.08.01/Matriz_correspondencias.md) · [Catálogo de excepciones](INV-01.01.08.01/Catalogo_excepciones.md) · [Inventario de fuentes](INV-01.01.08.01/Inventario_fuentes.md) · [Protocolo de extracción propuesto](INV-01.01.08.01/Protocolo_extraccion_propuesto.md) · [Preguntas](INV-01.01.08.01/Preguntas.md) · [Requisitos candidatos](INV-01.01.08.01/Requisitos_candidatos.md)

Se abren **Q83–Q86**. Q82 queda **parcialmente respondida** (K127). Q23–Q81 mantienen su estado. Q-S15 sigue abierta y confidencial; Q44 no evaluada.

## INV-01.01.08.02 · Extracción y reconciliación física de PostgreSQL · 13 de diciembre de 2026

[Informe](INV-01.01.08.02/Informe.md) · [Protocolo](INV-01.01.08.02/Protocolo.md) · [Matriz de predicciones](INV-01.01.08.02/Matriz_predicciones.md) · [Matriz de correspondencias](INV-01.01.08.02/Matriz_correspondencias_fisicas.md) · [Catálogo de discrepancias](INV-01.01.08.02/Catalogo_discrepancias.md) · [Cobertura](INV-01.01.08.02/Cobertura_preguntas.md) · [Cierre fase 08](INV-01.01.08.02/Cierre_fase08.md) · [Propuesta fase 09](INV-01.01.08.02/Propuesta_fase09.md) · [Preguntas](INV-01.01.08.02/Preguntas.md) · [Requisitos candidatos](INV-01.01.08.02/Requisitos_candidatos.md)

Se abren **Q87–Q91**. Q82–Q86 tienen respuesta **local** (ninguna se cierra): ver [Cobertura](INV-01.01.08.02/Cobertura_preguntas.md). Q23–Q81 mantienen su estado. Q-S15 sigue abierta y confidencial; Q44 no evaluada.

## INV-01.01.09.01 · Naturaleza, cobertura y adquisición automática del conocimiento · 13 de diciembre de 2026

[Informe](INV-01.01.09.01/Informe.md) · [Mecanismos](INV-01.01.09.01/Inventario_mecanismos.md) · [Matriz de observabilidad](INV-01.01.09.01/Matriz_observabilidad.md) · [Cobertura por modalidad](INV-01.01.09.01/Matriz_cobertura_instalacion.md) · [Contrato](INV-01.01.09.01/Contrato_observacion.md) · [Arquitectura](INV-01.01.09.01/Arquitectura_adquisicion.md) · [Protocolo de validación](INV-01.01.09.01/Protocolo_validacion.md) · [Propuesta de cierre](INV-01.01.09.01/Propuesta_cierre_fase09.md) · [Preguntas](INV-01.01.09.01/Preguntas.md) · [Requisitos](INV-01.01.09.01/Requisitos_candidatos.md)

Se abren **Q92–Q97** ([Preguntas](INV-01.01.09.01/Preguntas.md)). Q23–Q91 sin cambio de estado; Q-S15 abierta y confidencial; Q44 no evaluada. X15–X18 (Q87–Q89) permanecen abiertas sin retrasar la fase 09.

## INV-00.04 · Auditoría de suficiencia científica, reproducibilidad y preparación · 13 de diciembre de 2026

[Informe](INV-00.04/Informe.md) · [Hallazgos](INV-00.04/Registro_hallazgos.md) · [Reproducibilidad](INV-00.04/Matriz_reproducibilidad.md) · [Verificadores](INV-00.04/Revision_verificadores.md) · [Analizador](INV-00.04/Evaluacion_analizador.md) · [Extractores](INV-00.04/Matriz_extractores.md) · [Antecedentes](INV-00.04/Reconciliacion_historica.md) · [Requisitos](INV-00.04/Catalogo_requisitos.md) · [Benchmark](INV-00.04/Benchmark_representacion.md) · [Bloqueos](INV-00.04/Matriz_bloqueos.md) · [Decisión](INV-00.04/Decision_GO_NOGO.md)

Se abren **Q98–Q101**: Q98 ¿qué modos de consistencia temporal de captura basta garantizar en v0.1?; Q99 ¿qué tupla define la revisión de una instalación?; Q100 ¿dónde están las fuentes originales de los 122 requisitos históricos?; Q101 ¿qué licencia y qué política de citas de código Enterprise adopta el proyecto (decisión del titular)? Q23–Q97 mantienen su estado. AUD-01…AUD-07 siguen abiertas ([Bloqueos](INV-00.04/Matriz_bloqueos.md)). Q-S15 abierta y confidencial; Q44 no evaluada.

## INV-00.04.01 · Cierre de la auditoría y preparación de la fase 10 · 13 de diciembre de 2026

[Informe](INV-00.04.01/Informe.md) · [Reproducción remota](INV-00.04.01/Reproduccion_remoto.md) · [Benchmark rev.2](INV-00.04.01/Benchmark_representacion_rev2.md) · [Cambios](INV-00.04.01/Registro_cambios_benchmark.md) · [Criterios](INV-00.04.01/Criterios_evaluacion.md) · [Requisitos históricos](INV-00.04.01/Requisitos_historicos_estado.md) · [Licencia](INV-00.04.01/Revision_licencia.md) · [Bloqueos](INV-00.04.01/Matriz_bloqueos_rev2.md) · [Decisión](INV-00.04.01/Decision_GO_NOGO_rev2.md)

Sin preguntas nuevas. Q100 (fuente de los 122 requisitos) queda **sin fuente conocida**; Q101 (licencia) provisional. Obligaciones del titular sin ejecutar: copia cifrada y prueba de aislamiento ([procedimiento](INV-00.04.01/Procedimiento_pendientes_titular.md)). Q-S15 abierta y confidencial; Q44 no evaluada.

## INV-01.01.10.01 · Formalización del problema de representación · 13 de diciembre de 2026

[Informe](INV-01.01.10.01/Informe.md)

|ID|Pregunta|
|---|---|
|Q102|¿Es suficiente la clave local para la continuidad de identidad entre revisiones?|
|Q103|¿Qué formas de condición (módulos, contexto, revisión) requieren cálculo propio y cuáles basta tratar como alcance?|
|Q104|¿Qué consultas de inferencia y de impacto son estructurales y cuáles requieren validez de premisas?|

Abiertas: copia cifrada, aislamiento efectivo y licencia (titular). Q-S15 abierta y confidencial; Q44 no evaluada.

## INV-01.01.10.02 · Axiomatización y análisis comparativo · 13 de diciembre de 2026

[Informe](INV-01.01.10.02/Informe.md) · [Bibliografía](INV-01.01.10.02/Revision_bibliografica.md) · [Correcciones](INV-01.01.10.02/Correcciones_formalizacion.md) · [Axiomatización](INV-01.01.10.02/Axiomatizacion_minima.md) · [Propiedades](INV-01.01.10.02/Propiedades_contraejemplos.md) · [Expresividad](INV-01.01.10.02/Matriz_expresividad.md) · [Complejidad](INV-01.01.10.02/Analisis_complejidad.md) · [Arquitecturas](INV-01.01.10.02/Arquitecturas_candidatas.md) · [Protocolo 10.03](INV-01.01.10.02/Protocolo_prototipado_10_03.md)

|ID|Pregunta|
|---|---|
|Q105|¿Basta la lógica de cuatro valores más cobertura para v0.1 (H1), o hace falta distinguir fuentes con fiabilidad distinta?|
|Q106|¿Requiere v0.1 recursión (Datalog) o basta con cierre acotado (H2)?|
|Q107|¿Qué tamaño alcanzan las anotaciones de procedencia en derivaciones recursivas (medición en 10.03)?|
|Q108|¿Son suficientes las cinco máquinas de estados de operación (H-op)?|

Q102–Q104 (10.01) se refinan: Q102 → H-ctn (continuidad como hipótesis), Q103 y Q104 siguen abiertas. Pendientes del titular: copia cifrada, aislamiento y licencia. Q-S15 abierta y confidencial; Q44 no evaluada.

## INV-01.01.10.03 · Prototipos comparables de representación · 13 de diciembre de 2026

[Informe](INV-01.01.10.03/Informe.md) · [Addendum 10.02](INV-01.01.10.03/Addendum_10_02.md) · [Contrato común](INV-01.01.10.03/Contrato_comun.md) · [Candidatas](INV-01.01.10.03/Especificacion_candidatas.md) · [Resultados](INV-01.01.10.03/Resultados_desarrollo.md) · [Estructuras](INV-01.01.10.03/Inventario_estructuras.md) · [Protocolo 10.04](INV-01.01.10.03/Protocolo_10_04_propuesto.md)

|ID|Pregunta|
|---|---|
|Q109|¿Cambia el panorama con una A1 relacional clásica (tablas tipadas, claves y restricciones declarativas) en lugar de EAV para las propiedades?|
|Q110|¿Aparecen diferencias de escalado con volúmenes mayores o con datos de otra instalación (el reservado es sintético)?|
|Q111|¿Cómo se enlazan las columnas de tablas de relación con los campos Many2many sin reglas implícitas (648 columnas sin correspondencia)?|
|Q112|¿Debe el contrato admitir observaciones negativas explícitas (polaridad) además de la ausencia por cobertura?|

Q105–Q108 (10.02) siguen abiertas. Pendientes del titular: copia cifrada, aislamiento, licencia y verificación del hash del conjunto reservado. Q-S15 abierta y confidencial; Q44 no evaluada.

## INV-01.01.10.03.01 · Revisión técnica v3 y preparación de la evaluación formal · 13 de diciembre de 2026

[Informe](INV-01.01.10.03.01/Informe.md) · [Defectos](INV-01.01.10.03.01/Registro_defectos.md) · [Especificación v3](INV-01.01.10.03.01/Especificacion_v3.md) · [Resultados](INV-01.01.10.03.01/Resultados_desarrollo_v3.md) · [Oráculo](INV-01.01.10.03.01/Defectos_del_oraculo.md) · [Protocolo 10.04 v2](INV-01.01.10.03.01/Protocolo_formal_v2_10_04.md) · [Diferencias](INV-01.01.10.03.01/Informe_diferencias_v1_v2_v3.md)

|ID|Pregunta|
|---|---|
|Q113|¿Contiene el oráculo B09 todas las columnas sin campo? La captura deja 12 frente a 7 enumeradas (O2).|
|Q114|¿Debe el oráculo B06a guardar la lista de 48 y el motivo de cada campo? Sin ello no se detectan permutaciones de motivos (O1).|
|Q115|¿Cómo se modela la ventana temporal en la comparabilidad (hoy solo revisión e instalación)?|
|Q116|¿Qué esquema tienen las filas de metadatos de restricción (hoy se asume `public`)?|
|Q117|¿Qué produce la deriva por bloques de los tiempos (frecuencia/energía/carga ajena)? Repetir las mediciones de tiempo en un equipo controlado antes de concluir nada sobre latencia o construcción.|
|Q118|¿Se mantiene la equivalencia observada entre candidatas ante el conjunto reservado (bloque B, evaluador independiente)? Sin abrir; pendiente de autorización.|
|Q119|¿Un oráculo de B06a con motivo por campo, congelado desde la fuente, sustituye al suplementario calculado por mí? (L4)|
|Q120|¿Escala la proyección en memoria y PostgreSQL a una instalación de producción? (H4, H5; requiere medición controlada)|
|Q121|¿Qué resultado da una validación independiente real (instalaciones y casos nuevos, adaptadores sin lógica de las semánticas) sobre Core v0.1?|
|Q122|¿Cómo se modelan el borrado y renombrado incrementales y el emparejamiento de renombrados (continuidad) sin alterar la inmutabilidad? (extensión)|

Q109–Q112 (10.03) siguen abiertas. Pendientes del titular: copia cifrada, aislamiento efectivo, licencia y verificación del hash del conjunto reservado. Q-S15 abierta y confidencial; Q44 no evaluada.
