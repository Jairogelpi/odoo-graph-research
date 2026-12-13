# Diagramas de ejecución (06.07.05)

```mermaid
flowchart TD
  A[write con lista de comandos] --> B[_parse_write_commands: normaliza]
  B --> C{origen real, almacenado?}
  C -->|O2M real| D[acumula to_create / to_delete / to_link]
  C -->|M2M real| E[estado new_relation en memoria]
  C -->|nuevo o no almacenado| F[solo caché]
  D --> G[flush: borrar, crear, vincular]
  E --> H[INSERT/DELETE de pares + comprobar acceso y dominio]
  G --> I[modified]
  H --> I
```

```mermaid
flowchart LR
  U[UNLINK] --> O{One2many?}
  O -->|sí| P{inverso cascade?}
  P -->|sí| Q[borra el registro]
  P -->|no| R[inverso = False]
  O -->|no, Many2many| S[quita el par; el registro permanece]
```

```mermaid
flowchart TD
  S6[SET o CLEAR en O2M] --> T{allow_full_delete?}
  T -->|no| V[CLEAR: nada; SET: como LINK]
  T -->|sí| W[flush] --> X[unlink de líneas visibles que cumplen el dominio] --> Y[asignar ids al último origen]
```
