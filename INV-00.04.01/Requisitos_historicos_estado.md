# Estado final de los 122 requisitos históricos (INV-00.04.01)
## Búsqueda acotada (solo rutas conocidas; sin búsquedas globales del sistema)
|Ámbito|Alcance buscado|Resultado|
|---|---|---|
|74 documentos indexados en [INV-00.03](../INV-00.03/Antecedentes.md) (proyecto Odoo, L, NV/Odoograph, Rebind)|texto completo, patrón `R-NNN` y «122 requisitos»|0 coincidencias|
|`odoo-graph/reports` (NV-03 … NV-03.2.3)|`.md`|0|
|`odoo-graph/specs` (7 especificaciones)|`.md`|0 coincidencias reales (las apariciones de `R-001` son subcadenas de `FR-001`); las especificaciones definen **52 FR y 26 SC** (001: 13/12; 003: 16/6; 004: 23/8), cifra distinta de 122|
|`research/` y `proyecto_odoo/`|`.md`|0|
|`rebind/` (local)|`.md`|0|
|Este repositorio (414 archivos publicados)|`.md`|solo menciones del número («El número comunicado no constituye un inventario individual verificado»)|
**Origen del número:** una comunicación del historial («el número comunicado»), no un documento con textos individuales. **Conclusión formal: los 122 requisitos históricos no están disponibles** en las fuentes conocidas; no se reconstruyen ni se inventan. Si el titular localiza el original (conversación, adjunto o repositorio), se reabre AUD-01.
## Qué decisiones quedan condicionadas por antecedentes no reconciliados
|Decisión|¿Condicionada?|Base que se usa|
|---|---|---|
|Elección de la familia de representación (fase 10)|**No**|benchmark rev.2 y requisitos catalogados (80 REQ)|
|Contrato de observación, identidad local, procedencia, cobertura|**No**|fases 01–09 y K128–K146|
|Criterios de aceptación de v0.1 (AUD-05)|**Parcialmente**|las 15 pruebas V del benchmark + 28 REQ obligatorios v0.1 + requisitos AUD; los históricos no recuperados se declaran desconocidos|
|Modelo de autoridad y seguridad|**Sí, con restricciones ya conocidas**|defectos y límites del [consolidado INV-00→03.03](../INV-00.04/Reconciliacion_historica.md): conocimiento ≠ autoridad; sandbox no apto para producción|
|Compilador de capacidades, agentes, recuperación|**Sí, pero fuera de v0.1**|resultados negativos conservados (H11, H11-V, generalización 0/40)|
|Invariantes empresariales (AUD-04)|**Sí**|requieren responsables del negocio; no los aportan los antecedentes|
**Regla:** no se retrasa el núcleo por documentación irrecuperable. Cada decisión que dependa de un requisito no reconciliado se marcará «condicionada por antecedente no recuperado» en su registro, y el requisito se tratará como **desconocido**, no como ausente.
**Pendiente (no bloqueante para la fase 10):** series L, Rebind, VC, RC1, OBS, GEN-01 y CMP-01 siguen indexadas pero sin revisar (AUD-02, AUD-03).
