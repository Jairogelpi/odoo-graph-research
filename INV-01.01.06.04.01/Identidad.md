# Identidad de objetos en un proceso

A designa inv604a y B designa inv604b. Se mantuvieron vivos ambos registros. Las etiquetas identifican papeles en la prueba. Las comparaciones de identidad usan `is` en inspeccion.py:60–110. El JSON guarda resultados booleanos, sin direcciones. Véanse Observaciones.json:196–1524 y 1525–1590.

## Observación dinámica

A y B tienen registros, clases efectivas de sale.order y mapas `_fields__` distintos. Las clases Python declarantes y sus cuatro objetos de campo coinciden por pares entre A y B.

|Campo de sale.order|Declaraciones en orden deducido, posición MRO|Efectivo is declaración en cada registro|Efectivo A is B|Tipo Python A is B|En vars de la clase efectiva|Clave reconstruida en caché|
|---|---|---|---|---|---|---|
|name|N1 (13)|Sí|Sí|Sí|Ausente|Ausente|
|expected_date|N2 (13), S2 (6)|No, no|Sí|Sí|Sí, mismo objeto|Sí, mismo objeto|
|show_sol_numbers|N3 (13)|No|No|Sí|Sí, mismo objeto|Ausente|

N1, N2 y N3 pertenecen a `odoo.addons.sale.models.sale_order.SaleOrder` (N:34–35). S2 pertenece a `odoo.addons.sale_stock.models.sale_order.SaleOrder` (S:16–17). Cada declaración está directamente en el diccionario de su propietaria. Los tipos de las declaraciones coinciden por nombre cualificado con los de sus respectivos campos efectivos. [Procedencia](Procedencia.md) enumera todos sus argumentos. D pertenece a `odoo.addons.sale.models.res_company.ResCompany` (A:12–13,77–79, posición 8).

|Nombre técnico|Clase en odoo.orm y tipo Odoo|_module / _modules en orden|_args__|_base_fields__|_shareable|
|---|---|---|---|---|---|
|name|fields_textual.Char · char|sale / (sale,)|Local, seis argumentos N1|Heredado ()|Heredado True|
|expected_date|fields_temporal.Datetime · datetime|sale_stock / (sale, sale_stock)|Heredado None|Heredado ()|Heredado True|
|show_sol_numbers|fields_misc.Boolean · boolean|sale / (sale,)|Heredado None|Local (N3,), identidad verificada|Local False|

En los tres efectivos, `model_name` vale sale.order y `_setup_done` vale True. Ambos son locales, como `name`, `_module`, `_modules` y las propiedades examinadas. `type` procede de la clase concreta. Los demás valores heredados de la tabla proceden de `odoo.orm.fields.Field`. Las listas JSON representan también tuplas (inspeccion.py:34–41).

Los tres están en `_fields` y `_fields__` y ambas consultas dan el mismo objeto por nombre dentro del registro. La búsqueda estática del descriptor coincide en los tres casos. En name se accede por herencia. La función default es idéntica a la de N1 y entre registros. El destino de N3 es idéntico al campo efectivo de res.company en cada registro y también entre registros. Se comparó por separado del campo relacionado.

## Interpretación y límites

Las cuatro declaraciones tienen `_shareable` True, True, True y False en orden N1, N2, S2, N3. El recuento global de SHARED_FIELD_CACHE pasó de 0 a 2958 tras A y seguía en 2958 tras B (Ejecucion.log:12–14). Las tres instantáneas dan la misma columna de caché al consultar `('sale.order', tuple(declaraciones))` con get. Es una caché débil (C:34–35, W:92–97). Ni su tamaño ni la identidad final prueban qué consultas internas acertaron. No se instrumentaron llamadas ni se forzó la recolección. La igualdad de las capturas de A se refiere a datos serializados, sin comparación temporal directa de todos sus objetos.
