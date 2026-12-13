# Protocolo congelado propuesto para 10.04 (evaluación formal) · INV-01.01.10.03
**Propuesta**, pendiente de aprobación del titular. No se ha accedido al conjunto reservado (compromiso `9f969465…cc5f3f`: 15 problemas, 121 instancias) ni se ha usado su descripción agregada para especializar los prototipos.
## 1. Separación de fases
|Fase|Qué es|Resultados|
|---|---|---|
|10.03 (esta)|**piloto de desarrollo** sobre el benchmark rev.2 (no ciego)|orientativos; sirven para depurar el protocolo y el código|
|10.04|evaluación formal con el código y el protocolo **congelados**; benchmark de desarrollo repetido con más repeticiones y, después, el **conjunto reservado**|vinculantes para la decisión de 10.05|
## 2. Preregistro (antes de abrir el conjunto reservado)
Se registran con manifiesto SHA-256 (`sha256sum --text`): (a) especificación de cada candidata ([Especificacion_candidatas.md](Especificacion_candidatas.md)); (b) código `prototipos/*.py` (**versión v2**, ver Informe); (c) traducciones (contrato y entre candidatas); (d) consultas generales y adaptadores del evaluador; (e) algoritmos e índices; (f) dependencias y versión de Python; (g) hipótesis; (h) criterios de comparación ([Criterios_evaluacion](../INV-00.04.01/Criterios_evaluacion.md), [Criterios_comparacion](../INV-01.01.10.01/Criterios_comparacion.md)); (i) este procedimiento. El manifiesto se **publica o se entrega al titular antes** de abrir el conjunto.
## 3. Procedimiento
1. Congelar código v2 y manifiestos; ejecutar pruebas unitarias y de desarrollo (deben pasar).
2. El titular **verifica el SHA-256 del conjunto reservado** (hasta ahora solo comunicado) y entrega el contenido a quien ejecute la evaluación.
3. Quien ejecute **no** modifica prototipos ni consultas generales. Los adaptadores de las pruebas reservadas los escribe el titular o un tercero con la misma interfaz común; las candidatas no los conocen.
4. Cada prueba se ejecuta **una vez** por candidata con cada orden de rotación; se registran todas las respuestas (aciertos y fallos).
5. Si una candidata falla: clasificar el fallo en **representación · traducción · reconciliación · algoritmo de consulta · oráculo · implementación** (con evidencia). Un defecto de implementación o de oráculo puede corregirse y repetirse **solo** si se conservan el resultado original y la corrección en un registro; el defecto de implementación **no** descarta un formalismo.
6. Mediciones: ≥ 30 repeticiones por tamaño, equipos documentados (idealmente dos sistemas operativos), todas las medidas individuales, mediana e intervalo; memoria con ≥ 5 ejecuciones.
7. Informe por candidata: matriz propiedad × {demostrada, superada, no cumplida}; consultas inexpresables; coste común frente a particular; resultados negativos conservados; distinción entre **equivalencia demostrada para un fragmento de consultas** y **equivalencia observada en pruebas**.
## 4. Criterios
Compuertas v0.1 (aprueba/suspende): exactitud 100 % en B01–B06b, B08, B09, B12, B14, B18; B19 (conservación), B20 (determinismo), B23 (ida y vuelta) y, tras el congelado, el conjunto reservado. Sin pesos ni puntuaciones; las diferencias de latencia, memoria, tamaño y coste de actualización se presentan en perfiles, sin ranking automático. Las pruebas futuras (B07, B10, B11, B13, B15, B16, B17) **no** son requisitos de implementación de v0.1.
## 5. Riesgos reconocidos
Sesgo de desarrollador único y de benchmark no ciego; contrato diseñado conociendo las preguntas; capa de propiedades compartida (diferencias solo en relaciones); una sola instalación y un solo equipo; el reservado sintético mide capacidades pero no volumen real.
