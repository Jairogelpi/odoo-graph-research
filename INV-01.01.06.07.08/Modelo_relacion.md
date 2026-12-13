# Modelo conceptual de una relación (06.07.08)

Una relación no es un objeto único: es un `Field` relacional (`_Relational`) cuyo significado depende del mecanismo (K70). No se reduce a una arista genérica porque cada mecanismo aporta conexiones, almacenamiento, borrado y propagación distintos.

## 1. Cinco estados de una relación

|Estado|Pregunta que responde|Fuente típica|
|---|---|---|
|Declarada|¿qué dice el código/módulo?|código, metadatos|
|Efectiva|¿qué configuración resultó tras la composición de módulos?|registro en ejecución|
|Persistida|¿qué existe físicamente (columna, FK, tabla, filas)?|PostgreSQL|
|Observada|¿qué devuelve el ORM en un contexto y momento concretos (colección)?|lectura por ORM|
|Autorizada|¿qué puede ver o cambiar una identidad concreta?|permisos (**no evaluado experimentalmente**)|

Persistida ⊇ observada en el caso ordinario (K81); la diferencia la producen dominio, archivado, permisos e inaccesibles (K108, K90).

## 2. Dimensiones

|#|Dimensión|Many2one|One2many|Many2many|Fuentes|
|---|---|---|---|---|---|
|R1|Identidad del campo|campo|campo (+ inverso)|campo; terna `(relation, column1, column2)`|K70, K86|
|R2|Modelo de origen y destino fijo/dinámico|fijo|fijo|fijo (`Reference` y `Many2oneReference` son aparte)|K70, K72|
|R3|Cardinalidad y dirección|n→1|1→n por el inverso|n↔n|K71|
|R4|Almacenamiento físico|columna `int4` + FK|ninguno propio|tabla de relación|K71, K80, K86|
|R5|Conexiones entre registros|valor de la columna|filas del comodelo con `inverse = id`|filas de la tabla (una vez por par)|K80, K86, K105|
|R6|Inversos y hermanos|inversos One2many|inverso Many2one obligatorio|inverso cruzado o hermanos que comparten terna|K74, K82, K87, K91|
|R7|Dominios|dominio del campo en búsqueda y enlace|dominio comprobado al crear/vincular (rama real)|dominio en lectura; no comparado en archivados|K83, K89, K90, K108|
|R8|Contexto|—|contexto del campo|`active_test=False` en lectura|K89|
|R9|Colecciones calculadas|—|calculado/`related`: otra clase de almacenamiento|derivadas (`invoice_ids` ← `invoice_lines`)|K80, K91|
|R10|Registros nuevos|—|rama almacenada-nueva distinta|estado `new_relation`|K83, K90|
|R11|Política de eliminación|`ondelete` + FK|`UNLINK` borra o suelta según el `ondelete` del inverso|FK `cascade`/`restrict` en la tabla|K75, K84, K88, K98|
|R12|Integridad|FK, `NOT NULL`|inversa vía FK del hijo|FK + PK de la tabla|K76, K99, K104, K105|
|R13|Autorización|`bypass_search_access`, reglas|acceso al comodelo; protección|destinos ilegibles se conservan|K62, K90|
|R14|Propagación|inverso o búsqueda; sudo y `active_test=False`|ídem|ídem|K103, K110|
|R15|Dependencias físicas adicionales|SQL directo, tablas `x_`|—|tablas compartidas por otro módulo|K91, REQ-REL-13|

## 3. Lo que no se reduce a una arista

- Dos campos pueden compartir **una** tabla (identidad lógica ≠ física): la PK pertenece a la tabla y orienta según el campo que la creó (K105).
- La colección observada puede omitir conexiones persistidas (archivados, dominio): K108.
- El borrado ocurre por tres canales: Python sobre `self`, SQL del ORM y acciones de FK en PostgreSQL; la cascada física no ejecuta métodos del hijo (K100, K109).
- Un efecto derivado (recálculo) puede producirse sin que el registro afectado reciba una llamada (K110).
