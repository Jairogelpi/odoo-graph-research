# Propiedades demostradas, contraejemplos y operadores (INV-01.01.10.02)
**Alcance de la verificación.** Las «comprobaciones» son exhaustivas **solo sobre los dominios finitos enumerados** en [verificar_propiedades.py](verificar_propiedades.py) (resultado: [JSON](Verificacion_propiedades.json), 20/20 se cumplen). Una comprobación finita **no** es una demostración general; donde existe una prueba corta se da. Los contraejemplos constructivos (T-ID1, T-EV) son modelos explícitos de la posibilidad, no mediciones de Odoo.
## A. Propiedades que se cumplen
|ID|Enunciado|Demostración / comprobación|Estado|
|---|---|---|---|
|T-ACU|(𝒫fin(𝒪bs), ∪) es un semirretículo (ACI, identidad ∅); ρ(A∪B)=ρ(A)⊕ρ(B) con ⊕ la unión componente a componente del par (a favor, en contra)|ρ(A)=(∃ obs. positiva, ∃ obs. negativa); ∃ distribuye sobre ∪ como OR. Comprobado exhaustivamente en un universo de 3 observaciones|**demostrado** (prueba directa) + comprobado|
|T-MON|añadir evidencia no reduce ρ en el orden de conocimiento (N ≤ T,F ≤ B)|consecuencia de T-ACU|demostrado + comprobado|
|T-BEL|∧, ∨, ⊕ son ACI sobre {N,T,F,B}; absorción; ¬ involutiva y De Morgan|inspección de las tablas; comprobado en los 64 casos|comprobado (finito, 4 elementos: equivale a prueba)|
|T-REI|la reificación con nodo de instancia **y roles** es inyectiva: dec∘enc = id (sobre relaciones de aridad fija con identidad de instancia derivada del contenido)|si ι es inyectiva, las ternas (ι(t), rol, valor) determinan *t* agrupando por ι; comprobada en un dominio|**esbozo de prueba** + comprobado|
|T-RES|la restricción de alcance σ y la proyección π distribuyen sobre ∪ y son idempotentes|σ y π actúan elemento a elemento|demostrado (trivial)|
|T-CMP|la composición de relaciones es asociativa, tiene identidad (la igualdad) y no es conmutativa|propiedad estándar del álgebra relacional (L01)|conocido; no re-demostrado|
|T-NU|ν idempotente (ν∘ν=ν) y compatible con ∪ si se aplica elemento a elemento|exigible por diseño|**requisito**, no teorema|
## B. Contraejemplos (propiedades que NO se cumplen)
|ID|Propiedad refutada|Contraejemplo|
|---|---|---|
|T-ID1|ν(a)=ν(b) ⇒ a=b|dos instalaciones clonadas: igual contenido normalizado, distinto identificador externo|
|T-ID2|continuidad por contenido|dos tablas de contenido idéntico renombradas: **2 biyecciones** consistentes con el contenido; baja+alta y renombrado producen la misma pareja de estados|
|T-PARA|explosión (de una contradicción se sigue todo)|p=B, q=F: p y ¬p designados, q no|
|T-DS|silogismo disyuntivo con B|p=B, q=F: p∨q y ¬p designados, q no|
|T-MP|modus ponens con condicional material|p=B, q=F: p y ¬p∨q designados, q no ⇒ la derivación necesita **implicación fuerte**|
|T-NAF|la derivación con ausencia observada es monótona y homomorfa a ⊕|g(A)=(0,1); g(B)=(1,0); g(A∪B)=(1,0) ≠ g(A)⊕g(B)=(1,1): la conclusión «ausente» se retira al llegar evidencia sin tocar capturas|
|T-PRO|las proyecciones binarias conservan una relación ternaria|dos relaciones ternarias distintas con las mismas tres proyecciones (ver JSON)|
|T-DEP|argumentos de cálculo determinan las condiciones de disparo|mismos argumentos {cantidad, precio, descuento}, disparo solo por {cantidad} frente a los tres|
|T-EV|huella válida ⇒ afirmación verdadera|una afirmación falsa tiene huella SHA-256 verificable|
## C. Operadores y su idoneidad para v0.1
|Operador|Asociativo|Conmutativo|Idempotente|Identidad|Monótono|¿v0.1?|
|---|---|---|---|---|---|---|
|∪ observaciones|sí|sí|sí|∅|sí|**necesario**|
|⊕ respaldo|sí|sí|sí|N|sí|**necesario**|
|∧ / ∨ (Belnap)|sí|sí|sí|T / F|sí|necesario si hay derivación|
|σ (restricción de alcance)|—|—|sí|id|sí|**necesario**|
|π (proyección)|—|—|sí|id|sí|**necesario**|
|ν (normalización)|—|—|sí (requisito)|—|—|**necesario**|
|Composición de relaciones|sí|**no**|no|igualdad|sí|necesario (navegación)|
|Derivación positiva (Horn)|—|—|—|—|**sí**|solo si hay recursión (H2)|
|Derivación con negación por fallo|—|—|—|—|**no** (T-NAF)|aplazable|
|Reconciliación|—|—|—|—|**no**|**necesaria como función determinista**; no como operador algebraico|
**Consecuencia para el diseño:** el estado persistente debe ser el **conjunto de observaciones** (semirretículo); derivaciones y reconciliaciones son **vistas recalculables**, no operaciones de unión.
**Pendiente (honesto):** no se demostró que ⊕ sea **el** mecanismo mínimo, que la lógica de cuatro valores baste (H1) ni la suficiencia de las cinco máquinas de operación (H-op).
