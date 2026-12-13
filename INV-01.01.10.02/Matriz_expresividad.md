# Matriz de expresividad (INV-01.01.10.02)
## 1. Definiciones
**Representación** ℛ = (𝓛, ⟦·⟧, enc, dec). **Traducción** τ : ℛ₁ → ℛ₂ es un par (τ_s sobre estados, τ_q sobre consultas).
- **D-IP (conserva información):** dec₂(τ_s(enc₁(𝒪))) = 𝒪 (o igual tras ν).
- **D-CQ (conserva respuestas) para un fragmento 𝒬:** ∀ q∈𝒬, ∀ estados s: q(s) = κ(τ_q(q)(τ_s(s))), con κ una biyección fija de respuestas.
- **D-EQ (equivalencia respecto a 𝒬):** existen τ : ℛ₁→ℛ₂ y τ′ : ℛ₂→ℛ₁ que conservan respuestas para 𝒬 (y, si se desea, información).
- **D-DIR / D-REI / D-NOEX:** una estructura es *directa* si se declara con construcciones primitivas de 𝓛; *reificada* si exige entidades auxiliares con **D-CQ**, y se mide el coste (entidades añadidas, aumento de longitud de la consulta); *no expresable* si algún q∈𝒬 no se formula sin perder información.
- **Capacidad de codificación ≠ facilidad de consulta:** que exista τ no implica que τ_q(q) sea corta, indexable o legible; se mide aparte.
## 2. Estructuras frente a candidatas
(D = directa, R = reificada con conservación de respuestas, L = depende del *lenguaje de consulta*, no del modelo; «arg.» = por argumento, no prueba general.) Candidatas: [A1–A4](Arquitecturas_candidatas.md).
|Estructura (consulta de referencia)|A1 relacional|A2 multigrafo tipado|A3 observaciones + Datalog|A4 hipergrafo + anotaciones|Fundamento|
|---|---|---|---|---|---|
|Relación binaria con atributos (FK; B05, B06a)|D|D (arista con propiedades)|D|D|L01, L06|
|Relación n-aria con roles (M2M; B03)|D (tabla)|R (nodo de instancia + aristas por rol; T-REI)|D (hecho n-ario)|D (hiperarista)|T-REI, T-PRO|
|Correspondencia n:m (B02, B03)|D|D (aristas)|D|D|—|
|Colisión por esquema (B18)|D (clave compuesta)|D (clave en propiedad)|D|D|—|
|Estado epistémico, contradicción (B08, B09)|D (columnas a favor/en contra)|D (propiedades de la arista/nodo)|D (polaridad en el hecho)|D (anotación)|T-ACU, L10|
|Procedencia por afirmación (B14)|R (relación de justificaciones)|R (nodos de justificación)|D (anotación en el hecho)|D (anotación; L14)|L14|
|Cierre/alcanzabilidad (B11)|L (requiere punto fijo; el álgebra básica no lo expresa: resultado clásico, fuente no verificada aquí)|L (expresiones de navegación; L07)|D (regla recursiva; L04)|L|L04, L07|
|Negación por fallo con cobertura (D18)|L (diferencia con cobertura explícita)|L|D (estratificada)|L|L05|
|Dependencia con argumentos y disparo (B07)|R (tablas de argumentos y de disparo)|R|D (hechos de argumento y de disparo)|D (hiperarista para argumentos; disparo aparte)|T-DEP|
|Revisión y vigencia (B10, B17)|D (columna de revisión)|D (propiedad de revisión)|D (argumento de revisión)|D|—|
|Continuidad entre revisiones (H-ctn)|R (tabla de hipótesis)|R|R|R|T-ID2|
|Extensión conservadora con nuevo tipo (B16)|D (tabla/tipo nuevo)|D (etiqueta nueva)|D (predicado nuevo)|D|—|
|Operaciones: cinco máquinas (B15)|R|R|R|R|L16 (fuera de v0.1)|
## 3. Qué conservan las traducciones
|Traducción|Conserva información (D-IP)|Conserva respuestas (D-CQ)|Restricciones|Coste adicional|
|---|---|---|---|---|
|n-aria → binaria **con nodo de instancia y roles**|sí (T-REI)|sí para consultas por rol; las consultas por patrón n-ario requieren reconstruir la instancia|se pierde la restricción de aridad (hay que reimponerla)|+1 nodo por instancia, +*n* aristas|
|n-aria → proyecciones binarias **sin nodo de instancia**|**no** (T-PRO)|**no**|—|—|
|grafo de propiedades → relacional|sí (tablas de nodos y aristas)|sí si el lenguaje relacional incluye punto fijo para las expresiones de navegación|integridad referencial explícita|uniones por arista|
|relacional → hipergrafo|sí|sí|claves → identidad de hiperarista|—|
|Datalog sobre A1|sí (es un lenguaje sobre relaciones)|sí|estratificación|—|
**Conclusión del análisis (argumentos, no medición):** las cuatro candidatas **pueden codificarse entre sí**; la diferencia está en (i) qué es primitivo, (ii) qué consultas son cortas, (iii) qué restricciones se imponen sin código adicional, (iv) el coste de reificar. Eso se mide en 10.03; aquí no se concluye superioridad.
