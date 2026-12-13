# Modelo conceptual de un campo (06.07.08)

Síntesis de K01–K112. Cada dimensión indica si es **común** a todo campo o **específica** de un tipo/mecanismo, y la clase de evidencia dominante (códigos en [Matriz de evidencias](Matriz_evidencias.md)). No fija ontología ni formato de representación.

|#|Dimensión|Qué debe poder decir|Alcance|Evidencia dominante|Fuentes|
|---|---|---|---|---|---|
|D1|Identidad|modelo + nombre técnico; clase Python, nombre del modelo y clase de registro son tres identidades distintas|común|DC, CE|K01, K06|
|D2|Tipo|clase del descriptor y atributos propios del tipo|común|DC|K07|
|D3|Declaración y procedencia|qué módulo declaró qué argumento; argumento omitido, valor de clase y propiedad derivada son procedencias distintas|común|DC, CE|K08, K09|
|D4|Composición efectiva|reutilización directa, compuesto compartido o campo propio del registro; una sola clave puede sobrescribirse|común|DC, RL|K09, K10, K11|
|D5|Almacenamiento|columna / ninguno / tabla relacional; `NOT NULL` y FK reales se leen de PostgreSQL, no del `required` declarado|común (forma varía)|DC, CE, RF|K71, K76, K80, K104, K105|
|D6|Representación del valor|vacío distinto por capa (`None`, `NULL`, recordset vacío, `False`); nombre visible en sudo|común|DC|K64, K73, K77|
|D7|Cálculo|existe `compute`; pendientes (`tocompute`), lote, `precompute`, copia almacenada que puede quedar obsoleta|específica (campos calculados y `related`)|DC, RL|K12–K15, K23, K63, K67, K68|
|D8|Búsqueda|`search`/`compute_sql` declarados o sintetizados; la equivalencia con el cálculo no la garantiza el ORM|específica (no almacenados)|DC, RL|K35–K50, K65, K69|
|D9|Escritura inversa|`inverse` declarado o sintetizado; condiciona `readonly` y puede tener varios destinos|específica|DC, RL|K26–K34, K55|
|D10|Dependencias|explícitas, generadas por prefijo (`related`), disparadores (`modified`) y ruta de propagación|común|DC, RL|K58, K60, K61, K66, K103, K110|
|D11|Restricciones|`required`, `ondelete`, FK, `@constrains`, `_check_company`; momento y cobertura de cada una|común|DC, RF, RL, RE|K98, K102, K104, K111|
|D12|Permisos|`groups` del campo, `compute_sudo`, reglas del registro; separables por eslabón|común|DC (sin contraste)|K62, K28|
|D13|Contexto|claves de contexto de las que depende el valor; la caché no se separa si falta `depends_context`|común|DC, RL|K44, K48|
|D14|Caché|estado del valor en la transacción; invalidaciones por ruta|común|DC, RL|K14, K48, K66, K110|
|D15|Persistencia y transacción|valor visible en la propia conexión tras `flush`, invisible a otra hasta `commit`, restaurado por rollback|común|RL|K15, K24, K112|
|D16|Evidencia y condiciones de validez|clase de evidencia, instalación/caso, límites, hipótesis y refutaciones asociadas|metadato|—|este modelo|

**Específicas de tipo (no repetir en el modelo común):** `related` (cadena de eslabones, atributos copiados del destino: K53–K64); campo calculado no almacenado con búsqueda (K35–K51); relacionales (ver [Modelo de relación](Modelo_relacion.md)); `Reference`/`Many2oneReference` (no `_Relational`, sin FK: K72, solo estático).

**Regla de uso.** Una propiedad se registra con su clase de evidencia y su condición; un valor experimental local no pasa a garantía universal.
