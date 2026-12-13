# INV-01.01.06.05.01 — Naturaleza y vinculación de los campos calculados en Odoo 20

**La línea de venta guarda en el campo una referencia al cálculo.** En la declaración de `price_subtotal`, esa referencia es el texto `"_compute_amount"`. El subtotal procede de una asignación dentro del método de venta, que también asigna el total y los impuestos. Para identificar la implementación que intervendría en una instalación hay que conocer la clase efectiva del registro y las contribuciones a los auxiliares.

Estudio estático de Odoo Enterprise 20.0+e.20261202 (P:2–3). Las claves de archivo y huellas están en el [inventario](Inventario.md). Se consultaron archivos de código y evidencias previas. No se importó ni ejecutó Odoo, no se consultaron bases de datos y no se ejecutó ningún cálculo.

## 1. Declaración original observada

En `odoo/addons/sale/models/sale_order_line.py`, la clase `SaleOrderLine(models.Model)` declara `_name = "sale.order.line"` (L:12–13). El módulo es sale. La declaración completa del subtotal ocupa L:240–242.

```python
price_subtotal = fields.Monetary(
    string="Subtotal", compute="_compute_amount", store=True, precompute=True
)
```

Los cuatro argumentos están escritos en la declaración. El tipo Odoo es `monetary`, implementado por `Monetary(Field[float])` (N:188–208). No se proporciona currency_field. L:56–61 declara currency_id relacionado con la moneda del pedido. N:227–238 busca primero la moneda indicada, luego currency_id y finalmente x_currency_id, y comprueba su presencia en el modelo.

**Deducción.** Si prevalecen estos argumentos, se espera readonly=True, copy=False, inverse=None y compute_sudo=True. Store y precompute se solicitan explícitamente. La [tabla de propiedades](Propiedades.md) distingue valores de clase, argumentos y reglas, incluida la excepción de copy. Ninguno de estos valores se ha leído de un registro en esta fase.

## 2. Cómo se establece el vínculo

**Observaciones del ORM.** F:296 admite `str | Callable[[BaseModel], None] | None`. None es la ausencia de referencia ordinaria. La prueba de F:485 utiliza el valor lógico de compute. Una cadena vacía tampoco activa la rama. El constructor no valida allí que el nombre exista.

1. N:207–208 reenvía parámetros a Field. F:327–329 incorpora string, excluye SENTINEL y conserva las claves suministradas en el diccionario inmutable `_args__`.
2. F:418–434 distingue declaración y campo de registro. F:445–463 combina argumentos compatibles en orden. Una contribución posterior puede reemplazar compute. En la rama ordinaria F:485–500 deriva opciones sin resolver la cadena a una función. F:522–531 actualiza el diccionario del campo. Los argumentos locales de construcción pueden eliminarse aunque quede el atributo compute.
3. En F:557–590, setup evita repetir una configuración terminada y distingue related de no relacionado. Para el segundo caso, F:595–597 deja vacío el método base y N:235–238 añade la comprobación monetaria. Para related, F:673–674 establece el cálculo interno. El parámetro compute_sql tiene otra finalidad (F:299,471–475).
4. **Lectura de dependencias.** F:515–518 transforma depends y depends_context en atributos internos. F:599–636 da prioridad a _depends cuando es distinto de None, incluso vacío. Trata aparte related y la ausencia de cálculo. Para una cadena busca funciones en _model_classes__ mediante resolve_mro. F:51–64 omite clases sin la clave y detiene el recorrido al encontrar un valor que no satisface callable. Para un invocable directo usa una lista con ese objeto. En ambos casos recoge _depends y _depends_context. Una especificación invocable de dependencias recibe el modelo.
5. **Selección del método.** Para precisar el vínculo basta la llamada de F:2101–2102 y M:4452–4453 a `determine(field.compute, self)`. En F:77–87 se exige un conjunto de registros BaseModel. Para texto se hace `getattr(records, needle)` y se llama al método ligado. Para un invocable directo se pasan los registros como primer argumento. Ambas ramas comprueban `__name__.find('__')`, que da cero si el nombre comienza por dos guiones bajos. Ese caso cae en TypeError. Un objeto invocable sin __name__ o una referencia inexistente pueden fallar antes en el acceso al atributo.

**Deducción.** La lista de funciones inspeccionadas para conocer dependencias no demuestra que se invoquen todas. La búsqueda por nombre depende de las bases de la clase efectiva (C:356–361,382). Con una función directa se conserva la referencia recibida, sin sustituirla mediante una búsqueda homónima. Véase el [diagrama de vinculación](Diagrama.md).

## 3. Método y resultados observados en el código de sale

La clase original contiene un único decorador sobre este método (L:1079–1089).

```python
@api.depends("product_uom_qty", "discount", "price_unit", "tax_ids", "document_tax_mode")
def _compute_amount(self):
    AccountTax = self.env["account.tax"]
    for line in self:
        company = line.company_id or self.env.company
        base_line = line._prepare_base_line_for_taxes_computation()
        AccountTax._add_tax_details_in_base_line(base_line, company)
        AccountTax._round_base_lines_tax_details([base_line], company)
        line.price_subtotal = base_line["tax_details"]["total_excluded_currency"]
        line.price_total = base_line["tax_details"]["total_included_currency"]
        line.price_tax = line.price_total - line.price_subtotal
```

D:209–231 muestra que api.depends asocia metadatos `_depends` a la función. L:243–248 declara también price_tax (Float) y price_total (Monetary) con la misma referencia textual. El método itera sobre self y asigna tres resultados por línea. No retorna un importe para que el campo lo recoja.

|Nivel de evidencia|Información localizada|Fuente|
|---|---|---|
|Dependencias declaradas en sale|product_uom_qty, discount, price_unit, tax_ids, document_tax_mode|L:1079|
|Accesos directos del cuerpo|line.company_id, alternativa self.env.company y lecturas de price_total y price_subtotal tras asignarlos|L:1081–1089|
|Accesos potenciales del auxiliar|tax_ids, product_uom_qty, name, order_id y sus company_id, partner_id, currency_id, currency_rate y document_tax_mode. Puede usar la moneda de la compañía.|L:1055–1065|
|Ramas condicionales|_is_global_discount consulta extra_tax_data. Si no es descuento global se comprueba is_downpayment. Los kwargs pueden sustituir claves antes de delegar a account.tax.|L:1066–1077|
|Salida hacia otro cálculo|_compute_price_reduce_taxexcl declara price_subtotal y product_uom_qty y contempla cantidad cero.|L:1091–1096|

**Deducción.** discount y price_unit aparecen en el decorador sin lectura explícita en esos dos cuerpos de venta. Se entrega la línea a account.tax, por lo que queda abierta su utilización posterior. document_tax_mode de la línea es un related de order_id.document_tax_mode (L:213), ruta usada por el auxiliar. Una lectura de compañía no prueba una dependencia declarada adicional. El origen inmediato del subtotal es el dato fiscal de moneda sin impuestos tras solicitar el redondeo. La fórmula fiscal completa y los importes de registros concretos quedan fuera del estudio.

## 4. Contribuciones disponibles y MRO

**Resultado de búsqueda.** En las rutas y patrones del [inventario](Inventario.md) no se localizó otra redefinición directa de _compute_amount atribuible a sale.order.line. Los métodos homónimos de otros modelos no permiten deducir una extensión. El cuerpo de sale de L:1080–1089 no llama a super().

**Un ejemplo indirecto.** X:6–7,52–57 declara _inherit sobre sale.order.line en sale_loyalty. Su método _prepare_base_line_for_taxes_computation comprueba reward_id y el tipo de recompensa mediante sudo(). Si es descuento, establece `kwargs["special_type"] = "loyalty_discount"`. Delega mediante `super()._prepare_base_line_for_taxes_computation(**kwargs)`.

**Deducción condicionada.** Si participa esa clase y se alcanza su método, super continúa desde su posición en el MRO. Si el argumento llega intacto a L:1070, base_values.update(kwargs) puede sustituir el tipo especial previo. Así puede cambiar una entrada al cálculo sin redefinir _compute_amount. Se desconocen instalación, orden real y efecto numérico.

## 5. Siete unidades de conocimiento

|Unidad|Qué representa en el caso estudiado|Evidencia|
|---|---|---|
|Campo calculado|Descriptor monetario con opciones que identifican cómo obtener su contenido|L:240–242, F:296|
|Función o método|Cuerpo que procesa líneas y asigna tres campos|L:1080–1089|
|Referencia|Nombre compartido por tres descriptores, resoluble sobre el modelo|L:240–248, F:79–82|
|Dependencia declarada|Metadato como discount que figura en el decorador|L:1079, D:227–231|
|Acceso|Lectura posible como line.company_id, sujeta al camino ejecutado|L:1083|
|Asignación|Instrucción que toma total_excluded_currency y lo asigna a price_subtotal|L:1087|
|Valor empresarial|Importe sin impuestos de una línea en su moneda. Su cuantía requiere datos concretos y la lógica que los procese.|L:56–61,1084–1087, N:188–198|

## 6. Hipótesis de producto para Odoo Graph

Estas necesidades candidatas se deducen del caso. No se ha implementado ni validado ninguna funcionalidad.

|Objetivo|Información que convendría reunir|
|---|---|
|Explicar el origen del importe|Línea, moneda, asignación, clave fiscal, pasos de redondeo y evidencia del camino realmente tomado.|
|Identificar la función responsable|Forma de compute, contribuciones al campo, clase efectiva, MRO y método resuelto para esa instalación.|
|Explicar qué utiliza|Separar dependencias declaradas, lecturas posibles, condiciones, auxiliares y lecturas efectivamente observadas.|
|Detectar modificaciones|Comparar versiones y huellas de declaraciones, decoradores, métodos y auxiliares, además de módulos y orden de clases.|
|Proponer un nuevo campo|Precisar unidad, entradas, resultados por registro, tratamiento de casos límite y opciones de almacenamiento, edición, inversa, copia, privilegios y precomputación.|
|Evaluar impacto|Distinguir entradas declaradas y accesos inferidos. Considerar resultados hermanos y consumidores como L:1091–1096. Confirmar por separado cualquier cambio real.|

**Conclusión.** El código permite justificar qué referencia declara sale, qué método ofrece y de dónde toma cada resultado. Para afirmar qué implementación produjo un importe concreto faltan la composición efectiva, el camino recorrido y los datos de esa operación. Las [preguntas abiertas](Preguntas.md) delimitan ese trabajo posterior.
