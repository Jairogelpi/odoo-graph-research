# Informe · INV-01.01.10.01 · Formalización del problema de representación computacional de Odoo
13 de diciembre de 2026. Fase 10 (investigación matemática, **sin implementación**, **sin seleccionar representación ni tecnología**). No se accedió al conjunto reservado, ZIP, generador ni oráculos; no se investigaron Q-S15 ni Q44; no se repitieron experimentos.
**Compromiso registrado** (comunicado por el titular; no verificado por el agente): SHA-256 `9f969465257a11eb519de189c6776294a52a936a03b94194696e651772cc5f3f`; 15 problemas, 121 instancias (25 positivas, 28 negativas, 68 adversariales), todas sintéticas ([registro](../INV-00.04.01/Compromisos_conjunto_reservado.sha256)). BL-01 actualizado; ver [decisión](../INV-00.04.01/Decision_GO_NOGO_rev3.md).
## Resultados
1. [Planteamiento formal](Planteamiento_formal.md): representación ℛ = (𝓛, ⟦·⟧, enc, dec); problema como comparación bajo restricciones; separación de representación, almacenamiento, consulta, inferencia y ejecución.
2. [Universo](Universo_entidades.md): criterio E1–E3 para decidir qué es entidad; 13 familias obligatorias, 8 extensibles, estados epistémicos como atributos, no nodos.
3. [Identidad](Modelo_identidad.md): igualdad, equivalencia, correspondencia (no función) y continuidad (no decidible solo con estructura); problemas I1–I8.
4. [Conocimiento](Modelo_conocimiento.md): 10 estados epistémicos sin nulo genérico; ausencia observada ≠ ausencia de observación; negación solo con cobertura.
5. [Relaciones y dependencias](Relaciones_dependencias.md): expresividad directa/reificada/no expresable (evita la trivialidad de «todo se reifica»); separación entre alcanzabilidad, dependencia, causalidad y efecto observado.
6. [Operaciones](Modelo_operaciones.md): 13 elementos, 8 estados, posible ≠ observado; sin motor de ejecución.
7. [Propiedades](Propiedades_exigibles.md): 12 propiedades con definición, criterio y prueba; «completitud»/«corrección» solo relativas a universo y condiciones.
8. [Consultas](Consultas_fundamentales.md): 10 familias; v0.1 = C1–C4, C10 y la parte estructural de C6/C7.
9. [Criterios de comparación](Criterios_comparacion.md): sin pesos; compuertas v0.1 y perfiles; teoría separada de medición.
10. [Trazabilidad](Trazabilidad.md) y [alcance de 10.02](Alcance_10_02.md).
## Hallazgos de la formalización
- La **correspondencia no es función** y **la continuidad no se decide con la estructura**: son dos fuentes de error previsibles en cualquier candidata.
- Comparar expresividad por «se puede codificar» es **trivial**: se exige conservación de consultas y se mide el coste de reificar.
- Reificar toda declaración como nodo viola E1–E3 y borra la diferencia entre entidad y estado epistémico.
## Límites
Es formalización conceptual: **no hay teoremas demostrados**, las definiciones son propuestas a validar en 10.02; la cobertura depende de una sola instalación; los 122 requisitos históricos no están; el conjunto reservado no se ha abierto.
