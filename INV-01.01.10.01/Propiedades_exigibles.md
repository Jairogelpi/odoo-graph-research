# Propiedades exigibles de una representación (INV-01.01.10.01)
Notación: ℛ representación ([definición](Planteamiento_formal.md)); 𝒪 conjunto de observaciones del alcance; ν normalización; *Q* conjunto de consultas; *U* universo de requisitos. **Ninguna propiedad se declara sin su universo y condiciones.** «V» = obligatoria v0.1 (aprueba/suspende); «M» = se mide; «F» = futura.
|Propiedad|Definición|Criterio verificable|Prueba|Alcance|
|---|---|---|---|---|
|**Fidelidad**|ν(dec(enc(𝒪))) = ν(𝒪)|igualdad de hash de la serialización canónica|B19|V|
|**Ausencia de pérdida relevante**|para todo *q* ∈ *Q*: *q*(enc(𝒪)) = *q*ᵒ(𝒪) (respuesta de referencia calculada de 𝒪)|exactitud 100 % sobre *Q*₀; lista de consultas sin respuesta|B01–B06b, B08, B09, B12, B14, B18|V|
|**Expresividad**|toda declaración de *U*₀ tiene enc que conserva las consultas de *Q*₀|matriz tipo-de-declaración × {directa, reificada, no expresable}|análisis 10.02|V (teórica)|
|**Trazabilidad**|toda respuesta *a* = *q*(s) viene con soporte σ(*a*) ⊆ 𝒪 y cada elemento de σ(*a*) con evidencia verificable|% de respuestas con soporte y hash verificable = 100 %|B14|V|
|**Determinismo**|enc(𝒪) idéntica bajo permutación y repetición|número de serializaciones canónicas distintas = 1|B20|V|
|**Consistencia (conservadora)**|ninguna contradicción entre observaciones comparables se oculta o resuelve silenciosamente; invariantes internos (referencias resueltas, identidades únicas) se cumplen|detección de las contradicciones sembradas; 0 referencias colgantes|B08, B12; reservado|V|
|**Composicionalidad**|existe una unión ⊕ tal que enc(𝒪₁ ∪ 𝒪₂) = enc(𝒪₁) ⊕ enc(𝒪₂), con ⊕ **asociativa, conmutativa e idempotente**|propiedades algebraicas comprobadas sobre particiones de las capturas|derivada de B20|M (V si v0.1 admite varias capturas)|
|**Extensibilidad**|añadir un tipo de entidad, propiedad o relación es una **extensión conservadora**: las respuestas previas no cambian|0 definiciones de identidad/procedencia modificadas; 0 pruebas previas rotas|B16|V (condición de 0 modificaciones); resto F|
|**Comparabilidad**|dos revisiones de un mismo alcance se comparan con un diff bien definido y sin diferencias efímeras|diff = ediciones registradas; 0 espurias|B10|F|
|**Eficiencia**|coste en tiempo y memoria al construir, consultar y actualizar|latencia p50/p95, pico de memoria, coste de actualización (B21, B22 + actualización)|B21, B22|M|
|**Capacidad de abstención**|para toda *q* fuera de cobertura, ℛ devuelve abstención con su motivo y **nunca** un valor inventado|precisión de abstención = 100 % y 0 respuestas inventadas|B09, B13|V (B09); F (B13)|
|**Alcance**|toda respuesta declara instalación, revisión y contexto; ninguna se extrapola|100 % con alcance explícito|B14, reservado|V|
## Uso de términos
**Completitud** y **corrección** solo se usan en la forma: *ℛ es correcta (completa) respecto a Q₀ sobre 𝒪 bajo las condiciones K* si todas las respuestas calculadas son verdaderas (si toda respuesta de referencia es obtenible) sobre 𝒪. No se predica de «Odoo» en general.
## Separación teoría/medición
Teóricas: expresividad, composicionalidad, consistencia, extensibilidad (demostrables o argumentables). Empíricas: exactitud, determinismo observado, eficiencia, trazabilidad medida. Cada candidata debe declarar para cada propiedad si la **demuestra** o solo la **supera en pruebas**.
