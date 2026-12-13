# Inventario de evidencias · INV-01.01.06.04.01

## Archivos entregados

SHA-256 de los bytes guardados junto a este documento. El inventario se excluye de su propio cálculo. Ejecucion.log:1,16 registra las huellas de la predicción previa y de la captura. Observaciones.json:1591–1595 permite contrastar los tres archivos de declaraciones leídos por el cliente.

```text
22dabd39bf431fd659604312a02ef885ea9a640052b020f0916745584967e95d  Ejecucion.log
4efb48f007f75c9b96da968306cb4ee1d455cf4b707f5428308d051b8ed89581  Hipotesis.md
48d56c6218cd16d9fbd76d45e87a04596512d6930d60df1f38ae33b5864043a3  Identidad.md
e7a73e1edd649bfc580e0fc17337f751a4336c6ccf7d074acfaeb88d646c12a5  Informe.md
0219c598f25a61d7edc7ae67d913ea19e205d5a644dfa7b1c3c01900d845be4d  inspeccion.py
7f12cbd064f68a14918a9781c329795ca2d39d9017a3a7684b7006c55d242f1b  laboratorio.py
297f688e40b150b68faff878f4459f874b2974606bb133c28ca2b4f344827102  Observaciones.json
0e2f82a6bd04861db481898919c99ec96a7334b2d21327c495b896ae965bc918  Predicciones.json
0ddf532b61021dde988883da9bbe3fa899a50f83b4c7e3f54a2419d9e224561b  Procedencia.md
1d26f4edc39d9732f53613959d11c34dd6f9d233a547871d439446a88a7c0fb2  Seguridad.md
```

## Fuentes de referencia

Rutas relativas a /opt/odoo del volumen odoo20_src salvo la ruta absoluta de Python. Se recalcularon las trece huellas del inventario de INV-01.01.06.04 y las dos de carga de INV-01.01.05.01, todas coincidentes. Las letras son claves de cita. Se incluyen archivos de contexto para continuidad de versión.

```text
P d37b96c64e21f6be9209655cdcfa3976534370c5030a2b82256167437aa1bde9  PKG-INFO
F 990bc91296bba15e52a63dad0dda583a537f5acf08cd6a2c91403fa852929dac  odoo/orm/fields.py
C c5d1f08d2edf0be0cc6933c75887b6c778aa9f68c7364e3e717901cac834392b  odoo/orm/model_classes.py
R a05ad54a2f75cb3e43c71564e39339ee3c302cf828fad216340ee7ed807e5c89  odoo/orm/registry.py
M 0a2e01f5b7cc8367085a1f4b66a8d3a80663785b9bed5787d3551e03941badd7  odoo/orm/models.py
T 47cf0399d66df388cffb87e5cf2b9c992e08df038e34052dfbec63dd85c5bf4c  odoo/orm/fields_textual.py
D 6c0ea35b1c29142ec8ee2ab6fe7fcfaeceb39d6fa42f7d55c924d16b49967aa1  odoo/orm/fields_temporal.py
B 55c5088053d74c3b69c6a515e2096ed26a0542e43646bc036888a19de1111598  odoo/orm/fields_misc.py
N e08e3cdec2910f4308319a5b63c6d0f13212fa5a1632919caef93754f0c8666b  odoo/addons/sale/models/sale_order.py
S 0731f7ee81052077c096fcc577fb1ef99b7c6eef1580dd0ea238cc29c9e51e53  odoo/addons/sale_stock/models/sale_order.py
A ab74acfe7b1e22f117d89360b879a4ab91f83cd9ceb79181dafb321faf0faa46  odoo/addons/sale/models/res_company.py
I f1c8cf35ace895fad7b6c250c36b30c6ea0252f48cd305a8cec04c7d1fbbe5f3  odoo/addons/base/models/ir_model.py
W 56f8d313fb74019e53eb9287400702fbce788b7fe30e097b0b6e06296f3f080c  /usr/lib/python3.12/weakref.py
87758ad06cd28b24b2c67eb85ff0aa3b47f699c93cb91c60a9981af20547525c  odoo/modules/loading.py
6f219fd607f78fb0d45fffc5492c7d673a2b0db9e04cfb6010f4a9611c66e819  odoo/modules/module.py
```

Los identificadores SHA-256 de imágenes y la huella del listado ordenado de nombre, estado y versión de módulos constan en Ejecucion.log:2,7 y Observaciones.json, bloque control. La huella del listado solo cubre esas columnas. No se conserva copia de las bases.
