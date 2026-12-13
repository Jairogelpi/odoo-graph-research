# Síntesis científica de la fase 10 (con 01–09)
Cada afirmación lleva su categoría. **Prop.** propiedad demostrada · **Exp.** resultado experimental · **Eq.** equivalencia observada · **Ing.** decisión de ingeniería · **Hip.** hipótesis · **Lim.** limitación · **Pend.** capacidad pendiente.
## 1. De las fases 01–09 (resumen)
|Cat.|Afirmación|Fuente|
|---|---|---|
|Exp.|El conocimiento de una instalación Odoo 20 Enterprise se reparte en declaraciones de código, registro (`ir_model*`), catálogo físico de PostgreSQL y comportamiento observado; las fuentes no coinciden siempre y la discrepancia es dato|[08.01](../INV-01.01.08.01/Informe.md), [08.02](../INV-01.01.08.02/Informe.md)|
|Exp.|La identidad física exige (esquema, tabla/nombre) y puede diferir de la lógica (modelos que comparten tabla; Many2many sobre tabla de modelo; Many2one sin FK por `company_dependent` o `ir.actions`)|08.02, benchmark B02/B03/B06a|
|Exp.|Muchas relaciones lógicas no tienen respaldo físico y viceversa|08.02|
|Lim.|La evidencia procede de **una** instalación de laboratorio (Odoo 20 Enterprise); la generalización es hipótesis|[09.01](../INV-01.01.09.01/Informe.md)|
## 2. De la fase 10
|Cat.|Afirmación|Fuente|
|---|---|---|
|Prop.|Semirretículo de observaciones (ACI) y monotonía del respaldo al añadir evidencia; tablas de Belnap ACI/absorción/De Morgan; reificación con instancia y roles inyectiva (esbozo + comprobación finita)|[10.02 propiedades](../INV-01.01.10.02/Propiedades_contraejemplos.md)|
|Prop.|Contraejemplos: la identidad por contenido no es inyectiva entre instalaciones clonadas; una huella válida no acredita verdad; las proyecciones binarias no conservan relaciones n-arias; la ausencia observada no es monótona; el modus ponens material falla con B|10.02|
|Exp.|Diez defectos reproducibles de v1/v2 (siete en la capa común); corregidos en v3 y verificados con pruebas de regresión|[10.03.01](../INV-01.01.10.03.01/Registro_defectos.md)|
|Exp.|En v4: identidad siempre cualificada, ámbito explícito o abstención, orden de capturas irrelevante; 14/14 regresiones, 14/14 unitarias, diferencial de 180 comparaciones (60 semillas × 3) sin discrepancias, 44/44 pruebas negativas del evaluador|[10.04 A](../INV-01.01.10.04/Informe_evaluacion_funcional_publica.md)|
|Eq.|A1, A2 y A4 dan las mismas respuestas en el benchmark de desarrollo, en la fidelidad, en el diferencial y en la evaluación complementaria|10.04 A y B|
|Exp.|Memoria al 100 % (RSS): 541 / 562 / 562 MB; asignaciones de Python 320 / 347 / 350 MB; tamaño serializado 82,2 / 84,3 / 84,4 MB. Parte principal del coste pertenece a la capa común|10.04 A (45 mediciones de memoria)|
|Lim.|Los tiempos presentan cambios de régimen por bloques (causa no comprobada); no hay garantías temporales|[Deriva](../INV-01.01.10.04/resultados/Deriva_temporal.md)|
|Eq.|Evaluación complementaria (no ciega ni independiente, ejecutada por el agente de diseño): las capacidades clasificadas obligatorias v0.1 se responden correctamente; no hay respuestas incorrectas; todos los fallos son «operación no soportada», comunes a las tres, y pertenecen al contrato/interfaz|Informe privado del titular (solo agregados)|
|Lim.|Los adaptadores de esa evaluación implementan parte de las semánticas evaluadas (filtrado, ordenación, lógica); lo medido es el contrato y la capa común, no una representación|id.|
## 3. Lo que comparten las tres candidatas
Contrato de observación, identidad, almacenamiento de observaciones con procedencia, respaldo de Belnap, cobertura con alcance, correspondencias con regla CORR-1, reconciliación por identidad física y consultas generales. **Difieren solo** en cómo se indexan y recorren las relaciones. Por eso un resultado igual no prueba corrección: se compara siempre con oráculos externos.
## 4. Hipótesis que siguen abiertas
H1 Belnap basta para v0.1 · H2 Datalog estratificado basta para derivaciones · H-ctn la continuidad entre revisiones es siempre hipótesis registrada · H-op cinco máquinas de operación bastan · H3 una instalación es representativa · H4 una proyección en memoria escala a instalaciones de producción (no medido bajo condiciones controladas) · H5 PostgreSQL como almacén canónico cumple los requisitos de volumen (no medido).
## 5. Capacidades pendientes
Conteo y longitud de recorridos; puntos fijos de derivación; emparejamiento de renombrados e hipótesis de continuidad; borrado/renombrado incremental con revisiones; semánticas de ejecución, autorización y composición de vistas (fuera de v0.1); mediciones de tiempo controladas; validación independiente sobre instalaciones nuevas.
## 6. Lo que no se afirma
Que la evaluación complementaria sea independiente; que valide Odoo; que alguna candidata sea matemáticamente superior; que la arquitectura híbrida sea experimentalmente mejor que las candidatas.
