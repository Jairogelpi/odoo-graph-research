# Protocolo formal v3 del bloque A de 10.04 (congelado antes de medir) · INV-01.01.10.04
Aplica el [protocolo formal v2](../INV-01.01.10.03.01/Protocolo_formal_v2_10_04.md) con los ajustes siguientes, **registrados antes de ejecutar ninguna medida formal**. No se abre el conjunto reservado; este documento solo cubre el bloque A.
## 1. Qué se evalúa
Tres implementaciones de relaciones (A1 tablas con anotaciones, A2 multigrafo con instancias reificadas, A4 hipergrafo) **sobre una infraestructura común**. Ninguna conclusión se atribuye a los formalismos matemáticos en general.
## 2. Equipo (ajuste formal)
**Solo existe un equipo** (Windows 11 Pro, 10 núcleos físicos / 12 lógicos, 15 GiB, Python 3.14.10). **No se presenta una evaluación de dos equipos.** Los resultados valen para ese equipo y esa versión de intérprete; la generalización a otros equipos queda como limitación.
## 3. Funcional público
Se ejecuta [ejecutar_bloque_A.py](ejecutar_bloque_A.py) desde un **clon limpio del commit de congelación**: pruebas unitarias, reproducción de defectos (D01–D10 + E01–E04), diferencial contra la referencia (60 semillas, 3 instalaciones), pruebas negativas del evaluador (44), benchmark rev.2 completo con verificación estricta, fidelidad (B19, B20, B23), determinismo con permutación de observaciones **y** capturas, incorporación de observaciones, extensibilidad (B16), reconciliación de las 20 mutaciones. **Sin parches** sobre el JSON de resultados.
Clases de resultado (se informan por separado): **obligatorio v0.1** (B01–B06b, B08, B09, B12, B14, B18, B19, B20, B23), **futuro** (B07, B10, B11, B13, B15, B16, B17), **exploratorio** (reconciliación en cuatro criterios, diferencial, extensibilidad), **post hoc** (G01). Modalidad de cada prueba: dirigida / descubrimiento (campo `modalidad` en los resultados).
## 4. Medición
|Aspecto|Decisión|
|---|---|
|Tamaños|25 %, 50 % y 100 % (subconjuntos coherentes de 10.03)|
|Repeticiones|**30 por tamaño y candidata**; repetición *r* usa la permutación *r mod 6* de las seis permutaciones de (A1, A2, A4): cada permutación se repite 5 veces|
|Memoria|además de RSS y pico en las 30 ejecuciones de tiempo, **5 ejecuciones independientes** por combinación midiendo asignaciones de Python (`tracemalloc`) sin medir tiempos|
|Aislamiento|un proceso nuevo por medida; calentamiento: una pasada de consultas descartada; sin caché propia; `gc.collect()` antes de cada medida|
|Oráculos|respuestas de los subconjuntos de la referencia independiente ([oraculos_subconjuntos.py](oraculos_subconjuntos.py)); en el 100 % deben superar la verificación completa contra el oráculo congelado|
|Fases registradas|lectura de capturas · lectura+contrato · construcción total, común y particular (antes de actualizar) · latencia por consulta (solo `calc`) · verificación de evidencia (re-hash, B14, **fuera** de la latencia) · comparación con el oráculo (hash de respuestas) · serialización · deserialización · actualización · RSS · pico de conjunto de trabajo · asignaciones · tamaño serializado|
|Conservación|todos los valores individuales, sin redondeo|
## 5. Análisis (predeclarado)
Mediana, Q1–Q3, mínimo, máximo, MAD, media y desviación por (tamaño, métrica, candidata); **diferencias emparejadas por repetición** (A1–A2, A1–A4, A2–A4); estabilidad de signo; efecto de la posición en el orden.
**Significación:** prueba de aleatorización de signos sobre las diferencias emparejadas (20 000 permutaciones, semilla fija; exacta si n ≤ 12), **Holm sobre toda la familia** (tamaño × métrica × par), α = 0,05.
**Relevancia práctica (fijada ahora):** |Δ mediana| ≥ 10 % de la mediana de referencia **y** ≥ 0,05 s (tiempo) o ≥ 10 MB (memoria). Las cuatro combinaciones (significativa / relevante) se informan por separado. Con n = 5 (asignaciones) la prueba de signos no puede alcanzar α = 0,05 (p mínima 0,0625): solo se informa relevancia.
**No se crean ponderaciones, umbrales ni rankings tras ver los datos. No se selecciona ganadora.**
## 6. Qué hace cada resultado
Un fallo funcional se clasifica en representación · traducción · reconciliación · algoritmo de consulta · oráculo · implementación. Un defecto reparable de implementación **no** descarta una familia; pero toda corrección posterior a la congelación invalida el bloque A y obliga a repetirlo (no se parchea).
## 7. Paquete para el evaluador reservado
[Paquete_evaluador_reservado](Paquete_evaluador_reservado/): código congelado, interfaz pública, formato de entrada/salida, ejemplos mínimos, instrucciones, dependencias y manifiestos. No contiene preguntas ni resultados esperados del conjunto reservado. El evaluador independiente clasifica cada capacidad reservada (obligatoria v0.1 / extensibilidad futura / fuera de alcance) **antes** de ver resultados; los prototipos **no se modifican** tras conocer las instancias.
