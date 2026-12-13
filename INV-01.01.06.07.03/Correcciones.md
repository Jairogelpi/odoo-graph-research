# Correcciones a 06.07.01 y 06.07.02 · reconciliación (INV-01.01.06.07.03 §0)

Criterio: separar **identidad del campo** (modelo, nombre), **identidad del almacenamiento** (columna, tabla o ninguno), **declaración**, **configuración efectiva** (tras `setup`) y **observación** (sin ejecución, solo lectura de código; no hay observaciones de comportamiento en estas fases).

|#|Dónde|Generalización|Corrección y justificación|
|---|---|---|---|
|C1|07.01 Informe §2.3; K71|«One2many … se resuelve por la columna del inverso»|Solo cuando el inverso es una columna almacenada. `One2many.read` consulta `inverse in ids` (:1001-1028). Un One2many calculado no almacenado (`product.product.pricelist_rule_ids`) obtiene su colección de `compute`; `_condition_to_sql_relational` contempla inversos no almacenados (:1213-1226). Corregido en el texto.|
|C2|07.01 Informe §6|«su persistido es el de la columna del inverso»|Un One2many con `store=True` calculado (`product_custom_attribute_value_ids`) **escribe** en el inverso al guardar (`write_batch`, rama `store and is_real`, :1051-1122); uno no almacenado no persiste nada. Corregido.|
|C3|07.02 Informe §4|«vacío ≡ cuatro representaciones»|Vale para el caso ordinario; no para `company_dependent` (`jsonb`), `NewId` con `delegate` ni valores no reconocidos (→`None` silencioso, :326-349). Corregido.|
|C4|07.02 Informe §1|«único tipo ordinario con columna»|Precisado: único `_Relational`; `Many2oneReference` y `Reference` también tienen columna pero no son relacionales (fields_reference.py:13, 58). Corregido.|
|C5|07.02 Informe §5|caché del inverso «depende del dominio»|Más exacto: el dominio del One2many se aplica tanto al actualizar la caché (:446-461) como a la consulta de lectura (:1001-1028); el conjunto persistido por FK y el devuelto por el campo pueden diferir en ambos sitios. Añadida referencia cruzada.|
|C6|07.02 §2, K75|`ondelete` «por defecto» como valor efectivo|Es el valor asignado en `setup_nonrelated` cuando no se declara; el efecto real depende de la FK presente en la base de datos (Q31). No se afirma efecto observado. Mantenida como **[D]**; K75 permanece en nivel 2.|
|C7|07.01 Tabla|`ondelete` de One2many «el del M2O»|Ya corregida en 07.02 (consecuencia de desvincular, :1059-1063). Sin cambios adicionales.|

|C8|07.03 Informe §4|`V ⊆ D ⊆ P` / «dos inversos no representan lo mismo»|Acotado al caso ordinario; §4 y §11.1.|
|C9|07.03 §11|`bypass_search_access` como «sin filtro de acceso»|Solo tres efectos localizados; no equivale a ausencia de autorización (§11.2).|
|C10|07.03 §3|«no se comprueba el tipo del inverso»|Solo se localizó la comprobación de existencia; no prueba inexistencia (§11.3).|
|C11|07.03 §6.5, K83|«dominio como restricción»|Aplica solo a `CREATE`/`LINK` y a `SET`/`CLEAR` en el modo sin borrado completo (§11.4).|
|C12|07.03 §6.2, K84|«desvincular borra si cascade»|Depende del comando y del inverso efectivo; ver §11.5.|
|C13|07.03 §6.4, K85|«anulación de disparadores»|Se precisa qué eslabones se eliminan y que el motivo no está documentado (§11.6).|
|C14|07.01–07.03|referencias aproximadas|Corregidas: 07.01 `:325-352`→`:326-349`, `:592-680`→`:591-593, :625-690`, `:357-361`→`:351-355`, `:1380+`→`:1373-1430`, `:973-980`→`:974-981`, `:322-323`→`:323-324`, `:113-118`→`:118`, `:330-334`→`sale_order_line.py:330-334`; 07.02 `:306-307`→`:304-305`, `reg:1015-1055`→`reg:1015-1052`, `models:3733-3741`→`models:3729-3739`; 07.03 `:588-593`→`:591-593`, `models:1385-1400`→`models:1385-1399`, `:1075-1085`→`:1073-1085`, `:1014-1020`→`:1014-1019`, `:1208-1230`→`:1213-1226`.|

|C15|07.03 §6.3, §11.2, Matriz|«LINK/UNLINK exigen escritura en el comodelo (models:1385-1399)»|**Error de atribución**: esas líneas están dentro de `default_get` (models:1317), no de `write`. Retirado. Detectado al leer `write` en 06.07.05. El verificador de referencias ahora muestra la función contenedora.|

Q23–Q38 y Q39–Q46 permanecen abiertas.
