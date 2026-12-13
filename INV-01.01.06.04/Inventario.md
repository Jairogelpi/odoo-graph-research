# Inventario de evidencias · INV-01.01.06.04

**12 de diciembre de 2026.** Fuentes leídas desde el contenedor existente `odoo20_app`. P:2–3 identifica el paquete `odoo 20.0+e.20261202`. Rutas relativas a `/opt/odoo`, salvo W, que es la biblioteca estándar local de Python. La evidencia es estática. Los valores empresariales y el contenido de registros y cachés en ejecución no fueron observados.

## Fuentes completas y SHA-256

La primera columna identifica los archivos citados. La segunda indica el sufijo de la fase INV-01.01 utilizada para el cotejo. Se consultaron los inventarios de 06.03, 06.02 y 05.01 y el informe de 02. Coincidieron las once huellas reutilizadas. Se incorporan dos nuevas. Los archivos se leyeron con utilidades de texto y se verificaron con `sha256sum`.

```text
P 06.03 d37b96c64e21f6be9209655cdcfa3976534370c5030a2b82256167437aa1bde9  PKG-INFO
F 06.03 990bc91296bba15e52a63dad0dda583a537f5acf08cd6a2c91403fa852929dac  odoo/orm/fields.py
C 06.03 c5d1f08d2edf0be0cc6933c75887b6c778aa9f68c7364e3e717901cac834392b  odoo/orm/model_classes.py
R 06.03 a05ad54a2f75cb3e43c71564e39339ee3c302cf828fad216340ee7ed807e5c89  odoo/orm/registry.py
M 06.02 0a2e01f5b7cc8367085a1f4b66a8d3a80663785b9bed5787d3551e03941badd7  odoo/orm/models.py
T 06.03 47cf0399d66df388cffb87e5cf2b9c992e08df038e34052dfbec63dd85c5bf4c  odoo/orm/fields_textual.py
D 06.03 6c0ea35b1c29142ec8ee2ab6fe7fcfaeceb39d6fa42f7d55c924d16b49967aa1  odoo/orm/fields_temporal.py
B 02 55c5088053d74c3b69c6a515e2096ed26a0542e43646bc036888a19de1111598  odoo/orm/fields_misc.py
N 06.03 e08e3cdec2910f4308319a5b63c6d0f13212fa5a1632919caef93754f0c8666b  odoo/addons/sale/models/sale_order.py
S 06.03 0731f7ee81052077c096fcc577fb1ef99b7c6eef1580dd0ea238cc29c9e51e53  odoo/addons/sale_stock/models/sale_order.py
A nueva ab74acfe7b1e22f117d89360b879a4ab91f83cd9ceb79181dafb321faf0faa46  odoo/addons/sale/models/res_company.py
I 05.01 f1c8cf35ace895fad7b6c250c36b30c6ea0252f48cd305a8cec04c7d1fbbe5f3  odoo/addons/base/models/ir_model.py
W nueva 56f8d313fb74019e53eb9287400702fbce788b7fe30e097b0b6e06296f3f080c  /usr/lib/python3.12/weakref.py
```

## Localización de la evidencia

| Clave | Líneas | Objeto de estudio |
|---|---|---|
| P | 2–3 | Nombre y versión del paquete |
| C | 34–35,147–152,192–204 | Caché débil, retirada de atributos y creación del mapa y su vista |
| C | 321–350,373–447 | Orden de las pasadas, recopilación y elección de objeto |
| C | 449–494,543–564,628–666 | Marcas de modelo, configuración, errores, incorporación y retirada |
| F | 274–281,327–329,375–434 | Valores de clase, argumentos, identificación y descarte |
| F | 440–463,476–484,522–547 | Procedencia, atributos y preparación local |
| F | 554–597,642–719,883–884,905–908 | Marcas del campo, validadores, destino relacionado y campo base |
| R | 467–474,505–599 | Preparación completa, invalidación parcial y operaciones posteriores |
| M | 247–253,396–397,521–528 | Colecciones, parámetro adicional y llamada posterior |
| T, D, B | T:28–38,495,520–534 · D:29,206 · B:21–25 | Tipos Char, Datetime y Boolean |
| N | 34–35,64–75,379,457–463 | Tres declaraciones de Ventas y acceso a la empresa |
| S | 16–17,41–44 | Aportación adicional de Inventario |
| A | 12–13,77–79 | Declaración del destino en res.company |
| I | 579–580,1586–1587 | Comprobación base del nombre de campo manual |
| W | 92–97 | Duración de las entradas de WeakValueDictionary |

## Entregables

Las transcripciones de C:628–652 y N:379 se contrastaron línea por línea con la fuente. El diagrama se comprobó como XML y se revisó el ancho de sus textos. La matriz describe once comprobaciones futuras sin ejecutarlas. Las huellas locales se calcularon con `Get-FileHash` y excluyen el inventario que las contiene.

```text
ccaeb86a082094b076cdf580294afe36bcf9d6e0c5903f449140f7a884c5269b  Comparativa.md
66785068945e69bb1d45886ca2e9f4fd9fc0a0f17f2d2611cacd03e6baf79aef  Informe.md
ecda9d75669a6fb61aaba1587a278b09e4f1b6560f2c689e1e9079ac4738a756  Matriz.md
b70d843e95044c09b1fc1c53572719097fd1fb36a8f9e1696faed94955aae033  Ciclo.svg
```

