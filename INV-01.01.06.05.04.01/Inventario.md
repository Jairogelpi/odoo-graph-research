# INV-01.01.06.05.04.01 · Inventario de evidencias

[Informe](Informe.md) · 12 de diciembre de 2026 · Distribución local Enterprise 20.0+e.20261202. Serie y sufijo en release.py:15–17 y 43. El sufijo literal es +e-20261202. Se identifica el contenido por archivo.

## Fuentes de solo lectura

Contenedor odoo20_app, raíz /opt/odoo/odoo. Lectura de texto con grep, nl y sed, huellas mediante sha256sum. La guía REA remite al análisis directo cuando se dispone del código fuente. No se realizó inspección de procesos, carga de Odoo, acceso a bases ni ejecución de los métodos estudiados.

|Clave|Archivo y tramos principales|
|---|---|
|F|orm/fields.py · 67–87, 100–103, 255, 300, 310, 327–329, 394–463, 477–493, 522–531, 673–676, 1675–1692, 1994–2030, 2084–2111|
|C|orm/model_classes.py · 373–447 y 628–652|
|M|orm/models.py · 3805, 3846–3854, 3873–3911, 3932–3987, 4138–4162, 4202–4218 y 4452–4453|
|N|orm/fields_numeric.py · 188–208 y 271–290|
|S|addons/sale/models/sale_order.py · 34–35, 146–161, 201–208, 351–353, 530–548, 584–586, 741, 1286–1292, 1367–1370, 1501–1504 y 2619–2629|
|L|addons/sale/models/sale_order_line.py · 151 y 653–684|
|Vista|addons/sale/views/sale_order_views.xml · 1030–1043|
|Contraste|addons/account/models/account_move.py · 573–577 y 2738–2756|
|Homónimo|addons/sale/wizard/payment_link_wizard.py · 8–13|

F, C, M, N, S y L coinciden por SHA-256 con el [inventario anterior](../INV-01.01.06.05.03.02/Inventario.md). Se buscaron en addons y /mnt/extra-addons archivos Python con los patrones literales de definición de _inverse_prepayment_amount y de asignación prepayment_amount = fields. Aparecieron S:154,543 y el homónimo del asistente. La búsqueda textual no descarta otras grafías, composición dinámica ni modificaciones en una base. No se deduce de ella qué módulos están activos.

### SHA-256 de las fuentes

```text
c9712274ba35a28d8de23322dd2fceb30e4bdf2b3488b3455d661d7e3393d27b  release.py
990bc91296bba15e52a63dad0dda583a537f5acf08cd6a2c91403fa852929dac  orm/fields.py
c5d1f08d2edf0be0cc6933c75887b6c778aa9f68c7364e3e717901cac834392b  orm/model_classes.py
0a2e01f5b7cc8367085a1f4b66a8d3a80663785b9bed5787d3551e03941badd7  orm/models.py
a500f6a6af5426b4e1f6122c78d0d2fc2e651b674af094d4a7b1132b05951140  orm/fields_numeric.py
e08e3cdec2910f4308319a5b63c6d0f13212fa5a1632919caef93754f0c8666b  addons/sale/models/sale_order.py
af7fc70b9b9f8447c8461243f37e363a400397c988f54b7f9fc8fcfc3a1f30a4  addons/sale/models/sale_order_line.py
fd0fde8a8b19ddf836587b206d9e70adc72c372dececc871c9cf744b4938031b  addons/sale/views/sale_order_views.xml
d690dbd40adbad48384494c6570977682629940c5d21da46bf7fdb6f54bb8c1d  addons/account/models/account_move.py
cbcfc7b7b90034458c1b88b9ffb5d05c851848e824c46e2e4c3d95b4bef834e9  addons/sale/wizard/payment_link_wizard.py
```

## Documentos al cierre

Se verificaron los cinco maestros anteriores frente al [inventario de EXP-5302](../INV-01.01.06.05.03.02/Validacion/Inventario.md) antes de actualizarlos. Corte_anterior conserva sus bytes originales. Las rutas ascendentes son los maestros tras la actualización. Se excluye este inventario de su propia lista.

```text
e8459804b826cc1060dcbbefc040163065545503acf9e9532acba57ca41ea7f9  Informe.md
d58e409be350574ff8370f4fb0df578480a4ffe464fb92ae7b5c6c45f20f1a34  Corte_anterior/PRODUCT.md
38ddddc07999d47f1a5286d7651d036479098b84220bf0d80476a5d7c21c4620  ../PRODUCT.md
d402fc05a2224b55a8ddc182c757a424a47be5a879d922767edf64c0f01533cd  Corte_anterior/RESEARCH_MAP.md
a70bcd86f7593e9694ddf898247f47dd63345a22b343e9c3dd2f9976d8105454  ../RESEARCH_MAP.md
476e5e27074fb52387de7f9f1ec3715ff30f74a6a7274f509a8f42773ab5bf12  Corte_anterior/KNOWLEDGE_REGISTER.md
600c0a29283f083af7a8032d0b0bc09680ae169a806883e94f93f4924df448d6  ../KNOWLEDGE_REGISTER.md
8eedee6af767de2a61f20edf1092cd117f33efb208db02e65d982fd141c46ebc  Corte_anterior/COVERAGE_MATRIX.md
1a026e1aed0fe08db481e4f5d5138c28870e0068049317e6ad33b16ed2db80e5  ../COVERAGE_MATRIX.md
78273d8fd4cb40ff3a3bce821d467958797df663ec0dd582b93074f346d092db  Corte_anterior/OPEN_QUESTIONS.md
f3ab277444108a8e53a281987a86b9ba9be46f5366916d7350d51f62841b3122  ../OPEN_QUESTIONS.md
```
