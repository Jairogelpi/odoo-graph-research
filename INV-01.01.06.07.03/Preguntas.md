# Preguntas abiertas · INV-01.01.06.07.03

|ID|Pregunta|Para contrastar|
|---|---|---|
|Q39|¿Qué conexiones persistidas quedan fuera del campo por dominio, contexto, archivado o acceso en las relaciones nativas (conteo real por One2many)?|Consulta SQL frente a lectura ORM|
|Q40|¿Se valida en algún otro punto que el inverso de un One2many sea Many2one/Many2oneReference y que su comodelo sea el modelo propio?|Lectura de ir.model reflejo y `check` posteriores|
|Q41|¿Cómo se comporta un One2many `related` con `inverse_name` y con `sudo` forzado?|Caso nativo + 06.07.07|
|Q42|¿Qué ocurre con `NewId` y `check_access`/`_filtered_access` al leer un One2many de registros nuevos?|Lectura de `models` + experimento|
|Q43|¿Cómo se ordena exactamente la colección (`_order` del comodelo, `sequence`, contexto) y es estable entre rutas?|Estático + experimento|
|Q44|¿Qué papel tiene `bypass_search_access` frente a las reglas de registro al leer y al buscar un One2many?|Estático + experimento (sin tocar Q-S15)|
|Q45|¿Cuándo el dominio del One2many impide enlazar y qué error se observa?|Experimento (06.07.05/07)|
|Q46|¿La anulación `M2O.One2many` en el árbol de disparadores deja algún dependiente sin recalcular?|Estático + experimento|
