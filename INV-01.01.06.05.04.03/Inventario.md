# EXP-5403 · Inventario y reproducción

[Informe](Informe.md) · [Matriz](Matriz.md) · [Resultados](Resultados.csv)

## Evidencias

|Identificador|Contenido|
|---|---|
|EV-5403-P|[Base.md](Base.md) conserva sin cambios el plan de INV-01.01.06.05.04.02. [Protocolo.md](Protocolo.md) es la ampliación anterior al montaje. Ambos se comprobaron por hash antes del ensayo.|
|EV-5403-F|[Fuentes.sha256](Fuentes.sha256) registra 16 archivos relativos a /opt/odoo/odoo. Trece coinciden con el [inventario anterior](../INV-01.01.06.05.04.02/Inventario.md). Las restantes cubren usuario, compañía y grupos. [Preparacion.json](Preparacion.json) registra también módulos y hashes de métodos efectivos y restricciones, incluidos los de las extensiones.|
|EV-5403-L|[Ejecucion.log](Ejecucion.log) conserva fecha UTC, imágenes, verificaciones y limpieza. [Primer montaje](Montaje1/Ejecucion.log) conserva el fallo previo a las pruebas, el controlador y el cliente de esa preparación. Su Original.jsonl está vacío. El cambio del controlador se limitó a la conexión auxiliar de notificación en el servidor desechable.|
|EV-5403-O|[Original.jsonl](Original.jsonl) recoge la salida producida durante la ejecución. La primera línea es la preparación y las 186 siguientes son las observaciones. [Observaciones.jsonl](Observaciones.jsonl) separa las pruebas sin la preparación. El informe y el CSV numeran este segundo archivo desde 1.|
|EV-5403-S|[Servidor.json](Servidor.json) conserva las 294 sentencias de modificación de pedidos y líneas de las ventanas medidas, con PID, tiempo y XID. No es un volcado de todo el tráfico SQL. El XID de inicio puede ser cero.|
|EV-5403-B|[Bloques.sha256](Bloques.sha256) registra huellas de líneas sin salto final y de tres bloques de 62 líneas cada uno con salto final. Se generó al separar los datos tras la ejecución. La salida cruda se escribió incrementalmente.|
|EV-5403-R|[analisis.py](analisis.py) lee las capturas, coteja secuencias y aplica el oráculo decimal. [Resultados.csv](Resultados.csv) es un derivado de una fila por prueba.|

## Cómo leer una prueba

La clave combina bloque, brazo y modo. El campo op remite al brazo de referencia cuando se cambia de usuario o se omiten controles. peticion conserva la entrada anterior a la llamada. En create, buscar el retorno de _prepare_create_values y la entrada de _create para distinguir nombres, valores de A, P y T y precomputación. Los otros valores de negocio se minimizan. Los datos del contexto y la identidad efectiva se conservan por réplica.

Los eventos n y los índices s empiezan en cero. El estado s agrupa mapas del escritor. tc representa trabajo pendiente, dirty indica campos marcados, protegidos conserva identificadores por campo del pedido y cache recoge los tres campos para IDs reales. La ausencia de una clave no significa cero. Las pilas son de marcos Odoo. Un evento de retorno del perfil puede acompañar la propagación de una excepción. El desenlace se contrasta con error, traza, cierre y las lecturas externas. El último rollback del lector de solo lectura no pertenece al escritor.

En lecturas, interior corresponde al escritor REPEATABLE READ y exterior a un lector nuevo READ COMMITTED de solo lectura. En rows, cada ID se asocia a porcentaje, total, estado y xmin. El nulo SQL se representa como cadena None. final es la consulta externa posterior y sesion la proyección SQL del nuevo lector ORM REPEATABLE READ de solo lectura. reconstruido procede de su acceso a A. Las consultas de control se identifican por fase. S01–03 no incorporan consultas intermedias.

En el CSV las columnas P_examinado y P_asignado contienen pares de evento y valor. Los perfiles mínimos no aportan invocaciones internas. La columna SQL_interior usa la última muestra disponible tras la intervención. El analizador compara los valores de negocio, orden de DML, retornos de lectura, estado y cierre. Excluye xmin de las comparaciones entre copias y normaliza horas y espacios del SQL. La restitución dentro de cada copia sí se contrasta con xmin.

## Reproducción sin Odoo

En una carpeta nueva copiar analisis.py, Original.jsonl, Observaciones.jsonl, Preparacion.json, Servidor.json y Bloques.sha256. Ejecutar con Python 3 sin optimización.

```powershell
python -B analisis.py
```

El análisis debe regenerar Resultados.csv, mostrar 336 observaciones de filas posteriores, 294 DML conciliados y un diccionario de discrepancias vacío. La evaluación decimal de W12 y C03 carece de llamada ORM. El análisis local se volvió a ejecutar y produjo el mismo SHA-256 del CSV. No constituye una reproducción independiente del laboratorio.

## Reproducción experimental en laboratorio autorizado

El controlador [laboratorio.py](laboratorio.py) es específico del laboratorio local Docker Linux con odoo20_app, odoo20_db, inv00_lab y el volumen odoo20_src. Requiere las mismas fuentes, módulos, rutas, imágenes y configuración. Revisar la coincidencia de las imágenes con el log antes de repetir. No usar con una base operativa. Crear una carpeta vacía y copiar sin recodificar Base.md, Protocolo.md, Fuentes.sha256, laboratorio.py, [experimento.py](experimento.py) y analisis.py. La ejecución experimental usa únicamente las condiciones incluidas en la ampliación.

```powershell
python -B laboratorio.py
python -B analisis.py
```

El cliente se entrega por entrada estándar dentro del contenedor, nunca se ejecuta por separado. laboratorio.py:27–60 verifica fuentes y plan, crea el servidor temporal y lee la copia lógica. Las líneas 61–99 preparan roles, validan módulos y arrancan el cliente con código de solo lectura. Las líneas 100–138 conservan resultados y gestionan el cierre. experimento.py:44–126 recoge preparación, plantilla y orden. Las líneas 127–215 definen peticiones y observaciones. Las líneas 216–275 efectúan las operaciones y verifican el cierre. Desde 276 se crean las copias y procesos de cada brazo. Los identificadores y tiempos de otra ejecución podrían diferir. El analizador fija los IDs del testigo y del objetivo de esta serie y debe comprobarse su correspondencia antes de usarlo con otras plantillas.

## SHA-256 del corte documental

Las rutas ascendentes son los cinco maestros actualizados. Corte_anterior conserva las versiones que se contrastaron con el inventario precedente. Se excluye este inventario de su propia lista.

```text
d9af9851a657cd93174d6ec5d0579418c119d185e1cc64a4caecf1851f2aadc0  analisis.py
2ca9e3c676bcd78afcd5b4a44ce4643820050a33c9e411fce676e6c3e5e6c4eb  Base.md
f66b3cc1b0a525c14d0a28f3347df9cb0960947c1aca3647971e3d39342a6525  Bloques.sha256
29a64943d0a04f1fe823f8956b99bc9845408f1f80bc1d8aed997b5b9fd2cca2  Corte_anterior/COVERAGE_MATRIX.md
25f5d0c852c59eccd60d62656488031f39e29dccab74679e3580ee8b872771e5  Corte_anterior/KNOWLEDGE_REGISTER.md
c20e09515f4f24e93e37f417dfa539be7b4e94bfc688dbabf5202aa56a4a6fa6  Corte_anterior/OPEN_QUESTIONS.md
1bc41cb89a7ff86e4e7acc3ca2c87edebcba277f0c19c6ebd0d6242468939d24  Corte_anterior/PRODUCT.md
d2f0774b2d599209d55b8c82e31933d28bd9b3a205949cab929cc14ded34a85b  Corte_anterior/RESEARCH_MAP.md
481251c99775214a424f7cecc3d551bd89130213b0da55d8143e0852155f6cf3  Ejecucion.log
5f3067a81fc89a981a233a413dd16947566051a6d977dab2f8d18ebf42722bad  experimento.py
38af937259cd02262e304ecad0c5435a616df1fdde472327927d767bb41d0f48  Fuentes.sha256
d1715498e656509181eb4aa2ea42101546ec61b590b45e0d8e409a11de2b564d  Informe.md
6376d7b9e3bf8374ec82d1962c3168c5f0fba1abd2b840baeb78282191532636  laboratorio.py
ebf374006caa6db2cd22ed25a8b03398deeb14ec2a42ae8ef991eb0bab297513  Matriz.md
30035c0cb934d4e73a905c0cc1a504975e4548b0791b45932c3930d9513f96ab  Montaje1/Ejecucion.log
5f3067a81fc89a981a233a413dd16947566051a6d977dab2f8d18ebf42722bad  Montaje1/experimento.py
32c489ce5a088f2d467d8c7223c78f7f8274d7f68139405be135e7f9f8e0995e  Montaje1/laboratorio.py
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855  Montaje1/Original.jsonl
f706cea7636360c272bc0bb1bec59858600c04290bb5f340e1ae20c5771ba0c9  Observaciones.jsonl
5e15c7b5a7fb937d398fdbcee374c96b79af69d671c827349f069d9900f5a78d  Original.jsonl
899378869a9ba3e888f2f410ed37e3ce9ae3a5f1cdf96e79e50dd424f9b8f43e  Preparacion.json
3eca93375a5cfd16d6fdf7e52029b0eb900cc8ab80004f659bde92ecdb592ee5  Protocolo.md
37a2682461112093a9c828f6f981bb14fac7d06baa8352ffb7175f5998039092  Resultados.csv
3b10d098c4862a51394ac7b3711b9c6caa793f34d053332c133b0b9b12844de3  Servidor.json
91f0a359d7aac6723adc57714ac3df286aa2e559288e502313a9098421665768  ../PRODUCT.md
d331f2e45f17d06ea360ea300961680d1dc60c220e7e1b3792159f9bf1145c15  ../RESEARCH_MAP.md
0d543d581b6bcba746f8318b3181b3eed304d964ad4baad654cf209587280113  ../KNOWLEDGE_REGISTER.md
8fcaeb8d3c06a77194774bf3918487c0fd210ef7ecffe9aa37db93840164fd12  ../COVERAGE_MATRIX.md
3044a25742981bc30411a39ba7b37fe34908be0caaeb80635643a14f9096b41f  ../OPEN_QUESTIONS.md
```
