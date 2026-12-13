# Matriz de efectos (06.07.06)

Canales de eliminación y sus efectos. [O] observación de código; [D] deducción; nada observado en ejecución.

|Canal|Quién ejecuta|`@api.ondelete` de los afectados|`unlink` de los afectados|`modified`/recálculo|Caché|Autorización|
|---|---|---|---|---|---|---|
|`unlink` sobre `self`|ORM (models:3658-3803)|sí, solo en `self` (3670-3678)|—|`modified(before=True)` (3698-3699)|`invalidate_all` (3792)|`check_access('unlink')` (3667)|
|Cascada FK (`cascade`)|PostgreSQL [D]|no|no|[P] Q65, Q67|`invalidate_all` de la operación que la origina|ninguna del ORM [D]|
|FK `set null`|PostgreSQL [D]|no|no|[P] Q64|ídem|ninguna del ORM [D]|
|FK `restrict`|PostgreSQL [D]|no|no|—|—|rechaza el `DELETE`; traducción de excepción [P] Q33|
|`company_dependent` Many2one|ORM por SQL (3741-3784)|no|no|—|ídem|—|
|Pares de Many2many|PostgreSQL por FK [D] o ORM por `DELETE` de pares (:1615-1633)|no|no|`modified` (:1704-1707)|caches de hermanos/inversos (:1641-1702)|lectura/dominio de lo añadido (:1592-1599)|
|One2many `UNLINK`/`SET`/`CLEAR` con cascada|ORM `unlink` del hijo (:1059-1063)|sí|sí|sí|sí|`unlink` del hijo|
|One2many `UNLINK` sin cascada|ORM `write` del hijo (:1063)|no|no|sí (`write`)|sí|`write` del hijo|

## Propagación

|Elemento|Comportamiento [O]|Evidencia|
|---|---|---|
|Antes/después|`modified` antes y después para campos que modifican relaciones|models:3887-3888, 3930, 3950|
|Selección del inverso|primero sin dominio; si no, búsqueda por columna|models:6408-6442|
|Creación|no sigue Many2one; ni Many2many almacenado sin inversos|models:6396-6404|
|No almacenados|se invalidan, no se recalculan|models:6350-6352|
|Sudo / archivados|recorrido con sudo y `active_test=False`|models:6380|
