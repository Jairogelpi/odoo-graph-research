# Decisión GO / NO-GO actualizada (INV-00.04.01)
## Lista de preparación
|#|Condición|INV-00.04|Ahora|Motivo|
|---|---|---|---|---|
|1|Repositorio reproducible en su alcance público|parcial|**sí (un entorno)**|clon remoto del commit `2934fb8`: 0 FALLO, 0 archivos modificados; solo probado en Windows|
|2|Seguridad de publicación y recuperación verificadas|no|**no**|escaneo sin hallazgos; copia cifrada y aislamiento efectivo siguen sin hacerse (titular)|
|3|Requisitos históricos reconciliados|parcial|**parcial (cerrado como no disponible)**|los 122 no existen en las fuentes conocidas; decisiones condicionadas identificadas; no bloquea la fase 10|
|4|Cobertura real de los extractores documentada|sí|**sí**|—|
|5|Verificadores con pruebas negativas|sí|**sí**|—|
|6|Benchmark definido y congelado|sí (propuesto)|**parcial**|rev.2 corregida y con esperados calculados; **falta su aprobación y el compromiso del conjunto reservado**|
|7|Alcance de v0.1 y criterios de aceptación|parcial|**parcial**|15 pruebas V + 28 REQ obligatorios; criterios por requisito pendientes (AUD-05)|
Resultado: 3 sí, 3 parciales, 1 no. Ninguna condición se declara cumplida por obtener cero fallos documentales.
## Decisión
- **Fase 10: GO CONDICIONADO** a dos actos del titular, ambos breves: (1) aprobar la **rev.2** del benchmark (la aprobación dada se refiere a la rev.1, que se corrigió); (2) registrar el compromiso SHA-256 del conjunto reservado o declarar por escrito que no habrá evaluación independiente. Con ello, el diseño de la fase 10 puede comenzar. **No se ha iniciado.**
- **Implementar v0.1: NO-GO** (BL-03 a BL-09).
- **Operaciones empresariales: NO-GO** (BL-10, BL-11).
**Justificación:** los pendientes ya no son de conocimiento sobre el ORM sino de **evaluación independiente** (conjunto reservado) y de **obligaciones del titular** (recuperación, aislamiento, licencia). El benchmark rev.2 es medible y no favorece a ninguna representación.

## Registro de aprobación (13 de diciembre de 2026)
El titular **aprobó la rev.2 del benchmark** (hash en `Benchmark_rev2.sha256`). Queda pendiente la segunda condición: compromiso SHA-256 del conjunto reservado, o renuncia escrita a la evaluación independiente. La fase 10 no se ha iniciado.

## Actualización (fase 10 autorizada)
El titular registró el compromiso SHA-256 `9f969465257a11eb519de189c6776294a52a936a03b94194696e651772cc5f3f` (15 problemas, 121 instancias; sintéticos) y autorizó la fase 10 (investigación matemática, no implementación). **BL-01 resuelto** (rev.2 aprobada + compromiso registrado; el hash **no ha sido verificado** por el agente: se comprobará al abrir el conjunto). **Fase 10: GO (iniciada como INV-01.01.10.01). v0.1: NO-GO. Operaciones: NO-GO.** Pendientes del titular: copia cifrada, aislamiento efectivo, licencia.
