# Informe · INV-01.01.10.03 · Prototipos comparables de representación computacional
13 de diciembre de 2026. Tres prototipos experimentales mínimos en Python (en memoria) sobre una capa común de adquisición y conocimiento (A3). **No se seleccionó arquitectura, no se implementó el producto, no se accedió al conjunto reservado ni a su descripción para especializar nada, no se investigaron Q-S15 ni Q44, no se modificó Odoo.**
## Qué se hizo
1. [Addendum a 10.02](Addendum_10_02.md): 9 correcciones (D16, justificaciones registradas/admisibles, acumulación bajo criterios fijos, acto de captura, reificación, fuerza de las 20 comprobaciones, complejidad, respaldo≠verdad, observaciones temporalmente incompatibles) + [6 comprobaciones](Verificacion_addendum.json). 10.02 intacto.
2. [Contrato común](Contrato_comun.md): 624 671 observaciones desde 4 capturas; hashes de entradas y de la lista canónica.
3. [Tres candidatas](Especificacion_candidatas.md): A1 relacional con anotaciones, A2 multigrafo con instancias reificadas, A4 hipergrafo. Interfaz común; algoritmos e índices documentados.
4. Evaluador común, 14 pruebas unitarias, pruebas de fidelidad, 20 pruebas negativas, B10 y sintéticas ([resultados](Resultados_desarrollo.md)).
5. Protocolo de mediciones **congelado antes de medir**; 45 ejecuciones individuales conservadas; [protocolo propuesto para 10.04](Protocolo_10_04_propuesto.md).
## Resultados principales
- **Las tres candidatas pasan las 15 pruebas obligatorias de v0.1 del benchmark rev.2 y las 7 futuras (B07, B10, B11, B13, B15, B16, B17)**, con respuestas idénticas y reconstrucción exacta del inventario normalizado (hash igual). Esto era previsible: comparten almacén de propiedades y consultas generales.
- **Las diferencias medidas son pequeñas frente al ruido.** La memoria sí separa algo (+29 / +41 / +57 MB sobre una base común de 222 MB, una sola ejecución); el tiempo no (rangos solapados; en la primera repetición la primera candidata tardó el doble (calentamiento), efecto que no se repite en todas).
- **La reificación n-aria apenas pesa en estos datos:** 359 nodos de instancia sobre 60 275 aristas.
- **Un «fallo» de rendimiento era un defecto de implementación** (falta de índice por tipo en A2/A4), no del formalismo; se corrigió y se conserva el resultado original.
- **Las 20 mutaciones se detectan en las tres**, pero la prueba solo muestra que se conserva la información, no que haya un reconciliador.
## Decisión y estado
Sin ganadora. Lo que 10.03 **sí** respalda: las tres son viables y **equivalentes observadas** (no demostradas) sobre este fragmento. Lo que **no** respalda: diferencias de latencia o de escalado entre formalismos, la superioridad de ninguna, ni el comportamiento con datos ciegos o más volumen. La prueba discriminante real es el conjunto reservado (10.04), que **no** se ha abierto.
## Límites y riesgos
Piloto no ciego; desarrollador único; capa de propiedades compartida; una instalación y un equipo; 5 repeticiones; memoria 1 ejecución; A1 no es un esquema relacional clásico; código v1 medido, v2 (índice por tipo y comparabilidad de revisiones) verificado con pruebas pero **no re-medido** (salvo un suplemento de latencia de consultas). Obligaciones del titular pendientes: copia cifrada, aislamiento efectivo, licencia, verificación del SHA-256 del conjunto reservado (solo comunicado).
