# Evaluación del analizador de 08.02 con pruebas negativas (INV-00.04)

Copias de las capturas de 08.02 mutadas en un directorio temporal; el analizador **congelado** se ejecuta sin cambios ([script](pruebas_negativas_analizador.py), [JSON](Pruebas_negativas_analizador.json)). **No cambia los veredictos históricos de 08.02**: es una evaluación separada de la capacidad del analizador como reconciliador. «Detectada» = difieren los conteos de `no_explicada`/`diferencia_esperada` o algún veredicto frente a la línea base.

|ID|Mutación|Resultado|Comprobaciones afectadas|
|---|---|---|---|
|A01|índice de campo: mismo nombre, otra columna (columnas e indexdef)|**NO_DETECTADA**|—|
|A02|índice de campo: mismo nombre, método hash|**NO_DETECTADA**|—|
|A03|índice de campo inválido (indisvalid=false)|**NO_DETECTADA**|—|
|A04|índice de campo parcial (WHERE)|**NO_DETECTADA**|—|
|B01|FK: ON DELETE cascade→set null|**detectada**|F5|
|B02|FK: apunta a otra tabla destino|**detectada**|F5|
|B03|FK: no validada|**detectada**|F4, X11_fk_duplicada_misma_columna|
|B04|FK: diferible|**detectada**|F4, X11_fk_duplicada_misma_columna|
|B05|FK: ON UPDATE cascade|**detectada**|F4, X11_fk_duplicada_misma_columna|
|B06|FK añadida sin contraparte en el ORM|**detectada**|F5|
|B07|FK con columna de origen duplicada (compuesta aparente)|**detectada**|F4, F5, X04_m2o_sin_fk, X11_fk_duplicada_misma_columna|
|C01|UNIQUE declarado: definición física distinta, comentario intacto|**NO_DETECTADA**|—|
|C02|CHECK declarado: definición física distinta, comentario intacto|**NO_DETECTADA**|—|
|D01|columna física renombrada (falta la esperada)|**detectada**|F2|
|D02|tipo físico cambiado (varchar→integer)|**detectada**|F2|
|D03|NOT NULL retirado de una columna `required` almacenada|**detectada**|F3|
|E01|tabla homónima en otro esquema (colisión de nombre)|**NO_DETECTADA**|—|
|E02|tabla física sin modelo (debe clasificarse en F11)|**detectada**|—|
|F01|F9: FK reflejada ausente en su tabla pero con el mismo nombre en otra tabla|**detectada**|F5, X04_m2o_sin_fk|
|G01|F12 post hoc: dos registros que difieren en un nombre con forma hexadecimal (0xa1 / 0xb2)|**OCULTADA por la normalización post hoc**|posthoc.norm|

**No detectadas (8 de 20):** A01, A02, A03, A04, C01, C02, E01, G01.

## Interpretación
- **Índices (A01–A04):** F8 solo comprueba que exista un índice con el nombre esperado: no se detectan columnas, método, validez ni predicado distintos. **El ejemplo hipotético de la auditoría externa (`sale_order__partner_id_index` sobre otra columna) no se detectaría.** F7 se apoya en el comentario del objeto (C01–C02): una definición física distinta con comentario intacto no se detecta.
- **Esquemas (E01):** el analizador solo considera `public`; una tabla homónima en otro esquema pasa inadvertida.
- **F9 (F01):** por la corrección de 08.02 que busca el nombre en cualquier tabla, F9 por sí sola no detecta una FK reflejada que falta en su tabla pero existe con ese nombre en otra; en este caso F5 sí detecta la ausencia de la FK esperada.
- **F12 post hoc (G01):** la normalización por expresión regular de direcciones hexadecimales (`0x[0-9a-f]+`) también oculta diferencias semánticas con esa forma.
- Detectadas: tipos y NOT NULL (F2/F3), propiedades de FK (F4/F5), FK añadidas o desviadas, columnas ausentes, tablas sin modelo clasificadas (F11).

## Consecuencia
Los veredictos «respaldada» de F7 y F8 de 08.02 deben leerse como «los nombres y comentarios coinciden», **no** como «las definiciones físicas coinciden». Un reconciliador del núcleo debe comparar definiciones efectivas (REQ-AUD-03). Los datos de 08.02 permiten hacer esa comparación (los campos `indexdef`, `columns`, `am`, `valid`, `partial` y `def` están capturados) sin repetir la extracción.
