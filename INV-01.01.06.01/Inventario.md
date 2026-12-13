# INV-01.01.06.01 · Inventario de evidencias

**12 de diciembre de 2026.** Fuentes locales de `odoo20_app`, relativas a `/opt/odoo`. P:2–3 identifica `odoo 20.0+e.20261202`. El informe emplea la letra inicial y los números de línea del archivo correspondiente. Se calculó SHA-256 sobre cada archivo completo con `sha256sum`.

## Fuentes

La segunda columna indica la fase previa con la que se cotejó la huella. 05.01 corresponde al inventario de INV-01.01.05.01, 02 al informe de INV-01.01.02 y 05 al informe de INV-01.01.05. N identifica una fuente nueva. Coincidieron las cinco huellas reutilizadas. La distribución local no conserva el commit de origen.

```text
P 05.01 d37b96c64e21f6be9209655cdcfa3976534370c5030a2b82256167437aa1bde9  PKG-INFO
S 05.01 e08e3cdec2910f4308319a5b63c6d0f13212fa5a1632919caef93754f0c8666b  odoo/addons/sale/models/sale_order.py
E N 994379343ab0e1762a58cba4f51ac7befb15ee4d3286df1d193dd2b1944f11d7  odoo/fields/__init__.py
T N 47cf0399d66df388cffb87e5cf2b9c992e08df038e34052dfbec63dd85c5bf4c  odoo/orm/fields_textual.py
F 02 990bc91296bba15e52a63dad0dda583a537f5acf08cd6a2c91403fa852929dac  odoo/orm/fields.py
M 05.01 0a2e01f5b7cc8367085a1f4b66a8d3a80663785b9bed5787d3551e03941badd7  odoo/orm/models.py
U 05 caa41d67f07128dc089dfe0f449c004dceb6f94abc135ac19ea24c110a14fbb6  odoo/tools/misc.py
A N a249c04eee0146804cd084b10593b0e7252e4a1419aceb65da1374860c586ec5  odoo/orm/environments.py
```

| Clave | Líneas principales | Uso |
|---|---|---|
| P | 2–3 | Distribución |
| S | 9, 34–35, 64–71 | Declaración y propietario |
| E | 1–9 | Exportación pública |
| T | 20, 28–38, 148–152, 495–534 | Herencia textual y opciones de Char |
| F | 90–120, 139–145, 262–287, 324–372, 394–434, 1816–1833, 1846–1850, 1992–2030 | Contratos de Field |
| M | 228, 247–261, 278, 363, 382–391, 6572–6575 | Clase propietaria y conjuntos de registros |
| U | 125–130, 1655–1663 | Marcador de omisión y mapa de solo lectura |
| A | 346–359 | Traducción en el entorno |

## Comprobaciones con REA

- `inspect_artifact` sobre INV-01.01.05.01, evidencia `ev_81a16de5c2eef0cb08336e54db015ffeba39d39cab538a67cce8717bc6491b53`. El SHA-256 del informe antecedente coincidió con el cálculo local, `4724c66ec152b60fd8c47438e16a9b3e4615379d4aa50775767f616a5d9004f5`.
- `inspect_artifact` sobre INV-01.01.06.01 antes de añadir este inventario, evidencia `ev_7ee6eccdd0a50d249b40c5c8393519cd7bf81ae716d60c5e2e5131af12232edb`. Las tres huellas de los entregables coincidieron con `Get-FileHash`. REA se usó para verificar los artefactos. Las afirmaciones sobre Odoo proceden de lectura directa.

## Archivos de esta fase

```text
91b352a2ee128c65e48cb376ce7b1cb11daa2e0f670917e128228b88f1807af9  Informe.md
af2e06e9c4271d541510a6d09a949e735eececc237bd95f618529a449d104574  descriptor.py
bfb27840b116fcc405b6f49090102379895c7510451f683a9091474dabd48afa  Resultados.txt
```

El ensayo con CPython 3.12.3 se repitió dos veces. Ambas salidas coincidieron línea por línea con Resultados.txt y el bloque del informe. Se contrastó también S:64–71 con la transcripción del informe. Ningún comando experimental importó Odoo. El inventario excluye su propia huella.

