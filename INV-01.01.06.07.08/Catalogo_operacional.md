# Catálogo operacional (06.07.08)

Para cada familia: entradas, condiciones, efectos potenciales (deducidos), efectos observados (experimento local) y evidencias. Se distingue **intención** (lo solicitado), **ejecución** (llamadas Python y SQL) y **resultado** (estado físico confirmado).

|Familia|Entradas|Condiciones relevantes|Efectos potenciales|Efectos observados (local)|Evidencia|
|---|---|---|---|---|---|
|Lectura|campo, registros, contexto|permisos, `active_test`, dominio, caché|valor desde caché/SQL; cálculo pendiente|colección omite archivados; lectura fría ≠ caliente si la caché es obsoleta|K13, K48, K89, K108, 07.07·H02|
|Búsqueda|dominio|`search`/`compute_sql`, normalización, `NULL`|SQL o método personalizado|equivalencia con oráculo en casos probados; `filtered_domain` evalúa valor, no `search`|K36–K50, K65|
|Escritura|valores|inversas, protección, validación|escritura en lote, inversas, recálculos|el pendiente se resuelve en la lectura; flush antes de validar|K26–K34, K67, 07.07·H17a|
|Creación|valores|precompute, defaults, validación|INSERT, inversas tras el INSERT|el `precompute` de un campo solo lectura descarta el valor aportado|K29, K68|
|Eliminación|registros|FK, `@api.ondelete`, canal|DELETE, cascada, `set null`, `restrict`|cascada sin métodos del hijo; `set null` sin escritura ORM del hijo; `restrict` → `ForeignKeyViolation`|K79, K100, K109, 07.07·H12–H14|
|Vinculación|comando LINK/SET, ids|dominio, archivado, varios orígenes|asignación al último origen (One2many) o a todos (Many2many)|archivado: error en One2many, persiste en Many2many|K94, K95, K106, K108|
|Desvinculación|UNLINK/CLEAR|`ondelete` del inverso|suelta o borra|sin cascada suelta; con cascada borra; `UNLINK` ≠ `DELETE`|K84, K106, K107|
|Recomposición de colecciones|listas de comandos|orden efectivo, comandos previos|diferido vs inmediato|`[LINK x, UNLINK x]` deja `x` vinculado; con cascada `MissingError` sin efectos|K93, K107|
|Cálculo|dependencias|`modified`, pendientes|recálculo en lote|dependiente almacenado recalculado tras `set null`|K13, K67, K110|
|Invalidación|escritura/borrado|ruta de propagación|caché invalidada o no|escribir un lado deja actualizada la colección del inverso|K66, K74, K78, 07.07·H11|
|Sincronización|`flush`|cuándo se vacía|SQL emitido|tras `flush` visible en la propia conexión, no en otra|K15, K112|
|Confirmación|`commit`|estado final|persistencia|pares, valores y borrados visibles desde otra conexión solo tras commit|K15, K112|
|Reversión|rollback / excepción|¿hay savepoint? ¿se captura la excepción?|estado inicial restaurado|rollback restaura el estado; **excepción capturada y commit posterior persistió el valor inválido**|K112, 07.07·H18|

## Transacción: siete estados que el runtime no debe confundir

Operación solicitada · operación ejecutada · validación realizada · excepción producida · cambios pendientes · reversión efectiva · estado finalmente confirmado.

**Resultado local (G2, `_check_company`):** la excepción se produjo tras escribir; al capturarla dentro de la transacción y continuar, el commit persistió el producto inválido y la escritura previa del mismo `write`. Ver [contradicciones y límites](Contradicciones_limitaciones.md) §3: no implica que una petición normal de Odoo confirme una operación fallida; implica que **la excepción por sí sola no demuestra reversión** (REQ-REL-32).
