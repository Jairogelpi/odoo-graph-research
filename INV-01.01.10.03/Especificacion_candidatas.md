# Especificación de las tres candidatas (A3 como capa común) · INV-01.01.10.03
Todas se implementan en Python 3 con estructuras en memoria; **no determina el stack definitivo**. Identificadores históricos conservados (A1, A2, A4; A3 pasa a ser la capa común). Código: [prototipos/](prototipos/).
## Interfaz común (primitivas que cada candidata implementa)
|Operación|Firma|Quién la implementa|
|---|---|---|
|Construcción / adición|`construir(K, O)`, `agregar(K, O)`|común (propiedades) + candidata (relaciones)|
|Identidad|`existe(s)`, `sujetos(tipo)`|común|
|Propiedades|`props(s)`, `buscar(tipo, prop, valor_json)`|común (índice propiedad-valor)|
|Relaciones de un sujeto|`rels(s, rtipo, rol)`|**candidata**|
|Navegación|`vecinos(s, rtipo, de, a)`, `alcanzables(s, rtipo, de, a, pred)`|**candidata**|
|Instancias de un tipo|`instancias(rtipo)`|**candidata**|
|Serialización|`serializar()` / `deserializar(b)` / `observaciones()` (reconstrucción)|común + candidata|
Sobre estas primitivas, [consultas.py](prototipos/consultas.py) implementa operaciones generales (selección por conjunción de propiedades, procedencia, constituyentes, correspondencias, anti-join, reconciliación de existencia, diferencia entre revisiones, impacto, clasificación de cambios).
## A1 · Modelo relacional con anotaciones
|Aspecto|Diseño|
|---|---|
|Estructura|una **tabla por tipo de relación** (columnas = roles); filas únicas `(valores, atributos_json)`; tabla de soportes `(captura, localizador)` como anotación de procedencia|
|Índices|hash por **cada rol** de cada tabla: sujeto → claves de fila|
|Navegación|`vecinos`: búsqueda por índice y proyección; `alcanzables`: punto fijo **semi-ingenuo** (solo se une la frontera nueva)|
|Restricción|**esquema rígido**: el primer conjunto de roles de un tipo fija la tabla; otro conjunto de roles lanza error (en un sistema real sería DDL)|
|Serialización|tablas ordenadas, filas y soportes ordenados|
|Complejidad (RAM, hash O(1))|alta de fila O(1); `vecinos` O(grado); `alcanzables` O(n+m) para n nodos y m filas alcanzadas|
## A2 · Multigrafo dirigido y tipado con instancias reificadas
|Aspecto|Diseño|
|---|---|
|Estructura|**aristas** para relaciones binarias (tipo, origen, destino, atributos, soportes) con listas de adyacencia **salientes y entrantes por tipo**; relaciones de aridad ≠ 2 → **nodo de instancia** (`rel:` + hash de tipo, participantes con rol y atributos) con una arista `rol:<nombre>` por participante|
|Reificación|condiciones del [Addendum](Addendum_10_02.md) §5: identidad por contenido, roles, atributos en la identidad, multiplicidad como soportes, procedencia en la instancia|
|Navegación|`vecinos` binarios por adyacencia directa; n-arios en dos saltos (participante → instancia → otro rol); `alcanzables` BFS|
|Restricción|los roles de una relación **binaria** deben llamarse `origen`/`destino` (no se guardan nombres de rol en la arista)|
|Complejidad|alta de arista O(1); n-aria O(aridad); `alcanzables` BFS O(n+m)|
## A4 · Hipergrafo con participantes, roles y anotaciones
|Aspecto|Diseño|
|---|---|
|Estructura|toda relación es una **hiperarista** `(tipo, participantes con rol, atributos, soportes)`; no hay nodo de instancia|
|Índices|**incidencia** nodo → tipo → [(hiperarista, rol)]|
|Navegación|`vecinos` y `alcanzables` por incidencia (BFS)|
|Restricción|ninguna de esquema; mayor indirección por objeto hiperarista|
|Complejidad|alta O(aridad); `vecinos` O(grado); `alcanzables` O(n+m)|
## Componentes comunes (coste común)
Entidades y soportes · propiedades (`sujeto → prop → valor_json → [soportes]`) · índice propiedad-valor `(tipo, prop, valor_json) → conjunto` · cobertura y revisión por captura · serialización JSON canónica de lo común.
## Diferencias reales y diferencias no logradas
**Reales:** almacenamiento de relaciones (tablas / aristas+instancias / hiperaristas); reificación solo en A2; índices por rol (A1), adyacencia (A2) e incidencia (A4); esquema rígido solo en A1. **No logradas:** las tres comparten el almacén de propiedades y las consultas generales, por lo que **las diferencias medidas reflejan solo la capa de relaciones**; una candidata «relacional clásica» con tablas tipadas por tipo de entidad, claves y restricciones declarativas **no** se ha implementado (A1 usa EAV para propiedades).
## Dependencias
Solo biblioteca estándar de Python (`json`, `hashlib`, `time`, `gc`, `tracemalloc`, `unittest`) y `psutil` (solo para registrar el entorno).
## Hipótesis de desarrollo (preregistradas)
H1 las tres pasan todas las pruebas V · H2 A2 paga memoria por la reificación solo en las relaciones n-arias (pocas) · H3 A4 es la más lenta por la indirección · H4 A1 es la más rápida en `vecinos` por el índice por rol · H5 ninguna diferencia de latencia entre candidatas supera 2× en datos de este tamaño. Se evaluarán sin ajustar el protocolo.
