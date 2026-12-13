# Inventario de evidencias · INV-01.01.06.05.03

[Informe](Informe.md) · 12 de diciembre de 2026 · Análisis estático

## Identificación y continuidad

Distribución local de Odoo Enterprise. PKG-INFO:2–3 contiene Name: odoo y Version: 20.0+e.20261202. Las rutas parten de /opt/odoo en odoo20_app. Cada cita usa una clave de archivo y líneas físicas numeradas desde 1, con extremos incluidos.

Se contrastaron las trece huellas del inventario de Desktop/INV-01.01.06.05.02 con sha256sum. Todas coinciden. Q se añade en esta fase. Se repitió la lectura de las catorce huellas al terminar y no hubo diferencias. D, X, U y K se incluyen por continuidad del inventario previo. Las conclusiones sobre sincronización dependen de F, M, N, E y Q, sin asumir que X esté activo.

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

## Índice de pasajes

|Clave|Líneas y evidencia|
|---|---|
|P|2–3, identificación de paquete.|
|L|240–248 y 1079–1089, declaración monetaria, hermanos y asignaciones.|
|C|34,435–444, caché débil de descriptores.|
|R|326,577–587, dependencias de contexto. 611–649, agrupación por cálculo y avisos.|
|T|934–948, Collector y tuplas vacías.|
|F|67–87, llamada. 889–891, columna. 1148–1173, parámetro para UPDATE. 1675–1692, escritura. 1700–1735, selección e invalidación. 1750–1809, comparación, inserción y marcas. 1816–1951, lectura. 1994–2030, asignación. 2037–2107, pendientes, protección y errores.|
|N|188–202, tipo. 247–269, parámetro monetario. 271–293, conversión y presentación del valor.|
|M|111, límite de UPDATE. 3077–3095,3111–3143,3229–3275, recuperación. 3997–4081, actualización SQL. 4333–4344, precomputación. 4452–4458, llamada. 5834–5913, sincronización. 5922–5935, registro virtual. 6225–6273, invalidación. 6275–6285,6308–6324,6346–6358, notificación. 6446–6486, selección de pendientes.|
|E|41,70–90, entorno. 199–207, protección y vista de caché. 382–422, invalidación y sincronización. 424–501, pares protegidos y pendientes. 503–564, contexto y SQL. 581–590,624–649, estructuras. 743–752, flush. 867–934, invalidación, limpieza y reinicio. 937–1013, confirmación y reversión. 1022–1084, gestión de puntos de retorno.|
|Q|132–185, savepoints. 295–317, sincronización y selección de clase. 331–337, cierre del contexto. 398–422, entrega al controlador. 554–589, commit, rollback y callbacks.|

## Alcance probatorio

La lectura de fuentes acredita las condiciones programadas. No se importó ni ejecutó Odoo, no se consultó PostgreSQL y no se capturaron transacciones. Las sentencias mencionadas son las que prepara el código. Los escenarios no contienen mediciones, filas afectadas ni pruebas de confirmación.

## Documentos entregados

SHA-256 de los otros seis archivos junto a este documento. El inventario se excluye de su propio cálculo.

```text
108a35710df1d921001cf955adbb6f7106c0ce9f756155852bd72c28a96e149c  Diagrama.md
046ec4cc45bd27413db28cc0a18cb4da3ade20cec0ecdb60ffe06d1e4fbd7a13  Efectos.md
67797ecb7b39f98e424f578a9aa3c49305142808555f3be887b77f3bb2c2bb81  Escenarios.md
6bf7a3da9c25e0776dacd97ed5684ba1c4a1aaa4a8889c9d4358dbcf054547ff  Estructuras.md
bb9ef903b4dec9300fe6ee3826e17d0c38a53a81f1ad7c92c58df1b87534badb  Informe.md
27d4e2ec472cc851a67f60f802b98e6b01ab79a48b131fbcfa4a3ca529a8b96b  Preguntas.md
```
