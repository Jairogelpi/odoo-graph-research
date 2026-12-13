# Jerarquía de clases de los campos relacionales · INV-01.01.06.07.01

Observación directa de `Fuentes/orm_fields_relational.py` y `Fuentes/orm_fields_reference.py` (Odoo 20.0+e-20261202). Los números son líneas de esos archivos.

```
Field[T]                                   (orm_fields.py:90; `relational = False` orm_fields.py:263; `_column_type = None` orm_fields.py:272)
├─ _Relational(Field[BaseModel])           (fields_relational.py:32)  relational = True :34; comodel_name = '' :35
│  ├─ Many2one                             (:208)  type 'many2one'; _column_type ('int4','int4') :240
│  └─ _RelationalMulti                     (:586)  write_sequence = 20 :589
│     ├─ One2many                          (:898)  type 'one2many'; inverse_name :923
│     └─ Many2many                         (:1241) type 'many2many'; relation/column1/column2 :1286-1288
├─ Integer → Many2oneReference             (fields_reference.py:58)  type 'many2one_reference'; model_field; sin FK («pseudorrelacional»)
└─ Selection → Reference                   (fields_reference.py:13)  type 'reference'; varchar «modelo,id»; sin FK
```

## Qué aporta cada nivel (observado)

|Nivel|Aporta|Líneas|
|---|---|---|
|`Field`|`relational` (falso por defecto), `column_type`, `update_db`|fields.py:263, 889-891, 1240|
|`_Relational`|`comodel_name`, `domain`, `context`, `bypass_search_access`, `check_company`; `__get__` multirregistro; comprobación `comodel_name in pool` en el montaje; `setup_inverses` vacío; `filter_function`|:32-205, :83-89|
|`Many2one`|columna `int4`, `ondelete`, `delegate` (`_inherits`), clave foránea, caché = id o `None`|:208-420|
|`_RelationalMulti`|caché = tupla de ids (incluye inactivos), interpretación de comandos en `convert_to_cache`, `write_sequence = 20`|:586-680|
|`One2many`|`inverse_name`, vínculo con su inverso, recálculo previo del inverso calculado, dominio adicional para `many2one_reference`; **sin columna propia**|:898-1000|
|`Many2many`|tabla de relación (`relation`, `column1`, `column2`), nombre canónico, claves foráneas, inversos por tabla compartida|:1241-1430 (hasta `update_db`)|
|`Many2oneReference`|id entero + nombre del modelo en otro campo (`model_field`)|fields_reference.py:58-80|
|`Reference`|texto `"modelo,id"`|fields_reference.py:13-30|

## Deducciones (no observadas como código)

- «Relación» en el ORM = *un campo con `relational = True`*; `Reference` y `Many2oneReference` **no** lo son (no heredan de `_Relational`): se declaran pseudorrelacionales en su propia documentación, y `setup_inverses` solo se invoca para campos con `relational` (registry.py:603-609). Deducción: solo las relaciones «ordinarias» participan en `field_inverses`, salvo que un `One2many` apunte a un `Many2oneReference` (One2many.setup_inverses, :946-959).
- La clasificación en tres tipos no cubre: `Reference`, `Many2oneReference`, `Properties` (jsonb con referencias, orm_fields_properties.py:55, 983), `Many2one` con `delegate`/`_inherits`, relaciones `company_dependent` (columna `jsonb`, fields.py:889-891), relaciones `related` (setup_related) y `x2many` calculadas sin almacenamiento (`invoice_ids`, `allowed_uom_ids`).
