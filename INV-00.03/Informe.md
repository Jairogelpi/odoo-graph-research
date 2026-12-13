# INV-00.03 · Auditoría de cobertura, dependencias y evidencias

12 de diciembre de 2026 · Corte documental inicial · Desktop/odoo_research

**El proyecto cuenta con evidencia experimental de composición de modelos, identidad de campos y visibilidad transaccional. La principal laguna para supervisar agentes es atribuir los efectos indirectos a una operación concreta.** Para transformar una empresa con garantías también falta establecer con sus responsables qué condiciones económicas y de autorización deben conservarse.

[Producto](../PRODUCT.md) · [Mapa](../RESEARCH_MAP.md) · [Registro](../KNOWLEDGE_REGISTER.md) · [Matriz](../COVERAGE_MATRIX.md) · [Preguntas](../OPEN_QUESTIONS.md)

## 1. Qué se ha inventariado

Se identificaron 15 investigaciones en las carpetas INV-01.01 de la nueva raíz, con 68 archivos. Diez informes se basan en lectura estática, dos incluyen ensayos aislados de Python y tres cuentan con capturas experimentales de Odoo. El mapa enlaza cada informe y sus dependencias. Se distinguen los métodos empleados de la madurez de una conclusión cuando otra fase la corrobora.

Se cotejaron 51 archivos con nombre y SHA-256 en el Inventario.md de su carpeta. Coincidieron los 51. Los otros 17 son diez inventarios y siete archivos de las cinco primeras carpetas sin inventario propio. La nueva [lista de huellas](Serie_SHA256.txt) cubre los 68. Las rutas de ambos manifiestos se interpretan desde odoo_research. Los antiguos documentos con rutas absolutas anteriores al traslado se conservaron intactos. Para localizar un archivo de la serie usar la nueva raíz más INV-…/archivo.

El [índice de antecedentes](Antecedentes.md) identifica otros 74 documentos con [huellas actuales](Fuentes_SHA256.txt). Incluye informes, especificaciones, protocolos y memorias. No son 74 estudios independientes. Se revisaron selectivamente memorias y conclusiones relacionadas con las preguntas actuales. Parte del material continúa bajo ../odoo-enterprise-docker. Los enlaces dependen de esa ubicación. Rebind se trata como antecedente de observación de herramientas. No se inventariaron artefactos de compilación, datos privados, sesiones, todas las versiones ni cada prueba de los proyectos antiguos. Las carpetas GEN-01_trabajo y CMP-01_competencia quedan pendientes de calificación documental. Esta auditoría no certifica exhaustividad de todo el ordenador.

## 2. Qué permite afirmar la evidencia

|Evidencia primaria|Resultado que se puede usar|Salto injustificado|
|---|---|---|
|[Registro de sale.order](../INV-01.01.05.01/Informe.md)|Se observaron las clases de la copia y el primer candidato de action_confirm.|Afirmar que los tres candidatos se ejecutaron.|
|[Identidad y procedencia](../INV-01.01.06.04.01/Informe.md)|Se contrastaron 17 propiedades y tres patrones de identidad en dos registros simultáneos.|Inferir aciertos de caché o autoría completa a partir de identidad o _module.|
|[Validación transaccional](../INV-01.01.06.05.03.01/Informe.md)|Se contrastaron seis hipótesis para una línea sintética. Un lector independiente distinguió 200 de 180 USD según el desenlace.|Afirmar que se confirmó un pedido, que los permisos ordinarios son suficientes o que se conocen todas las causas.|
|[Consolidado histórico](../../odoo-enterprise-docker/proyecto_odoo/INV-03.03_trabajo/entregables/CONSOLIDADO_INV-00_a_INV-03.03.md)|Hay antecedentes de aprobación, restauración y compilación acotadas, además de resultados negativos de generalización.|Dar por elegida una representación o por validado el producto empresarial.|

La validación de la última fase ya existe. No procede repetirla solo porque la revisión previa la daba por pendiente. En los datos de F.41 y F.47 hay dos UPDATE 1 adicionales antes del commit. F.41 identifica una línea. F.47 conserva una plantilla parcial de sale_order. F.55 acredita el subtotal observado posteriormente. De esos tres hechos no se deduce qué operación era necesaria o suficiente para cada efecto.

## 3. Dependencias que condicionan decisiones

|Decisión|Evidencia disponible|Falta antes de decidir|
|---|---|---|
|Elegir una representación persistente|Identidad, procedencia parcial y estados simultáneos.|Q06. Comparar alternativas con consultas y contraejemplos reservados.|
|Atribuir acciones a un agente|Lecturas, eventos ORM y escritura local acotada.|Q01 y Q08. Controles comparables, identidad y autoridad por operación.|
|Ofrecer predicciones o simulación|Predicciones previas en una muestra y un rollback real.|Q04, Q05, Q07 y Q11. Procesos completos, efectos externos y oráculos empresariales.|
|Automatizar cambios nativos|Catálogo histórico y experimentos de composición.|Q02, Q09, Q10 y Q12. Colisiones, equivalencia, actualización y degradación controlada.|
|Entregar el producto|Prototipos y documentación previa.|Q13 y Q14. Supervisión humana, coste, privacidad y evaluación externa.|

**Prioridad propuesta.** Investigar la atribución de los dos UPDATE adicionales con controles separados antes de diseñar una visualización que prometa causalidad. Registrar las invariantes de ventas y el límite de autorización en paralelo a la definición del siguiente estudio. La selección de los próximos experimentos sigue abierta.

## 4. Protocolo para mantener los documentos maestros

Cada investigación nueva debería registrar cinco aspectos.

1. **Comprensión.** Identidad del objeto, creación, descubrimiento, mecanismo y versión.
2. **Evidencia.** Código, registro, configuración, observación y confirmación con sus referencias. En un experimento, fijar predicciones y criterios de refutación antes de medir.
3. **Representación.** Datos que deben recuperarse, estado temporal, procedencia y qué información se pierde si no se captura durante la ejecución.
4. **Transformación.** Punto de extensión, quién puede modificarlo, dependencias, consecuencias, prueba de invariantes y recuperación.
5. **Limitaciones.** Alternativas causales, resultados negativos, condiciones desconocidas y motivos para abstenerse.

Al cierre, enlazar el informe en el mapa, actualizar afirmaciones y evidencias del registro, revisar impacto en la matriz y mantener o cerrar las preguntas. Actualizar PRODUCT cuando cambie la intención o la aceptación empresarial. Mantener historial de los cortes de auditoría. No asignar el nivel de una prueba a la funcionalidad completa.

## 5. Alcance de esta entrega

Se creó documentación nueva y se verificaron archivos existentes. No se ejecutó Odoo ni se accedió a bases de datos. No se movieron, reescribieron ni normalizaron los antecedentes. No se implementó el producto ni se abrió la investigación de inversas y búsquedas. El total histórico de requisitos candidatos queda pendiente de reconciliación individual.
