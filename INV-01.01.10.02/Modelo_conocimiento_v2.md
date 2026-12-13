# Modelo de conocimiento (revisión 2) · INV-01.01.10.02
Sustituye a [10.01](../INV-01.01.10.01/Modelo_conocimiento.md) (conservado). Fuentes: Belnap 1977 (L10), Priest 1979 (L11), Doyle 1979 (L13), AGM 1985 (L12).
## 1. Dimensiones (no estados excluyentes)
|Dimensión|Dominio|Dónde vive|Derivada de|
|---|---|---|---|
|Justificaciones (naturaleza)|conjunto de {declaración, observación, inferencia, hipótesis}|Σ(p)|—|
|Respaldo|{N, T, F, B} = (a favor?, en contra?)|ρ(p)|Σ⁺(p), Σ⁻(p) tras filtrar por validez|
|Conocimiento|conocido ⇔ ρ(p)≠N|—|**derivada** del respaldo (no independiente)|
|Procedencia|fuentes, premisas, método, evidencia|cada *j*|—|
|Cobertura|completa · parcial · no evaluada (por observación)|cada observación|método|
|Validez temporal|vigente · obsoleta · indeterminada (por justificación)|cada *j*|revisión y eventos|
|Autorización|(sujeto, acción, recurso, contexto) → concedida/denegada/desconocida|**relación aparte**|autoridad; no es propiedad epistémica|
## 2. Ausencia, negación y desconocimiento
|Noción|Condición|Efecto en ρ|Revisable|
|---|---|---|---|
|Desconocimiento|sin justificaciones|N|sí|
|Ausencia de observación|nadie observó o no es observable|N (con motivo)|sí|
|**Ausencia observada**|observador con cobertura completa del dominio y sin hallazgo|Σ⁻ ∋ (ausencia, cobertura), **defeasible**|**sí** (nueva observación positiva)|
|**Negación justificada**|evidencia directa en contra (p. ej. catálogo declara `not null` = falso)|Σ⁻ directa|solo por nueva evidencia a favor (⇒ B)|
## 3. Contradicción y paraconsistencia
Contradicción = ρ(p)=B (T-PARA: no se deduce cualquier cosa: contraejemplo exhaustivo). Se conserva la evidencia de ambos lados; la clase de reconciliación es una **lectura** de ρ y de la comparabilidad, no un valor de verdad. B ≠ «inconsistencia de Odoo»: puede ser cambio entre capturas no comparables (→ indeterminado).
## 4. Tres capas con propiedades distintas
|Capa|Operación|Propiedades|
|---|---|---|
|Acumulación|∪ sobre observaciones; ρ homomorfa a ⊕ de Belnap|ACI, **monótona** (T-ACU)|
|Derivación|reglas Horn estratificadas + negación por fallo con cobertura|**no monótona** si usa negación por fallo; **no** es homomorfismo (T-NAF)|
|Reconciliación|clasificación de (sujeto, propiedad) entre fuentes|función de lo acumulado y de las derivaciones; puede cambiar con nueva evidencia sin tocar capturas|
Regla: el sistema **acumula con ⊕** y **recalcula** lo derivado desde el conjunto acumulado (o lo actualiza con justificaciones: L13); la revisión de creencias (L12) no se usa como mecanismo, sino como marco para describir qué conclusiones pueden retirarse.
## 5. Integridad frente a verdad
La huella acredita que los bytes no cambiaron; la afirmación puede ser falsa o no comparable. Una cadena de custodia verificada **no eleva** el respaldo de la afirmación.
## 6. Admisibilidad de reglas (resumen)
Admisible: ∧, ∨, ¬ de Belnap; MP con implicación de derivación; negación por fallo con cobertura. No admisible: explosión, silogismo disyuntivo con B, tratar N como F sin cobertura ([Axiomatización §8](Axiomatizacion_minima.md)).
