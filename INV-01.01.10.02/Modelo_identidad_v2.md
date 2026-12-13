# Modelo de identidad (revisión 2) · INV-01.01.10.02
Sustituye el uso de [10.01](../INV-01.01.10.01/Modelo_identidad.md), que se conserva.
|Relación|Definición formal|Propiedades|Decidible con|Contraejemplo de confusión|
|---|---|---|---|---|
|**Identidad** *a = b*|misma entidad del universo (misma ℓ en el alcance, o misma asignación externa)|equivalencia; la fija una regla de asignación o el observador|regla pública sobre atributos estables; **identidad de instalación: asignada externamente**|clones: mismas propiedades, instalaciones distintas|
|**Igualdad estructural** *a =ₛ b*|ν(a)=ν(b) (propiedades normalizadas)|equivalencia; **no** implica identidad (T-ID1)|contenido|dos tablas con las mismas columnas|
|**Equivalencia a fragmento** *a ≡𝒬 b*|∀q∈𝒬 q(a)=q(b)|depende de 𝒬; transitiva|consultas|dos nombres de FK con distinto OID, misma definición|
|**Correspondencia** *a ↔ b*|relación entre dominios, general|ni función ni inyectiva (muchos-a-muchos)|reglas de asociación|`ir_actions` ↔ 2 modelos|
|**Continuidad** *a ⤳ b*|*a* en ρ y *b* en ρ′ son la misma entidad que persiste|**hipótesis**; no se determina por contenido (T-ID2)|evidencia adicional (historial, eventos, declaración)|renombrado frente a baja+alta|
## Dos clases de identidad de captura
- **Acto de captura:** (observador, herramienta+versión, contexto, ventana temporal). Dos ejecuciones con salida idéntica son **dos capturas**.
- **Contenido capturado:** huella *h* de los bytes; dos capturas pueden compartirla.
- **Huella semántica** (tras ν) ≠ **identidad persistente**: la primera responde «¿es lo mismo en contenido?»; la segunda «¿es la misma cosa?».
## Condiciones de la clave local ℓ
Inyectiva en el alcance; estable bajo ν; sin OID; incluye esquema; los homónimos se distinguen por el componente que los separa. **No** garantiza continuidad ni unicidad entre instalaciones.
## Reglas para la continuidad (H-ctn)
Registrar como `hipótesis` con (criterio, evidencia, puntuación cualitativa); admitir **varias** candidatas; la alternativa por defecto es baja+alta. Un renombrado solo se acepta con evidencia independiente del contenido (declaración, evento, historial) cuando el contenido es ambiguo.
