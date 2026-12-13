# Modelo conceptual de operaciones (INV-01.01.10.01)
Alcance: **qué debe poder expresar** la representación; **no** se implementa motor de ejecución ni v0.1 contiene operaciones (v0.1 es estructural y de solo lectura). Base: [06.07.07](../INV-01.01.06.07.07/Informe.md) (excepción ≠ reversión garantizada), [B15](../INV-00.04.01/Benchmark_representacion_rev2.md) y los defectos históricos de autoridad.
## 1. Elementos
|Elemento|Definición|Observable hoy|
|---|---|---|
|Estado inicial *s₀*|estado del sistema antes de la operación (conocido solo parcialmente: vista del observador)|parcial|
|Intención *i*|lo que un agente se propone; texto o contrato; **no** equivale a lo ejecutado|sí (si se registra)|
|Precondiciones *Pre*|predicados sobre estado, contexto y **autorización** que deben cumplirse|declarables|
|Operación *o*|acción con parámetros sobre el sistema|—|
|Transición *s₀ —o→ s₁*|relación entre estados; puede ser **no determinista** o parcialmente desconocida|solo por captura antes/después|
|Efectos *E*|diferencias **observadas** entre *s₀* y *s₁* (≠ efectos **posibles**, que son inferencias)|solo con ejecución|
|Restricciones *C*|invariantes que la operación debe respetar (SQL, ORM, de negocio)|parcial|
|Excepciones *X*|terminación anómala; **no** determina el estado final|sí|
|Postcondiciones *Post*|predicados que deben cumplirse tras confirmar|declarables|
|Confirmación|estado final aceptado (commit); debe observarse|—|
|Reversión|restitución del estado; **solo si se observa** (savepoints, rollback)|—|
|Compensación|operación posterior que anula efectos sin restaurar el estado|—|
|Incertidumbre|el sistema no sabe si los efectos ocurrieron|sí (estado propio)|
## 2. Estados de una operación (dominio finito)
`propuesta` → `autorizada` → `iniciada` → {`confirmada`, `excepcionada`, `revertida`, `compensada`, `indeterminada`}. Reglas: (1) `excepcionada` **no** implica `revertida`; (2) `revertida` y `confirmada` requieren observación de *s₁*; (3) `indeterminada` es estado de primera clase, no valor nulo; (4) `autorizada` es una **autoridad** distinta del conocimiento de que la operación sea posible.
## 3. Posible frente a ocurrido
|Clase|Naturaleza|
|---|---|
|Efecto **posible**|inferencia desde estructura (alcanzabilidad/dependencia); hipótesis hasta observar|
|Efecto **observado**|medida entre capturas con revisión y ventana|
|Efecto **intencionado**|parte de la intención|
Una respuesta de análisis de impacto debe declarar a qué clase pertenece (B11, B15).
## 4. Qué debe poder expresar la representación
Cuatro **capas** de una operación (intención, ejecución, efecto, resultado) con sus estados epistémicos; precondiciones y postcondiciones como predicados con referencia a entidades; incertidumbre; vínculo con la autorización y la autoridad; referencia a la captura que respalda cada estado. **No** necesita en v0.1 evaluar precondiciones ni calcular efectos.
## 5. Límites
Los antecedentes históricos (rollback acotado de laboratorio, sandbox «no apto para producción», defectos de confianza) condicionan cualquier ejecución futura y **no** se reconcilian aquí.
