# Arquitectura lógica de Core v0.1
```
 adquisición (fuera del Core)         Core v0.1
 extractores Odoo/PostgreSQL ──►  [Observation Engine] ──► [Knowledge Store]  ◄── fuente de verdad (append-only)
 (captura = bytes + metadatos)        │  valida, canoniza, deduplica          │
                                      ▼                                       ├─► [Identity Engine]   (IDs cualificados)
                                [Evidence Engine] ◄──────────────────────────┤
                                  hash, custodia, integridad                  ├─► [Relationship Engine] (instancias n-arias, estados epistémicos)
                                                                              ├─► [Reconciliation Engine] (correspondencias, diff, comparabilidad)
                                                                              └─► [Graph Projection Engine] ──► proyección en memoria (reconstruible)
                                      [Query Engine] ◄── consulta pública ◄── Knowledge Store + proyección + Reconciliation
```
**Principios:** (1) una sola fuente de verdad; (2) escritura solo por el Observation Engine; (3) todo lo demás es lectura o derivación reconstruible; (4) la abstención es un resultado, no un error; (5) cada componente tiene un contrato verificable por pruebas automatizadas.
## Flujos
- **Ingesta:** captura → Evidence (registra y hashea) → Observation (valida, canoniza, deduplica) → Knowledge Store (inserta) → invalidación y reconstrucción incremental de proyecciones.
- **Consulta:** Query (resuelve alcance) → Knowledge/Projection → respuesta con estado explícito y soportes.
- **Reconciliación:** Reconciliation compara alcances (revisión A/B o fuentes distintas) y escribe **derivaciones** (no observaciones).
## Qué se evita deliberadamente
Un componente de «ontología» separado (el contrato de tipos vive en el Knowledge Store); un bus de eventos; un motor de reglas general; proyecciones editables; un segundo almacén.
