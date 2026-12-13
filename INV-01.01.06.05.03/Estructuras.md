# Inventario de estructuras internas

[Informe](Informe.md) · [Claves y huellas](Inventario.md)

**Observación directa.** Environment toma la transacción de cr.transaction o la crea con el registro de la base. Puede reutilizar un entorno por uid, contexto y su. Los entornos del mismo cursor comparten la transacción (E:70–90). Las claves Field de las tablas siguientes son objetos de campo, no cadenas con el nombre técnico.

|Propietario y estructura|Clave y contenido|Uso y ciclo de vida|Fuente|
|---|---|---|---|
|Transaction.field_data|Field → datos administrados por el campo. En la implementación base, ID → valor o clave de contexto → ID → valor.|Conserva valores leídos y asignados. No duplica importes en la cola de escritura. Puede sobrevivir a un flush. Se vacía con invalidate_field_data y clear.|E:633–640,867–890, F:1700–1721|
|Environment._field_cache_memo|Field → mapa de IDs seleccionado para este entorno|Acelera _get_cache. La invalidación global elimina esta referencia en cada entorno. La selectiva modifica el mapa existente.|E:531–534,874–877, F:1709–1735|
|Registry.field_depends_context y Environment._field_depends_context|Field → tupla de claves de contexto|Metadatos del registro accesibles desde el entorno. Collector elimina la entrada si la tupla está vacía.|R:326,577–587, E:546–548, T:934–948|
|Transaction.field_dirty, accesible por env._field_dirty|Field → OrderedSet de IDs|Indica pares pendientes de sincronización. _flush extrae conjuntos completos del modelo. clear descarta las marcas.|E:541–544,637–640,889, F:1799–1802, M:5868–5877|
|Transaction.tocompute|Field → OrderedSet de IDs|Trabajo de cálculo pendiente. add_to_compute añade para compute almacenado. remove_to_compute resta IDs y elimina la clave vacía. clear lo vacía.|E:467–501,647,890|
|Transaction.protected y env._protected|StackMap de campos a IDs protegidos|Cada ámbito agrega pares y retira su capa en finally. Determina la ruta de asignación. No acredita permiso de usuario.|E:199–202,424–465,645, F:1994–2010|
|Registry.field_computed|Field → lista común de campos del modelo agrupados por field.compute|Determina compañeros protegidos y pendientes retirados o repuestos en un intento.|R:611–649, F:2084–2107|
|Transaction._cache y env.cache|Vista de compatibilidad Cache sobre la transacción|No representa otro juego independiente de precios. field_data_patches sirve para adiciones relacionales x2many y queda fuera de la ruta monetaria.|E:204–207,641–649,888|
|Transaction._state_stack__ y ormcaches__|Pila de TransactionState y capas de cachés ORM|save_state conserva entorno predeterminado, capas, invalidación y secuencia del registro. No copia field_data. merge_state combina capas y restore_state limpia o reinicia el estado.|E:624–632,1022–1084|
|Transaction._wrote__|Indicador booleano auxiliar|_write_multi lo activa antes del SQL. invalidate_field_data también lo activa por precaución. Interviene al restaurar cachés. No prueba escritura.|M:4001–4003, E:874–878,1005–1013,1065–1069|
|SHARED_FIELD_CACHE en model_classes.py|Tupla de nombre de modelo y tupla de declaraciones → referencia débil a Field|Comparte descriptores compuestos en el proceso mientras exista la referencia pertinente. No contiene precios por línea ni pertenece al cursor.|C:34,435–444|

## Cómo se selecciona una vista del valor

F:1718–1721 selecciona field_data[self] y solo abre un submapa si el campo figura en _field_depends_context. E:503–529 construye una tupla en el orden de las dependencias. company aporta el identificador de compañía. uid aporta uid si compute_sudo es verdadero y el par (uid, su) en otro caso. lang utiliza el idioma o None. active_test consulta el contexto y luego el del campo, con True de respaldo. Otras listas se convierten en tuplas. Un valor que no admite hash provoca TypeError.

**Deducción limitada.** L:240–242,1079 no declara dependencia contextual explícita para el subtotal. Se espera un mapa simple si el registro efectivo tampoco aporta dependencias de contexto. La presencia de varias compañías o usuarios por sí sola no prueba particiones para ese campo. La estructura de marcas dirty no incluye una clave de contexto. Para un almacenado contextual ordinario, F:1160–1173 toma la primera entrada encontrada para ese ID y señala el problema de diseño de tener varias. La rama company_dependent de F:1154–1159 es distinta.
