# Inventario de evidencias · INV-01.01.06.05.02

[Informe](Informe.md) · 12 de diciembre de 2026 · Lectura estática

## Identificación y verificación

Raíz /opt/odoo del contenedor local odoo20_app. P:2–3 identifica odoo 20.0+e.20261202. Las citas identifican archivo y líneas físicas desde 1, con extremos incluidos. Se usaron búsquedas textuales, lectura numerada y sha256sum sin iniciar Odoo ni abrir sesiones de base de datos. Los únicos documentos creados corresponden a este entregable.

Se comprobaron los ocho archivos de INV-01.01.06.05.01/Inventario.md (P, F, M, C, N, D, L, X). También coinciden R con INV-01.01.06.04, E con INV-01.01.06.02 y T con INV-01.01.06.03. U y K se registran como fuentes nuevas respecto a los inventarios cotejados. Las trece huellas coincidieron en una segunda lectura. C, D y X se conservan para continuidad de fuentes de la fase previa, sin atribuirles evidencia de ejecución.

```text
P  d37b96c64e21f6be9209655cdcfa3976534370c5030a2b82256167437aa1bde9  PKG-INFO
F  990bc91296bba15e52a63dad0dda583a537f5acf08cd6a2c91403fa852929dac  odoo/orm/fields.py
M  0a2e01f5b7cc8367085a1f4b66a8d3a80663785b9bed5787d3551e03941badd7  odoo/orm/models.py
C  c5d1f08d2edf0be0cc6933c75887b6c778aa9f68c7364e3e717901cac834392b  odoo/orm/model_classes.py
N  a500f6a6af5426b4e1f6122c78d0d2fc2e651b674af094d4a7b1132b05951140  odoo/orm/fields_numeric.py
D  c03349d08454da15eae8d8f7f81bc7f0050affb6f513020f9033258429afb865  odoo/orm/decorators.py
L  af7fc70b9b9f8447c8461243f37e363a400397c988f54b7f9fc8fcfc3a1f30a4  odoo/addons/sale/models/sale_order_line.py
X  1747e8f8e88757b6aa8ce6e3f205728791ebe388e3ff64b7dca4907c8667c8e6  odoo/addons/sale_loyalty/models/sale_order_line.py
R  a05ad54a2f75cb3e43c71564e39339ee3c302cf828fad216340ee7ed807e5c89  odoo/orm/registry.py
E  a249c04eee0146804cd084b10593b0e7252e4a1419aceb65da1374860c586ec5  odoo/orm/environments.py
U  8b85491c3d370c7d4e45851c510ae133596408f3f51e2f47f9e7463df07e07e6  odoo/orm/utils.py
K  421430d6b61fc6bc8df581fcea24734fb07a11977a8732e86257ed89efe5e403  odoo/tools/constants.py
T  caa41d67f07128dc089dfe0f449c004dceb6f94abc135ac19ea24c110a14fbb6  odoo/tools/misc.py
```

## Localización de la evidencia principal

|Clave|Líneas y función en el análisis|
|---|---|
|F|20,67–87,224–227,485–493, referencia y opciones. 1675–1692,1745–1767,1783–1809, escritura y selección. 1816–1992, descriptor de lectura. 1994–2030, asignación. 2037–2082, pendientes y recuperación de errores. 2084–2107, ejecución protegida.|
|M|2737–2754, acceso. 3077–3095, recuperación. 4258–4344, creación. 4452–4458, llamada y restricciones. 5417–5464, cardinalidad y entorno. 5834–5858, sincronización. 6201–6203, acceso por nombre. 6240–6252, invalidación. 6446–6486, selección de pendientes.|
|N|188–208,271–293, tipo Monetary y conversiones.|
|L|12–13,240–248,1079–1089, modelo, tres campos y resultados de venta.|
|R|611–649, agrupación por compute y avisos.|
|E|41,145–150,199–202, entorno y protección. 400–422, bucles de sincronización. 424–465, protección. 467–501,647, pendientes por campo.|
|U|113–123, expand_ids.|
|K|13, IN_MAX.|
|T|927–931, clean_context.|

**Límite.** El flujo se refiere al descriptor base y a la declaración monetaria de venta. La lectura no certifica el estado de un registro, extensiones activas, accesos de un usuario, importes, escritura SQL ni resultado de transacción.

## Documentos entregados

SHA-256 de los otros cinco archivos. Este inventario se excluye de su propio cálculo.

```text
dbd8e31d94854bd9cf359bc97c0e5e2ab8fae587f768577dff8900650a42ad27  Condiciones.md
0c80aba7d1830ebc7b5929ec26d577f5af6c8528f2e1aa1c3a84f21a584b7c77  Diagrama.md
6e7069ce214547f9248f188f378133203a3fff148e73fbc854bf5e9e03d604b1  Efectos.md
81dcf2b5cbca9f58cceb8e39a77c68e1d774d8502fbaf6e292a1a3dfaf893d4e  Escenarios.md
a90e363ee3085e14bab85af2de9d7233bad8d6f2e26152a8d94b572fdb4331bb  Informe.md
```
