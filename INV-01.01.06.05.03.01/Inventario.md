# Inventario de evidencias · INV-01.01.06.05.03.01

[Informe](Informe.md) · 12 de diciembre de 2026 · Ejecución entre 10:57:36 y 10:58:14 UTC.

## Archivos experimentales y documentación

SHA-256 de los bytes de los nueve archivos adjuntos al inventario. Se excluye el propio inventario. La predicción previa figura en Ejecucion.log, línea 1, y en Observaciones.json, predicciones_sha256. Los identificadores de imágenes se guardaron en el log y en control. El inventario de módulos tuvo huella d37081a7c9aedce378bb12afc93ba2900dc3f309a4c46d86006176020dee0545 antes y después.

```text
4c1651aa9fa18060614880d9bc02c7d90059642965557606fe7b3c87e2d57000  Efectos.md
aa11d232fd9363422c0a3578f0cf5622d7c652e89546713de97094318dba5d82  Ejecucion.log
18beeaf79ecb6c5e8970ac8a6376a33dc30f631c86f945dd686143b7b0870337  experimento.py
92b98c2634079dcfe084f1685d9929742f4d1b03efa9b1f73acacebf70fa2f6f  Hipotesis.md
4985d0fc5648be4efad29557dad919a1998ae610fe52a21ea4bf9407c2efb763  Informe.md
a59a5f49d7b1237bbd28d31489de6f5da3ac9b6979308a2c5c68091f1c9c82b3  laboratorio.py
a9c5359d171e11250285b00e3b3e6cee66c3a15bf9db1136e27c4048a6b23306  Observaciones.json
be6f7413d89073148f8f099e73207765ff52379b36b80f833b5546f08754ba09  Predicciones.json
e77906e1a4813ab465b44bcc5693548bca6b003d42eab0589368954fc0edfa53  Seguridad.md
```

|Objeto|Localización de evidencia|
|---|---|
|Aislamiento y restauración|laboratorio.py:27–76 y Ejecucion.log:1–7|
|Cliente, ejecución y limpieza|laboratorio.py:77–110, Ejecucion.log:8–24|
|Controles del entorno y caso sintético|experimento.py:5–56, Observaciones.json → sesiones y preparacion|
|Consultas de contraste|experimento.py:57–76, inicial y eventos de tipo lector o escritor|
|Muestreo y perfil acotado|experimento.py:77–128, eventos n y fase dentro de casos.A a casos.F|
|Secuencia e intervención|experimento.py:129–183, predicciones A–F y eventos correlativos en cada caso|
|Resultado y control|Observaciones.json → control, predicciones_sha256 y último lector de cada caso|

Los seis casos contienen respectivamente 12, 32, 51, 41, 41 y 55 eventos, incluidos los puntos de muestreo. Los ns solo son comparables dentro de cada caso. Las consultas independientes se conservan como resultados etiquetados. El texto común de su sentencia está en experimento.py.

## Procedimientos revisados

```text
6829a947dd8660172acfc6dea56a39d0be163b71f8b4460fc8afb80f27e470f6  ../INV-01.01.05.01/laboratorio.py
7f12cbd064f68a14918a9781c329795ca2d39d9017a3a7684b7006c55d242f1b  ../INV-01.01.06.04.01/laboratorio.py
```

## Fuentes de la distribución

Raíz /opt/odoo del volumen odoo20_src. Se cotejaron las catorce huellas del inventario de INV-01.01.06.05.03 antes y después del experimento, todas coincidentes. El listado mantiene las claves previas, incluidas fuentes de contexto. La presencia de un archivo no acredita la ejecución de su código.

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
Q  9e89344d35bf05ba15d823400c11f4b29988d76dfbfad224653bda85fbf023a0  odoo/sql_db.py
```

- P:2–3 identifica la distribución. L:231–248,1079–1089 identifica descuento, grupo e implementación observada.
- F:1675–1692,1750–1760,1783–1809,1835–1852,1994–2010,2084–2107 localiza comparación, marcas, lectura, asignación y protección.
- E:633–649 identifica estructuras. R:611–649 describe agrupación. N:271–293 describe conversión monetaria.
- M:3997–4037,4068–4081,5834–5913 localiza extracción de marcas y preparación del UPDATE.
- Q:331–337,398–422,554–589 localiza cierre por contexto, ejecución, commit y rollback.
