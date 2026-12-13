# INV-01.01.06.05.04.02 · Inventario

[Informe](Informe.md) · [Diagrama](Diagrama.md) · [Matriz](Matriz.md) · [Protocolo previo propuesto](Protocolo.md)

Corte documental del 12 de diciembre de 2026. Se leyó la distribución local en odoo20_app bajo /opt/odoo/odoo. En release.py:15–17,43 figura la serie 20.0 con sufijo +e-20261202. El procedimiento de REA para fuentes disponibles remite a la lectura directa. Se usaron búsquedas textuales, numeración de líneas y sha256sum sin ejecutar Odoo ni acceder a sus bases. El protocolo es una propuesta sin datos experimentales. Las citas identifican el código fuente, no una clase efectiva observada.

|Clave|Ruta relativa|Objeto|
|---|---|---|
|F|orm/fields.py|Conversión, caché, descriptor y despacho|
|M|orm/models.py|Validación, write, create, modified y SQL|
|N|orm/fields_numeric.py|Float y Monetary|
|C|orm/model_classes.py|Orden de campos y composición|
|R|orm/registry.py|Grupo por compute|
|E|orm/environments.py|Protección, colas, sincronización y transacción|
|D|sql_db.py|Cursor y cierre de conexión|
|S|addons/sale/models/sale_order.py|Caso de Ventas|
|V|addons/sale/views/sale_order_views.xml|Condición de vista original|
|H|addons/mail/models/mail_thread.py|Delegación y seguimiento|
|B|addons/base/models/res_partner.py|Referencia compartida|
|I|addons/l10n_in/models/res_partner.py|Extensión con delegación|

Las huellas de release.py, F, M, N, C, S y V coinciden con el [inventario de vinculación](../INV-01.01.06.05.04.01/Inventario.md). R, E y D coinciden con el [inventario de la reconstrucción causal](../INV-01.01.06.05.03.02/Inventario.md). Se incluyen también H, B e I.

## SHA-256 de las fuentes

```text
c9712274ba35a28d8de23322dd2fceb30e4bdf2b3488b3455d661d7e3393d27b  release.py
990bc91296bba15e52a63dad0dda583a537f5acf08cd6a2c91403fa852929dac  orm/fields.py
0a2e01f5b7cc8367085a1f4b66a8d3a80663785b9bed5787d3551e03941badd7  orm/models.py
a500f6a6af5426b4e1f6122c78d0d2fc2e651b674af094d4a7b1132b05951140  orm/fields_numeric.py
c5d1f08d2edf0be0cc6933c75887b6c778aa9f68c7364e3e717901cac834392b  orm/model_classes.py
a05ad54a2f75cb3e43c71564e39339ee3c302cf828fad216340ee7ed807e5c89  orm/registry.py
a249c04eee0146804cd084b10593b0e7252e4a1419aceb65da1374860c586ec5  orm/environments.py
9e89344d35bf05ba15d823400c11f4b29988d76dfbfad224653bda85fbf023a0  sql_db.py
e08e3cdec2910f4308319a5b63c6d0f13212fa5a1632919caef93754f0c8666b  addons/sale/models/sale_order.py
fd0fde8a8b19ddf836587b206d9e70adc72c372dececc871c9cf744b4938031b  addons/sale/views/sale_order_views.xml
2c645b7fb46aa0a8d11473dee03433e27d44b54f114f52d4bad070e053545668  addons/mail/models/mail_thread.py
9aa94d96f56511ec1b3c24f4a15ec8c8ee0241e10e2c73090e0f38190af530f1  addons/base/models/res_partner.py
d98ef96d3d296535ab7ecb4751f630eed3a4dcb010a41242cd38549eb733d817  addons/l10n_in/models/res_partner.py
```

## SHA-256 de los documentos

Se cotejaron los cinco maestros anteriores con el corte de vinculación antes de conservarlos en Corte_anterior. Las rutas ascendentes corresponden a los maestros actualizados. Se excluye este inventario de su propia lista.

```text
574ff4fe10d1df8c0831c7d9fe2a909f229acdecce7f4a82520a1cd34d3a9b9c  Informe.md
a7a8caea99f644587c21724c7092daa53c9c408f44d3899374537566f235eb9f  Diagrama.md
91d71aac44be48418f3af6f533aaa064a2ea93763066a1c6c9c8efd5ada63716  Matriz.md
2ca9e3c676bcd78afcd5b4a44ce4643820050a33c9e411fce676e6c3e5e6c4eb  Protocolo.md
38ddddc07999d47f1a5286d7651d036479098b84220bf0d80476a5d7c21c4620  Corte_anterior/PRODUCT.md
1bc41cb89a7ff86e4e7acc3ca2c87edebcba277f0c19c6ebd0d6242468939d24  ../PRODUCT.md
a70bcd86f7593e9694ddf898247f47dd63345a22b343e9c3dd2f9976d8105454  Corte_anterior/RESEARCH_MAP.md
d2f0774b2d599209d55b8c82e31933d28bd9b3a205949cab929cc14ded34a85b  ../RESEARCH_MAP.md
600c0a29283f083af7a8032d0b0bc09680ae169a806883e94f93f4924df448d6  Corte_anterior/KNOWLEDGE_REGISTER.md
25f5d0c852c59eccd60d62656488031f39e29dccab74679e3580ee8b872771e5  ../KNOWLEDGE_REGISTER.md
1a026e1aed0fe08db481e4f5d5138c28870e0068049317e6ad33b16ed2db80e5  Corte_anterior/COVERAGE_MATRIX.md
29a64943d0a04f1fe823f8956b99bc9845408f1f80bc1d8aed997b5b9fd2cca2  ../COVERAGE_MATRIX.md
f3ab277444108a8e53a281987a86b9ba9be46f5366916d7350d51f62841b3122  Corte_anterior/OPEN_QUESTIONS.md
c20e09515f4f24e93e37f417dfa539be7b4e94bfc688dbabf5202aa56a4a6fa6  ../OPEN_QUESTIONS.md
```
