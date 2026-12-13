# Propuesta acotada para la fase 09 original · Observación y extracción (NO iniciada)

Objetivo: determinar **qué conocimiento puede obtenerse automáticamente, por qué mecanismos y con qué límites**, usando las extracciones de 07.01 y 08.02 como referencia. No implementa Odoo Graph Core.

|ID|Pregunta|Método acotado|
|---|---|---|
|E1|¿Qué canales de extracción existen y qué ve cada uno? (proceso del registro, RPC/ORM, SQL de solo lectura, código y manifiestos sin ejecutar Odoo)|inventario de canales y de privilegios mínimos de cada uno; sin acceso con identidades no autorizadas|
|E2|¿Qué fracción de la referencia (registro + metadatos + catálogo) reproduce cada canal por separado?|comparar con las extracciones ya obtenidas; una extracción por canal en copia desechable|
|E3|¿Qué se pierde sin cargar el registro (solo SQL + metadatos)? Predicción: no se pueden obtener `_modules`, `column_type`, objetos de tabla ni `index` con certeza|contrastar E2 con 07.01 y 08.02|
|E4|¿Qué normalización necesita una captura para ser reproducible (OID, direcciones de memoria, orden)?|las ya identificadas|
|E5|¿Qué observación dinámica (hooks, trazas de agentes) aporta lo que la estructural no? Se apoya en trabajos previos de observación (Rebind/OBS)|solo alcance y contrato; sin nuevos experimentos de seguridad|
Fuera de 09: formalización (fase 10), aristas no basadas en campos salvo lo que E1 identifique, Q-S15, Q44. Condición: aprobación explícita.
