# Protocolo formal v2 para 10.04 (propuesta) · INV-01.01.10.03.01
Sustituye a [Protocolo_10_04_propuesto](../INV-01.01.10.03/Protocolo_10_04_propuesto.md) (que se conserva). **Es una propuesta: no se inicia 10.04, no se ha abierto el conjunto reservado y no se selecciona arquitectura.**
## 0. Qué compara 10.04
**Tres implementaciones de relaciones (tablas con anotaciones, multigrafo con instancias reificadas, hipergrafo) sobre una infraestructura común** (contrato de observaciones, almacén de entidades/propiedades/negaciones, consultas generales, serialización de lo común). **No** compara tres formalismos completos en todas sus dimensiones: las propiedades, la semántica de conocimiento y la reconciliación son comunes. Una conclusión sobre «A1/A2/A4» vale para esas implementaciones de relaciones, no para el modelo relacional, los grafos o los hipergrafos en general.
## 1. Congelación (antes de abrir nada del reservado)
|Qué|Cómo se fija|
|---|---|
|Especificaciones|[Especificacion_candidatas](../INV-01.01.10.03/Especificacion_candidatas.md) + [Especificacion_v3](Especificacion_v3.md)|
|Código|`prototipos_v3/*.py`, `referencia.py`, `generador.py`, `test_*.py`, `mediciones_v3.py`, `medir_uno.py` con SHA-256 en un manifiesto fechado|
|Interfaz pública|primitivas de [base.py](prototipos_v3/base.py) (docstring) y consultas generales de [consultas.py](prototipos_v3/consultas.py); cualquier cambio posterior a la apertura se registra como corrección post-apertura|
|Dependencias|biblioteca estándar de Python 3.14 (+ `psutil` solo para memoria); versión exacta registrada|
|Algoritmos e índices|inventario por candidata en [Inventario_estructuras](../INV-01.01.10.03/Inventario_estructuras.md) (A1: tabla por tipo + índice por posición; A2: aristas + adyacencia + nodos de instancia; A4: hiperaristas + incidencia)|
|Contrato y traducciones|[Contrato_comun](../INV-01.01.10.03/Contrato_comun.md) + v3 (orden canónico de participantes, calificación por instalación, polaridad, estatus)|
|Hipótesis y criterios|este documento §3–§4, registrados antes de abrir el reservado|
## 2. Evaluador independiente
1. Recibe el manifiesto y el código congelados, y el conjunto reservado verificado por el titular contra su compromiso (`9f969465…`; hasta ahora solo comunicado).
2. Escribe los adaptadores de consulta de las pruebas reservadas sin acceso a las candidatas ni a su historial de desarrollo.
3. Ejecuta cada prueba por candidata **una sola vez** con cada orden de rotación y registra, por separado, para cada respuesta: **correcta · incorrecta · abstención explícita (con motivo) · operación no soportada (`NoSoportado`) · error de ejecución**. Una abstención que el oráculo prevé cuenta como correcta; una abstención donde el oráculo espera valor, como incorrecta.
4. No modifica prototipos. Cualquier defecto se registra con su clase: representación · traducción · reconciliación · algoritmo de consulta · oráculo · implementación.
5. Preserva todas las respuestas originales (aciertos y fallos) antes de cualquier corrección.
## 3. Clasificación de capacidades
Obligatorias v0.1 (exactitud 100 %): B01–B06b, B08, B09, B12, B14, B18, B19, B20, B23. Medidas: B21, B22. Futuras (no son requisitos de v0.1; se informan por separado): B07, B10, B11, B13, B15, B16, B17. Un fallo en una futura no descalifica; una **no soportada** en una futura se informa como capacidad ausente, no como error.
## 4. Métricas y criterios
Exactitud por prueba (verificación completa, no recuentos; [pruebas negativas del evaluador](Evaluador_negativas.json)); diferencial contra la referencia ([Diferencial_v3](Diferencial_v3.json)); reconciliación en cuatro criterios separados (visibilidad, identificación, clasificación, justificación) más comparabilidad. Rendimiento solo como perfil, sin ranking automático: construcción total y desglosada (común/particular), latencia **solo de consulta**, verificación aparte, serialización, deserialización, actualización, **RSS y pico de conjunto de trabajo** y **asignaciones de Python** como métricas distintas, tamaño serializado.
Procedimiento de medición: un proceso nuevo por medida, una pasada de calentamiento descartada, orden equilibrado (las 6 permutaciones de 3 candidatas, repetidas), ≥ 30 repeticiones por tamaño, ≥ 2 equipos documentados, todos los valores individuales sin redondeo, mediana e intervalo; oráculos de subconjuntos preparados antes ([Oraculos_subconjuntos](Oraculos_subconjuntos.json)).
## 5. Políticas
**Resultados originales:** nunca se sobrescriben; las correcciones añaden una versión.
**Correcciones tras la apertura:** el código corregido después de conocer casos reservados se marca como *corrección post-apertura*; sus resultados **no** se contabilizan como ciegos; se informan ambas versiones.
**Clasificación de fallos:** un fallo de implementación u oráculo reparable no descarta una familia matemática; una limitación del formalismo requiere un argumento, no solo un fallo.
**Cambios de criterio:** ninguno retroactivo; B11/B16 conservan su clase (ver [Resultados_desarrollo](../INV-01.01.10.03/Resultados_desarrollo.md) §8).
## 6. Riesgos
Contrato diseñado conociendo las preguntas; capa común de propiedades; desarrollador único; una instalación; reservado sintético; limitaciones del oráculo registradas en [Defectos_del_oraculo](Defectos_del_oraculo.md).
