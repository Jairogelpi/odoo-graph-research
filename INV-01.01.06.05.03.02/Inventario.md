# Inventario · INV-01.01.06.05.03.02

[Informe](Informe.md) · [Diseño previo](Diseno.md) · [Recorte de evidencia](Evidencias_F.json)

**Alcance.** Solo lectura de archivos y preparación documental. No se abrió ningún registro, no se consultó PostgreSQL ni se ejecutaron ensayos. Los 16 códigos EXP son propuestas. Las hipótesis corresponden a este corte del diseño. Cualquier alteración requiere otra versión y una explicación de los cambios antes de ejecutar.

## Evidencia histórica

Rutas relativas a odoo_research. EV-05302-M es la primera captura de la lista siguiente. EV-05302-F es la segunda. Los eventos EV-05302-41, 47 y 55 proceden de casos.F con sus respectivos n. El recorte es una reserialización de esos objetos completos. El documento original conserva el contexto.

```text
297f688e40b150b68faff878f4459f874b2974606bb133c28ca2b4f344827102  INV-01.01.06.04.01\Observaciones.json
a9c5359d171e11250285b00e3b3e6cee66c3a15bf9db1136e27c4048a6b23306  INV-01.01.06.05.03.01\Observaciones.json
18beeaf79ecb6c5e8970ac8a6376a33dc30f631c86f945dd686143b7b0870337  INV-01.01.06.05.03.01\experimento.py
a59a5f49d7b1237bbd28d31489de6f5da3ac9b6979308a2c5c68091f1c9c82b3  INV-01.01.06.05.03.01\laboratorio.py
```

Ambas capturas conservan la huella d37081a7c9aedce378bb12afc93ba2900dc3f309a4c46d86006176020dee0545 en control.modulos_sha256. La comparación cubre nombre, estado y versión de módulos. No demuestra equivalencia completa de datos ni de código histórico.

## Código de referencia

SHA-256 bajo /opt/odoo del contenedor local odoo20_app. P corresponde al paquete 20.0+e.20261202. Las catorce primeras huellas coinciden con la serie previa. O, G, H, S y V se registran específicamente para esta reconstrucción. Las líneas citadas en el informe se numeran desde 1. La búsqueda de contribuciones se centró en archivos sale_order*.py de los complementos disponibles. Su existencia no acredita ejecución ni excluye otras intervenciones.

```text
P d37b96c64e21f6be9209655cdcfa3976534370c5030a2b82256167437aa1bde9  PKG-INFO
F 990bc91296bba15e52a63dad0dda583a537f5acf08cd6a2c91403fa852929dac  odoo/orm/fields.py
M 0a2e01f5b7cc8367085a1f4b66a8d3a80663785b9bed5787d3551e03941badd7  odoo/orm/models.py
C c5d1f08d2edf0be0cc6933c75887b6c778aa9f68c7364e3e717901cac834392b  odoo/orm/model_classes.py
N a500f6a6af5426b4e1f6122c78d0d2fc2e651b674af094d4a7b1132b05951140  odoo/orm/fields_numeric.py
D c03349d08454da15eae8d8f7f81bc7f0050affb6f513020f9033258429afb865  odoo/orm/decorators.py
L af7fc70b9b9f8447c8461243f37e363a400397c988f54b7f9fc8fcfc3a1f30a4  odoo/addons/sale/models/sale_order_line.py
X 1747e8f8e88757b6aa8ce6e3f205728791ebe388e3ff64b7dca4907c8667c8e6  odoo/addons/sale_loyalty/models/sale_order_line.py
R a05ad54a2f75cb3e43c71564e39339ee3c302cf828fad216340ee7ed807e5c89  odoo/orm/registry.py
E a249c04eee0146804cd084b10593b0e7252e4a1419aceb65da1374860c586ec5  odoo/orm/environments.py
U 8b85491c3d370c7d4e45851c510ae133596408f3f51e2f47f9e7463df07e07e6  odoo/orm/utils.py
K 421430d6b61fc6bc8df581fcea24734fb07a11977a8732e86257ed89efe5e403  odoo/tools/constants.py
T caa41d67f07128dc089dfe0f449c004dceb6f94abc135ac19ea24c110a14fbb6  odoo/tools/misc.py
Q 9e89344d35bf05ba15d823400c11f4b29988d76dfbfad224653bda85fbf023a0  odoo/sql_db.py
O e08e3cdec2910f4308319a5b63c6d0f13212fa5a1632919caef93754f0c8666b  odoo/addons/sale/models/sale_order.py
G 5fbc38d02389ef482a4a634e0d7d2964b8179ecae404f6da55eefbf8111d0820  odoo/addons/sale_margin/models/sale_order_line.py
H 95a323d80693cac71f2b4658327906e8418fb6bd5751c6b95e185ef6d0ebf6bf  odoo/addons/sale_margin/models/sale_order.py
S f8a8d7fdc3eb8e316a429dcd1f8a73c6eedd3220e24a21b3c0c0a07945ecbee3  odoo/addons/sale_stock_margin/models/sale_order_line.py
V a5339c2aa14f7caa41cbe6a535b010ee89687f62934f3cde1337bdf36ad30f21  odoo/addons/pos_sale/models/sale_order.py
```

## Documentos y predicciones fijadas

Huellas SHA-256 desde la raíz de investigación. Corte_anterior contiene copias intactas de los cinco maestros anteriores verificadas contra REA_INV-00.03.md. Para reproducir el estado previo, leer esas copias como si estuvieran en la raíz original. Los documentos activos se actualizaron por adición. El inventario se excluye de su propio cálculo.

```text
204f2fe6e5988d37dcb8eaf67f7ae1815c3c6eed174ae9eb762cc3f5c151af8d  PRODUCT.md
a55e6ca9a600d7da7ba01b7f271874faeaf3edbfc29106d15ef49b6436d464ba  RESEARCH_MAP.md
dbdf4c557ea8d393415d90fe1fda944f19670002b654693fa713807e27efb64b  KNOWLEDGE_REGISTER.md
e9c12b22125604ff664b48b45d6b8d8251c4bd9e0aae6112b6b19acf73a36430  COVERAGE_MATRIX.md
fef545d32f070c4c9e1ca60195e9cf55fe2d2fdd3f64810f92e3133e145e6042  OPEN_QUESTIONS.md
b82242b219f1288b3bb5cf35465b8656c440e5eafa0f341c954435be639555c4  INV-01.01.06.05.03.02/Corte_anterior/COVERAGE_MATRIX.md
8b4077f641ad4d2296a66575f14f6336729eb3236046e1d9c0606d8f6c4a645a  INV-01.01.06.05.03.02/Corte_anterior/KNOWLEDGE_REGISTER.md
67675a10afc765d09dffe8bf58d005baddf88e48eb6746681c90914129184ae2  INV-01.01.06.05.03.02/Corte_anterior/OPEN_QUESTIONS.md
866b97d7b006d5492b0c49f1cda39a8891c205937b92e9c9991ff830ce797a90  INV-01.01.06.05.03.02/Corte_anterior/PRODUCT.md
b7e48ca6e9770361ce2485dcad744a4dbb7e21b39883d3299a60e4d1dea81f53  INV-01.01.06.05.03.02/Corte_anterior/RESEARCH_MAP.md
5e73a7bfeeaeeabc2d09499dbbe8577240f92d5cf5af82ba3419c3e65a3a17a7  INV-01.01.06.05.03.02/Diseno.md
7c41936c0cb383bbb215571fe9afeb4ab09fd18885b561b8f9cc6fa4841f4ec3  INV-01.01.06.05.03.02/Evidencias_F.json
3b1e1eee85653c11a2460ad9d0d5b31898f3346a41dff74b8275c18c838a8aa0  INV-01.01.06.05.03.02/Informe.md
```
