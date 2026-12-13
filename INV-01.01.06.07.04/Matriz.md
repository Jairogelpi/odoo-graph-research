# Matriz de condiciones · Many2many

**[O]** salvo la columna Deducción. Líneas: `orm_fields_relational.py` salvo prefijo.

|Condición|Efecto|Líneas|Deducción|
|---|---|---|---|
|`store` falso|`relation=column1=column2=None`; sin tabla; `read` no aplica; búsqueda SQL imposible|:1342-1343, :849-850|colección derivada|
|`relation` implícita|`<t1>_<t2>_rel` alfabético; `assert` si t1 = t2|:1327-1333|autorreferente exige parámetros explícitos|
|`column1`/`column2` implícitas|`<tabla>_id` del modelo y del comodelo|:1336-1339|—|
|`ondelete`|solo `cascade`/`restrict`; FK de `column2`|:1315-1320, :1425-1429|`restrict` bloquea borrar el comodelo|
|FK de `column1`|`cascade`, `force=False`|:1421-1424|—|
|Tabla del modelo/comodelo no ordinaria|no se crea la FK de ese lado|:1420, :1425|sin integridad física de ese lado (Q52)|
|PK / índice|`PRIMARY KEY(id1,id2)` + índice `(id2,id1)`|:1384-1388|no hay duplicados de par|
|Ternas iguales|hermanos; permitido con mismo modelo/comodelo y ambos explícitos o con un `_auto=False`|:1350-1360|—|
|Ternas cruzadas|inversos|:1365-1371|—|
|Ternas iguales sin permiso|`TypeError`|:1361-1362|orden de carga (H)|
|Lectura|`JOIN` rel + dominio + `sudo` + orden del comodelo|:1431-1458|D ⊆ P por JOIN y dominio|
|Acceso y archivado|filtrados al convertir a record|:692-725|V ⊆ D|
|Escritura de usuario sin acceso a algunos destinos|esos pares se conservan|:1497-1520, :1525-1531|preservación|
|`SET`/`CLEAR` con `active_test`|inactivos no se comparan ni se quitan|:1487-1496, :1607-1608|archivados persisten|
|Destinos añadidos|acceso de lectura y dominio comprobados|:1592-1599|—|
|`DELETE`|borra el registro del comodelo; FK elimina filas|:1584-1587, :1527|—|
|SQL|`INSERT … ON CONFLICT DO NOTHING`; `DELETE` de pares|:1615-1633|—|
|Hermanos e inversos|actualiza caché con dominio y llama a `modified`|:1641-1707|—|
|Campo no almacenado|escritura solo en caché|:1615|según `inverse` del campo (P)|
|Registro nuevo|`NewId`, solo caché|:1538-1542, :1574-1575|—|
|Personalizado (`x_`)|nombre `x_<t1>_<t2>_rel`; `id1`/`id2` si tablas iguales; aviso en el `onchange`|ir_model:929-968|dependencias ocultas entre personalizaciones|
