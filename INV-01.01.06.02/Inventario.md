# INV-01.01.06.02 · Inventario de evidencias

**12 de diciembre de 2026.** La distribución en `odoo20_app` se identifica en `PKG-INFO:2–3` como `odoo 20.0+e.20261202`. Todas las rutas de fuentes son relativas a `/opt/odoo`. Se utilizó exclusivamente lectura de texto y cálculo de SHA-256. No se inició ni importó Odoo, no se realizaron consultas a bases de datos y no se ejecutaron experimentos.

## Identificación de las fuentes

La letra inicial es la clave usada en [Informe.md](Informe.md) y [Tabla.md](Tabla.md). El signo `=` indica que la huella coincide con el inventario de INV-01.01.06.01. El signo `+` identifica una fuente añadida. Las huellas corresponden a archivos completos, sin normalización de líneas.

```text
P = d37b96c64e21f6be9209655cdcfa3976534370c5030a2b82256167437aa1bde9  PKG-INFO
S = e08e3cdec2910f4308319a5b63c6d0f13212fa5a1632919caef93754f0c8666b  odoo/addons/sale/models/sale_order.py
E = 994379343ab0e1762a58cba4f51ac7befb15ee4d3286df1d193dd2b1944f11d7  odoo/fields/__init__.py
T = 47cf0399d66df388cffb87e5cf2b9c992e08df038e34052dfbec63dd85c5bf4c  odoo/orm/fields_textual.py
F = 990bc91296bba15e52a63dad0dda583a537f5acf08cd6a2c91403fa852929dac  odoo/orm/fields.py
M = 0a2e01f5b7cc8367085a1f4b66a8d3a80663785b9bed5787d3551e03941badd7  odoo/orm/models.py
U = caa41d67f07128dc089dfe0f449c004dceb6f94abc135ac19ea24c110a14fbb6  odoo/tools/misc.py
A = a249c04eee0146804cd084b10593b0e7252e4a1419aceb65da1374860c586ec5  odoo/orm/environments.py
C + dddb3a941f81141145c3a1d4adffd915640487f75bf93939503c36f42ef9d63a  odoo/tools/translate.py
```

| Clave | Líneas | Objeto de comprobación |
|---|---|---|
| P | 2–3 | Nombre y versión del paquete |
| S | 9, 34–35, 64–71 | Clase y seis argumentos de la declaración |
| E | 5, 9 | Exportación de Field y Char |
| T | 16–20, 28–38, 495–501, 520–540 | Constructor de BaseString, reglas específicas de Char y tamaño |
| F | 21, 107–120, 139–145, 274–319, 327–329 | Importaciones, contratos, valores de clase y argumentos |
| F | 362–434 | Preparación directa, reutilización y descarte |
| F | 440–520, 522–547 | Construcción del mapa e instalación de atributos |
| F | 554–579, 888–891 | Límite de validaciones posteriores y condición de precarga |
| M | 247–251, 255–261, 278 | Preparación del propietario y módulo |
| U | 125–130, 1655–1663 | Marcador y copia de solo lectura |
| A | 346–359 | Contrato de traducción de la función predeterminada |
| C | 954–978 | Fábrica de la función alternativa de copia |

## Verificaciones

Se cotejaron las ocho fuentes reutilizadas con el [inventario anterior](../INV-01.01.06.01/Inventario.md), cuya huella SHA-256 es `6276aae7b28a8eea0b9709196cf5811482cf922e5075e4d47ad8bde04f3bd989`. La transcripción de S:64–71 coincide con el fragmento original línea por línea. Se comprobó que las 16 propiedades documentadas en la tabla tienen las ocho columnas previstas, incluida la propiedad que se identifica.

REA verificó las huellas de los dos entregables mediante `inspect_artifact` antes de añadir este inventario. Evidencia `ev_52560de2411efa1670c1f02c148aa126bc157d043131174643be011b7da182f0`. Las afirmaciones sobre la transformación proceden del código local. No se observó un campo en ejecución.

```text
aa75a5443a11ce8d8a03ff5776f3e5406a4d30372d90f7d9d24aa9bb79c3ea10  Informe.md
758bef209c6dacaf8e5cb885e8103d7eb503d9e7ac7754e4a2ce799c6c9eb268  Tabla.md
```

