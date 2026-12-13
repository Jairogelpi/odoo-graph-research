# Protocolo propuesto de prototipado comparativo (INV-01.01.10.02 → 10.03)
**No se ejecuta en esta fase.** Usa el [benchmark rev.2](../INV-00.04.01/Benchmark_representacion_rev2.md); no se accede al conjunto reservado (compromiso `9f9694…3f`), ni se ajustan criterios usando su descripción agregada.
1. **Entrada común:** lista canónica de hechos (JSON, ordenada y sin OID) generada una vez desde las capturas; hash registrado antes de construir nada.
2. **Preregistro por candidata (antes de medir):** (a) consultas que **espera no poder expresar**, (b) predicción cualitativa de coste de reificación, (c) hash de su especificación. Sin cambios después.
3. **Prototipo mínimo:** estructuras en memoria de un único lenguaje de referencia para las cuatro (capa física y de implementación **iguales**); el almacenamiento definitivo no se elige.
4. **Pruebas obligatorias v0.1:** B01–B06b, B08, B09, B12, B14, B18, B19, B20, B23 (exactitud 100 %). **Futuras:** B07, B10, B11, B13, B15, B16, B17 (se intentan; resultado informativo). **Mediciones:** B21, B22 con los mismos tamaños (25/50/100 %).
5. **Criterios de equivalencia:** respuestas canónicas idénticas (misma serialización) y D-EQ ([definición](Matriz_expresividad.md)) sobre el fragmento 𝒬 de las pruebas V; reconstrucción con hash igual (B19).
6. **Conservación de información:** dec(enc(𝒪)) = 𝒪 normalizado; las traducciones entre candidatas se prueban en ambos sentidos.
7. **Eficiencia:** latencia p50/p95 (5 repeticiones), pico de memoria, coste de actualización por captura añadida; mismo equipo y herramienta.
8. **Informe por candidata:** matriz propiedad × {demostrada, superada en pruebas, no cumplida}; consultas inexpresables; líneas de código y conceptos; resultados de las pruebas futuras.
9. **No se decide aquí:** no hay pesos; la decisión de 10.04 es humana y se toma tras el conjunto reservado.
10. **Criterio de refutación de una candidata:** incumplir una prueba V (con la consulta correspondiente documentada). Ninguna se descarta por peor latencia o tamaño.
11. **Riesgos conocidos del protocolo:** desarrollador único (sesgo de implementación: se reduce con plantillas comunes y recuento de líneas), una sola instalación, y que el prototipo exprese más por ser nuestro que por ser el formalismo.
