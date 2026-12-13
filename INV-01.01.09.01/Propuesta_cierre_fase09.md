# Propuesta de cierre de la fase 09 (09.01) — para aprobación
**Estado:** estudio documental completado sin nuevas extracciones. Se propone **cerrar la fase 09** con estos resultados y pasar a la fase 10, manteniendo abiertas las brechas listadas.

## 1. Qué se concluye
- Existe un conjunto estructural **reutilizable** de tres observadores (registro, metadatos, catálogo) con reproducibilidad demostrada en una instalación ([Componentes](Componentes_reutilizables.md)).
- La **matriz de observabilidad** (35 propiedades) separa lo observable directamente, lo combinado, lo deducible del código, lo que exige ejecución y lo no cubierto.
- Hay un **contrato conceptual** de observación y una **arquitectura** con alcance v0.1 propuesto.
- La cobertura por modalidad de instalación es **hipótesis** salvo la local.

## 2. Brechas que se mantienen abiertas (no se investigan ahora)
Análisis estático automatizado (AST) y XML (OB32); interfaces externas (M-11); permisos/multicompañía (OB31); modalidades alojadas; segunda instalación para validación; X15–X18; revisión del código y contrato de los observadores dinámicos `odoograph_*` (M-07).

## 3. Entrada para la fase 10 (problemas observados → representaciones a comparar; sin decisión)
|Problema identificado|Evidencia|Técnica candidata a evaluar|
|---|---|---|
|Entidades con varias relaciones entre sí y relaciones de distinto tipo|07.01 (2 658 pares, 3 958 relaciones)|multigrafo dirigido, grafo de propiedades|
|Dependencias de varios elementos a la vez (`depends`, M2M con tabla propia, restricciones compuestas)|06.07, 08.02|hipergrafo (o reificación)|
|Observaciones contradictorias de distintas fuentes que deben conservarse|08.02 (F9, X15–X18)|modelo de procedencia + reconciliación como datos|
|Reglas de reconciliación que hoy están en código|`analizar.py`|Datalog o reglas declarativas|
|Evolución entre revisiones|M-08, Cobertura_evolucion|representación temporal|
|Operaciones con efecto condicionado (excepción ≠ reversión)|06.07.07|máquina de estados / sistema de efectos|
|Contratos y operaciones válidas|06.07, 08.01|sistema de tipos|
|Capacidades derivadas a partir de observaciones|—|representación intermedia (IR)|
Ninguna se elige; se evaluarán con los problemas, no por preferencia.

## 4. Condiciones para pasar a la fase 10
Aprobación explícita; la validación independiente (§Protocolo) puede ser **posterior** a la formalización; las obligaciones pendientes (copia cifrada de recuperación, comprobación del aislamiento) siguen a cargo del titular.
