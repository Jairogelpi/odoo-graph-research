# Inventario de evidencias · INV-01.01.05.01

## Entregables y antecedente

SHA-256 de archivos completos. La última entrada es el informe anterior. El inventario excluye su propia huella.

```text
4724c66ec152b60fd8c47438e16a9b3e4615379d4aa50775767f616a5d9004f5  C:\Users\User\Desktop\INV-01.01.05.01\Informe.md
c6d7b770f3c460d83b3204aef747a5bb91ba03abad85670080db8647df9db002  C:\Users\User\Desktop\INV-01.01.05.01\inspeccion.py
6829a947dd8660172acfc6dea56a39d0be163b71f8b4460fc8afb80f27e470f6  C:\Users\User\Desktop\INV-01.01.05.01\laboratorio.py
763f279ea413af3faf30ffad3c9523f7aaa9a9dae11bb9b0b752e8713140215c  C:\Users\User\Desktop\INV-01.01.05.01\Observaciones.json
e8977761ac5bb9bfc283b8ff412ca9f0410ab4648af9b86b818c3bc075b3d267  C:\Users\User\Desktop\INV-01.01.05.01\Ejecucion.log
edda066b929de35b666a8ca235efff859de694952b3d4fe8a3756ae6898724b1  C:\Users\User\Desktop\INV-01.01.05\Informe.md
```

REA · `inspect_artifact` sobre INV-01.01.05 · `ev_a0ecbf5642e688cf700e99b0d1119394996126354c2bba72248987903d18f116`. La huella del informe precedente coincide con el cálculo local.

REA · `inspect_artifact` sobre la carpeta experimental antes de redactar el informe · `ev_230cb99614960a769e9fae6d854fc043e4ce571f8fbad14efd7f2c2cc5760bd3`. Incluye los dos scripts, el registro y las observaciones. Las identidades de las imágenes Docker, los contadores de PostgreSQL y el resumen SHA-256 del listado de módulos constan en Ejecucion.log:1–13 y Observaciones.json:2610 en adelante. Las claves de clase son etiquetas de la muestra. No se guardan punteros.

## Fuentes de Odoo

Primeras ocho entradas relativas a `/opt/odoo`. A continuación, 53 rutas absolutas observadas desde el cliente desechable y cotejadas por SHA-256 con los montajes de la referencia. Las 53 coincidieron. Las rutas de declaración y las líneas se conservan en Observaciones.json:1130–2554. Un archivo puede contener varias declaraciones. No se incluyen filas empresariales, credenciales ni el volcado de la base.

```text
d37b96c64e21f6be9209655cdcfa3976534370c5030a2b82256167437aa1bde9  PKG-INFO
a05ad54a2f75cb3e43c71564e39339ee3c302cf828fad216340ee7ed807e5c89  odoo/orm/registry.py
c5d1f08d2edf0be0cc6933c75887b6c778aa9f68c7364e3e717901cac834392b  odoo/orm/model_classes.py
87758ad06cd28b24b2c67eb85ff0aa3b47f699c93cb91c60a9981af20547525c  odoo/modules/loading.py
6f219fd607f78fb0d45fffc5492c7d673a2b0db9e04cfb6010f4a9611c66e819  odoo/modules/module.py
e6e4f28f4462aac87e43c70ec62329a588e7b1a54297f5bc95b1242c8bc08e0b  odoo/cli/shell.py
f3b1adfcbb8ab435aff8a48b26b0c6ed9eb95d319a08905379cb05c8bd903353  odoo/tools/config.py
c9712274ba35a28d8de23322dd2fceb30e4bdf2b3488b3455d661d7e3393d27b  odoo/release.py
2fdfc40d7956b00da58cea3ba9c676bc4d389f14a7b37df7764ed4b2f1931889  /opt/odoo/odoo/addons/spreadsheet_sale_management/models/sale_order.py
32ed0ce3797ab9dd355b522b9f71c025c20021639f83b9fdcc2d0e67a5e278a6  /opt/odoo/odoo/addons/sale_purchase_stock/models/sale_order.py
89985b4f06992e16397258106e542e100e0079e1a42a0619726e949d5eee24b9  /opt/odoo/odoo/addons/sale_pdf_quote_builder/models/sale_order.py
a0c0fe668e31d485a33c379742e7740721c88a1b6032ea9f314c760b7825f90f  /opt/odoo/odoo/addons/sale_mrp/models/sale_order.py
95a323d80693cac71f2b4658327906e8418fb6bd5751c6b95e185ef6d0ebf6bf  /opt/odoo/odoo/addons/sale_margin/models/sale_order.py
0731f7ee81052077c096fcc577fb1ef99b7c6eef1580dd0ea238cc29c9e51e53  /opt/odoo/odoo/addons/sale_stock/models/sale_order.py
c742a2ff20b5b9e4b342e45977d2b501f80f24bb9774ea4c4a07f9d3930c6ff8  /opt/odoo/odoo/addons/sale_purchase/models/sale_order.py
51112464bf8abfc64eb0faa5056b05d2d3c9532e211fc63334db683a68dd02a1  /opt/odoo/odoo/addons/sale_management/models/sale_order.py
86fd32bd1ecb60b7e48a8d3319b2d8d6d749f3361496864f60e0d9658db98480  /opt/odoo/odoo/addons/sale_edi_ubl/models/sale_order.py
a1dada346e89c02b571e0d9dd5c48598696351313dbeb375fce16602d690a33a  /opt/odoo/odoo/addons/sale_crm/models/sale_order.py
c65022cfe5c82715556dce71e299dcc2c0de341ada8f62597e2c526d733bf6fd  /opt/odoo/odoo/addons/sale_account_accountant/models/sale_order.py
37cc40dcae9298fa0584c0f648a91843aa10b7235d606785f42eddc96cbb6c06  /mnt/extra-addons/odoograph_capture_lab/models.py
e08e3cdec2910f4308319a5b63c6d0f13212fa5a1632919caef93754f0c8666b  /opt/odoo/odoo/addons/sale/models/sale_order.py
0a2e01f5b7cc8367085a1f4b66a8d3a80663785b9bed5787d3551e03941badd7  /opt/odoo/odoo/orm/models.py
5f8e905ca2a793dbe59e136bbf094bc0294d6492338715be8aa11e25c7c66c7e  /opt/odoo/odoo/addons/account/models/account_document_import_mixin.py
a4485fb1e9b70df24c031084c014521fac7f733be3fbd18fba00b613fec150b5  /opt/odoo/odoo/addons/phone_validation/models/mail_activity_mixin.py
abf0d532b30ed5d9ac7b412ec1d035f3703bec012463f91cd798fbf302cc4e2d  /opt/odoo/odoo/addons/calendar/models/mail_activity_mixin.py
120efde7125258928a8beaadcb516051e355c7ca76e6912a5efc9ce1027f1eff  /opt/odoo/odoo/addons/mail/models/mail_activity_mixin.py
bb97986d33f41eb4e0a72836ad25e30215d86a8aeb85e4aa1306ab8eed7ebce8  /opt/odoo/odoo/addons/mail/models/mail_thread_subject_suggested.py
e71d5478dab5d12e4ce4b29e51d67c530b0d6287d5ee23f126aa24dfa7867d99  /opt/odoo/odoo/addons/account_reports/models/mail_thread.py
bd91e907aaff01b1fc0baf745c89ee09419801b72b776772dede9cdb2f3e3da9  /opt/odoo/odoo/addons/web_studio/models/mail_thread.py
85e79ccc883f07e7c6650026ea2ee72100bf0d4d6c45eb9cfbc0802de89f5308  /opt/odoo/odoo/addons/sms/models/mail_thread.py
70b894b0d9b5d7422c04907465d7dc9c04b2a98740ba309ebc9d8bffff9b6530  /opt/odoo/odoo/addons/portal/models/mail_thread.py
369176d9a60e38f83b3f467ce330ee1bd4ac8a87f822221ce03ffdf63531a084  /opt/odoo/odoo/addons/mail_mobile/models/mail_thread.py
6146b1fca4d2e56af13bc1a8fd976380c560b4f9644a116f3f762b12ef552a0b  /opt/odoo/odoo/addons/ai/models/mail_thread.py
2c645b7fb46aa0a8d11473dee03433e27d44b54f114f52d4bad070e053545668  /opt/odoo/odoo/addons/mail/models/mail_thread.py
72af6aef39a04d967bfc18c9b82b542f0f5bba45c6d54478deeaee7c0b61b9a6  /opt/odoo/odoo/addons/mail/models/discuss/bus_listener_mixin.py
bb9f551e3df4ee7763a9a68c0f84dcdb43a217dbe007dd236cf3923d2da4c14b  /opt/odoo/odoo/addons/bus/models/bus_listener_mixin.py
fc11e0fda4c06fcd76920a013dd42a63a31c5137ed9adeebbf0df71b3014c445  /opt/odoo/odoo/addons/mail/models/mail_track_mixin.py
24b44fd5f5493fb1236eec8916d297d91c348800fda8191e7a966f989e5f2962  /opt/odoo/odoo/addons/portal/models/portal_mixin.py
4a2099d0c8f8a357f8625c4abd6b6a5a5ccbee6a7a7a6f20d0a89aa1688577e6  /opt/odoo/odoo/addons/account/models/product_catalog_mixin.py
eb2a1c807647b5b8e2dad0b77180c57896aadb9bb7e48427543623aae159db37  /opt/odoo/odoo/addons/product/models/product_catalog_mixin.py
66b29ce9ffc1a513370e7d610f98746218d5eaa8bde28627c5aa7ea81152ad86  /opt/odoo/odoo/addons/utm/models/utm_mixin.py
802e9125caef84962a75574fdfa78cdc4b2310206ca63564b64c2d9722a47610  /mnt/extra-addons/odoograph_causal_lab/models.py
cac49425386dde7b4501aa0c9d1e02519630bdf823d35763c8fc2103bce49127  /opt/odoo/odoo/addons/web_studio/models/models.py
3bb87eef8097bb14735b4cf0431fe11dbbd2104079b6ed5be204bc317f783d56  /opt/odoo/odoo/addons/web_studio/models/ir_ui_view.py
7e2105a40b6250e8b6d23e1f6a026e865d4724b3b088dacf8ce88b13cbd98d67  /opt/odoo/odoo/addons/web_studio/models/ir_model.py
fdd219a67ef357a6ee0d56e79f469cb1d11d8b9c5b273d828aba5434297e4418  /opt/odoo/odoo/addons/hr_gantt/models/models.py
fbdf40a30d315dc764197e507d9d4851c6c1715273096fdd78c37069da2a7f3e  /opt/odoo/odoo/addons/hr/models/models.py
a51eacddb4204e6ba6cf2cf56ea2c010164097402a781dc5f8463c4a80df1a9e  /opt/odoo/odoo/addons/ai_fields/models/models.py
6b49a2b0ff7a3cef8a920aed18bcb41ac85ca663a11f8a0696f613eb0eb184bb  /opt/odoo/odoo/addons/phone_validation/models/models.py
5c0c10017bff4bccd1aaf72fb8a205e033a8c936e8dcdaa0f49ba180177a12ea  /opt/odoo/odoo/addons/ai/models/models.py
ec4b9e286ea6e76cb3263fc6594483fb0f68d9d4ecb5faf29d638d65382012a4  /opt/odoo/odoo/addons/web_map/models/models.py
27f5e7fc161aea89e09873ea098922d13dbe2f68af9d978e5990a0e7c00936d6  /opt/odoo/odoo/addons/mail/models/models.py
02a3fd2a4376a5b29e47925629d3dabe3a59207707ed66adfc5bfabfac69ce7e  /opt/odoo/odoo/addons/html_editor/models/models.py
6d2da1a9b7dbb8ed4840e82544f23f6e48f855dfb041d1faa6cc1cd51e8e42c8  /opt/odoo/odoo/addons/web_hierarchy/models/models.py
832d38b38cb6b928b589f2f58cd5f6d4d0b6b20735214f6994c40b9fbdb519f4  /opt/odoo/odoo/addons/web_grid/models/models.py
63838c0aa9fcc31228b720c482548bb60d4af3ed2c9e7b544108c670c05f9637  /opt/odoo/odoo/addons/web_gantt/models/models.py
f26b0489a5152e0784c648c45cac9904271d2f307122a295ae8b309cf95aabf9  /opt/odoo/odoo/addons/web_cohort/models/models.py
dd07ecc771808c654ad7387270313778d8b796ebe47ff12967232c72e523f016  /opt/odoo/odoo/addons/base_import/models/base_import.py
022bc03f944a03e3956ee89473599eabc7cff5876134720e40e3014a0f61b003  /opt/odoo/odoo/addons/web/models/models.py
dd3db2a9e8cde119b619b1f4e39d44123fff9b7a053d032d2517437d960aa6b9  /opt/odoo/odoo/addons/base/models/ir_ui_view.py
f1c8cf35ace895fad7b6c250c36b30c6ea0252f48cd305a8cec04c7d1fbbe5f3  /opt/odoo/odoo/addons/base/models/ir_model.py
```

