# Diagrama conceptual · qué es una relación para el ORM

```mermaid
flowchart TD
  D["Declaración en la clase del modelo<br/>fields.Many2one / One2many / Many2many(comodel_name, …)"] --> A["_setup_attrs__<br/>(delegate se decide aquí)"]
  A --> S["setup_nonrelated / setup_related<br/>exige comodel_name ∈ registro"]
  S -->|"Many2one"| M1["ondelete por defecto<br/>(restrict si required, si no set null)"]
  S -->|"One2many"| O1["enlaza inverse_name con el campo del comodelo"]
  S -->|"Many2many"| M2["fija relation, column1, column2<br/>(alfabético si no son explícitos)"]
  M1 & O1 & M2 --> I["registry.field_inverses<br/>setup_inverses: pares (campo, inverso)"]
  I --> ST["Almacenamiento<br/>M2O: columna int4 + FK<br/>O2M: ninguno propio (columna del M2O del comodelo)<br/>M2M: tabla de relación"]
  I --> V["Valor en caché<br/>M2O: id o None · x2many: tupla de ids"]
  V --> R["Recordset del comodelo (vacío = sin destino)"]
  P["Pseudorrelacionales<br/>Reference · Many2oneReference<br/>(sin FK, sin _Relational)"] -.-> ST
```

Leyenda: caja continua = observado en código; la línea discontinua indica solo analogía de almacenamiento (deducción).
