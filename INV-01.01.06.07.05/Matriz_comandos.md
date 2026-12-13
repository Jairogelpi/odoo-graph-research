# Matriz comparativa de los siete comandos (06.07.05)

[O] según [Informe](Informe.md). «Real» = origen persistido. O2M = One2many almacenado; M2M = Many2many almacenado. Referencias: `orm_fields_relational.py`.

|Comando|O2M real|M2M real|Conexión|Registro del comodelo|Momento|Orígenes múltiples|
|---|---|---|---|---|---|---|
|CREATE `(0,0,vals)`|un registro por origen, inverso forzado (:1090-1092)|un registro para todos (:1538-1539, :1578-1582)|añade|crea|diferido (`flush`)|O2M: uno por origen; M2M: uno compartido|
|UPDATE `(1,id,vals)`|`write` inmediato sin comprobar vínculo (:1093-1095)|`write` inmediato sin comprobar vínculo (:1543-1547)|no cambia|modifica|inmediato|—|
|DELETE `(2,id,0)`|`unlink` del comodelo (:1096-1097, :1068-1071)|`unlink` y pares fuera por FK (:1552-1555, :1584-1587)|quita|borra|diferido|—|
|UNLINK `(3,id,0)`|inverso cascade: borra; si no, inverso=False inmediato (:1059-1063)|quita el par, omite ilegibles (:1560-1564, :1510-1514)|quita|O2M: depende de `ondelete`; M2M: no|O2M: según rama; M2M: acumulado|—|
|LINK `(4,id,0)`|último origen; mueve el registro (:1100-1102, :1078-1085)|todos los orígenes (:1565-1569)|añade (O2M mueve)|no|O2M diferido; M2M acumulado|O2M: solo `recs[-1]`|
|CLEAR `(5,0,0)`|solo si `allow_full_delete`: desvincula visibles que cumplen dominio (:1103-1118)|vacía conservando ilegibles (:1516-1523)|quita todas|O2M: borra si cascade|`flush` previo (O2M)|O2M: todos los orígenes, sin `CREATE`/`LINK` previo|
|SET `(6,0,ids)`|como CLEAR + asigna `ids` a `recs[-1]` (:1114-1119)|asigna `ids` a todos (:1516-1523)|sustituye|O2M: borra o suelta lo retirado|ídem|O2M: solo el último|

Nuevo / no almacenado: solo caché (O2M :1123-1150, :1152-1184; M2M :1541-1576). Código desconocido: ignorado (sin `else`) salvo O2M no almacenado (`assert False`, :1183-1184).
