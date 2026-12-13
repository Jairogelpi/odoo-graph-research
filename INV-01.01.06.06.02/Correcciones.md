# Correcciones a INV-01.01.06.06.02 · 12 de diciembre de 2026

Aplicadas a Informe, Matriz, Diagrama y Protocolo_propuesto tras la revisión del responsable. Se conservan con su justificación; el protocolo definitivo es el de [06.03](../INV-01.01.06.06.03/Protocolo.md).

|#|Error|Corrección|Justificación (código)|
|---|---|---|---|
|1|La Matriz decía que `inverse` existe si el campo **o** el destino tienen `readonly=False`|`inverse` si `inherited`, o **ambos** son editables|`fields.py:675`: `inherited or not (self.readonly or field.readonly)`|
|2|`compute_sql` exigía eslabones «almacenados»|cada eslabón: `column_type` y (`store` o `compute_sql` propio); sin `_access_domain_heavy` en intermedios|`fields.py:677-689`|
|3|El diagrama decidía `store?` antes de consultar la caché|1.º recálculo pendiente (almacenado), 2.º caché del campo, 3.º lectura o cálculo|`fields.py:1834-1851` (el acierto de caché retorna antes)|
|4|HR5 tenía una refutación («`AccessError`»)|caracterización sin predicción; sin criterio de refutación|instrucción del responsable; en el laboratorio un usuario interno suele poder leer `res.company`|
|5|Se trataban como equivalentes `fields_get` y los atributos del registro|`fields_get` expone solo `_description_*` (`store`, `readonly`, `related`, `searchable`, `string`, `help`, `groups`, `depends`…); `compute`, `inverse`, `search`, `compute_sql`, `compute_sudo`, `precompute` son internos|`fields.py:1013-1109`|
|6|`precompute` se describía como «calcula antes del INSERT» sin alcance|solo en `create`, exige `store`, y descarta el valor aportado si `readonly`|`models.py:4274-4280, 4303-4330`; `fields.py:495-500`|
