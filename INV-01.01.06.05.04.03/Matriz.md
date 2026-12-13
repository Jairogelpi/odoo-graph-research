# EXP-5403 · Matriz de resultados

[Informe](Informe.md) · [Plan anterior](Base.md) · [Ampliación previa](Protocolo.md) · [186 filas de resultados](Resultados.csv)

Cada brazo ejecutado tiene seis pruebas, tres por modo. Las llamadas internas se evalúan en las tres detalladas. Un mismo resultado económico en modo mínimo no demuestra la misma secuencia interna. A significa importe de anticipo, P porcentaje como proporción y T total del pedido.

## Hipótesis

|HIP|Decisión local|Resultado y alcance|
|---|---|---|
|5402-01|Respaldada|W01 y W13 calcularon A sin inversa. W02 y W03 alcanzaron la inversa y asignaron 0,25.|
|5402-02|Respaldada|W02 mostró un write anidado del destino. W06 y W07 mostraron protección de P y la misma asignación de negocio independientemente del orden de entrada.|
|5402-03|Respaldada|W04 descartó la actualización igual de A, W05 conservó el ID sin precarga y ambos ejecutaron la inversa. W08 convirtió a 50,00 antes de dividir.|
|5402-04|Respaldada|W10 y W16 asignaron cero a P. El importe inmediato fue 50. W16 dio 0 tras confirmar y recalcular en otra sesión.|
|5402-05|Inconclusa en conjunto|Respaldado el rechazo de W11. W12 se limitó a aritmética. Los casos válidos conjuntos muestran el momento de la comprobación, sin resolver la otra condición.|
|5402-06|Inconclusa en conjunto|Respaldadas la preparación y asignación del destino de C01 y la selección del segundo ID en C05. C03 quedó sin ensayo ORM.|
|5402-07|Respaldada|W14, W15 y C04 reconstruyeron 50 con P = 0,25 y T = 200. Las reversiones conservaron las filas originales o la ausencia del pedido nuevo.|
|5402-08|Respaldada para observables comunes|93/93 parejas equivalentes en campos proyectados, retorno o error, cierre y DML normalizado. Las 18 comparaciones de S01–03 coincidieron con sus controles en desenlace, estado final y DML. No se compararon todas las consultas ni tiempos.|
|5403-09|Respaldada para el usuario ensayado|36/36 comparaciones entre perfiles de usuario coincidieron en resultados de negocio y cierre. U17 y W17 rechazaron. No se exige igualdad de auditoría.|
|5403-10|Respaldada|336/336 observaciones posteriores cumplieron rango y producto redondeado. La igualdad incondicional entre importe pedido y reconstruido queda refutada por W16.|

## Condiciones observadas

En P examinado se informa de lecturas dentro de _check_prepayment_percent. El guion indica que no se observó esa lectura. DML cuenta sentencias filtradas por ensayo, no filas. B indica reversión, C confirmación y E rechazo seguido de reversión. Las referencias son líneas de [Observaciones.jsonl](Observaciones.jsonl) para el bloque 1 detallado.

|Brazo|Línea|P examinado|P asignado por inversa|A leído antes del cierre|DML|Cierre|
|---|---:|---|---|---|---:|---|
|W00|11|—|—|20|0|B|
|W01|39|0,25|—|50|1|B|
|W02|6|0,25|0,25|50|1|B|
|W03|50|0,25|0,25|50|1|B|
|W04|38|0,10|0,10|20|1|B|
|W05|51|0,10|0,10|20|1|B|
|W06|7|0,10|0,25|50|1|B|
|W07|46|0,10|0,25|50|1|B|
|W08|47|0,25|0,25|50|1|B|
|W09|54|—|—|0|0|B|
|W10|10|0|0|50|1|B|
|W11|59|1,25|1,25|rechazo|0|E|
|W13|23|—|—|30|2|B|
|W14|2|0,25|0,25|50|1|C|
|W15|43|0,10|0,25|50|1|C|
|W16|55|0|0|50|1|C|
|W17|15|1,25|—|rechazo|0|E|
|C00|22|0,10|—|20|4|B|
|C01|27|0,10|0,25|50|4|B|
|C02|19|0,10|0,25|50|4|B|
|C04|35|0,10|0,25|50|4|C|
|C05|31|0,10 en los dos|0,25 solo segundo|20 y 50|5|B|
|S01|34|0,25|0,25|omitida|1|B|
|S02|58|0,10|0,25|omitida|4|B|
|S03|30|0|0|omitida|1|B|
|U01|62|0,25|—|50|1|B|
|U02|14|0,25|0,25|50|1|B|
|U06|18|0,10|0,25|50|1|B|
|U14|26|0,25|0,25|50|1|C|
|U17|3|1,25|—|rechazo|0|E|
|UC01|42|0,10|0,25|50|4|B|

## Alcance sobre K25–K30

|Afirmación|Validado localmente|Reserva|
|---|---|---|
|K25|Despacho por nombre a la implementación de sale para A.|Sin sustitución del método, referencia callable ni comparación entre MRO.|
|K26|Campo editable sin almacenamiento propio, permisos de dos perfiles y protección diferenciada.|Sin interfaz, inversa compartida ni múltiples destinos de una misma inversa.|
|K27|Cambio de P y decisión con T cero. La identidad universal de ida y vuelta queda refutada.|El onchange permanece estático.|
|K28|Se observaron las dos rutas del descriptor sobre registros existentes.|Sin generalizar agrupaciones por referencias compartidas.|
|K29|Preparación, inserción, comprobación y posterior asignación distinguidas en los brazos válidos.|No resuelto el rechazo en las dos condiciones omitidas.|
|K30|Caché, estado SQL, cierre y reconstrucción son distinguibles.|Divisa y configuración concretas.|

Se conservan los enunciados amplios anteriores con su alcance estático. K31–34 registran por separado lo validado. No se convierte la ausencia de eventos en garantía de cobertura total.
