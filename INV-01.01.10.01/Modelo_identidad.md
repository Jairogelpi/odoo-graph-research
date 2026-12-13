# Modelo conceptual de identidad (INV-01.01.10.01)
No se fija una representación del identificador; se definen **problemas** y **condiciones** que cualquier solución debe cumplir. Formalización definitiva de continuidad/renombrados: 10.02.
## 1. Cuatro relaciones que no deben confundirse
|Relación|Símbolo|Definición|Ejemplo|
|---|---|---|---|
|Igualdad|a = b|mismo objeto tras normalización ν|el mismo índice en dos extracciones|
|Equivalencia|a ≡ b|regla explícita de intercambiabilidad respecto a un conjunto de consultas|dos nombres de FK con distinto OID pero igual definición|
|Correspondencia|a ↔ b|relación entre entidades de **dominios** distintos, en general muchos-a-muchos|modelo ↔ tabla; campo ↔ columna; `ir_actions` ↔ 2 modelos; M2M ↔ tabla de modelo|
|Continuidad|a ⤳ b|*a* en la revisión ρ y *b* en ρ′ son la **misma entidad que persiste**|renombrado de tabla|
La igualdad y la equivalencia son relaciones de equivalencia; la **correspondencia no es función ni inyectiva**; la continuidad **no es decidible solo con la estructura**: requiere hipótesis o evidencia adicional (marca epistémica).
## 2. Identidades a definir y su problema central
|Identidad de|Problema que debe resolver|Condiciones necesarias|Casos del benchmark|
|---|---|---|---|
|Instalación|distinguir instalaciones con las mismas versiones y módulos|asignada externamente; no derivable del contenido|B18, reservado|
|Captura|dos ejecuciones del mismo observador sobre el mismo sistema|contenido (hash) + contexto + ventana temporal|B20, B17|
|Revisión|«misma versión de Odoo y módulos» ≠ misma revisión|tupla (versión, módulos, huella de código, personalizaciones, estructura, momento)|B10, B17|
|Entidad (local)|identificar sin depender de OID|clave local (instalación, esquema, tipo, nombre) **estable bajo ν**, inyectiva en el alcance, distinta por esquema|B01, B18|
|Versión de entidad|estado de la entidad en una revisión|(entidad, revisión)|B10|
|Propiedad|valor de una propiedad en una entidad|(entidad, nombre de propiedad)|B12|
|Relación|distinguir dos relaciones con los mismos extremos|tipo + extremos con **rol** + atributos que la distinguen (p. ej. nombre de FK, columnas)|B05, B06a/b|
|Observación|trazar de dónde procede un valor|(captura, localizador)|B14|
|Evidencia|verificar sin confiar|hash del contenido|B14, B19|
## 3. Problemas que cualquier solución debe resolver
- **I1 Colisión de nombres:** mismo nombre en distintos esquemas/tablas ⇒ entidades distintas (B18; E01 de [evaluación](../INV-00.04/Evaluacion_analizador.md)).
- **I2 Almacenamiento compartido:** n entidades lógicas ↔ 1 entidad física sin duplicarla (B02).
- **I3 Composición/delegación:** un campo de un modelo vive en la tabla del padre (`_inherits`); la propiedad «dónde se almacena» ≠ «a quién pertenece» (B04).
- **I4 Correspondencias múltiples:** conservar todas; no elegir una (B03).
- **I5 Identificadores efímeros:** OID y direcciones de memoria **no** forman parte de la identidad (REQ-OBS-05).
- **I6 Homonimia con otra definición:** igualdad de nombre no implica igualdad de definición efectiva (B12).
- **I7 Renombrados y sustituciones:** ¿baja+alta o continuidad? La continuidad es una **hipótesis** con evidencia (nombre, definición, posición, relaciones) y se registra como tal; alternativa aceptable en v0.1: baja+alta (B10).
- **I8 Identidad entre observadores:** el mismo hecho observado por dos fuentes se **corresponde** sin fundirse (B08, B14).
## 4. Criterios verificables (para los candidatos)
Estabilidad bajo ν (misma clave en dos extracciones); inyectividad en el alcance; no uso de identificadores efímeros; invariancia bajo permutación de la entrada (B20); resolución de I1–I8 en B01–B03, B08, B10, B12, B18.
