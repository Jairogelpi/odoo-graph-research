# INV-01.01.06.05.04.02 · Ejecución, protección y efectos de las funciones inversas

12 de diciembre de 2026 · Odoo Enterprise 20.0+e.20261202 · Estudio estático

[Diagrama](Diagrama.md) · [Matriz de condiciones](Matriz.md) · [Protocolo propuesto](Protocolo.md) · [Fuentes, claves y SHA-256](Inventario.md)

**Hallazgo principal.** En el código base, editar el importe del anticipo puede llevar a dos rutas distintas al asignar el porcentaje. Si el porcentaje ya está protegido para ese pedido, el descriptor escribe directamente en el campo. Si el pedido existe y el porcentaje está desprotegido, el descriptor llama a otro `write` del modelo. Esta diferencia importa porque la segunda ruta incorpora sus propias notificaciones y validaciones. Hay que registrar el valor que vio cada comprobación antes de concluir que el porcentaje final quedó validado.

Las referencias identifican líneas del código instalado en /opt/odoo/odoo. **Observación** significa texto de la distribución. **Deducción** identifica un camino condicionado a que prevalezcan esas definiciones. **Pendiente** indica que falta observación experimental. No se cargó un registro de Odoo ni se realizaron operaciones de negocio. EXP-5302 conserva su cierre local y aporta el método de contraste, sin aportar resultados sobre anticipos.

## 1. Contrato del caso de Ventas

**Observación.** En SaleOrder, S:34–35,146–161,351–353,530–548, las tres magnitudes tienen funciones distintas.

|Símbolo|Campo de sale.order|Declaración y papel|
|---|---|---|
|A|prepayment_amount|Monetary editable con currency_id, compute e inverse. Al omitir store, el cálculo ordinario queda sin almacenamiento propio según F:485–493.|
|P|prepayment_percent|Float almacenado, editable, calculado y precomputable. Su cálculo por compañía puede copiar la configuración de anticipos o asignar cero.|
|T|amount_total|Monetary almacenado, calculado por _compute_amounts. La lectura puede encontrar trabajo pendiente.|

En S:538–548 se observa la decisión completa.

```python
@api.depends("prepayment_percent", "amount_total")
def _compute_prepayment_amount(self):
    for order in self:
        order.prepayment_amount = order.prepayment_percent * order.amount_total

def _inverse_prepayment_amount(self):
    for order in self:
        if order.amount_total:
            order.prepayment_percent = order.prepayment_amount / order.amount_total
        else:
            order.prepayment_percent = 0.0
```

La inversa visita cada pedido. Lee primero T. Con total cero, el cuerpo de esa rama no lee A. Con total distinto de cero, usa el importe disponible en el registro, que puede haber pasado por conversión monetaria. N:169–176,271–293 distingue conversión de Float y redondeo de Monetary. Con validación activa, un valor no nulo y varias divisas, la conversión monetaria incluso puede fallar. El destino explícito es P. T no se asigna en este método.

## 2. Entrada y despacho del método

**Observación.** F:1994–2030 separa por identificador los registros de una asignación de atributo. Para protegidos llama a Field.write. Para nuevos sin protección ejecuta la rama de caché y modified bajo protección, con tratamiento adicional de relaciones. Para existentes sin protección convierte mediante convert_to_write y llama a records.write. Asignar en un pseudorregistro no equivale a crear una fila.

La implementación original de Ventas, S:1456–1471 y 1501–1504, prepara la secuencia del pedido en create y contiene una comprobación de tarifa en write antes de delegar. H:346–362,416–423 muestra que mail.thread puede añadir comportamiento según tracking_disable. Son definiciones disponibles, sin afirmar una cadena de llamadas observada.

F:2109–2111 pasa la referencia y el recordset a determine. F:67–87 comprueba el tipo del recordset, busca una cadena con getattr y llama al método ligado, o pasa los registros a una función directa. La búsqueda por nombre usa la clase efectiva en ese instante. La elección del atributo del campo se compone antes, según C:381–399,435–447 y F:440–463,522–531. La inversa recibe registros, no el diccionario original de entrada. El retorno no sustituye a las asignaciones.

**Contraste nativo.** B:326,362,1422–1424 declara la misma referencia _inverse_vat en vat y country_id de res.partner. La implementación invoca dos operaciones. I:19,87–91 muestra una extensión que delega en super() y añade trabajo condicionado al país. Esto ilustra agrupación y sustitución con delegación. No implica que dicha extensión esté instalada ni que redefina el anticipo. Si una implementación efectiva omite la delegación, la referencia por nombre por sí sola no fuerza la ejecución de la anterior.

## 3. Ruta write para pedidos existentes

**Observaciones del código base, en orden.**

|Paso|Instrucciones y condición|Referencia|
|---|---|---|
|1. Admisión|Retorna enseguida para conjunto vacío. Comprueba acceso al modelo y a cada campo, filtra nombres especiales y puede agregar auditoría.|M:3846–3868|
|2. Orden|Ordena los pares por _fields_update_order__. La clave es (write_sequence, posición en _fields). El valor general es 0 y Monetary usa 10. En las definiciones estudiadas P se procesa antes que A.|M:3869–3872, C:345–350, F:268–269, N:60,188–200|
|3. Selección|Si field.inverse es verdadero, agrupa por esa referencia en una lista. Precarga x2many con inversa. Para inversas o calculados editables prepara protección del grupo de cálculo, salvo la excepción x2many no almacenada. Recalcula antes los miembros calculados protegibles omitidos en vals.|M:3873–3908|
|4. Protección|Entra en env.protecting. Apila un mapa, une IDs por campo con protecciones externas y restaura el mapa anterior en finally. El grupo de cálculo se forma por field.compute dentro de cada modelo.|M:3910–3911, E:424–465, R:612–621,649|
|5. Escritura|Notifica antes las relaciones pertinentes. Selecciona real_recs con id. Llama a field.write con cada valor y luego a modified(vals). Field.write retira trabajo propio, convierte, filtra iguales y actualiza la caché si procede.|M:3930–3953, F:1675–1692,1750–1760|
|6. Primera validación|Construye inverse_fields y llama a _validate_fields(vals, inverse_fields). Se exige intersección con campos declarados por la restricción y ausencia de nombres excluidos. El método de comprobación se ejecuta sobre registros con sudo.|M:3955–3957,1299–1314|
|7. Inversa|Por cada grupo repone con el valor de vals los campos no almacenados ausentes de caché cuando se cumple la condición de M:3962. Llama una vez a fields[0].determine_inverse(real_recs) para ese grupo en esa invocación. Una llamada anidada puede abrir otros grupos.|M:3959–3977, F:2109–2111|
|8. Salida|Puede invalidar cachés del ORM. Valida los nombres con inversa, sale de la protección, comprueba compañía si corresponde y devuelve True.|M:3979–3991|

**Deducción para A solo.** En la ruta ordinaria, A está protegido mientras actúa la inversa. P tiene otro compute y, si no hay protección exterior sobre P, su asignación en un pedido existente vuelve a entrar en write. Ese write puede comprobar acceso, notificar la modificación de P y evaluar la restricción de S:1286–1292. Mientras A esté protegido, el recorrido de modified descuenta ese pedido al procesar A (M:6323–6330). No se deduce una recomputación inmediata del importe.

**Deducción para P y A juntos.** Si ambos entran como campos editables con las definiciones originales, P y A quedan protegidos. La primera validación puede ver el P suministrado antes de que la inversa le asigne otro. En esa asignación, F:2007–2010 llama a Field.write directamente. Ese tramo no inicia por sí mismo un nuevo write de modelo ni otro modified(P). La validación posterior del write exterior recibe los nombres con inversa, aquí A. Una restricción declarada solo sobre P no se selecciona por A. Debe comprobarse qué otros validadores actúan y en qué estado. No se ha observado aceptación, rechazo ni persistencia de un porcentaje fuera de rango.

## 4. Ruta create para nuevos pedidos

**Observaciones.** La preparación cambia los campos presentes antes de invocar la inversa. Esta es la principal diferencia respecto de leer únicamente la petición inicial.

1. M:4114–4134 comprueba create y acceso de escritura a los campos aportados y a los default_ pertinentes del contexto. M:4258–4301 añade valores por defecto, descarta campos especiales y precomputados de solo lectura y completa auditoría.
2. M:4303–4344 selecciona precomputables. Si se aporta un miembro de un grupo precomputable, completa hermanos ausentes con False. Para los faltantes usa registros new, convierte a formato de escritura y registra los campos generados en __precomputed__. El P editable puede llegar suministrado, por defecto o precomputado.
3. M:4136–4171 construye por fila stored, inversed, cached_only, inherited y protected. El almacenamiento se decide por separado. Una inversa entra en el grupo si el campo no sigue la rama inherited y no está en precomputed. La protección incluye calculados editables o precomputables y cached_only. El agrupador es un OrderedSet por referencia.
4. M:4173–4192 trata padres y llama a _create. M:4347–4396 ejecuta INSERT con RETURNING id. M:4401–4445 prepara caché, relaciones y notificaciones create=True bajo protección. M:4447–4450 valida campos almacenados y comprueba acceso de creación sobre los registros obtenidos. La inserción precede a la inversa y aún puede revertirse.
5. M:4194–4218 entra en otro contexto de protección por fila. Actualiza cached_only y ordena los grupos por la menor clave de actualización de sus miembros. Para cada grupo selecciona las filas que aportan al menos uno de sus campos, carga únicamente valores inversos no almacenados de ese grupo y llama a determine_inverse sobre esos IDs. M:5545–5561 convierte y ordena la carga de caché.
6. M:4219–4233 invalida x2many no almacenados pertinentes y valida por fila los nombres inversos excluyendo los almacenados. Puede comprobar compañía. El retorno de create no acredita confirmación transaccional.

**Deducción.** Si P se incorporó al preparar el pedido, puede quedar protegido aunque el cliente solo enviase A. La asignación de P podría entonces seguir la rama directa de campo, a diferencia del write ordinario de A solo. Debe observarse el T que ve la inversa al crear líneas, porque un cálculo pendiente de T puede resolverse al leerlo. Comparar el mismo diccionario sin registrar valores preparados y T efectivo no aislaría el mecanismo.

## 5. Qué ocurre después con la caché y la transacción

**Observaciones.**

- F:1835–1858 trata el trabajo pendiente de un calculado almacenado y busca el valor en caché. Si falta un calculado no almacenado y está protegido, F:1912–1925 convierte False con validate=False y lo guarda. Para A esto puede representar 0,0 según N:271–273,292–293. Si no está protegido puede calcularse. La reposición anterior en write o create debe comprobarse antes de atribuir un cero a ese mecanismo.
- M:6360–6380 selecciona ramas almacenadas calculadas o con datos en caché. M:6313–6358 excluye pares protegidos, añade al trabajo pendiente los calculados almacenados pertinentes e invalida otros valores. Un cambio de P o T fuera de la protección puede invalidar A. La lectura posterior puede llevar a F:2084–2107, S:2472–2474 y M:4452–4453. La asignación de A dentro de su cálculo protegido no precisa llamar a su inversa.
- F:1783–1805 reserva las marcas de escritura para columnas almacenadas con ID real. A puede existir en caché sin columna propia. Un cambio de P puede producir una marca. La igualdad tras conversión puede evitar una marca nueva aunque continúe el despacho del grupo de inversas. La auditoría u otras columnas aún pueden generar SQL.
- E:400–422,743–752 procesa pendientes y modelos con marcas. M:5833–5845,5870–5913,4071–4080 muestra cómo se reúnen columnas por fila y se emite UPDATE. Otras operaciones pueden adelantar una sincronización. Una marca retirada o una sentencia emitida por sí solas no prueban confirmación.
- D:295–306,554–582 y E:937–951,1008–1013 separan flush y precommit, la posible segunda sincronización en committing, la confirmación de conexión, callbacks y rollback. Una excepción antes de confirmar requiere observar el cierre real. Un fallo posterior al commit no prueba que la operación se revirtiera.

**Deducción decisiva.** La proporción P y el total T pueden verificarse en SQL. El importe A debe volver a leerse mediante un entorno ORM independiente, registrando si se ejecutó compute. Un valor derivado de datos confirmados no es una columna de importe confirmada.

## 6. Coherencia, autorización y presentación

|Dimensión|Qué se puede afirmar|Qué queda abierto|
|---|---|---|
|Matemática|Para T distinto de cero, sin redondeo y manteniendo T, (A/T)×T recupera A. Con T cero y A distinto de cero no hay solución por P.|Precisión monetaria y valor realmente leído.|
|Estado|El importe protegido puede conservar un valor en caché mientras P cambia. Salir de protecting restaura el mapa.|Cuándo se invalida A y qué devuelve otra sesión.|
|Negocio|S:1286–1292 exige 0 ≤ P ≤ 1 cuando se ejecuta esa comprobación. S:2619–2629 calcula el anticipo requerido con redondeo.|Qué valor vio la restricción en cada ruta y qué reglas adicionales intervinieron.|
|Autorización|M:3849–3854 y 4116–4132 comprueba entradas. El sudo de la validación en M:1306–1314 no concede permiso al solicitante.|Usuario, compañía, reglas, permisos y extensiones efectivos.|
|Interfaz|V:1032–1041 condiciona la edición en sale y cancel. S:1367–1370 divide en onchange solo si hay total. La inversa sí asigna cero en su rama alternativa.|Vista compuesta, valores que el cliente remite y orden de sus peticiones.|

No aparece en los recorridos estudiados una operación general que fuerce compute después de inverse y compruebe igualdad con la solicitud. El total cero ya impide convertir esa igualdad en garantía universal. La [matriz](Matriz.md) separa las hipótesis de los hechos.

## 7. Implicaciones para Odoo Graph y límites

Una explicación de una edición debería conservar la petición original, los valores añadidos por el ORM, el conjunto protegido por campo y registro, el método resuelto y el valor que vio cada validación. También debería distinguir asignación directa de campo, nueva escritura del modelo, SQL, confirmación y lectura derivada. Si dos operaciones terminan con el mismo importe, aún pueden haber recorrido reglas distintas.

**Pendiente.** ¿Qué extensiones intervienen en el laboratorio? ¿Cuándo se conoce T durante create? ¿Qué comprobaciones alcanzan el P resultante? ¿Puede una lectura previa cambiar una rama de caché? ¿Qué valores envía la vista? Las preguntas se mantienen abiertas en [Q03](../OPEN_QUESTIONS.md). K28–K30 quedan en comprensión estática. Se entrega el diseño experimental sin ejecutar, sin cambios de Odoo ni implementación de producto.
