# Arquitecturas lógicas candidatas para 10.03 (INV-01.01.10.02)
**Máximo cuatro; ninguna seleccionada.** Se definen **por capa** (corrección 9). No se elige motor de almacenamiento ni lenguaje: la capa física y la implementación son comunes y provisionales (estructuras en memoria de un lenguaje de referencia) para comparar solo lo lógico. Toda candidata recibe las **mismas observaciones** (lista canónica de hechos extraída de las capturas) mediante su traducción enc.
## Capas comunes
1 Modelo abstracto (entidades, identidad, relaciones, significado: [Axiomatización](Axiomatizacion_minima.md)) · 2 Representación lógica · 3 Semántica del conocimiento · 4 Consulta/inferencia · 5 Física · 6 Implementación.
## Perfiles
|Aspecto|**A1 · Relacional con anotaciones (referencia obligatoria)**|**A2 · Multigrafo dirigido tipado, instancias de relación reificadas**|**A3 · Registro de observaciones + capa derivada declarativa**|**A4 · Hipergrafo con roles + anotaciones de procedencia**|
|---|---|---|---|---|
|Capa 2 · representación lógica|relaciones por tipo; relaciones n-arias como tablas; justificaciones en relaciones propias|nodos de entidad y de instancia; aristas con rol|hechos básicos inmutables (relaciones) + reglas|hiperaristas con roles; nodos de entidad|
|Capa 3 · semántica del conocimiento|pares (a favor, en contra) por afirmación; Belnap en vistas|ídem como propiedades|polaridad en el hecho; ρ por agregación; negación por fallo con cobertura|anotación en semianillo (L14) + polaridad|
|Identidad|clave local compuesta; ι por contenido|ℓ en el nodo; ι por contenido para instancias|ℓ en el argumento; ι por contenido|ℓ en el nodo; ι = identidad de hiperarista|
|Procedencia|columnas/relaciones de justificación (hash+localizador)|nodos de justificación enlazados|anotación del hecho + derivación como (regla, premisas)|anotación de la hiperarista|
|Contradicciones|se conservan ambas filas; vista B|ambas aristas; propiedad B|dos hechos de polaridad contraria|dos anotaciones|
|Capa 4 · lenguaje|álgebra relacional + punto fijo acotado|patrones y expresiones de navegación (L07)|Datalog estratificado (L04/L05) sobre relaciones|patrones de incidencia + reglas|
|Extensibilidad (B16)|tabla nueva + vista|etiqueta nueva|predicado nuevo|tipo de hiperarista nuevo|
|Traducción desde las mismas observaciones|hecho → fila|hecho → nodo/aristas|hecho → hecho (identidad)|hecho → hiperarista|
|Combinaciones justificadas|—|—|capa 3 y 4 de A1 con otra semántica de consulta|capa 3 de A3 con otra capa 2|
|Riesgo conocido|cierre y negación fuera del álgebra básica|reificación: más entidades|sobrecoste conceptual si v0.1 no necesita recursión|menos soporte maduro; hipergrafos sin fuente verificada|
|Justificación de inclusión|referencia (Codd) y base de la equivalencia|forma natural de navegación y de B01/B05|separa acumulación (T-ACU) y derivación (T-NAF)|expresividad directa de n-arias y procedencia semianillo|
## Qué **no** son candidatas (y por qué)
Una base de datos concreta, un motor de grafos, un motor Datalog concreto: son **implementaciones** (capa 6). Una ontología OWL/RDF completa: introduce una semántica de mundo abierto y razonamiento no necesarios (H, sin fuente verificada aquí; se revisará si el titular lo pide). Una IR: no hay fuente verificada ([bibliografía](Revision_bibliografica.md)).
## Cuáles de las áreas matemáticas aportan a v0.1
|Área|Veredicto|Razón|
|---|---|---|
|Conjuntos y relaciones, álgebra relacional|**necesarias**|identidad, correspondencias, consultas C1–C4|
|Procedencia (anotaciones simples)|**necesaria** (conjunto de fuentes); semianillo completo = opcional|B14|
|Lógica de cuatro valores (Belnap)|**necesaria como mínimo** (par a favor/en contra)|B08, B09|
|Teoría de grafos (alcanzabilidad)|**necesaria**, nivel mínimo|C6/C7 estructural|
|Datalog|**condicional** (si v0.1 incluye recursión)|H2|
|Hipergrafos|**opcional**: la reificación basta para v0.1 (T-REI)|B03|
|Lógica paraconsistente completa|**innecesaria** (Belnap cubre el caso)|—|
|Semántica temporal (Allen)|**innecesaria** en v0.1 (revisión discreta)|B10/B17 sin intervalos|
|Sistemas de tipos|**ligera**: contratos de tipo de entidad|B16|
|Sistemas de transición|**futura**|B15|
|Complejidad|**análisis**, no componente|—|
