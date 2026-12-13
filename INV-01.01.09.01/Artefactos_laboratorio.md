# Artefactos del laboratorio en las capturas de 08.02 (recuentos con y sin)
Calculados por [artefactos.py](artefactos.py) a partir de las capturas existentes (solo lectura); [JSON](Artefactos_laboratorio.json). **Heurística:** modelo del laboratorio = prefijo `inv00.` u `odoograph.`; campo del laboratorio = todos sus módulos son del laboratorio (no hay campos del laboratorio en modelos ajenos). Las cifras de 07.01/08.02 **no se modifican**.
|Magnitud|Con laboratorio|Del laboratorio|Sin laboratorio|
|---|---|---|---|
|Módulos instalados|176|4 (`inv00_lab`, `odoograph_capture_lab`, `odoograph_causal_lab`, `odoograph_explorer`)|172|
|Modelos del registro|690|10|680|
|Campos (almacenados o relacionales, extracción 08.02)|9 655|63|9 592|
|FK físicas|2 889|24 (tocan una tabla del laboratorio)|2 865|
|Tablas físicas del laboratorio|—|11 (`inv00_*` 5 y `odoograph_*` 6); 6 con modelo y 5 `odoograph_*` sin modelo|—|
|Filas de `ir_model_constraint`|—|29|—|
|Objetos de tabla declarados|291|3|288|
Notas: (1) los «5 `odoograph_*` sin modelo» y las 2 filas obsoletas de `inv00.effect.attempt` de 08.02 son artefactos nuestros; los 3 abstractos con vista, las subtablas `ir.actions.*` y los 3 Many2many (X15–X17) **no** lo son. (2) Las 2 filas obsoletas (F9) pertenecen a `inv00_lab`: la refutación de F9 refleja en esta instalación un artefacto propio, no necesariamente del producto Odoo. (3) El recuento de campos relacionales de esta extracción (4 432) no es la cifra de 07.01 (4 440 identidades, que incluye delegados): son definiciones distintas, no una discrepancia. (4) Los resultados F1–F12 originales permanecen intactos.
