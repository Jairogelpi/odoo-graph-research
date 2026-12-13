# Matriz de evidencias (06.07.08)

Generada por `generar_matriz_evidencias.py` desde el nivel declarado en el registro; las anulaciones manuales llevan motivo. Una clase experimental es **local** a su caso.

|Clase|Código|Afirmaciones|
|---|---|---|
|Declaración observada|DO|6|
|Comportamiento deducido del código|DC|71|
|Configuración efectiva observada|CE|6|
|Restricción física observada|RF|2|
|Resultado experimental local|RL|32|
|Hipótesis|HI|1|
|Resultado refutado|RE|1|
|Desconocido / no evaluado|DE|1|

|ID|Nivel declarado|Clase|Afirmación (inicio)|Nota|
|---|---|---|---|---|
|K01|3|CE|Clase Python, nombre técnico y clase de registro tienen identidades distintas.||
|K02|2|DC|MetaModel agrupa declaraciones por módulo y recibe aportaciones mediante __set_name__.||
|K03|2|DC|Registry.load consume declaraciones tras seleccionar módulos y dependencias de la base.||
|K04|2|DC|add_to_registry distingue extensión por pertenencia del nombre a los padres y difiere aplicar las bases.||
|K05|2|DC|El MRO ordena candidatos y super puede continuar o detener la cadena.||
|K06|4|CE|En la copia, sale.order tuvo 20 bases, 66 clases en el MRO y 13 aportaciones directas. action_confirm resolvió|configuración efectiva en una copia|
|K07|2|DC|Un descriptor distingue acceso por clase y por instancia.||
|K08|2|DC|Argumentos omitidos, valores de clase y propiedades derivadas tienen distinta procedencia.||
|K09|2|DC|La composición de argumentos compatibles permite sobrescribir una sola clave.||
|K10|2|DC|Puede haber reutilización directa, composición compartida o campo propio del registro.||
|K11|4|CE|En dos registros del mismo proceso name fue la declaración, expected_date fue un compuesto compartido y show_s|comparación de 17 propiedades entre registros de una instalación|
|K12|3|CE|price_subtotal conserva _compute_amount como texto. El método de sale asigna tres resultados.||
|K13|2|DC|El descriptor comprueba pendientes antes del valor y puede ampliar el cálculo a un lote.||
|K14|3|CE|field_data, tocompute y field_dirty representan estados distintos. _flush extrae marcas antes del SQL.||
|K15|4|RL|Seis escenarios sobre una línea. Tras flush el escritor vio 180 USD y el lector 200. Tras rollback vio 200 y t||
|K16|Interceptor y memoria INV-01|DO|Chat nativo, capacidades catalogadas, edición, aprobación y despliegue con tres identidades.||
|K17|Memoria INV-02 y consolidado|DO|Contratos tipados para un catálogo de artefactos nativos.||
|K18|INV-03.02 y consolidado §2|RE|H11 quedó refutada bajo sus criterios. El consolidado registra entre un 35 % y un 53 % de reutilizaciones inco|H11 refutada bajo sus criterios (INV-03.02)|
|K19|VC-01 y VC-02|DO|Versionado y restauración de configuración de IA en un módulo específico.||
|K20|OBS-01, Rebind y mapa de agentes|DO|Existen informes de observación de sesiones, captura de hooks e integración de agentes.||
|K21|3 · Contraste documental con captura|CE|F.41 y F.47 ocurrieron durante el primer flush de Cursor.commit, antes del retorno del commit de conexión. Se ||
|K22|2 · Reconstrucción estática|DC|Las fórmulas de venta explican los dos precios reducidos. El margen y los totales disponen de rutas concretas.||
|K23|4 · Validado|RL|En la réplica normal, W genera pendientes y R adelanta el cálculo. Tras S, la agregación de margen fuerza la e||
|K24|4 · Validado|RL|G permite observar cambios internos antes de decidir el cierre. B revierte el objetivo y C lo hace visible. Do||
|K25|2 · Comprendido|DC|La composición selecciona una referencia. Un nombre se busca sobre los registros al invocarlo y una función di||
|K26|2 · Comprendido|DC|inverse influye en el readonly por defecto. La escritura agrupa por inversa y distingue protección, acceso y a||
|K27|2 · Comprendido|DC|La inversa del anticipo de Ventas modifica el porcentaje. Con total cero elige cero, mientras que el onchange ||
|K28|2 · Comprendido|DC|La protección se aplica por campo e ID. El descriptor de un registro real deriva a Field.write o a write de mo||
|K29|2 · Comprendido|DC|create puede añadir el porcentaje antes de clasificar y proteger la fila. El INSERT y la validación de almacen||
|K30|2 · Comprendido|DC|El importe de anticipo de la declaración base es no almacenado. Una lectura de caché, un nuevo cálculo y la le||
|K31|4 · Validado localmente|RL|La inversa por nombre de A alcanzó sale en los casos previstos. La protección de P distinguió la asignación de||
|K32|4 · Validado localmente|RL|En la edición aislada válida la restricción examinó 0,25. En ediciones conjuntas válidas y creación con A exam||
|K33|4 · Validado localmente|RL|Con T cero, el escritor leyó A = 50 y después de confirmar otra sesión calculó A = 0. El producto de P y T con||
|K34|4 · Validado localmente|RL|El comercial sintético y el usuario 1 coincidieron en resultados de negocio y cierre en los seis pares. El orá||
|K35|2 · Reconstrucción estática|DC|`prepayment_amount` no declara `search`, `store` ni `compute_sql`. Buscarlo falla en la optimización por falta||
|K36|2 · Reconstrucción estática|DC|El ORM invoca `Field.search` tras normalizar operadores, con reintento del inverso negado, descomposición por ||
|K37|2 · Reconstrucción estática|DC|No hay mecanismo del ORM que compare `search` con `compute`. La equivalencia es responsabilidad del desarrolla||
|K38|2 · Reconstrucción estática|DC|`filtered_domain` construye su predicado en nivel `DYNAMIC_VALUES`, por debajo de `FULL`, donde se invoca `sea||
|K39|2 · Reconstrucción estática|DC|`is_expired` tiene `compute` sin dependencias y `search` que ignora el valor. `is_unfulfilled` tiene `search` ||
|K40|2 · Reconstrucción estática|DC|En un booleano con `search`, el método solo debería recibir `in`/`not in` con `[True]`: la normalización convi||
|K41|2 · Reconstrucción estática|DC|El ORM declara equivalencia semántica de la reescritura «en el punto dado de la transacción» (garantía expresa||
|K42|2 · Reconstrucción estática|DC|`filtered_domain` construye su predicado sin pasar por `Field.search` y evalúa el valor del campo (cálculo, ca||
|K43|2 · Reconstrucción estática|DC|`is_unfulfilled` declara `search` sin `compute`. Su método solo acepta `=`/`!=`, que el ORM ha normalizado ant||
|K44|2 · Reconstrucción estática|DC|La caché de `is_expired` no se separa por contexto (sin `depends_context`) ni se invalida por dependencias (si||
|K45|4 · Validado localmente|RL|En `is_expired`, `search`, `filtered_domain` y la lectura individual coincidieron con un oráculo independiente||
|K46|4 · Validado localmente|RL|El método de búsqueda de `is_expired` solo recibió `in`/`not in` con `[True]`. Los operadores no booleanos fal||
|K47|4 · Validado localmente|RL|`filtered_domain` y la lectura individual no invocaron `Field.search` (0 llamadas en 123 pruebas `det`); evalú||
|K48|4 · Validado localmente|RL|La caché caliente de `is_expired` quedó obsoleta al avanzar un día, al modificar `validity_date` y al cambiar ||
|K49|4 · Validado localmente|RL|`is_unfulfilled` se resuelve en `search` por la ruta de compatibilidad (primera llamada `in`/`not in` → `NotIm||
|K50|4 · Validado localmente|RL|`prepayment_amount` no admite búsqueda («no SQL representation»), pero `filtered_domain` y la lectura dieron e||
|K51|4 · Validado localmente|RL|Una sesión independiente no ve lo no confirmado; la propia sí lo ve al buscar. La instrumentación no cambió id||
|K52|3 · Observado, mecanismo sin determinar|DE|**Hallazgo bajo revisión confidencial (Q-S15):** una discrepancia de aislamiento entre rutas de acceso a regis|bajo revisión confidencial (Q-S15); no se detalla|
|K53|2 · Reconstrucción estática|DC|Un `related` es un campo del mismo tipo que su destino al que `setup_related` sintetiza `compute=_compute_rela||
|K54|2 · Reconstrucción estática|DC|Por defecto `store=False`, `readonly=True`, `copy=False`, `compute_sudo=True` (`related_sudo`). Declarar `comp||
|K55|2 · Reconstrucción estática|DC|`inverse` solo si `inherited` o ni el campo ni el destino son `readonly`; `search` y `compute_sql` solo si no ||
|K56|2 · Reconstrucción estática|DC|Atributos copiados del destino si no se declaran: `string`, `help`, `groups`, `aggregator`; comodelo, contexto||
|K57|2 · Reconstrucción estática|DC|Lectura recorre un campo cada vez para todos los registros (`[:1]` en x2many); búsqueda reescribe como `any`/`||
|K58|2 · Reconstrucción estática|DC|Dependencias: `[related]` y contextos de los eslabones, salvo `depends` explícito. El cierre transitivo de dis||
|K59|1 · Deducido de un caso|HI|`sale.order.show_sol_numbers` (related `company_id.show_sol_numbers`) debería tener `search` y probablemente `|deducción de un caso; contrastada después por K69|
|K60|2 · Reconstrucción estática|DC|`resolve_depends` expande cada prefijo de la ruta como dependencia: cambiar un eslabón o el destino dispara el||
|K61|2 · Reconstrucción estática|DC|`modified` recorre los disparadores con `sudo` y `active_test=False`; los no almacenados se invalidan (solo si||
|K62|2 · Reconstrucción estática|DC|El acceso al campo de proyección se comprueba con el usuario sobre `groups` (copiados del destino si no se dec||
|K63|2 · Reconstrucción estática|DC|Almacenado: copia con `precompute` en creación y recálculo diferido; no almacenado: proyección con caché de tr||
|K64|2 · Reconstrucción estática|DC|Relación vacía → valor nulo del tipo (recordset vacío en many2one). x2many en la cadena fuerzan `sudo` en `_co||
|K65|4 · Experimento|RL|En `show_sol_numbers` (no almacenado) la búsqueda y la lectura (fría y caliente) coinciden con el oráculo SQL ||
|K66|4 · Experimento|RL|Cambiar el destino o la relación intermedia se refleja en la lectura caliente sin recálculo pendiente (se inva||
|K67|4 · Experimento|RL|En `salesman_id` (almacenado) escribir el origen deja el recálculo pendiente (2 líneas), se resuelve en la lec||
|K68|4 · Experimento|RL|`precompute` + solo lectura: en la creación el valor aportado se descarta; una escritura SQL fuera del ORM dej||
|K69|4 · Experimento|RL|Metadatos efectivos: `show_sol_numbers` tiene `search` y `compute_sql` y no `inverse`; `salesman_id` no tiene ||
|K70|2 · Reconstrucción estática|DC|Una relación no es un objeto propio: es un `Field` con `relational=True` (`_Relational`: Many2one, One2many, M||
|K71|2 · Reconstrucción estática|DC|Almacenamiento: Many2one = columna `int4` + FK con `ondelete`; One2many = sin columna propia (se resuelve por ||
|K72|2 · Reconstrucción estática|DC|`Reference` y `Many2oneReference` no son `_Relational` (pseudorrelacionales, sin FK); solo un One2many puede e||
|K73|2 · Reconstrucción estática|DC|Ausencia de destino: caché `None` (Many2one) o tupla vacía (x2many); `required` con `ondelete='set null'` está||
|K74|2 · Reconstrucción estática|DC|La inversión de campos es de mantenimiento de caché/invalidación, no una restricción semántica; un One2many re||
|K75|2 · Reconstrucción estática|DC|`ondelete` por defecto: `restrict` si requerido, si no `set null` (transitorio→no transitorio: `cascade`/`set ||
|K76|2 · Reconstrucción estática|DC|El `NOT NULL` real se lee de PostgreSQL (`not_null_fields`) y condiciona el SQL (`IS NULL OR`, `JOIN`/`LEFT JO||
|K77|2 · Reconstrucción estática|DC|Vacío = `None` en caché, `NULL` en columna, recordset vacío al leer, `False` al escribir/leer; el nombre visib||
|K78|2 · Reconstrucción estática|DC|La escritura actualiza en caché los One2many inversos del antiguo y del nuevo destino; en el nuevo, solo los r||
|K79|2 · Reconstrucción estática|DC|El borrado es un `DELETE` SQL; la cascada/`set null`/`restrict` de las FK las aplica PostgreSQL y el ORM inval||
|K80|2 · Reconstrucción estática|DC|One2many no tiene almacenamiento propio: si el inverso es columna almacenada, las conexiones son las filas del||
|K81|2 · Reconstrucción estática|DC|Para el caso ordinario (One2many persistido por Many2one almacenado, registros reales, sin pendientes): persis||
|K82|2 · Reconstrucción estática|DC|El inverso solo se valida por existencia en la clase; el tipo (Many2one/Many2oneReference) condiciona `setup_i||
|K83|2 · Reconstrucción estática|DC|En la rama almacenada-real de `One2many.write_batch`, el dominio se comprueba al crear y vincular (y en SET/CL||
|K84|2 · Reconstrucción estática|DC|`unlink(lines)` de One2many (usado por UNLINK y SET/CLEAR) borra si el Many2one inverso es `cascade`, si no lo||
|K85|2 · Reconstrucción estática|DC|`concat` elimina el par Many2one + One2many inverso al componer rutas del árbol de disparadores; el motivo no ||
|K86|2 · Reconstrucción estática|DC|Un Many2many almacenado se identifica por la terna `(relation, column1, column2)` registrada en `many2many_rel||
|K87|2 · Reconstrucción estática|DC|Dos campos pueden compartir la terna (hermanos) solo con mismo modelo/comodelo y esquema explícito en ambos, o||
|K88|2 · Reconstrucción estática|DC|La tabla se crea con `PRIMARY KEY(id1,id2)` e índice `(id2,id1)`; las FK (`column1` cascade; `column2` con el ||
|K89|2 · Reconstrucción estática|DC|Lectura: unión con la tabla relacional y el comodelo con dominio, `sudo`, `active_test=False` y orden del como||
|K90|2 · Reconstrucción estática|DC|Escritura: calcula el estado previo (en sudo si almacenado), conserva conexiones con destinos ilegibles y no c||
|K91|2 · Reconstrucción estática|DC|La tabla `sale_order_line_invoice_rel` se declara en dos campos de `sale` (`invoice_lines`, `sale_line_ids`) y||
|K92|2 · Reconstrucción estática|DC|`Command` es un `IntEnum` (0–6) con constructores que devuelven tuplas de tres elementos sin validar; el forma||
|K93|2 · Reconstrucción estática|DC|En One2many real los comandos no se ejecutan en el orden listado: UPDATE y UNLINK sin cascada son inmediatos; ||
|K94|2 · Reconstrucción estática|DC|En One2many real, LINK y SET asignan solo al último registro de origen; CREATE crea una línea por origen; CLEA||
|K95|2 · Reconstrucción estática|DC|En Many2many real todos los orígenes comparten LINK y SET, CREATE crea un único registro y los destinos ilegib||
|K96|2 · Reconstrucción estática|DC|UPDATE escribe en el registro del comodelo sin comprobar que esté vinculado al origen (One2many y Many2many).||
|K97|2 · Reconstrucción estática|DC|Corrección C15: models:1385-1399 pertenece a `default_get`; no es una comprobación de permisos de `write`. Ret|corrección C15 de una referencia|
|K98|2 · Reconstrucción estática|DC|El `ondelete` por defecto de un Many2one es `restrict` si es obligatorio y `set null` si no (transitorio: `cas||
|K99|2 · Reconstrucción estática|DC|`check_foreign_keys` crea la FK si falta y la sustituye si difiere el destino o la acción, al final de la inic||
|K100|2 · Reconstrucción estática|DC|`unlink` ejecuta `@api.ondelete` solo sobre `self`, hace `DELETE` SQL, marca dependientes con `modified(before||
|K101|2 · Reconstrucción estática|DC|Los Many2one `company_dependent` aplican `restrict`/`set null` mediante SQL en `unlink` y bloquean el borrado ||
|K102|2 · Reconstrucción estática|DC|`@constrains` y `_check_company` validan el estado resultante solo de los campos escritos, tras `write`/`creat||
|K103|2 · Reconstrucción estática|DC|`modified` y `_modified_triggers` propagan por el primer inverso sin dominio o por búsqueda por columna, con s||
|K104|4 · Experimento|RF|En esta instalación, 2 286 de 2 294 Many2one almacenados con tabla propia tienen FK con la acción esperada, ni|FK/NOT NULL leídos de PostgreSQL en esta instalación|
|K105|4 · Experimento|RF|La PK de una tabla Many2many sigue la orientación del campo que la creó y el índice adicional es el inverso; l|PK/índices leídos de PostgreSQL; orientación por tabla|
|K106|4 · Experimento|RL|Con varios orígenes: One2many `CREATE` crea un hijo por origen, `LINK` solo al último y `SET` desvincula los h||
|K107|4 · Experimento|RL|En One2many el orden efectivo difiere del solicitado: `[LINK x, UNLINK x]` deja `x` vinculado sin cascada y fa||
|K108|4 · Experimento|RL|La colección devuelta omite registros archivados (o fuera de dominio) que siguen persistidos; vincular un arch||
|K109|4 · Experimento|RL|La cascada física por FK elimina hijos y pares relacionales sin `unlink` ni `@api.ondelete` de los hijos; `set||
|K110|4 · Experimento|RL|En `unlink` de una línea el orden fue `@api.ondelete`, `modified(before=True)`, `DELETE`, `invalidate_all`; tr||
|K111|4 · Experimento|RL|`@constrains` se evalúa cuando la fila ya está actualizada (H17a refutada), solo para los campos escritos y es|contiene un resultado refutado: 07.07·H17a (la fila ya estaba actualizada al validar)|
|K112|4 · Experimento|RL|Aislamiento transaccional: ninguna escritura es visible desde otra conexión antes del commit; el rollback devu||
|K113|2 · Síntesis documental|DO|Auditoría de K01–K112: 7 contradicciones, refinamientos o correcciones (C-1…C-7) y 6 grupos de duplicados conc|síntesis documental|
|K114|2 · Síntesis documental|DO|La serie 06.07.07 no fue una evaluación ciega: predicciones fijadas desde el código evaluado y cuatro pilotos |síntesis documental|
|K115|4 · Experimento local|RL|Capturar una excepción empresarial no garantiza reversión efectiva: con `_check_company` capturada y commit po||
|K116|4 · Experimento (extracción)|RL|En esta instalación el grafo de 514 modelos concretos (2 658 pares) es casi conexo (componente de 511) y tiene||
|K117|4 · Experimento (extracción)|RL|Cascada física: 308 aristas `cascade`, 226 `restrict`, 1 751 `set null`; cierres de cascada pequeños (≤ 44; `r||
|K118|4 · Experimento (extracción)|RL|Registro, metadatos persistidos y PostgreSQL coinciden en 4 198 campos relacionales sin divergencias; `ir_mode||
|K119|4 · Experimento (extracción)|RL|**Corrección de 06.07.07:** `ir_attachment_spreadsheet_mixin_rel` no carecía de PK sino de tabla: es el Many2m||
|K120|4 · Experimento (extracción)|RL|Atribución por módulo: 3 957/3 957 campos relacionales con módulo declarante coherente con el propietario del ||

Hipótesis de la serie 06.07.07: 21 respaldadas (clase RL), 1 refutada (07.07·H17a, clase RE); sin hipótesis no evaluadas en la serie, pero ver las preguntas no evaluadas en su [Cobertura](../INV-01.01.06.07.07/Cobertura_preguntas.md).
