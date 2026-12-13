# EXP-5302 · Evidencias y reproducción

## Lectura del expediente

- **EV-5302-P** · [Diseño](../Diseno.md), [protocolo previo](Protocolo.md), [errata](Errata.md) y [registro de ejecución](Ejecucion.log). La hora del registro está en UTC. El primer intento del 12 de diciembre de 2026 empezó a las 17:25:28. La repetición transcurrió de 17:27:32 a 17:29:02. Intento1 conserva el controlador original, su registro y SQL parcial respecto al conjunto de evidencias. No se usa para inferir resultados.
- **EV-5302-A** · [Preparacion.json](Preparacion.json) contiene modelos, MRO de 43 entradas para la línea y 66 para el pedido, módulos, moneda, empresa, campos, estado inicial y orden. Los nombres de campos corresponden a las proyecciones de experimento.py. El registro de ejecución identifica imágenes Docker, código y lista de módulos por SHA-256.
- **EV-5302-O** · [Observaciones.jsonl](Observaciones.jsonl) contiene 120 objetos. Localizar por bloque, brazo como cadena sin cero inicial salvo 03s y 04s, y modo det o min. eventos[n].s indexa estados desde cero. tc representa tocompute y dirty representa field_dirty. Se conservan IDs de ventas y recuentos ajenos. El guion en cache indica ausencia. ns mide tiempo monotónico relativo. Las pilas incluyen marcos de Odoo seleccionados por ruta. lecturas contiene interior y exterior. final es independiente. En 15 consultar también segundo y barrera.
- **EV-5302-S** · [Servidor.json](Servidor.json) conserva 264 UPDATE de ventas filtrados del CSV temporal, 132 en modo detallado. Correlacionar por PID de lecturas iniciales y segundo_pid, orden, SQL y claves. El XID registrado al emitir una sentencia puede ser 0. No usarlo aisladamente. La cantidad de filas procede del cliente detallado. No se retuvo un volcado completo del servidor.
- **EV-5302-R** · [Resumen.csv](Resumen.csv), [matriz](Matriz.md) e [informe](Informe.md) son derivados. Corte_anterior contiene los cinco maestros previos, contrastados con el inventario del diseño. Las rutas que empiezan por dos niveles ascendentes identifican el corte actualizado de los maestros.

## Reproducción

Para comprobar sin Odoo, copiar Observaciones.jsonl, Servidor.json, [resumen.py](resumen.py) y [contrastes.py](contrastes.py) a una carpeta vacía con Python 3. Ejecutar allí los dos comandos siguientes. El primero regenera Resumen.csv. Deben aparecer cuatro listas vacías de discrepancias y el mensaje final de contrastes superados.

```powershell
python -B resumen.py
python -B contrastes.py
```

Para repetir el experimento completo se necesita el mismo laboratorio local autorizado, Docker con contenedores Linux, odoo20_app, odoo20_db, volumen odoo20_src de solo lectura y extra-addons verificado. Crear una carpeta vacía hermana de Validacion manteniendo ../Diseno.md. Copiar allí sin recodificar Protocolo.md, [laboratorio.py](laboratorio.py), [experimento.py](experimento.py) y los dos scripts de análisis. Desde esa copia ejecutar primero `python -B laboratorio.py` y luego los dos comandos anteriores. Mantener activas las aserciones. No ejecutar el cliente por separado. Una nueva ejecución genera identificadores y tiempos propios. La plantilla efímera se destruyó, por lo que la repetición depende del estado de inv00_lab y de las imágenes disponibles.

El controlador verifica protocolo y diseño (27–29), inspecciona el entorno y realiza pg_dump en modo de solo lectura de inv00_lab hacia PostgreSQL temporal sin red exterior (30–57). Los roles, permisos, restauración y verificación de módulos operan en la copia (58–78). El cliente aislado usa código de solo lectura, almacenamiento temporal y loopback, sin filestore ni configuración original (79–99). Se filtra el registro del servidor, se guardan las capturas y se eliminan los contenedores temporales (100 en adelante). El cliente desactiva HTTP, cron, workers e instalación o actualización de módulos. No se requiere modificar Odoo para repetirlo.

## SHA-256 del corte de entrega

Rutas relativas a este inventario, excluido el propio inventario. Los maestros pueden evolucionar después del corte.

```text
13a9869081ebffa842f496846da37ba74df10c5748c847f47bead6a653622e08  contrastes.py
e9c12b22125604ff664b48b45d6b8d8251c4bd9e0aae6112b6b19acf73a36430  Corte_anterior/COVERAGE_MATRIX.md
dbdf4c557ea8d393415d90fe1fda944f19670002b654693fa713807e27efb64b  Corte_anterior/KNOWLEDGE_REGISTER.md
fef545d32f070c4c9e1ca60195e9cf55fe2d2fdd3f64810f92e3133e145e6042  Corte_anterior/OPEN_QUESTIONS.md
204f2fe6e5988d37dcb8eaf67f7ae1815c3c6eed174ae9eb762cc3f5c151af8d  Corte_anterior/PRODUCT.md
a55e6ca9a600d7da7ba01b7f271874faeaf3edbfc29106d15ef49b6436d464ba  Corte_anterior/RESEARCH_MAP.md
fa80c8d4a069985ce1c7a6c568ca40ad1f5b419cb6af4233921c91d821ae3b74  Ejecucion.log
fb8fb16339d6fd2334c73bedec54b7198d49ac53ec24c9a85bfc348699e7f71e  Errata.md
5735491cd16876fbda24b7dbdd4aaec57e75985bec755466381b215961ab9829  experimento.py
6abc9d92f866e5c7e4a62fb8504fead3b65fd4de725d5b717f93692415cb5d82  Informe.md
51108c0074b0d8cd86ce8cf75cbe076e6a9d07a09ab377f5f70a793c310c7336  Intento1/Ejecucion.log
80f90c9d0fc7a8993d6ee71999d0289f38925ede8222feb431d6157905661735  Intento1/laboratorio.py
5d63f107bf9fad6630e367ed5e3e56c9b48cab84ac3e6ae6f53a301bf0d309b6  Intento1/Servidor.json
84e65ee70ff2424ceae2810fae15fd9024f1174f6fbe197630eb8f0cfaac694d  laboratorio.py
2ef105d2d039ba7f9a24375a9ce6b68a87a1f9f90486a91f3b4429ea95bcc407  Matriz.md
44bca493693fb038cd65d3c69c5dbe5514adf00a6cba2c018543b85efd83fd9d  Observaciones.jsonl
7f8812eec6fa7bd1dff3ce798d8c9c2a61272913555207498b3a560062075304  Preparacion.json
6c4f9b828963500612f7991920ed085143ed7b57d80e146c1b7eb7b68f2f127b  Protocolo.md
258e946baa6d8809a742b460b4c3624f9f615b6e8177e112e820e2834e526211  Resumen.csv
714891216f63d3bff823cfb1ac8e672589a48ed910de5cd9c461696718c89ff6  resumen.py
191c21c9e99dbddbd8afb89cf1b334044790ebe5add896a5b4c9577a18b119be  Servidor.json
d58e409be350574ff8370f4fb0df578480a4ffe464fb92ae7b5c6c45f20f1a34  ../../PRODUCT.md
d402fc05a2224b55a8ddc182c757a424a47be5a879d922767edf64c0f01533cd  ../../RESEARCH_MAP.md
8eedee6af767de2a61f20edf1092cd117f33efb208db02e65d982fd141c46ebc  ../../COVERAGE_MATRIX.md
476e5e27074fb52387de7f9f1ec3715ff30f74a6a7274f509a8f42773ab5bf12  ../../KNOWLEDGE_REGISTER.md
78273d8fd4cb40ff3a3bce821d467958797df663ec0dd582b93074f346d092db  ../../OPEN_QUESTIONS.md
5e73a7bfeeaeeabc2d09499dbbe8577240f92d5cf5af82ba3419c3e65a3a17a7  ../Diseno.md
4f0f998e752fdaf486343e1883b436a221dcbb99aef4fadc84a84a7da00fa7ab  ../Inventario.md
3b1e1eee85653c11a2460ad9d0d5b31898f3346a41dff74b8275c18c838a8aa0  ../Informe.md
7c41936c0cb383bbb215571fe9afeb4ab09fd18885b561b8f9cc6fa4841f4ec3  ../Evidencias_F.json
```
