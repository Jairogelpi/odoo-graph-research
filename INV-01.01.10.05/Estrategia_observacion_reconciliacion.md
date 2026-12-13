# Estrategia de incorporación de conocimiento y reconciliación
Cada punto distingue **[v0.1]** obligatorio de **[Ext.]** extensión futura.
|Cuestión|Estrategia|
|---|---|
|Incorporar nuevas capturas|**[v0.1]** `ingerir(captura, obs)` transaccional: una captura nueva por acto de captura, con `orden` creciente por instalación; el estado previo no se modifica. La proyección se actualiza con el delta y se verifica contra `reconstruir` en las pruebas|
|Deduplicar observaciones|**[v0.1]** Dentro de una captura, por `(captura, hash)`. **Entre capturas no se deduplica**: la misma afirmación observada en dos actos conserva dos soportes (multiplicidad); el respaldo se calcula sobre el conjunto de soportes|
|Conservar actos de captura distintos|**[v0.1]** La captura es parte de la identidad de la observación; nunca se fusionan capturas|
|Actualizar proyecciones|**[v0.1]** Incremental por delta con equivalencia a reconstrucción (I-PRO-1, prueba de actualización ≡ reconstrucción). **[Ext.]** persistir proyecciones|
|Detectar cambios|**[v0.1]** `diff` entre dos revisiones de la misma instalación con alcance explícito: entidades, propiedades y relaciones, clasificados `añadido/eliminado/modificado/no comparable`, con justificación y soportes. Sin revisión indicada y con varias: `NO_COMPARABLE`|
|Retirar conclusiones obsoletas sin destruir evidencias|**[v0.1]** Las conclusiones son **derivaciones** con premisas; al llegar evidencia que cambia una premisa, la derivación pasa a `invalidada` (con quién la invalidó) y se recalcula. Las observaciones y capturas no se tocan (T-NAF)|
|Entidades desaparecidas|**[v0.1]** No se borra: una entidad «desaparece» en una revisión cuando falta existencia en una captura de **cobertura completa** de su tipo; sin cobertura completa es `DESCONOCIDO`, no desaparición|
|Hipótesis de continuidad (renombrado, migración)|**[v0.1]** Solo se *registran* (`hipotesis_continuidad`) con motivo y evidencia; no alteran identidades. **[Ext.]** propuesta automática por hash/similitud, con revisión humana; emparejamiento único de renombrados (hoy no soportado)|
|Evitar mezclas entre instalaciones y revisiones|**[v0.1]** Identidad siempre cualificada (I-ID-1); consultas con alcance o abstención (R-ALC-1); cobertura, selección, correspondencias y reconciliación por alcance (I-ALC-1); pruebas E03/E04|
|Borrado y renombrado incrementales|**[Ext.]** Se modelarán como nuevas revisiones con capturas de cobertura completa, no como edición de observaciones|
## Reconciliación entre fuentes (declarado / registrado / físico)
Regla de identidad física: `(esquema, tabla|nombre)`; una tabla pertenece a un modelo si es su tabla o la relacional de un Many2many suyo. Toda correspondencia derivada lleva `CORR-n`, versión y premisas. Las discrepancias son datos (p. ej. metadato registrado sin objeto físico), no errores.
## Aceptación de la estrategia
Pruebas de: orden de capturas irrelevante, reingesta idempotente, multiplicidad de soportes, actualización ≡ reconstrucción, invalidación de derivaciones sin tocar capturas, aislamiento por instalación y revisión, 20 mutaciones históricas.
