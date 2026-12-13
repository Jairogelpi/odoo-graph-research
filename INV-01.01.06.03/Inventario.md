# Inventario de evidencias · INV-01.01.06.03

**12 de diciembre de 2026.** El paquete P:2–3 identifica Odoo Enterprise `20.0+e.20261202`. Se inspeccionaron archivos locales del contenedor `odoo20_app` mediante comandos de lectura. El informe y la tabla usan letras para identificar los archivos. En la reconstrucción las letras representan aportaciones hipotéticas y se citan los archivos por nombre.

## 1. Fuentes y huellas SHA-256

Rutas relativas a `/opt/odoo`. La segunda columna identifica el antecedente con el que coincidió la huella del archivo completo. 06.02 remite al inventario de INV-01.01.06.02 y 05.01 al de INV-01.01.05.01. N indica una fuente nueva para este cotejo. Nueve huellas coincidieron con las referencias previas y cuatro se registran como nuevas.

```text
P 06.02 d37b96c64e21f6be9209655cdcfa3976534370c5030a2b82256167437aa1bde9  PKG-INFO
F 06.02 990bc91296bba15e52a63dad0dda583a537f5acf08cd6a2c91403fa852929dac  odoo/orm/fields.py
C 05.01 c5d1f08d2edf0be0cc6933c75887b6c778aa9f68c7364e3e717901cac834392b  odoo/orm/model_classes.py
R 05.01 a05ad54a2f75cb3e43c71564e39339ee3c302cf828fad216340ee7ed807e5c89  odoo/orm/registry.py
T 06.02 47cf0399d66df388cffb87e5cf2b9c992e08df038e34052dfbec63dd85c5bf4c  odoo/orm/fields_textual.py
U 06.02 caa41d67f07128dc089dfe0f449c004dceb6f94abc135ac19ea24c110a14fbb6  odoo/tools/misc.py
E 06.02 994379343ab0e1762a58cba4f51ac7befb15ee4d3286df1d193dd2b1944f11d7  odoo/fields/__init__.py
Q N 3df78c391722ffc5048175301d89e0cb0c9e5852f66e42197cd38acd35187559  odoo/orm/fields_selection.py
D N 6c0ea35b1c29142ec8ee2ab6fe7fcfaeceb39d6fa42f7d55c924d16b49967aa1  odoo/orm/fields_temporal.py
M N 80e507fef4d7594d5f395e07061eb444095d42ae12b9e4d659eb80187f612724  odoo/orm/fields_relational.py
N 06.02 e08e3cdec2910f4308319a5b63c6d0f13212fa5a1632919caef93754f0c8666b  odoo/addons/sale/models/sale_order.py
S 05.01 0731f7ee81052077c096fcc577fb1ef99b7c6eef1580dd0ea238cc29c9e51e53  odoo/addons/sale_stock/models/sale_order.py
B N 2b404c15ae6568786e801252d93995b4b1001e3c2c0c1a8d7f1661b53220c423  odoo/addons/sale_subscription/models/sale_order.py
```

## 2. Referencias literales a _base_fields__

Búsqueda recursiva con `grep -rnF --include="*.py" "_base_fields__" . /mnt/extra-addons` desde `/opt/odoo`. Dieciséis líneas en cuatro archivos, incluidas las que documentan el mecanismo. No se descartan referencias indirectas ni nombres construidos dinámicamente.

| Archivo | Líneas coincidentes | Clasificación |
|---|---|---|
| F · fields.py | 278, 372, 384 | Valor de clase y comentarios sobre orden y descarte |
| F | 419, 433, 434, 445 | Guarda de definición, comentario de conservación, eliminación local y lectura de los argumentos en `_get_attrs` |
| C · model_classes.py | 442, 447 | Construcción con tupla en ambas ramas que crean un campo compuesto |
| Q · fields_selection.py | 102, 122 | Iteración y prueba de presencia en `Selection._setup_attrs__` |
| R · registry.py | 544, 546, 548, 551, 560 | Condición, comentarios, recuperación y reinicialización en `Registry._setup_models__` |

## 3. Pasajes de contraste

| Fuente | Líneas | Finalidad |
|---|---|---|
| C | 34, 373–447, 628–652 | Selección, orden, ajustes, caché y vinculación |
| F | 51–64, 139–145, 274–319, 327–329, 369–434, 440–547, 557–569, 712–719 | Argumentos, ciclo, compatibilidad, reglas y metadatos |
| R y Q | R:467,544–563 · Q:19,96–130 | Reutilización incremental y consumo especializado |
| T y U | T:28–38,495,520–534,574–586 · U:1181–1194 | Jerarquía textual, regla de copia y orden de deduplicación |
| E, D y M | E:11,13 · D:29,206 · M:32,208,245–249 | Tipos y constructores de los ejemplos |
| N | 34–35,244–253,457–463 | Ambas aportaciones de Ventas |
| S | 16–17,41–44 | Ayuda de la fecha prevista |
| B | 37–39,106 | Seguimiento de las condiciones de pago |

Los dos pares se localizaron buscando nombres de campo repetidos en `odoo/addons/*/models/sale_order.py` y revisando manualmente clase, modelo y argumentos. No se infiere que sean los únicos participantes posibles. Se cotejaron las cinco transcripciones del informe con las líneas originales, incluido el bloque F:440–463.

## 4. Verificación con REA

REA `inspect_artifact` sobre la carpeta INV-01.01.06.02, evidencia `ev_f2fd6963e89d729f2f88e29d80ff51372369a701d407d69c7e7aaefcab31fbb0`. Las tres huellas anteriores coinciden con el cálculo local de PowerShell.

```text
aa75a5443a11ce8d8a03ff5776f3e5406a4d30372d90f7d9d24aa9bb79c3ea10  Informe.md
64464006dc93f2227a1d0677f7bf8dfc8a6a0d3ea93a253c7966246ae2952241  Inventario.md
758bef209c6dacaf8e5cb885e8103d7eb503d9e7ac7754e4a2ce799c6c9eb268  Tabla.md
```

REA `inspect_artifact` sobre INV-01.01.06.03 antes de incorporar este inventario, evidencia `ev_5761868de5900973faa5955ef5968e050a08d060cfaa54200767c1643a5a5a5b`. Las tres huellas actuales coinciden con el cálculo local.

```text
1c21af006f158d0e2e736ed41a47b0a2b9f6db70702c3a6f2bdb6bd69d1d1821  Informe.md
e3f30639cac92c985c2b918400acd845ab8956ada8ebb0208969a951e7ee42ca  Reconstruccion.md
c2d93f4663505d11cac70fcca4191de83e99ca2c33f583430dadedb9b513730c  Tabla.md
```

REA verificó artefactos. Las conclusiones sobre Odoo proceden de lectura estática y las reconstrucciones son deducciones condicionadas. No se observó ninguna combinación en ejecución.

