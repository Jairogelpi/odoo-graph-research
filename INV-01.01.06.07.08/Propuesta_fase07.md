# Propuesta de alcance de la fase 07 original · topología (06.07.08)

## 1. Ya estudiado en la fase 06 (no repetir)

Naturaleza y almacenamiento de Many2one, One2many y Many2many; comandos y su orden; `ondelete` y cascadas; colecciones, dominios y archivado; propagación de `modified`; conexión ORM–PostgreSQL de **cinco** Many2one y cinco Many2many nativos, más un barrido de FK de 2 294 Many2one y 610 ternas Many2many (K104, K105).

## 2. Qué falta para comprender la topología global (acotado)

|ID|Conocimiento adicional|Motivo|Dentro de 07|
|---|---|---|---|
|T1|Grafo **a nivel de modelo**: nodos = modelos, aristas = campos relacionales agregados por par (origen, destino) y mecanismo; métricas básicas (grado, componentes, ciclos de cascada)|Las aristas por campo existen; falta agregarlas|sí|
|T2|Contraste de tres fuentes de la topología: registro en ejecución, metadatos persistidos (`ir.model.fields`) y catálogo de PostgreSQL, **a escala de instalación** (no solo por campo)|El barrido de FK ya cubre una de las tres comparaciones|sí|
|T3|Propiedad del módulo: qué módulo aporta cada campo/arista y dependencias entre módulos|Necesario para atribuir y para el impacto|sí|
|T4|Herencia por delegación (`_inherits`, `delegate`) y su efecto en la topología|Citada en los requisitos, nunca estudiada|sí, acotado|
|T5|`Reference`, `Many2oneReference` y relaciones sin FK (los 8 `action_id`)|Aristas que no aparecen como FK|sí, acotado|

## 3. Fuera de 07 (se difiere a fases posteriores)

Aristas no basadas en campos (vistas, acciones, reglas de registro, automatizaciones, permisos) → 09; PostgreSQL más allá de FK/PK/índices de relaciones → 08; formalización → 10. Ninguna pregunta de seguridad (Q-S15, Q44).

## 4. Condiciones

Primero lectura/extracción sobre la copia del laboratorio, sin repetir experimentos de relaciones. Un experimento solo si la síntesis no puede construirse sin él (contradicción), con protocolo congelado previo. Los límites de generalización de [Contradicciones y límites](Contradicciones_limitaciones.md) se heredan.
