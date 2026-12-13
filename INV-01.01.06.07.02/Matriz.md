# Matriz de atributos y mecanismos de Many2one · INV-01.01.06.07.02

Todo **[O]** salvo la columna «Deducción». Líneas: `orm_fields_relational.py` (salvo `reg`, `fields`, `models`).

|Atributo / mecanismo|Valor por defecto|Efecto observado|Líneas|Deducción|
|---|---|---|---|---|
|`comodel_name`|obligatorio|debe existir en el registro|:83-86|—|
|`ondelete`|`restrict` si requerido, si no `set null` (transitorio→no transitorio: `cascade`/`set null`)|se traduce a FK; combinaciones inválidas lanzan error|:262-291; reg:1015-1052|el efecto real lo aplica PostgreSQL|
|`required`|falso|`NOT NULL` real leído de la base; condiciona SQL|reg:880-906; :491, :556|`required` declarado ≠ restricción física si la columna no la tiene|
|`delegate`|falso|solo con `_inherits`; implica `bypass_search_access`|:248-260|—|
|`bypass_search_access`|falso|exige leer el destino al escribir; omite reglas al buscar|:404-408, :492|—|
|`index`|ninguno (`btree_not_null` solo si `company_dependent`)|—|fields:290, 510|sin índice propio si no se declara|
|`company_dependent`|falso|columna `jsonb`; sin FK|fields:889-891; :304-305|integridad solo en el ORM|
|`check_company`|falso|`_check_company` en create/write|models:3351, 3990, 4233|—|
|FK|se crea|ausente en vistas, comodelo `_auto=False`, `ir_actions`, `company_dependent`|:303-318|sin integridad física en esos casos|
|Caché|id / `None`|`convert_to_cache` acepta int, recordset, tupla, dict|:326-349|—|
|Escritura|—|filtra iguales; actualiza inversos One2many (con dominio)|:397-461|caché del inverso depende del dominio|
|Lectura|—|`(id, display_name)` en sudo; vacío→`False`|:363-375|visibilidad del nombre = derechos sobre el registro actual|
|Búsqueda `any`/`any!`|—|`IN`/`JOIN`; `IS NULL OR` si nulo posible|:483-548|SQL depende de usuario y atributos|
|`join`|`LEFT JOIN` (`JOIN` si `NOT NULL`)|subconsulta con reglas salvo sudo/delegate/`compute_sudo`|:550-585|—|
|Borrado|—|`DELETE` SQL; FK actúa; caché global invalidada; `company_dependent` emulado|models:3658-3792|ORM no ve la cascada|
