# INV-01.01.06.05.04.01 · Naturaleza y vinculación de las funciones inversas

12 de diciembre de 2026 · Odoo Enterprise 20.0+e.20261202 · [Fuentes y huellas SHA-256](Inventario.md) · [Preguntas abiertas](../OPEN_QUESTIONS.md)

**Resultado central.** El ORM permite asociar al campo una operación que interpreta el valor escrito. El programador decide qué modificar. En Ventas, introducir el importe del anticipo puede cambiar el porcentaje exigido al cliente. Si el total es cero, el método elige un porcentaje cero. Esa decisión de negocio impide presumir que toda edición se pueda recuperar mediante el cálculo siguiente.

Alcance estático. Las referencias abreviadas remiten a rutas bajo `/opt/odoo/odoo` en el contenedor local `odoo20_app`. La versión procede de `release.py:15–17,43`. Se leyeron los archivos sin importar Odoo, abrir un registro ni consultar bases de datos. No se repitió EXP-5302. En lo que sigue, **observación** designa código leído, **deducción** una consecuencia condicionada y **pendiente** lo que necesita otras evidencias.

## 1. Qué representa inverse

**Observación.** En `orm/fields.py` (F), la documentación de la línea 255 describe el nombre de método. La declaración de la línea 300 es más amplia.

```python
inverse: str | Callable[[BaseModel], None] | None = None
```

|Referencia|Qué hace el código al invocarla|
|---|---|
|Nombre de método|F:79–82 obtiene el atributo mediante `getattr(records, needle)` y llama al método ligado.|
|Función invocable|F:83–85 llama a la función suministrada con el conjunto de registros como primer argumento.|
|Ausente o None|El valor predeterminado es None. La condición de `write` en `orm/models.py:3876–3886` (M) solo agrupa referencias verdaderas.|

F:2109–2111 define `Field.determine_inverse(records)` y ejecuta `determine(self.inverse, records)`. No pasa un importe separado ni utiliza un resultado para deducir qué asignar. El método puede leer el campo en cada registro y realizar asignaciones. Esta propiedad difiere del vínculo entre campos relacionales y de los métodos que actualizan esa relación.

**Detalles de la resolución.** F:67–87 exige un BaseModel, comprueba `needle.__name__.find('__')` y lanza TypeError en la salida de rechazo. El valor cero excluye nombres que empiezan por doble guion bajo, mientras que −1 permite los que no contienen esa secuencia. Una cadena inexistente puede fallar en getattr. Un objeto invocable que carezca de __name__ puede fallar antes de la llamada. En M:3886 la referencia se usa además como clave de diccionario. La anotación por sí sola no acredita que un objeto concreto satisfaga esas operaciones.

## 2. Cómo se vincula y qué puede cambiar una extensión

**Observaciones del ensamblaje.** C designa `orm/model_classes.py`.

1. F:327–329 conserva en `_args__` los parámetros explícitos, descartando SENTINEL. Omitir inverse y suministrar None son operaciones distintas.
2. F:394–429 registra las definiciones en `_field_definitions` y prepara atributos según la clase y la posibilidad de compartir el descriptor. C:373–399 reúne las definiciones por nombre recorriendo en sentido inverso la parte de la MRO formada por clases de definición.
3. C:401–447 contempla ajustes de base de datos, reutilización de una definición compartible y composición. En la composición usa el tipo de la última definición y entrega la secuencia mediante `_base_fields__`. C:628–652 instala el descriptor, llama a __set_name__ y actualiza `_fields__`.
4. F:440–463 superpone argumentos compatibles con update. Si falla `isinstance(self, type(field))`, descarta los parámetros y módulos acumulados y continúa. Finalmente aplica los argumentos propios. F:522–531 incorpora los atributos al descriptor. F:428–434 permite eliminar los argumentos temporales y las bases tras la configuración.
5. La cadena seleccionada permanece como referencia. El despacho del método sobre los registros ocurre en F:79–82 y 2109–2111. Por tanto, elegir la referencia del campo y elegir la implementación que se invoca son dos decisiones distintas.

**Deducciones condicionadas a la composición efectiva.**

|Intervención de una extensión compatible|Consecuencia esperable|
|---|---|
|Omite inverse|Conserva el parámetro anterior si ninguna otra declaración lo reemplaza.|
|Declara otro nombre o función|El último valor explícito aplicable sustituye al anterior. La mezcla de atributos no concatena las dos inversas.|
|Declara `inverse=None`|Desactiva la referencia en el campo calculado ordinario si es la última aportación. Un readonly explícito previo puede permanecer.|
|Redefine solo el método nombrado|La búsqueda sobre los registros puede seleccionar la nueva implementación. Alcanzar el método anterior dependerá de la delegación, por ejemplo mediante super().|
|Redefine un método homónimo cuando se suministró una función directa|El despachador usa el objeto recibido. El nombre coincidente por sí solo no lo reemplaza.|

La procedencia de la referencia puede diferir de la del método alcanzado. `_modules` informa de contribuyentes al campo. Para atribuir una propiedad individual habría que comparar argumentos explícitos y orden. No se ha inspeccionado una MRO viva en esta investigación.

## 3. Qué significa que se pueda escribir

**Observación.** F:100–103, 300, 310 y 485–493 distinguen la opción de interfaz, el almacenamiento y la operación inversa. Para un campo calculado ordinario, sin configuración adicional, se aplica lo siguiente.

```python
attrs['store'] = store = attrs.get('store', False)
attrs['compute_sudo'] = attrs.get('compute_sudo', store)
# F:493
attrs['readonly'] = attrs.get('readonly', not attrs.get('inverse'))
```

- Con inversa y sin readonly explícito, el valor por defecto es False. Sin inversa es True. El valor explícito tiene precedencia. F:491–492 también fija copy a False por defecto salvo la excepción de almacenamiento y escritura explícita. Los campos related tienen una rama diferenciada en F:477–484 y 673–676.
- Un calculado almacenado puede aceptar asignación directa sin inversa. El propio porcentaje de Ventas sirve de ejemplo. Una recomputación posterior puede cambiarlo. En un calculado sin almacenamiento ni inversa, quitar readonly no proporciona por sí mismo un mecanismo para trasladar el valor a datos persistentes.
- El ORM también consulta readonly para decidir protección durante la escritura (M:3889–3900). No es una autorización. M:3846–3854 comprueba permisos de modelo y campo. Una vista puede imponer condiciones propias. Tampoco se deduce privilegio de la inversa a partir de compute_sudo, aplicado al cálculo en F:2084–2089.

**¿Puede modificar varios campos?** Sí. Como comprobación acotada, `addons/account/models/account_move.py:573–577,2738–2756` declara amount_total con readonly=True e inverse. En los asientos que superan sus condiciones, el método puede preparar comandos para modificar debit, credit y amount_currency de varias líneas y llamar a move.write. Demuestra la posibilidad de varios destinos y de ramas sin asignación. No se midió su ejecución.

## 4. Caso nativo de Ventas

**Selección.** En `addons/sale/models/sale_order.py` (S), note delega la transformación de HTML a otro modelo (201–208, 584–586). En `addons/sale/models/sale_order_line.py:151,653–684`, label depende del producto, idioma y prefijos. Se escogió **sale.order.prepayment_amount** porque basta un producto aritmético, una condición y un único destino directo para contrastar ambas direcciones. El campo homónimo de `addons/sale/wizard/payment_link_wizard.py:8–13` pertenece a otro modelo.

**Observación directa.** SaleOrder declara `_name = "sale.order"` en S:34–35. Fragmentos completos del campo y sus dos métodos en S:154–161 y 538–548.

```python
prepayment_amount = fields.Monetary(
    string="Prepayment Amount",
    help="The amount that must be paid by the customer to confirm the order.",
    currency_field="currency_id",
    compute="_compute_prepayment_amount",
    inverse="_inverse_prepayment_amount",
    readonly=False,
)
```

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

|Elemento|Lecturas y asignaciones observadas|
|---|---|
|Cálculo|Para cada pedido de self lee porcentaje y total, asigna su producto al importe. Las dos referencias aparecen en @api.depends.|
|Inversa|Para cada pedido consulta el total. Si es verdadero lee el importe y lo divide por el total. Si es falso asigna 0,0 sin leer el importe en esa rama. Modifica el porcentaje y deja el total fuera de sus asignaciones directas.|
|Destino|prepayment_percent es Float calculado, almacenado, editable y precomputado. Su cálculo por compañía puede copiar la configuración de anticipos o asignar cero (S:146–153,530–536).|
|Otra dependencia|amount_total es Monetary almacenado y calculado por _compute_amounts (S:351–353,741).|
|Usos posteriores posibles|_get_prepayment_required_amount toma el porcentaje, devuelve cero o redondea el producto con la moneda (S:2619–2629). Esto identifica un consumidor potencial, sin demostrar una llamada durante la edición.|

**Deducción.** Si prevalece esta declaración, el importe es un calculado monetario sin almacenamiento propio, con readonly=False explícito. Monetary deriva de Field y reenvía los parámetros (`orm/fields_numeric.py:188–208`). La conversión de caché puede redondear según la moneda y rechazar divisas múltiples bajo las condiciones de las líneas 271–290. El importe leído por el método podría diferir de la entrada decimal original.

### Tres mecanismos que conviene separar

- **Regla de servidor.** S:1286–1292 declara una restricción que eleva ValidationError fuera del intervalo [0, 1]. La inversa no recorta la proporción. El disparo concreto de la restricción y el desenlace pertenecen a la investigación de ejecución.
- **Edición asistida.** S:1367–1370 contiene un onchange para el importe. Cuando hay total divide igual que la inversa. Cuando el total es cero carece de else. Por tanto, ese método por sí solo no realiza la asignación explícita de cero de la inversa.
- **Vista original.** `addons/sale/views/sale_order_views.xml:1030–1043` marca porcentaje e importe como readonly en los estados cancel y sale. Esa condición describe la vista fuente. La vista final, el usuario y el contenido de una petición concreta quedan pendientes.

## 5. Cálculo ordinario y edición directa

**Lectura estática de los puntos de enlace.** Esta tabla identifica las condiciones del código base. No constituye una traza.

|Situación|Punto de decisión|
|---|---|
|Se modifica una dependencia|M:3934–3950 escribe los valores y notifica modified. S:538 declara las dependencias del importe. El porcentaje o el total por sí solos no introducen el importe en el grupo de inversas de los valores entregados.|
|Se calcula el importe|F:2084–2107 protege el grupo de cálculo. M:4452–4453 despacha field.compute. Al asignar un campo protegido, F:1994–2010 usa Field.write directamente. Esto explica por qué la asignación del cálculo no tiene que entrar de nuevo en la inversa.|
|Se asigna directamente a un registro existente sin protección|F:2026–2030 convierte el valor y delega en records.write. F:2012–2024 distingue registros nuevos. S:1501–1504 contiene una delegación a super().write, sujeta a una condición sobre tarifa.|
|Se incluye un campo con inverse en write|M:3873–3911 agrupa por referencia de inversa y protege según el grupo de cálculo, con excepciones para x2many. Agrupar por inversa y proteger por cálculo son operaciones diferentes.|
|Se entrega el valor al método|M:3932–3967 limita real_recs a registros con id, escribe, notifica, valida primero los demás campos y puede reponer valores no almacenados invalidados. Invoca fields[0].determine_inverse(real_recs) una vez por grupo en ese recorrido. M:3986–3987 valida después los campos con inversa.|
|Se crea un registro|M:4138–4162,4202–4218 tiene selección propia, incluida la condición de precomputación. No se extrapola la ruta de write a create.|

F:1675–1692 puede filtrar una asignación igual en caché. M:3873–3886 ya ha agrupado las referencias antes de ese filtrado. **Deducción:** igualdad del valor escrito, omisión del método y ausencia de efectos son afirmaciones diferentes. Queda por averiguar qué llega efectivamente al ORM en cada ruta de entrada.

## 6. Coherencia y límites de lo demostrado

**Deducciones aritméticas, sin ensayo.** Se supone que el método original recibe los números indicados y se ignoran conversiones adicionales.

|Total|Importe propuesto|Porcentaje que asignaría la inversa|Producto si se recalculase con el mismo total|
|---:|---:|---:|---:|
|200|50|0,25|50|
|0|50|0|0|
|200|250|1,25|250 en aritmética. La proporción incumple la restricción declarada.|

La segunda fila refuta la identidad algebraica universal. Con total cero, múltiples porcentajes producen el mismo importe y un importe distinto de cero carece de solución mediante el porcentaje. La tercera distingue consistencia algebraica y validez empresarial. En F:2109–2111 y M:3955–3987 no hay una comprobación general que recalcule el importe y lo compare con la entrada. La validación de restricciones tiene otra finalidad. No se afirma que la interfaz admita esas entradas, que una lectura inmediata recalcule el valor o que una transacción se confirme.

## 7. Implicaciones y preguntas pendientes

Odoo Graph necesitaría conocer la declaración que aporta inverse, los parámetros efectivos, el orden de extensiones y el método alcanzable. Para explicar una edición también necesitaría separar argumentos de entrada, lecturas condicionales, destinos directos e indirectos, restricciones, redondeo, permisos y condiciones de vista. Revertir la dirección de las dependencias perdería la elección de modificar el porcentaje y conservar el total.

**Hipótesis pendientes.** La presencia conjunta de porcentaje e importe en una petición podría afectar al resultado. Un onchange podría cambiar los valores enviados antes de que intervenga la inversa. Una posterior recomputación podría hacer visible la pérdida de información con total cero. Faltan evidencia de la petición, MRO efectiva, estado de protección, asignaciones, validaciones y desenlace independiente. Se registran en [Q03](../OPEN_QUESTIONS.md).

**Cierre.** K25–K27 quedan en nivel 2, comprensión estática. Se conserva el cierre local de EXP-5302 con sus limitaciones. Este informe termina antes de la investigación de ejecución y de cualquier diseño definitivo del producto.
