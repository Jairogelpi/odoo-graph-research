# Requisitos candidatos (06.07.06) — no vinculantes

|ID|Requisito candidato|Base|
|---|---|---|
|REQ-REL-21|Distinguir tres canales de eliminación (Python sobre `self`, SQL emitido por el ORM, acciones de FK en PostgreSQL) e indicar qué comprobaciones de negocio se omiten en cada uno.|§4|
|REQ-REL-22|Cada arista Many2one registra su acción de borrado con estado: declarada, esperada, verificada en PostgreSQL o desconocida; abstenerse si solo es declarada.|§2|
|REQ-REL-23|El análisis de impacto calcula la clausura transitiva de cascadas, con control de ciclos, y marca los efectos `set null` y `restrict`.|§4, §6|
|REQ-REL-24|Separar validación durante la operación y validación del estado resultante; registrar sobre qué campos actúan `@constrains` y `_check_company`.|§3|
|REQ-REL-25|Registrar la ruta de propagación (inverso sin dominio o búsqueda) y marcar propagaciones dependientes de dominio.|§5|
|REQ-REL-26|Medir la cobertura del conocimiento por fuente (código, registro, PostgreSQL, SQL, observación) y abstenerse si es insuficiente; el análisis estático no garantiza hallar todas las dependencias.|§7|
