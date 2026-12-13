# Preguntas para una futura validación experimental

[Informe](Informe.md) · [Referencias](Inventario.md)

Las preguntas quedan abiertas. No se preparó ni se ejecutó ningún experimento.

|Pregunta|Observación que permitiría discriminar las alternativas|Fundamento|
|---|---|---|
|¿El subtotal tiene una vista contextual en el registro concreto?|Presencia del campo en field_depends_context y mapas seleccionados para la misma línea bajo entornos diferentes.|R:577–587, E:503–529, F:1714–1721|
|¿Qué cambia al repetir un importe con entrada presente o ausente?|Valor convertido, pertenencia inicial y final a field_dirty y existencia de trabajo previo por cada hermano.|F:1750–1760,1799–1802, N:271–290|
|¿Dos entradas distintas se convierten al mismo importe?|Precisión monetaria, valor de entrada, valor de caché y parámetro del UPDATE.|N:247–290, F:1148–1173|
|¿Cuántas líneas y campos alcanza una sincronización solicitada para un único subtotal?|IDs iniciales, pendientes, conjuntos extraídos por _flush y filas por sentencia.|M:5856–5913,3997–4037|
|¿Qué queda si falla el proceso entre la extracción de marcas y la ejecución SQL?|Última etapa alcanzada, valores, marcas y limpieza posterior. La cola vacía por sí sola no distingue éxito de interrupción.|M:5870–5913, Q:417–422|
|¿El cambio continúa vigente después de volver a un savepoint?|Orden de la sincronización respecto al SAVEPOINT, SQL posterior, estado tras ROLLBACK TO y desenlace exterior.|Q:132–185, E:1022–1084|
|¿Qué importe queda confirmado y qué callbacks se ejecutan después?|Correlación entre fila, último cambio vigente, resultado de commit y una observación independiente posterior. Separar errores de postcommit.|Q:554–569|
|¿Qué trabajo almacenado acompaña a un cálculo no almacenado?|Configuración real de los hermanos, asignaciones y marcas por campo. No se presupone que el subtotal sea no almacenado.|R:640–648, F:2084–2107|
|¿Cómo distinguir cambios de la operación de los inducidos por observarla?|Contrastar el estado previo con cualquier lectura, consulta con metadatos de flush o invalidación realizada por la propia observación.|F:1835–1837, E:550–563, M:6240–6252|
