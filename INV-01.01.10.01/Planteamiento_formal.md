# Planteamiento formal del problema de representación (INV-01.01.10.01)
**Estado:** formalización conceptual; **no** selecciona representación, tecnología de almacenamiento ni implementa nada. Todo lo que sigue se apoya en las fases 01–09, las auditorías INV-00.03/00.04/00.04.01, el [catálogo de requisitos](../INV-00.04/Catalogo_requisitos.md), la [matriz de observabilidad](../INV-01.01.09.01/Matriz_observabilidad.md), la [cobertura efectiva](../INV-00.04/Matriz_extractores.md) y el [benchmark rev.2](../INV-00.04.01/Benchmark_representacion_rev2.md).

## 1. Objetos del problema
- **Sistema observado** Σ(I, ρ): una instalación *I* en una revisión *ρ* (código, registro efectivo, configuración persistida, estructura física; los datos de negocio quedan fuera por diseño). Σ **no es directamente accesible**.
- **Observadores** 𝒪ₖ: mecanismos (registro, metadatos, catálogo, análisis de código, instrumentación…) que, ejecutados en un contexto *c* y un instante *t*, producen **capturas** bₖ (bytes originales con herramienta y versión).
- **Cadena de transformación:** captura *b* —ν→ forma normalizada —ι→ **observación** *o* —ρ̂→ **afirmación/correspondencia**. ν quita lo efímero (OID, direcciones de memoria, orden); ι asigna sujeto y propiedad; la reconciliación compara observaciones de fuentes distintas.
- **Observación** (contrato de [09.01](../INV-01.01.09.01/Contrato_observacion.md)): *o* = ⟨sujeto, propiedad, estado-epistémico, valor, fuente, método, contexto, alcance, revisión, momento, evidencia, limitaciones, comparabilidad⟩.
- **Universo de discurso del sistema de conocimiento:** el conjunto 𝒪bs de observaciones admisibles bajo un alcance; **no** es Σ. Toda afirmación del sistema es relativa a 𝒪bs y a su alcance.

## 2. Qué es una representación (definición de trabajo, neutral)
Una **representación** es una cuádrupla ℛ = (𝓛, ⟦·⟧, enc, dec) donde:
- 𝓛 es un **lenguaje de declaraciones** (qué se puede decir: tipos de entidades, propiedades, relaciones, estados epistémicos);
- ⟦·⟧ su **semántica** (qué significa cada declaración, incluida la noción de contradicción);
- enc : 𝒫(𝒪bs) → 𝓢 construye un **estado** de la representación a partir de observaciones;
- dec : 𝓢 → 𝒫(𝒪bs) reconstruye lo que el estado conserva.
Una **consulta** es una función q : 𝓢 → 𝒜 ∪ {abstención}, donde 𝒜 son respuestas y la abstención («no observado», «no observable», «fuera de alcance») es una respuesta de primera clase, **no un nulo**.
Ni 𝓛, ni 𝓢, ni q presuponen grafos, tablas, términos lógicos ni estructuras de datos concretas.

## 3. El problema de representación
> Dado un **universo de requisitos** *U* (entidades, relaciones y estados que deben poder expresarse), un **conjunto de consultas** *Q* y un **conjunto de propiedades** *P* ([definiciones](Propiedades_exigibles.md)), encontrar —y **comparar**— representaciones ℛ tales que, para el alcance de v0.1 (*U*₀ ⊆ *U*, *Q*₀ ⊆ *Q*), todas las propiedades obligatorias se cumplan sobre los casos de desarrollo y, después de congelar el diseño, sobre el conjunto reservado; y que *U* y *Q* puedan ampliarse por **extensión conservadora** (REQ-AUD-06).
Es un **problema de comparación bajo restricciones**, no de optimización con una función de utilidad: no se fijan pesos ([criterios](Criterios_comparacion.md)).

## 4. Separación de problemas
|Problema|Pregunta|Qué **no** decide|Dónde se trata|
|---|---|---|---|
|**Representación**|¿qué puede *decirse* y qué significa?|cómo se guarda, cómo se consulta eficientemente|este documento y los modelos de identidad, conocimiento y operaciones|
|**Almacenamiento**|¿cómo se persiste y se recupera un estado?|el significado de las declaraciones|fuera de alcance (fase posterior a 10.02; **no se eligen tecnologías**)|
|**Consulta**|¿qué preguntas admite y con qué respuestas (incl. abstención)?|el orden de evaluación|[consultas fundamentales](Consultas_fundamentales.md)|
|**Inferencia**|¿qué se *deriva* de lo observado, con qué reglas y validez?|qué se observó|[conocimiento](Modelo_conocimiento.md), [relaciones](Relaciones_dependencias.md)|
|**Ejecución**|¿qué acciones se realizan sobre Odoo?|—|**fuera de v0.1**; solo se define qué debe poder *expresarse* ([operaciones](Modelo_operaciones.md))|
Regla: una propiedad se asigna a **un** problema; si una técnica resuelve varios, se evalúa por separado en cada uno.

## 5. Supuestos y límites del universo (heredados de la evidencia)
1. Una instalación y una versión de evidencia propia (Odoo 20.0+e; PostgreSQL 17.12); lo demás es hipótesis.
2. Cobertura efectiva de extracción: 14 de 35 propiedades completas ([matriz](../INV-00.04/Matriz_extractores.md)); faltan `depends`, MRO, campos no almacenados y procedencia por atributo.
3. El reconciliador experimental no detecta definiciones físicas distintas con el mismo nombre ni esquemas distintos ([evaluación](../INV-00.04/Evaluacion_analizador.md)): la representación debe **conservar la definición efectiva**, no solo el nombre.
4. Resultados negativos históricos que condicionan lo futuro (generalización, sandbox, confianza): [reconciliación](../INV-00.04/Reconciliacion_historica.md).
5. Datos de negocio y credenciales quedan **fuera** del universo.
