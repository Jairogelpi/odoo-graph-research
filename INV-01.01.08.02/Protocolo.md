# Protocolo · INV-01.01.08.02 · Extracción y reconciliación física de PostgreSQL (Revisión 1, congelada)

Autoriza: aceptación de INV-01.01.08.01 y cierre de la fase 07. Reutiliza la infraestructura de [07.01](../INV-01.01.07.01/Protocolo.md). **No se repiten** investigaciones sobre campos, relaciones ni comandos. Sin Q-S15 ni Q44. Sin identidades no autorizadas.

## 1. Identidad, propiedades y estado (precisión conceptual provisional)
La identidad definitiva y la evolución (renombrados, sustituciones) se reservan a la fase 10. Aquí, solo para **representar sin confundir**, cada objeto físico se normaliza en capas separadas:
|Concepto|Contenido|
|---|---|
|Identidad local|instalación, esquema, tabla y nombre del objeto|
|Definición estructural|columnas de origen y destino, tipo, expresión|
|Comportamiento|`ON DELETE`, `ON UPDATE`, tipo de coincidencia|
|Estado|validada, diferible, diferida, existente|
|Identificador interno|OID (solo clave de unión dentro de una extracción; **excluido** del inventario normalizado)|
|Huella de contenido|SHA-256 de la definición normalizada|
Un cambio de comportamiento o de estado **no** crea otra identidad. Para una FK, la clave de reconciliación F5 es la tupla (tabla, columna, tabla destino, acción de borrado) por construcción del contraste, no por ser su identidad.

## 2. Fuentes (independientes)
- **A · registro efectivo** (`extraer_registro.py`): lo que Odoo espera (tablas, tipos de columna, `required`, `index`, objetos de tabla con definición y nombre, ternas Many2many). No consulta el catálogo físico.
- **B · metadatos persistidos** (`extraer_metadatos.py`, rol `lector`): `ir_model`, `ir_model_fields`, `ir_model_constraint`, `ir_model_relation`, `ir_model_inherit`, módulos. No lee `ir_model_data`, usuarios ni valores.
- **C · catálogo físico** (`extraer_fisico.py`): solo `psycopg2` con el rol `lector`; no importa Odoo ni lee `ir_*`. Esquemas, relaciones, columnas (tipo, `NOT NULL`, expresión por defecto estructural), restricciones de todos los tipos (columnas completas, destino, acciones, coincidencia, diferible, validada, definición, comentario), índices, secuencias (parámetros y propietario; **sin** valor actual), vistas (solo hash de la definición), extensiones, columnas eliminadas (recuento).
**No se extraen** filas de negocio, credenciales ni valores. Alcance efectivo de lectura verificado por `extraer_fisico.py` (rol sin superusuario ni `CREATE` en `public`, transacciones de solo lectura, sonda de escritura que debe fallar).

## 3. Laboratorio
Copia lógica desechable (sin red, tmpfs) de la instalación, restaurada dos veces en dos laboratorios distintos; cliente con sistema de archivos de solo lectura y sin red; módulos de la base idénticos antes y después; fuentes de Odoo verificadas contra los hashes de [08.01](../INV-01.01.08.01/Fuentes.sha256). **Versiones registradas** en `Ejecucion.log` y en las capturas: Docker, imagen de PostgreSQL y de cliente (hash), PostgreSQL, Python, psycopg2, Odoo. Orden: `python laboratorio.py Extraccion_1`, `python laboratorio.py Extraccion_2`, `python analizar.py Extraccion_1 Extraccion_2`.

## 4. Clasificación de cada correspondencia
Coincidencia · diferencia esperada y explicada (por una excepción catalogada antes del análisis) · discrepancia no explicada · elemento no comparable (sin expectativa automática) · elemento no observado (no se extrajo lo necesario). Las correspondencias múltiples (modelos↔tabla, terna↔campos) se conservan en el análisis; los objetos físicos sin equivalente ORM **no se descartan**: se clasifican y se cuentan.

## 5. Predicciones F1–F12 (origen: análisis estático de 08.01; criterios de refutación)
|ID|Predicción derivada del código|Se refuta si|
|---|---|---|
|F1|Cada modelo concreto `_auto` tiene tabla ordinaria con PK `id` y secuencia propietaria; ningún modelo abstracto tiene relación física propia|falta alguna, o hay una sin secuencia, o un abstracto con relación|
|F2|Para cada campo almacenado con `column_type`, el tipo físico base coincide con la tabla de tipos (M03/M04)|discrepancia (los tamaños de `varchar` solo se informan)|
|F3|`required` almacenado ⇒ `NOT NULL` (todos los tipos)|alguna divergencia|
|F4|Toda FK: una columna, `ON UPDATE NO ACTION`, coincidencia simple, no diferible, validada; sin duplicados por (tabla, columna)|alguna excepción|
|F5|FK físicas = FK esperadas (Many2one con ambas tablas `_auto` y destino ≠ `ir_actions`; Many2many: col1 `cascade`, col2 con su `ondelete`, prevaleciendo col2 sobre col1) ∪ las de tablas de modelos `_auto=False` (X05)|FK inexplicadas, o esperadas ausentes|
|F6|Las ternas Many2many tienen tabla salvo exactamente la de X02; PK permutación de las columnas y un único índice adicional con las columnas invertidas|otra ausente, o PK/índices distintos|
|F7|Cada `Constraint`/`Index`/`UniqueIndex` declarado existe (≥ 99 %) y su definición coincide con su comentario o definición (≥ 99 % de los existentes); índices sin comentario son X09|< 99 % en cualquiera|
|F8|Cada índice de campo esperado existe como `<tabla>__<col>_index`; no hay otros con ese patrón que no sean objetos de tabla declarados|ausente o inesperado|
|F9|Cada fila de `ir_model_constraint` y `ir_model_relation` tiene objeto físico|ausencias|
|F10|El nombre de cada objeto declarado coincide con `make_identifier("<tabla>_<nombre>")` y los nombres largos existen físicamente|diferencia|
|F11|Clasificación de todas las relaciones, vistas y secuencias físicas; **exploratoria**, sin refutación|—|
|F12|Dos extracciones independientes son idénticas tras normalizar (sin OID)|diferencia|

## 6. Excepciones X01–X14 (08.01) y su contraste
Para cada una se mide su presencia/cantidad (Resultados.excepciones); no cuentan como predicciones salvo cuando una F las usa como explicación (X02, X05, X09).

## 7. Modificaciones respecto a la propuesta de 08.01 (`Protocolo_extraccion_propuesto.md`, conservada)
1. F4/F5: la FK ya no se define con «todas sus propiedades» como identidad; se separan identidad, estructura, comportamiento y estado (§1).
2. Las FK de campos delegados almacenados (2) **no** son excepción: la regla de Many2one se aplica a todo campo almacenado (los 4 casos de 07.01 se reparten así: 2 por regla general y 2 por X05).
3. F5 incorpora la regla de que, en una tabla Many2many compartida por dos campos inversos, el FK de la columna2 (`force=True`) prevalece sobre el de la columna1.
4. F8 excluye de «inesperados» los objetos de tabla declarados.
5. F9: el nombre de una FK reflejada se busca en cualquier tabla del esquema (las FK de tablas relacionales se reflejan con el modelo de origen).
6. Se añaden clases «no observado» y la separación de OID.

## 8. Pilotos y conocimiento previo (**no es una evaluación ciega**)
Un piloto previo (`Pilotos/piloto1`, no es evidencia) permitió corregir errores de definición (puntos 3–5) y reveló hechos que **contradicen F1 y F6 tal como están redactadas**: cinco modelos `ir.actions.*` con PK `id` sin secuencia propia (X15), tres ternas Many2many cuya tabla es la de un modelo (X16), tres modelos abstractos con una vista homónima (X17), dos índices con patrón de campo fuera de `index=` (X18, hipótesis) y dos filas de `ir_model_constraint` sin objeto físico. **Las predicciones se conservan sin cambios** y se espera que F1, F6, F8 y F9 salgan refutadas; X15–X18 solo se anotan como explicación post-piloto en el campo `explicacion_post_piloto`, sin cambiar clase ni veredicto.

## 9. Archivos congelados y límites
`Protocolo.md`, `extraer_registro.py`, `extraer_metadatos.py`, `extraer_fisico.py`, `analizar.py`, `laboratorio.py` (`Congelado.sha256`). Cambios posteriores → revisión nueva conservando esta. Límites: una instalación, una versión de PostgreSQL y de Odoo; la reproducibilidad no es generalización; no se evalúan rendimiento, estadísticas ni permisos de aplicación.
