# INV-01.01.06.05.02 — Ejecución de los campos calculados en Odoo 20

**La decisión de calcular depende tanto de los pendientes de la transacción como de la disponibilidad del valor.** Para un campo almacenado, Odoo comprueba primero si debe procesar pendientes. Para un campo calculado sin valor que no se recupera del almacenamiento ni del origen, puede entrar directamente en el cálculo. Ambos caminos convergen en `Field.compute_value`, pero comprueban el resultado de forma distinta.

Estudio por lectura de Odoo Enterprise 20.0+e.20261202 (P:2–3). Las claves remiten al [inventario de fuentes y huellas](Inventario.md). Las referencias describen el código instalado. Las conclusiones sobre una línea concreta son condicionales. No se importó ni se ejecutó Odoo, no se consultaron bases de datos y no se realizaron cálculos.

[Diagrama](Diagrama.md) · [Tabla de condiciones](Condiciones.md) · [Escenarios A–E](Escenarios.md) · [Efectos y límites](Efectos.md)

## 1. Punto de entrada observado

Los nombres reales son `Field.__get__(self, record, owner=None)` y `Field.__set__(self, records, value)`. También `record[fname]` con clave str invoca el descriptor (M:6201–6203). Por clase se devuelve el campo. Por instancia se comprueba el acceso de lectura salvo modo su o permiso ya memorizado. Un conjunto vacío devuelve el nulo convertido. Varios registros provocan ValueError por ensure_one en el descriptor base (F:1816–1833, M:5417–5428).

Para un registro, F:1835–1852 separa dos preguntas. ¿Hay pendientes para este campo calculado almacenado? ¿Se puede devolver ahora el valor convertido? La existencia de pendientes de otros registros basta para entrar en recompute, aunque el ID leído puede quedar fuera. Si no se obtiene el valor, F:1872–1910 prioriza recuperar campos almacenados de registros reales o leer un origen utilizable. F:1912–1951 contempla el cálculo directo. La [tabla de condiciones](Condiciones.md) incluye las salidas y excepciones de cada rama.

## 2. Qué registros se entregan al método

**Observación.** E:647 define `transaction.tocompute` como un defaultdict de conjuntos ordenados de IDs por Field. E:467–501 expone consulta, incorporación y retirada. add_to_compute exige store y compute para registros no vacíos. remove_to_compute resta IDs y elimina la clave vacía.

|Ruta|Selección del conjunto|Fuente|
|---|---|---|
|Pendientes con recursive|Itera los registros recibidos en orden. Comprueba pertenencia en cada paso y llama individualmente.|F:2062–2071|
|Pendientes sin recursive|Para cada ID recibido aún pendiente, expand_ids empieza por ese ID y añade otros pendientes únicos de igual condición real o nueva. browse toma los primeros IN_MAX, 1000 en esta distribución. with_prefetch conserva la secuencia completa como referencia para precarga.|F:20,2073–2082, U:113–123, K:13|
|Cálculo directo con recursive|Usa el registro solicitado, siempre que la rama no se encuentre protegida.|F:1912–1918|
|Cálculo directo sin recursive|_to_prefetch parte del ID pedido y _prefetch_ids, conserva IDs únicos de la misma clase lógica y filtra entradas ya presentes para este campo. Aquí no se ve el corte explícito de 1000.|F:1762–1767,1918–1924, U:113–123|

**Deducción.** La cardinalidad exigida al lector y el tamaño del conjunto que recibe el método son independientes. En la vía de pendientes el lote puede ampliar los IDs iniciales. En la directa puede reducirse después de un error de acceso o de existencia.

## 3. Qué campos se calculan juntos

Registry.field_computed es una propiedad cacheada. R:611–620 recorre los modelos y crea un agrupamiento nuevo por modelo. Para cada campo con compute verdadero utiliza `groups[field.compute]`, apunta `computed[field]` a esa lista y añade el campo. La clave es el valor de compute. Dos nombres diferentes que terminen apuntando a una misma función no se agrupan automáticamente por esa circunstancia.

R:621–649 advierte de discrepancias en compute_sudo, precompute o store. Los avisos dejan el grupo formado. En particular, el código advierte que acceder al hermano no almacenado puede actualizar el almacenado. El campo iniciador determina la decisión de sudo en F:2086–2089.

## 4. Cadena de ejecución y estado

**Observaciones directas.** La ejecución normal de la implementación base sigue estos pasos.

1. `Field.recompute(records)` sale sin pendientes o selecciona uno o varios registros. La vía directa de __get__ llama a `self.compute_value(recs)` sin usar recompute para esa ausencia (F:1924,2037–2082).
2. `compute_value(records)` conserva env, aplica sudo cuando corresponde y obtiene `records.pool.field_computed[self]`. Retira los registros de los pendientes de cada hermano almacenado antes de invocar el método. F:2091–2098 explica que leer el valor anterior podría provocar una sincronización que volviera a calcularlo.
3. Dentro de `records.env.protecting(fields, records)` llama a `records._compute_field_value(self)`. Ahora el receptor es el conjunto y el argumento es el campo iniciador (F:2100–2102).
4. `BaseModel._compute_field_value(self, field)` llama a `determine(field.compute, self)`. Si el campo está almacenado y hay algún ID verdadero, reúne los nombres del grupo y valida restricciones con `self.filtered('id')._validate_fields(fnames)` (M:4452–4458).
5. F:67–87 exige un BaseModel. Para texto hace getattr sobre los registros y llama al método ligado. Para un invocable directo le pasa los registros. Comprueba __name__ en ambas rutas y rechaza nombres que empiezan por dos guiones bajos. Puede lanzar TypeError por argumentos no admitidos o fallar al resolver el atributo. determine devuelve lo que devuelve la función. M:4453 no usa ese retorno como valor del campo.
6. Al salir del bloque se retira la protección. Ante Exception dentro del bloque, F:2103–2107 vuelve a añadir los almacenados del grupo para ese lote y relanza. La selección de reintentos por MissingError y AccessError depende del llamante. El [escenario E](Escenarios.md) distingue ambos caminos.

## 5. Asignación y protección

E:199–202,424–465 sitúa la protección en la transacción. Cada ámbito apila un mapa, reúne IDs por campo, los une a los ya protegidos y retira la capa en finally. La protección se aplica a pares concretos y controla invalidación y recálculo. Los permisos del usuario se gestionan por separado.

F:1994–2030 divide los IDs en tres grupos, por este orden.

- **Protegidos.** Llama a Field.write directamente. F:1675–1692 retira pendientes del campo, convierte el valor, descarta entradas iguales y actualiza las restantes con dirty=True. Solo para campos almacenados con columna se marcan IDs verdaderos en _field_dirty (F:1750–1760,1783–1809).
- **Nuevos sin protección previa.** Protege el grupo o el propio campo. Para relacionales notifica modified antes, realiza Field.write y notifica modified después. Si el campo es heredado puede propagar la asignación a padres nuevos.
- **Existentes sin protección.** Convierte mediante convert_to_write y llama a records.write con un diccionario, abriendo la vía empresarial ordinaria.

La retirada anticipada de pendientes, la protección y la rama de nulo en F:1914–1916 reducen reentradas. No garantizan que cualquier código personalizado termine. La detección de omisiones en F:1939–1946 solo comprueba entradas ausentes en el camino directo. **No hay una comprobación universal de que cada hermano se haya asignado durante esa llamada.**

## 6. Usuario, entorno y resultado

F:1822–1823 comprueba el campo en el entorno de la lectura. Si compute_sudo es verdadero, F:2086–2088 reasigna localmente records. M:5431–5443,5461–5464 devuelve el mismo conjunto si ya está en ese modo o conserva clase, IDs y precarga con otro entorno. E:145–150 conserva cursor y uid al no indicar usuario. Al pasar a su sin contexto explícito, clean_context elimina claves que empiezan por default_ (T:927–931). Con compute_sudo falso se conserva el modo recibido, incluso si ya era elevado.

La consulta exterior sigue con su propio record y env (F:1839–1850,1948–1951,1992). No se aprecia una segunda comprobación individual de todos los datos usados como entradas al devolver el resultado. La lectura del importe no concede acceso general a esas entradas. M:4342 muestra una particularidad de creación, donde la lectura interna puede empezar ya sobre record.sudo(). N:271–290 emplea además sudo para obtener la moneda durante ciertas conversiones, una decisión separada del indicador compute_sudo.

## 7. Aplicación a la línea de venta

L:240–248 y 1079–1089 vinculan price_subtotal, price_total y price_tax a _compute_amount. Si prevalece esa definición, cada línea recibe el importe excluido, el incluido y su diferencia. Una lectura de subtotal puede ejecutar código para otros registros y dejar resultados hermanos preparados para actualización. No acredita persistencia ni una ejecución concreta.

**Precisión respecto a la fase anterior.** F:224–227 documenta que un valor explícito o predeterminado inhibe la precomputación. M:4275–4299 muestra que _prepare_create_values descarta antes las claves con precompute y readonly verdaderos, incluso tras completar predeterminados. La condición relevante en M:4335–4344 es la ausencia de la clave en ese momento. No basta con mirar los argumentos iniciales de creación.

## 8. Preguntas abiertas

- ¿Qué composición efectiva y qué lote se observarían para una línea y una transacción determinadas?
- ¿Qué valores quedarían disponibles después de una omisión, una invalidación o un reintento concreto?
- ¿Cuáles de las marcas de actualización llegarían a una escritura confirmada y qué efectos externos tendría el código instalado?

Estas cuestiones requieren evidencia posterior. La fase termina en el análisis estático de ejecución.
