# Análisis de complejidad (INV-01.01.10.02)
**Supuestos:** *n* = observaciones, *m* = relaciones/aristas, *a* = aridad máxima, |q| = tamaño de la consulta, memoria RAM suficiente, sin concurrencia; tabla hash en O(1) esperado. **Esto es complejidad del formalismo; no se atribuye a ninguna implementación.** «Datos» = complejidad con la consulta fija; «combinada» = *n* y |q| variables.
|Tarea|Resultado|Tipo|Fuente / estado|
|---|---|---|---|
|Construcción enc|O(n) con hash; O(n log n) si la serialización canónica ordena|datos|algoritmos estándar|
|Resolución de identidad (ℓ)|O(1) esperado por entidad con índice sobre la clave local|datos|estándar|
|Consulta por propiedades (conjuntiva)|datos: en AC⁰ (L02); combinada: **NP-completa** (L03)|datos / combinada|L02, L03 (verificadas)|
|Álgebra relacional / FO|datos: en LOGSPACE; combinada: **PSPACE-completa**|datos / combinada|L02 (verificada)|
|Navegación a distancia fija *k*|O(m^k) peor caso; con índices, O(grado^k)|datos|estándar|
|Alcanzabilidad|O(n+m) por BFS; **NL-completa** en datos|datos|clásico; libro no verificado|
|Datalog (positivo)|datos: **P-completa**; combinada: **EXPTIME-completa**|datos / combinada|L05 (verificada)|
|Datalog estratificado con negación|datos: P|datos|L05|
|Semántica de caminos en lenguajes de grafos|la elección de semántica (caminos simples, trayectos…) cambia la complejidad|—|L07 (resumen)|
|Reconciliación (agrupar por sujeto+propiedad y clasificar)|O(n) con hash|datos|estándar|
|Derivación incremental|añadir observaciones a la capa acumulada: O(Δ); recalcular derivados: depende del programa (P para Datalog estratificado)|datos|L05|
|Actualización|acumulación: O(Δ) (semirretículo); derivación: ver arriba|datos|T-ACU|
|Reconstrucción dec(enc(·))|O(n)|datos|—|
|Memoria|O(n+m) más anotaciones; reificación: Σ aridades en lugar de *m* (factor ≤ *a*)|datos|T-REI|
|Anotaciones de procedencia|el tamaño de las expresiones de procedencia **puede crecer** más que linealmente con la profundidad de derivación|—|**hipótesis**: medir en 10.03 (L14 define el modelo; no se verificó el resultado de tamaño)|
**Lectura para el diseño:** (1) lo que hace caro un lenguaje no es el almacenamiento sino su **potencia** (FO combinada: PSPACE; Datalog combinada: EXPTIME); v0.1 debe limitarse a un fragmento conjuntivo con punto fijo acotado si hace falta. (2) Una candidata «rápida en datos» puede ser inabordable en consulta combinada. (3) La memoria de la reificación es acotada por la aridad, no explosiva. (4) **No** se infiere latencia: eso es B21/B22.
