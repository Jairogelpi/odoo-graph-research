# Matriz de condiciones y efectos (06.07.05)

|Condición|Comando afectado|Efecto|Evidencia|Etiqueta|
|---|---|---|---|---|
|Inverso `ondelete='cascade'`|O2M UNLINK, SET, CLEAR|borra el registro|:1059-1063|[O]|
|Inverso sin cascada|ídem|`inverse = False`|:1059-1063|[O]|
|Inverso obligatorio sin cascada|ídem|fallaría por NOT NULL real|—|[D] Q58|
|`allow_full_delete` falso (modo creación o `CREATE`/`LINK` previos)|O2M CLEAR, SET|CLEAR no hace nada; SET equivale a LINK|:1105-1113|[O]|
|Varios orígenes|O2M LINK, SET|actúa solo el último|:1101, :1119|[O]|
|Varios orígenes|M2M LINK, SET|todos|:1565-1576|[O]|
|Dominio del campo|O2M CREATE/LINK|`ValueError` si no cumple|:1075-1076, :1083-1084|[O]|
|Dominio del campo|O2M SET/CLEAR|solo desvincula lo que cumple|:1117|[O]|
|Dominio del campo|M2M todo lo añadido|`ValueError`|:1598-1599|[O]|
|Destinos ilegibles|M2M UNLINK, SET, CLEAR|se conservan|:1497-1523|[O]|
|Archivados con `active_test`|M2M SET, CLEAR|no se comparan ni se quitan|:1487-1496, :1607-1608|[O]|
|Origen nuevo|todos|solo caché; el vínculo físico depende de crear el origen|:1123-1150, :1541-1576|[O]/[D]|
|`create` frente a `write`|x2many|se escriben tras el INSERT y al final de los campos|models:4434-4442; :589|[O]|
|`_allow_sudo_commands` falso|todo|sudo desactivado en el comodelo|:834-839|[O]|
|Usuario sin permiso de lectura de lo añadido|M2M|`AccessError`|:1593-1597|[O]|
|UPDATE sobre id no vinculado|O2M, M2M|escribe igualmente|:1093-1095, :1543-1547|[O]|
|Orden de la lista|O2M|borrar → crear → vincular; UPDATE y UNLINK sin cascada, inmediatos|:1065-1086|[O]; resultados de secuencias [D]|
