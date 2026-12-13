# Protocolo de extracción propuesto · INV-01.01.08.02 (NO ejecutado)

Propuesta para la siguiente investigación. **Nada de esto se ha ejecutado ni congelado**; se congelará (con hashes) antes de ejecutar, como en 07.01.

## 1. Alcance y seguridad
Solo lectura del **catálogo** (no se leen filas de negocio, ni valores, ni definiciones de vistas — solo su hash). Misma infraestructura efímera de 07.01 (copia desechable, sin red, rol `lector` con `default_transaction_read_only`). Dos extracciones en dos laboratorios (determinismo). Sin Q-S15 ni Q44; sin identidades no autorizadas.

## 2. Independencia de observaciones
- `extraer_fisico.py` usa **solo** `psycopg2` con el rol `lector`; no importa Odoo ni lee `ir_*`.
- `extraer_registro.py` carga el registro y emite lo esperado por campo/modelo (tabla, columna, tipo, `required`, `index`, `_table_objects` con su definición, ternas Many2many) sin consultar el catálogo físico.
- `extraer_metadatos.py` (`lector`) lee `ir_model_constraint`, `ir_model_relation`, `ir_model_inherit`, `ir_model_fields` (columnas relevantes).
- La reconciliación es **fuera de línea** (`conciliar.py`) sobre los tres archivos.

## 3. Extracción física (por esquema `public`)
`pg_class` (relkind, relpersistence, comentario), `pg_attribute` (nombre, `format_type`, `attnotnull`, `atthasdef`, `attgenerated`, `attidentity`, comentario; sin `attnum` como identidad), `pg_constraint` (tipo, columnas **completas**, tabla destino y columnas, `confdeltype`, `confupdtype`, `confmatchtype`, `condeferrable`, `condeferred`, `convalidated`, `pg_get_constraintdef`, comentario), `pg_index` (`indexdef`, `indisunique`, `indisprimary`, `indisvalid`, predicado, comentario), secuencias (`pg_sequence` y tabla/columna propietaria), vistas (`relkind` v/m, hash de la definición), extensiones. OID solo como clave interna de unión.

## 4. Clases de resultado de la reconciliación
|Clase|Significado|
|---|---|
|Correspondencia|objeto esperado y encontrado con identidad y atributos coincidentes|
|Diferencia esperada|discrepancia explicada por una excepción catalogada (X01–X14)|
|Discrepancia sin explicar|ninguna excepción la explica; se investiga|
|No comparable|sin contraparte posible (secuencias de `ir.sequence`, vistas, datos)|

## 5. Predicciones y criterios de refutación (a congelar)
|ID|Predicción|Se refuta si|
|---|---|---|
|F1|Cada uno de los 514 modelos concretos con `_auto` tiene tabla ordinaria (o es `_auto=False` explicado) con PK `id` y secuencia propietaria|falta alguna sin excepción|
|F2|Para cada campo almacenado con `column_type`, el tipo físico coincide con la tabla M03/M04|discrepancia sin excepción|
|F3|`required` almacenado ⇒ `attnotnull` (0 divergencias en todos los tipos)|alguna divergencia|
|F4|Toda FK física tiene `confupdtype='a'`, `confmatchtype='s'`, no diferible y validada; ninguna es multicolumna|alguna excepción|
|F5|Las FK físicas = FK esperadas por el código (M06, M08) ∪ las 4 explicadas por X05; ninguna otra|FK inexplicadas|
|F6|Las 358 ternas Many2many tienen tabla salvo exactamente la de X02; PK e índices según M08|otra ausente o PK distinta|
|F7|Cada `Constraint`/`Index` declarado existe con su nombre y su definición coincide con el comentario (≥ 99 %)|< 99 % (cuantificar X08)|
|F8|Cada índice de campo (`index` verdadero) existe como `<tabla>__<col>_index`; no existen otros con ese patrón|diferencia|
|F9|Cada fila de `ir_model_constraint` y `ir_model_relation` tiene objeto físico|ausencias|
|F10|Los nombres > 63 caracteres coinciden con `make_identifier`|diferencia|
|F11|Toda tabla de `public` es de un modelo, relación Many2many, o clase «no comparable» catalogada; las restantes se cuentan (exploratorio)|—|
|F12|Dos extracciones idénticas|diferencia|

## 6. Análisis y límites
Comparar con clave completa (esquema, objeto, definición normalizada). Una instalación (176 módulos); PostgreSQL de la copia; no se evalúan rendimiento, estadísticas ni permisos. Q-S15 y Q44 excluidas.
