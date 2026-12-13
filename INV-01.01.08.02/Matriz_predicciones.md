# Matriz de predicciones y resultados (08.02)

Generada por `matrices.py` desde `Resultados.json` (análisis congelado). Veredictos: **respaldada / refutada** (F11 exploratoria). Origen de las predicciones: análisis estático de 08.01 (derivadas del código); un piloto previo informó parcialmente (Protocolo §8): no es una evaluación ciega.

|ID|Predicción|Coincide|Dif. esperada|No explicada|No comparable|Veredicto|Causa de la discrepancia|
|---|---|---|---|---|---|---|---|
|F1|tabla, PK y secuencia por modelo concreto; abstractos sin relación|664|0|8|0|**refutada**|cinco modelos `ir.actions.*` tienen PK `id` sin secuencia propia (X15) y tres abstractos tienen una vista homónima (X17)|
|F2|tipo físico base por campo almacenado|7188|0|0|10|**respaldada**|—|
|F3|`required` ⇒ NOT NULL|1099|0|0|0|**respaldada**|—|
|F4|propiedades de todas las FK|2889|0|0|0|**respaldada**|—|
|F5|FK físicas = FK esperadas ∪ X05|2887|2|0|0|**respaldada**|Many2many: el FK de col2 prevalece sobre col1 (corrección de definición antes de congelar)|
|F6|tablas, PK e índice de las ternas Many2many|354|1|3|0|**refutada**|tres ternas Many2many usan la tabla de un modelo (X16)|
|F7|Constraint/Index declarados existen y coinciden|291|0|0|0|**respaldada**|—|
|F8|índices de campo esperados y sin inesperados|762|0|2|0|**refutada**|dos índices con patrón de campo creados fuera de `index=` y de los objetos de tabla (X18, hipótesis)|
|F9|metadatos persistidos con objeto físico|3480|0|2|0|**refutada**|dos filas obsoletas de `ir_model_constraint` del módulo `inv00_lab`|
|F10|nombres y `make_identifier`|293|0|0|0|**respaldada**|—|
|F11|clasificación de objetos físicos|0|0|0|0|**exploratoria**|exploratoria|
|F12|determinismo de dos extracciones|0|0|0|0|**refutada**|diferencia solo en direcciones de memoria de funciones Python (post hoc: iguales tras normalizarlas)|
