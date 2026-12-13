# Diagrama · ciclo de vida de un Many2one

```mermaid
flowchart TD
  A["Declaración<br/>comodel_name, ondelete, required, delegate, index…"] --> B["_setup_attrs__<br/>delegate sólo si hay _inherits"]
  B --> C["setup_nonrelated<br/>comodelo ∈ registro · ondelete por defecto · validaciones"]
  C --> D["update_db<br/>columna int4 (jsonb si company_dependent)"]
  D --> E["add_foreign_key → check_foreign_keys<br/>FK con ondelete (salvo vistas, _auto=False, ir_actions, company_dependent)"]
  C --> F["registry.not_null_fields<br/>NOT NULL real leído de la base"]
  A --> G["Valor: id | NewId | None"]
  G --> H["write: filtra iguales → quita de One2many antiguo → caché dirty → añade a One2many nuevo (según dominio)"]
  G --> I["lectura: (id, display_name sudo)"]
  F --> J["búsqueda: any/any! · LEFT JOIN o JOIN · IS NULL OR si admite nulos"]
  E --> K["unlink: DELETE SQL → PostgreSQL aplica cascade/set null/restrict → invalidate_all"]
```
