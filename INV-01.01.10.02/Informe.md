# Informe · INV-01.01.10.02 · Axiomatización y análisis comparativo de representaciones computacionales
13 de diciembre de 2026. Investigación matemática y bibliográfica; **sin implementación, sin seleccionar arquitectura, sin acceso al conjunto reservado, sin investigar Q-S15 ni Q44, sin modificar Odoo.** 10.01 se conserva intacto.
## Resultados
1. [Bibliografía](Revision_bibliografica.md): 17 referencias con metadatos verificadas individualmente (Crossref o segunda fuente); una (Buneman 2001) y los libros **no verificados** y no usados. **No se leyeron los textos completos**: los resultados citados deben releerse antes de usarse como evidencia publicable.
2. [Correcciones](Correcciones_formalizacion.md): las 9 cuestiones atendidas, con tres matices propios (naturaleza como conjunto de justificaciones; «conocimiento» derivado del respaldo; autorización como relación).
3. [Axiomatización](Axiomatizacion_minima.md): definiciones, axiomas, invariantes, hipótesis y propiedades separados; cinco máquinas de estados para operaciones.
4. [Identidad](Modelo_identidad_v2.md) y [conocimiento](Modelo_conocimiento_v2.md) revisados.
5. [Propiedades y contraejemplos](Propiedades_contraejemplos.md): 20 comprobaciones exhaustivas en dominios finitos (20/20); 9 contraejemplos (ν≠identidad, continuidad por contenido ambigua, no-explosión, silogismo disyuntivo, modus ponens material, negación por fallo no monótona, pérdida por proyección binaria, argumentos≠disparo, huella≠verdad); cuadro de operadores.
6. [Expresividad](Matriz_expresividad.md): definiciones D-IP, D-CQ, D-EQ; matriz 13 estructuras × 4 candidatas.
7. [Complejidad](Analisis_complejidad.md).
8. [Cuatro arquitecturas](Arquitecturas_candidatas.md) por capas (A1 relacional con anotaciones, A2 multigrafo con instancias reificadas, A3 observaciones + capa derivada declarativa, A4 hipergrafo con anotaciones) y veredicto sobre qué áreas matemáticas aportan a v0.1.
9. [Protocolo de prototipado](Protocolo_prototipado_10_03.md) y [trazabilidad](Trazabilidad.md).
## Hallazgos principales
- **Acumular no es derivar ni reconciliar:** las observaciones forman un semirretículo (ACI, monótono); lo derivado con ausencia observada es **no monótono** y no homomorfo (contraejemplo ejecutado). El estado persistente debe ser el conjunto de observaciones; lo demás son vistas recalculables.
- **La reificación con nodo de instancia y roles conserva información; las proyecciones binarias no.** Por tanto, «relaciones binarias bastan» es cierto solo con reificación y cuesta como máximo un factor igual a la aridad en memoria.
- **Belnap basta como mínimo** para respaldo a favor/en contra (H1, hipótesis, no teorema); la paraconsistencia completa y la lógica temporal de Allen no aportan a v0.1.
- Con un fragmento acotado, el coste del formalismo está en su **potencia** (FO combinada PSPACE; Datalog combinada EXPTIME), no en almacenar.
## Límites
Comprobaciones **finitas**, no demostraciones generales; resultados de literatura no releídos en texto completo; hipergrafos, tipos e IR sin fuente verificada; sin mediciones; una sola instalación. Preguntas nuevas: Q105–Q108 en `OPEN_QUESTIONS.md`.
