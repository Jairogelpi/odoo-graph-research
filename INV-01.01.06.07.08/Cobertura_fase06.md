# Cobertura de la fase 06 (06.07.08)

Fase 06 = campos y sus mecanismos. Se indica qué se estudió y con qué clase de evidencia dominante (códigos en [Matriz de evidencias](Matriz_evidencias.md)). «Sin cubrir» no significa irrelevante.

|Bloque|Tema|Afirmaciones|Clase dominante|Sin cubrir|
|---|---|---|---|---|
|06.01–06.04.01|descriptores, argumentos, composición, reutilización|K07–K11|DC; K11 CE|preparación incremental del registro|
|06.05 (EXP-5302 y atribución)|cálculo, pendientes, lote, flush, transacción|K12–K15, K21–K24|DC, RL|otros modelos y cálculos|
|06.05.04|funciones inversas, ciclo, anticipos|K25–K34|DC, RL (K31–K34)|otras inversas; permisos|
|06.05.05|búsqueda personalizada, equivalencia|K35–K51|DC, RL (K45–K51)|búsqueda en campos relacionales y agregaciones|
|06.05.05.04|revisión y línea de seguridad|K52|DE (confidencial)|Q-S15 abierta|
|06.06|`related`|K53–K69|DC, RL (K65–K69)|permisos por eslabón; `related` multimodelo|
|06.07.01–06.07.06|naturaleza, Many2one, One2many, Many2many, comandos, integridad|K70–K103|DC|`_inherits`, `delegate`, `Reference`, `company_dependent`, cadenas con varios módulos|
|06.07.07|validación experimental integrada|K104–K112|RL, RF, CE|web/RPC, identidades no autorizadas, contabilidad, Many2many `restrict`|

**Distribución de las 112 afirmaciones:** 71 deducidas del código, 26 resultados experimentales locales, 6 configuraciones efectivas, 2 restricciones físicas, 4 declaraciones, 1 refutación, 1 hipótesis, 1 desconocida (ver la matriz).

**Preguntas:** Q23–Q75 siguen abiertas. Con respuesta experimental local parcial: Q30–Q32, Q33, Q35, Q37, Q39, Q45, Q47, Q48, Q51, Q56, Q59, Q62, Q64–Q66, Q68. No evaluadas: las listadas en la [Cobertura 06.07.07](../INV-01.01.06.07.07/Cobertura_preguntas.md). Q-S15 y Q44: no investigadas.
