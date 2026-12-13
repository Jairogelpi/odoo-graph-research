# Matriz de condiciones y comportamientos · INV-01.01.06.05.04.02

[Fuentes](Inventario.md) · [Protocolo](Protocolo.md). Todas las predicciones están pendientes de prueba. A es el importe, P el porcentaje en proporción y T el total. Los números son ejemplos aritméticos bajo las definiciones originales, con T = 200 salvo indicación.

|Condición|Observación del código|Deducción que se contrastará|Qué discrimina|
|---|---|---|---|
|Se cambia P a 0,25|S:538–541, M:6323–6352,6373–6380|A en caché puede invalidarse. Una lectura sin protección calcularía 50. No se agrupa la inversa de A por escribir solo P.|Invalidación frente a trabajo almacenado pendiente.|
|Se cambia T por las líneas|S:351–353,538–541, F:1835–1837|Si P sigue en 0,10 y T pasa a 300, A recalculado sería 30.|Instante en que llega el nuevo T.|
|Se asigna A = 50 por atributo|F:1994–2030|Con ID real desprotegido pasa a write. Un registro nuevo o protegido sigue otra ruta.|Entrada efectiva y valores convertidos.|
|write de A = 50|M:3886–3911,3960–3967, S:543–548|Si P está libre, asignar 0,25 abriría un write de P. A puede seguir en caché.|Pila del descriptor y validación anidada.|
|write de P = 0,10 y A = 50, en ambos órdenes|C:345–349, M:3869–3911,3955–3987|Si permanecen ambos, la inversa puede reemplazar P por 0,25 bajo protección. El orden de claves no determina por sí mismo el resultado.|P antes de la inversa, P después y P visto por cada restricción.|
|A = 20 coincide con la caché|F:1675–1692,1750–1760, M:3873–3886|El filtro puede evitar una actualización de caché sin cancelar el grupo inverso.|Contar invocaciones, cambios y SQL por separado.|
|T = 0, A = 50|S:543–548,1367–1370|La inversa asignaría P = 0. Un cálculo nuevo devolvería 0. El onchange por sí solo no asigna P en esa rama.|Solicitud, caché inmediatamente posterior y nueva lectura.|
|A = 250, T = 200|S:1286–1292, M:1299–1314|La proporción 1,25 incumple la regla. Si el validador la recibe, debe elevar ValidationError.|Comprobar el valor realmente validado antes de clasificar el desenlace.|
|create con A, con y sin P explícito|M:4134–4167,4192–4230,4303–4344|P puede incorporarse antes del INSERT y quedar protegido. Puede diferir del P tras la inversa.|Registrar __precomputed__, P insertado, T observado, P posterior.|
|create en lote heterogéneo|M:4202–4218|Solo las filas cuya clasificación inversed intersecta el grupo entran en su recordset.|Comparar IDs por grupo y entradas preparadas por fila.|
|Dos campos comparten inversa|B:326,362,1422–1424, M:3959–3967,4202–4218|Una llamada exterior por referencia si ambos llegan juntos. El grupo de compute puede ser distinto.|No contar dos veces por dos campos ni asumir que el hermano ausente está protegido.|
|Una extensión sustituye el método|F:67–87, I:19,87–91|El nombre se resuelve en la clase efectiva. La implementación puede delegar y ampliar. Una función directa conserva otra semántica.|MRO, método alcanzado y delegaciones reales.|
|A = 50,004 con precisión 0,01|N:271–290|El valor entregado a la división puede ser 50,00.|Valor recibido frente a valor convertido.|
|Vista en sale o cancel|V:1032–1041, M:3849–3854|La prohibición de edición en esa vista no determina el resultado de una llamada ORM.|Vista compuesta, permisos y reglas específicas.|
|Sincronización seguida de cierre|E:400–422, D:554–582|El escritor puede ver P antes de que sea visible externamente. A debe derivarse en otra sesión.|Lectura interna, externa previa y externa posterior.|

El caso compartido y la extensión proceden de res.partner. Son contrastes de código independientes del caso principal. No se presupone que los anticipos compartan inversa ni que una localización esté activa.
