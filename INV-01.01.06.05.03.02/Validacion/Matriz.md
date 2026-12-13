# EXP-5302 · Matriz de hipótesis y resultados

Las predicciones y criterios de refutación figuran en [Diseño v1, §4](../Diseno.md). El [protocolo](Protocolo.md) y la [errata](Errata.md) delimitan la serie. Cada condición se repitió tres veces en cada modo. Las llamadas se contrastan en las tres detalladas. Valores en USD.

|HIP-5302|Decisión local|Contraste y resultado|
|---|---|---|
|01|Respaldada|04/01 y 08/00 separan W de los controles limpios. 10/11 aísla W con trabajo previo. Solo W lleva al objetivo normal de 200 a 180. Z provoca cálculo y auditoría sin diferencia económica.|
|02|Respaldada|04/06 adelanta _compute_amount de S a R. 07/08 lo adelanta de G a R. Coinciden importes después de G dentro de cada pareja. Queda refutada la necesidad de R para obtenerlos.|
|03|Respaldada|04 y 05 coinciden hasta G, incluida la lectura exterior aún en 200. Tras B vuelve a observarse 200 y tras C se observa 180. En 02 falta el segundo tramo y en 03 se ejecuta dentro de C. G basta para escribir aquí, no para confirmar.|
|04|Respaldada en la réplica|03 y 04 muestran UPDATE dentro de _read_group antes de SUM. En 12, M escribe margen por separado y la consulta ya no fuerza ese UPDATE. Queda refutada la atribución exclusiva de esa escritura al barrido final. F.41 histórico sigue sin pila.|
|05|Respaldada en la réplica|03–05 vinculan 136 con 230. _compute_amounts aporta base y total, _compute_amount_unpaid el saldo y _compute_margin el margen. UPDATE de 230 en el barrido general, confirmado externamente solo en 03 y 05. La clave original F.47 sigue inconclusa.|
|06|Respaldada para las dos variantes|13/13b separa margen de subtotal. 14/14b separa los dos precios, total y base. Sin prueba de unicidad matemática ni de coste e impuesto combinados.|
|07|Respaldada para resultados compartidos|60/60 parejas coinciden en proyecciones, estado, retorno de R y UPDATE ordenados normalizados. 12/12 contrastes sin consultas intermedias coinciden en valores finales y UPDATE. Efectos internos no compartidos inconclusos. La igualdad temporal no se sostiene.|

## Resultados por condición

W escribe 10 % en el objetivo, Z escribe 0 %, R lee subtotal, S sincroniza el subtotal del registro, G llama a Cursor.flush, M sincroniza margin de línea a nivel de modelo, B revierte y C confirma. T escribe 5 % en el testigo en la misma transacción. X lo hace y confirma en otra mientras la primera sigue abierta. Los números de la tercera columna cuentan sentencias por prueba, incluidas las de X. Los valores finales proceden de una conexión nueva.

|Brazo|Secuencia|UPDATE|Observación discriminante|Total final del objetivo|
|---|---|---:|---|---:|
|00|GB|0|Sin intervención|200|
|01|RSGB|0|R devuelve 200|200|
|02|WRSB|1|S deja subtotal 180, margen y pedido 200|200|
|03|WRSC|3|C completa línea y pedido|180|
|04|WRSGB|3|G deja margen y pedido 180 dentro|200|
|05|WRSGC|3|C conserva lo sincronizado en G|180|
|06|WSGB|3|S ejecuta el cálculo sin R|200|
|07|WRGB|2|G reúne las columnas de línea|200|
|08|WGB|2|G ejecuta el cálculo sin R ni S|200|
|09|ZRSGB|1|Solo write_date y write_uid en SQL|200|
|10|TWRSGB|3|R calcula 136 y 137. Cada UPDATE afecta a dos filas. S deja subtotales 180 y 190|200|
|11|TRSGB|2|Solo el testigo pasa a 190 en G. B lo revierte|200|
|12|WRSMGB|4|M deja margen 180 y pedido 200. G escribe reducidos y cabecera|200|
|13 / 13b|WRSGB / RSGB|3 / 0|Coste unitario 20|200|
|14 / 14b|WRSGB / RSGB|3 / 0|Impuesto excluido 10 %|220|
|15|XWRSGB|5|El escritor principal sigue viendo testigo 200. El externo ve 190 y lo conserva tras B|200|
|03s / 04s|WRSC / WRSGB|3 / 3|Se omiten lecturas SQL de contraste tras S y G|180 / 200|

## Separación de fórmulas

Estado interior tras G. Cada control sin W conserva su estado inicial. Tras B el lector externo recupera esos valores iniciales también en los brazos intervenidos.

|Par|Subtotal|Impuesto|Total y saldo|Margen línea y cabecera|Reducidos sin / con impuesto|Proporción margen cabecera|
|---|---:|---:|---:|---:|---|---:|
|01 → 04|200 → 180|0 → 0|200 → 180|200 → 180|100 / 100 → 90 / 90|1 → 1|
|13b → 13|200 → 180|0 → 0|200 → 180|160 → 140|100 / 100 → 90 / 90|0,8 → 0,777778|
|14b → 14|200 → 180|20 → 18|220 → 198|200 → 180|100 / 110 → 90 / 99|1 → 1|

El coste total de 40 explica 180 − 40 = 140. Con impuesto, 198 / 2 = 99 y 180 / 2 = 90. El saldo coincide con el total en ausencia de pagos. La proporción se ha redondeado para presentación.

[Resumen.csv](Resumen.csv) contiene una fila por prueba. Cada grupo de cuatro valores muestra subtotal de línea, margen de línea, total de cabecera y subtotal testigo. La barra separa escritor y lector. Las medianas de la ventana tras precarga y antes de verificación final fueron 134,01 ms con perfil y 75,36 ms sin él. Incluyen comprobaciones intermedias cuando corresponden. No son un benchmark de Odoo.

[resumen.py](resumen.py) normaliza espacios y marcas temporales de los UPDATE, excluye PID, xmin y tiempos de la igualdad y compara los campos de negocio de ambas filas. [contrastes.py](contrastes.py) verifica además las pilas y filas por sentencia. Ninguna comparación prueba igualdad de todos los SELECT, de cada llamada interna o de la duración.
