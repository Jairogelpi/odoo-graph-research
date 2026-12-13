# Modelo conceptual de conocimiento y evidencia (INV-01.01.10.01)
**Principio:** los estados epistémicos son **distintos y no colapsan en un valor nulo** (REQ-OBS-03). Cada declaración φ del sistema lleva un estado, un alcance y una validez.
## 1. Estados epistémicos
|Estado|Definición|Condición de validez|Ejemplo|
|---|---|---|---|
|**Declaración**|lo que el código o la configuración *declara*|fuente y edición identificadas|`ondelete` en el código (no observada hoy: OB13)|
|**Observación**|valor obtenido por un observador, con procedencia|método, contexto, revisión, momento|`ON DELETE CASCADE` en el catálogo (B14)|
|**Afirmación**|enunciado aceptado por un agente (persona o regla) con autoridad|agente y fecha|«esta FK es intencionada»|
|**Inferencia**|derivación por una regla desde premisas|regla + premisas + validez de cada una|alcanzabilidad por cascada (B11)|
|**Hipótesis**|candidato sin validar|origen y condiciones de refutación|renombrado ⤳ (B10)|
|**Evidencia**|contenido verificable por hash que respalda una observación|hash coincide|`Extraccion_1_fisico.json`|
|**Contradicción**|dos observaciones **comparables** no conjuntamente satisfacibles|mismo sujeto y propiedad, alcances y ventanas comparables|metadato dice «existe», catálogo no lo contiene (B08)|
|**Ausencia observada**|el observador *buscó* y no halló, con cobertura declarada|cobertura ⊇ dominio donde φ sería visible|0 de 291 objetos declarados ausentes (local)|
|**Ausencia de observación**|nadie observó (o no es observable por este método)|—|`no observado` / `no observable` (B09, B13)|
|**Autorización**|permiso concedido por una autoridad sobre una acción y recurso|autoridad, alcance, vigencia|(sin captura)|
Distinciones obligatorias: *ausencia observada* ≠ *ausencia de observación* ≠ *inexistencia*; *conocimiento disponible* ≠ *autoridad para actuar*; *contradicción de fuentes* ≠ *inconsistencia de Odoo* ≠ *cambio entre capturas* (B17).
## 2. Declaración con alcance y validez
Toda declaración φ se acompaña de: (alcance) instalación, revisión, contexto; (validez) ventana temporal y supuestos del método; (cobertura) para negaciones, el dominio realmente examinado. Una **negación sin cobertura declarada es inadmisible**. Una afirmación **no se propaga** fuera de su alcance (REQ-OBS-07).
## 3. Contradicción
Observaciones *o₁*, *o₂* se declaran **comparables** si comparten sujeto, propiedad y normalización, y sus alcances y ventanas lo permiten. Entonces, si sus valores son incompatibles según la semántica de la propiedad, constituyen una **contradicción**; **ambas se conservan**; su clase la fija la reconciliación (coincidencia, diferencia explicada, no explicada, no comparable, no observado). Si no son comparables (otra revisión, ventana sin evento que explique el cambio) el estado es **indeterminado** (B17 c): no se concluye contradicción.
## 4. Inferencia y derivación
Una inferencia = (conclusión, regla, premisas). Su validez es la **intersección** de las validez de sus premisas; si una premisa es hipótesis, la conclusión es hipótesis. Una inferencia **no sustituye** una observación; ambas se conservan. La inferencia puede **abstenerse** cuando alguna premisa es `no observado`.
## 5. Evidencia
Trazabilidad: toda respuesta remite a un conjunto de observaciones y, por ellas, a evidencias verificables. La evidencia **no se reescribe**; un cambio es otra observación de otra revisión.
## 6. Condiciones de validez del propio sistema
«Completitud» y «corrección» **solo se afirman respecto a** (universo = observaciones del alcance, condiciones = método y cobertura). Ninguna afirmación del sistema es sobre «Odoo en general».
