# Criterios de comparación de representaciones candidatas (INV-01.01.10.01)
Continúa [Criterios_evaluacion.md](../INV-00.04.01/Criterios_evaluacion.md) (rev.2) y añade las dimensiones pedidas. **No hay puntuaciones ni pesos.** Cada candidata se describe por un **perfil** (tabla), y la decisión final es humana con todos los datos. Tipo **T** = teórica (demostración/argumento); **E** = empírica (medición).
|Criterio|Tipo|Cómo se establece|Compuerta de v0.1|
|---|---|---|---|
|Capacidad expresiva|T|matriz tipo de declaración × {directa, reificada, no expresable} ([relaciones](Relaciones_dependencias.md)); lista de consultas de [C1–C10](Consultas_fundamentales.md) que no puede formular|**sí**: ninguna consulta v0.1 inexpresable|
|Fidelidad de reconstrucción|E (con prueba T)|B19: igualdad de hash|**sí**|
|Exactitud de resultados|E|% exacto sobre B01–B06b, B08, B09, B12, B14, B18 (+ reservado)|**sí**: 100 %|
|Preservación de evidencia|T+E|toda observación conserva sus bytes o hash y localizador; verificación por muestreo y total|**sí**|
|Coste de representación|E|tamaño de la serialización; nº de entidades auxiliares; sobrecoste por reificación|no (perfil)|
|Complejidad de consultas|T+E|longitud/estructura de cada consulta en el lenguaje de la candidata; latencia (B21)|no|
|Coste de actualización|E|añadir una captura, cambiar una revisión, añadir un tipo (B16): trabajo, tiempo, entidades afectadas|no (salvo condición de B16: 0 definiciones previas modificadas)|
|Memoria|E|pico (B22)|no|
|Latencia|E|p50/p95, 5 repeticiones, mismo equipo (B21)|no|
|Complejidad de implementación|E|líneas, conceptos, dependencias externas|no|
|Extensibilidad|T+E|extensión conservadora demostrada o verificada (B16)|**sí** (condición mínima)|
|Determinismo|E|B20|**sí**|
|Abstención|T+E|B09; 0 respuestas inventadas|**sí**|
## Reglas
1. Misma entrada y consultas; mismo equipo; versiones registradas.
2. Las compuertas v0.1 se evalúan sobre desarrollo (rev.2) y, **tras congelar el diseño**, sobre el conjunto reservado (compromiso `9f9694…3f`).
3. Una candidata se descarta solo por incumplir una compuerta; no por quedar peor en un criterio sin compuerta.
4. Las mediciones no se reinterpretan tras ver resultados; los umbrales no se crean después.
5. Cada candidata declara por propiedad si la **demuestra** o solo la **supera en pruebas**.
6. No se compara con técnicas no incluidas en la lista de familias sin documentar por qué.
## Familias a comparar (no se selecciona ninguna)
Grafos de propiedades, multigrafos, hipergrafos, modelos temporales, sistemas de tipos, Datalog/lógica, máquinas de estados, modelos de procedencia, representación intermedia, **y combinaciones**. Incluidas desde 10.02 con sus propias propiedades teóricas.
