# Diagramas (06.07.06)

```mermaid
flowchart TD
  A[unlink sobre self] --> B[check_access unlink]
  B --> C[@api.ondelete solo en self]
  C --> D[flush_all]
  D --> E[modified before=True]
  E --> F[DELETE SQL]
  F --> G{FK en PostgreSQL}
  G -->|cascade| H[filas hijas borradas sin Python]
  G -->|set null| I[columna a NULL sin Python]
  G -->|restrict| J[error: DELETE rechazado]
  F --> K[ir.model.data / adjuntos / defaults]
  K --> L[invalidate_all sin flush]
```

```mermaid
flowchart LR
  M[modified campos] --> N[árbol de disparadores]
  N --> O{inverso sin dominio?}
  O -->|sí| P[registros vía inverso]
  O -->|no| Q[búsqueda por columna]
  P --> R[marcar para recalcular / invalidar]
  Q --> R
```

```mermaid
flowchart TD
  S[Durante la operación] --> T[acceso, dominio, existencia, FK]
  U[Estado resultante] --> V[@constrains en campos escritos]
  U --> W[_check_company en campos escritos]
  T -.-> U
```
