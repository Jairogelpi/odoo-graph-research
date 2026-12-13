# Matriz requisito → componente → prueba
Pruebas existentes en el repositorio (reutilizables) o por crear (marcadas **nueva**).
|Requisito|Origen|Componente|Prueba|Estado|
|---|---|---|---|---|
|I-ID-1 identidad siempre cualificada|10.04 A|Identity|E01, E02 ([test_defectos](../INV-01.01.10.04/test_defectos.py))|existe|
|I-ID-2 independencia del orden de capturas|10.04 A|Identity, Observation|E01; diferencial con permutación de capturas|existe|
|I-ID-3 sin colisión por concatenación|10.04 A|Identity|E02 (`x@y`, separador prohibido)|existe|
|I-ID-4 mismo nombre en distinto esquema|B18|Identity|B18 (4 entidades)|existe|
|I-OBS-1 inmutabilidad; I-OBS-2 dedupe|—|Observation, Knowledge|reingesta idempotente; `REVOKE` efectivo|**nueva**|
|R-SER-1 / I-DET-1/2 determinismo y serialización|B20, B23|Observation, Projection|B20, B23, diferencial (ida y vuelta, permutaciones)|existe|
|Fidelidad: reconstrucción del inventario|B19|Observation, Knowledge|B19 (hash de inventario)|existe|
|I-VAL-1 tipos JSON exactos|—|Observation|pruebas de tipos (1, 1.0, "1", true; enteros > 2⁵³; null vs ausente)|**nueva**|
|I-BEL-1/2, D11 respaldo|10.02|Knowledge|pruebas unitarias de Belnap (ACI, monotonía)|existe|
|D12 incompatibilidad; I-HIP-1 hipótesis|10.03.01|Knowledge, Query|D (polaridad/incompatibilidad), batería de estados|existe/**nueva**|
|R-ALC-1, I-ALC-1 alcance y abstención|10.04 A|Query, Knowledge, Reconciliation|E03, E04|existe|
|R-AUS-1 ausencia con cobertura|10.03.01|Knowledge|B09, cobertura por alcance|existe|
|R-REV-1 no mezclar revisiones|10.03.01|Reconciliation|`no_comparable` (3 casos)|existe|
|I-REL-1/2 roles, n-arias, repetidos|10.03.01|Relationship, Projection|D (roles repetidos, n-aria), B03, B05, B06a/b|existe|
|R-REL-1 estados epistémicos de relación|10.05|Relationship|estados declarada/observada/inferida/confirmada independientes|**nueva**|
|I-COR-1 correspondencias con regla|10.03.01|Reconciliation|derivaciones CORR-1 con premisas|existe|
|I-DER-1 derivaciones invalidables|10.05|Reconciliation|invalidación sin tocar capturas|**nueva**|
|R-EVI-1 integridad separada|10.04 A|Evidence|B14 (`integridad` fuera de la latencia)|existe|
|I-PRO-1/2 proyección reconstruible|10.05|Projection|reconstrucción = huella; actualización ≡ reconstrucción; sin escritura directa|parcial/**nueva**|
|Navegación (vecinos, alcanzables)|10.03|Projection, Query|diferencial contra referencia independiente|existe|
|Reconciliación de mutaciones históricas|10.03.01|Reconciliation|20 mutaciones (19 + 1 post hoc)|existe|
|R-NS-1 operaciones no soportadas|10.04|Query|pruebas negativas del evaluador (44)|existe|
|Ocho estados de respuesta|10.05|Query|batería dirigida 8/8|**nueva**|
|Extensibilidad sin modificar|B16|Knowledge, Projection|B16|existe|
|Rendimiento registrado|B21/B22|Projection, Query|protocolo controlado (no garantizado)|**nueva** (controlada)|
