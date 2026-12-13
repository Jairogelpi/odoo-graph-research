# Inventario de evidencias · INV-01.01.06.05.01

[Informe](Informe.md) · 12 de diciembre de 2026 · Lectura estática

## Fuentes

Raíz /opt/odoo del contenedor local odoo20_app. P:2–3 identifica odoo 20.0+e.20261202. Las citas usan clave y línea física desde 1, con intervalos inclusivos. Se aplicó sha256sum directamente a los archivos. P, F, M y C coinciden con Desktop/INV-01.01.06.04.01/Inventario.md. N, D, L y X se incorporan a esta fase. La segunda lectura de las ocho huellas coincidió.

```text
P  d37b96c64e21f6be9209655cdcfa3976534370c5030a2b82256167437aa1bde9  PKG-INFO
F  990bc91296bba15e52a63dad0dda583a537f5acf08cd6a2c91403fa852929dac  odoo/orm/fields.py
M  0a2e01f5b7cc8367085a1f4b66a8d3a80663785b9bed5787d3551e03941badd7  odoo/orm/models.py
C  c5d1f08d2edf0be0cc6933c75887b6c778aa9f68c7364e3e717901cac834392b  odoo/orm/model_classes.py
N  a500f6a6af5426b4e1f6122c78d0d2fc2e651b674af094d4a7b1132b05951140  odoo/orm/fields_numeric.py
D  c03349d08454da15eae8d8f7f81bc7f0050affb6f513020f9033258429afb865  odoo/orm/decorators.py
L  af7fc70b9b9f8447c8461243f37e363a400397c988f54b7f9fc8fcfc3a1f30a4  odoo/addons/sale/models/sale_order_line.py
X  1747e8f8e88757b6aa8ce6e3f205728791ebe388e3ff64b7dca4907c8667c8e6  odoo/addons/sale_loyalty/models/sale_order_line.py
```

|Clave|Pasajes principales|
|---|---|
|P|2–3, paquete y versión|
|F|51–87, resolución y llamada. 212–251, documentación. 289–311,327–329, parámetros. 418–434,445–531, preparación. 557–636,673–674, configuración y dependencias. 934,958–962,986–987, límite de precompute. 2084–2102, enlace al modelo.|
|M|4452–4453, referencia recibida por determine|
|C|355–361,382, bases y clases de definición|
|N|188–208,227–238, tipo monetario y moneda|
|D|209–231, decorador depends|
|L|12–17,56–61,213,240–248, modelo y campos. 1048–1096, auxiliares, decorador, asignaciones y consumidor inmediato.|
|X|6–7,52–57, extensión del auxiliar|

## Búsqueda de contribuciones

Búsqueda recursiva de texto en archivos *.py bajo /opt/odoo/odoo/addons y /mnt/extra-addons. Se examinaron nombres de métodos y asignaciones, se cruzaron los archivos candidatos con menciones de sale.order.line y se revisaron las declaraciones relevantes. Patrones representativos de grep -E empleados en la búsqueda:

```text
def +_compute_amount *\(|^ +_compute_amount *=
def[[:space:]]+_compute_amount[[:space:]]*\(|^[[:space:]]*_compute_amount[[:space:]]*=|def _prepare_base_line_for_taxes_computation\(|^[[:space:]]+price_subtotal[[:space:]]*= fields\.
```

La única definición directa localizada para el modelo fue L:1080. X:52 es una contribución al auxiliar. La búsqueda textual puede omitir nombres dinámicos, alias, herencia indirecta, sintaxis repartida en varias líneas o código de otras rutas. No acredita instalación, MRO efectivo ni ausencia universal de extensiones. No se generó un extractor ni se consultó el estado de ninguna base.

## Documentos

SHA-256 de los cuatro documentos complementarios. Se excluye este inventario de su propio cálculo.

```text
63465ec0ea93226f161e6474a3f5b207ec8b2d099741bfc06a0961f348a0ecf2  Diagrama.md
519d7492c068717db4d0381ea06f1440b2e4aed3a4e7948bf1ecb2d4dbda6415  Informe.md
dd22235088fe86cd549f586576c8f706733f478fad055cd6c32ccef544ac56da  Preguntas.md
de4d0f433bc79422479f2c6ced38f4b7bc4f9ab6c7b935d4137ac8629617ffcc  Propiedades.md
```
