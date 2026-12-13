# Diagrama · construcción y lectura de One2many

```mermaid
flowchart TD
  A["Declaración<br/>comodel_name, inverse_name, domain, context, compute, store…"] --> B["setup_nonrelated<br/>inverso ∈ comodelo (si no, ValueError)"]
  B --> C["setup_inverses<br/>(invf, self) siempre · (self, invf) solo si M2O/M2OReference"]
  C --> D["update_db<br/>comprueba inverso (UserError)"]
  subgraph L["Lectura (campo almacenado/real)"]
    E["read: dominio ∧ inverse∈ids, active_test=False<br/>search_fetch en sudo, orden del comodelo"] --> F["caché: tupla de ids (con inactivos)"]
    F --> G["convert_to_record<br/>filtra acceso de lectura y active"]
  end
  D --> E
  G --> H["Colección visible"]
  I["Persistido: filas con inverse = id"] -.-> E
  J["write/create (comandos)"] --> K["write_batch: 3 ramas<br/>almacenado real · almacenado nuevo · no almacenado"]
  K --> M["escribe/borra en el inverso (comodelo)"]
  N["Cambio del Many2one inverso"] --> O["_remove_inverses (antiguo) / _update_inverses (nuevo, según dominio)"]
```
