# ADR-0001 · Arquitectura de Odoo Graph Core v0.1
Estado: **propuesta aceptada para especificar** (INV-01.01.10.05). No autoriza implementar. Fecha: 13 de diciembre de 2026.
## Contexto
Fase 10 formalizó el problema (10.01), lo axiomatizó (10.02), construyó tres implementaciones de relaciones sobre una capa común (10.03: A1 relacional, A2 multigrafo, A4 hipergrafo), las corrigió (10.03.01) y las evaluó en público (10.04 A) y en una evaluación complementaria **no ciega ni independiente** (10.04 B). Ver [síntesis](Sintesis_cientifica_fase10.md).
## Hechos que condicionan la decisión
1. Las tres candidatas comparten identidad, observaciones, conocimiento (Belnap), cobertura, reconciliación y consultas; solo difiere cómo almacenan y navegan las relaciones. Superan lo mismo y fallan en lo mismo: **el conjunto de evaluación no discrimina** entre ellas.
2. Diferencias medidas: memoria residente al 100 % 541 MB (A1) frente a 562 MB (A2, A4); serialización 82,2 / 84,3 / 84,4 MB. Son pequeñas; los tiempos están afectados por deriva y **no** se usan.
3. Los defectos reales hallados en 10.03 estaban en la capa común (identidad entre instalaciones, polaridad, cobertura sin alcance, reconciliación por nombre, derivaciones sin regla), no en la elección de representación.
4. Lo que faltó en toda evaluación fue de **contrato**: recorridos con longitud/conteo, puntos fijos, emparejamiento de renombrados, borrado y renombrado incremental, y semánticas de ejecución, autorización y composición de vistas (esto último excluido por diseño de v0.1).
5. A1 exigía una firma de roles única por tipo de relación (`EsquemaIncompatible`); A2 necesitó reificar relaciones de aridad ≠ 2 o con roles repetidos; A4 no aportó capacidades que la relación n-aria con roles no cubra.
## Decisión
**Arquitectura híbrida con una sola fuente de verdad:**
- **Almacén canónico relacional (PostgreSQL)** con registro **append-only** de capturas y observaciones inmutables, instancias de relación n-arias con roles y participantes en tabla genérica (sin firma de roles por tipo), justificaciones, evidencias, revisiones, contextos, correspondencias y derivaciones con regla y premisas.
- **Proyecciones reconstruibles** (multigrafo dirigido y tipado en memoria, con nodos de instancia para n-arias; índices por propiedad/valor), derivadas del almacén por función pura y verificables por huella. **Nunca son fuente de verdad.**
- **Motor de consultas estructuradas** que devuelve siempre uno de ocho estados explícitos.
## Por qué esta combinación (y no otra)
|Decisión|Razón basada en resultados|
|---|---|
|Relacional canónico|Persistencia, restricciones y transacciones; la capa común ya era un registro de observaciones; menor memoria observada (diferencia pequeña); evita la reificación como verdad|
|Tabla genérica de participantes en lugar de tablas por tipo|Elimina la limitación de A1; admite roles repetidos y aridad variable (defectos de roles repetidos y navegación n-aria en 10.03)|
|Multigrafo solo como proyección|La navegación y la alcanzabilidad se resolvieron con él sin pérdida (T-REI: la reificación con instancia y roles es inyectiva); como verdad sería redundante|
|Hipergrafo no como componente aparte|Las relaciones n-arias ya viven en el almacén; A4 no aportó capacidad nueva|
|Identidad siempre cualificada por instalación|Defecto real corregido en v4; independencia del orden de capturas probada|
|Respaldo de Belnap y abstención explícita|T-ACU/T-MON demostradas; evita inferencias por ausencia no justificada (T-NAF)|
## Lo que NO se afirma
- No se afirma superioridad experimental de esta combinación ni de ninguna candidata; **no se ha evaluado específicamente**. Es una decisión de ingeniería respaldada por equivalencia observada y por coste de mantenimiento.
- No se afirma validación integral de Odoo ni independencia de la evaluación complementaria.
- Las mediciones de tiempo no justifican nada sobre producción.
## Consecuencias
- Hay que especificar y probar la proyección ↔ almacén (reconstrucción y huella) antes de depender de ella.
- Capacidades futuras (conteo de recorridos, puntos fijos, reconciliación de renombrados, borrado incremental) quedan como extensiones sobre el mismo modelo, no como cambio de arquitectura.
- Si una prueba posterior mostrara que un tipo de consulta exige tablas o motor distinto, se abrirá un ADR nuevo, no se modificará éste.
## Alternativas descartadas
Base de datos de grafos como verdad (coste y dependencia sin necesidad demostrada); hipergrafo como almacén (sin ventaja medida); tablas por tipo de relación (A1 rígido); modelo documental sin esquema (pierde invariantes); motor de reglas completo (fuera de v0.1).
