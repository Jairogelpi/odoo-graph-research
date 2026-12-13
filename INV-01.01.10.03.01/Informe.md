# Informe · INV-01.01.10.03.01 · Revisión técnica y preparación de la evaluación formal
13 de diciembre de 2026. Se acepta 85c7c6b **como piloto de desarrollo**, no como evaluación definitiva. No se abrió el conjunto reservado, no se inició 10.04, no se seleccionó arquitectura, no se implementó el producto, no se modificó Odoo, no se investigaron Q-S15 ni Q44. v1/v2 se conservan íntegros.
## Qué se hizo
1. **D01–D10** ([Registro_defectos](Registro_defectos.md)): una prueba de reproducción por defecto, escrita antes de corregir; fallan en v2, pasan en v3. La numeración D01–D10 es la de este registro porque la revisión externa no estaba en el texto recibido.
2. **Prototipos v3** ([Especificacion_v3](Especificacion_v3.md)): roles binarios, navegación n-aria por tipo, alcanzabilidad genérica o `NoSoportado`, participantes repetidos y orden, identidad por instalación, polaridad/incompatibilidad/hipótesis/desconocimiento, relaciones en la comparación, derivaciones con regla y premisas, identidad física completa.
3. **Equivalencia de primitivas:** referencia sencilla independiente + generador independiente; 60 semillas, 0 discrepancias; sensibilidad comprobada con fallos inyectados.
4. **Evaluador estricto** con 44 pruebas negativas propias y registro de limitaciones del oráculo ([Defectos_del_oraculo](Defectos_del_oraculo.md)); el oráculo no se modificó.
5. **Reconciliación** en cuatro criterios separados sobre las 20 mutaciones.
6. **Arnés de mediciones corregido** y piloto mínimo; oráculos de subconjunto.
7. **Protocolo formal v2 para 10.04** ([Protocolo_formal_v2_10_04](Protocolo_formal_v2_10_04.md)): el experimento compara tres implementaciones de relaciones sobre una infraestructura común, no tres formalismos completos.
## Qué se descubrió
- v2 tenía **defectos reales** (A2 perdía roles, mezclaba tipos y devolvía conjuntos vacíos incorrectos; toda la capa común confundía instalaciones, mezclaba incompatibilidad con contradicción y comparaba por nombre). Los de la capa común afectaban a las tres candidatas por igual, así que **las coincidencias de 10.03 eran en parte coincidencia de errores compartidos**.
- El evaluador v1/v2 aceptaba respuestas por recuentos; una prueba negativa era vacía; la columna común/particular de las mediciones incluía la actualización.
- Ningún hallazgo apunta a una limitación de A1, A2 o A4 como formalismo.
## Qué no cambia / qué sigue sin saberse
Las tres implementaciones pasan las pruebas obligatorias y las futuras con verificación estricta y coinciden con una referencia independiente en entradas sintéticas. **No hay base para preferir una**: las diferencias de tiempo y memoria del piloto caen dentro del ruido y la capa común sigue siendo la mayor parte del coste.
## Límites y riesgos
Contrato diseñado conociendo las preguntas; defectos del oráculo O1–O5; verdad de G01 fijada tras ver el resultado; diferencial con semillas finitas; piloto de 2 repeticiones en un equipo; la numeración D01–D10 es propia; secciones B16/reconciliación parcheadas sin repetir la ejecución completa. Pendientes del titular: copia cifrada, aislamiento efectivo con una identidad no autorizada, licencia y verificación del SHA-256 del conjunto reservado.
