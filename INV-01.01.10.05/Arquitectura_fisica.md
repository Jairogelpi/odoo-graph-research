# Arquitectura física propuesta y stack tecnológico (v0.1)
|Decisión|Elección v0.1|Justificación|Coste / riesgo|Cuándo revisar|
|---|---|---|---|---|
|Almacén canónico|**PostgreSQL** (versión soportada del laboratorio o superior)|Transacciones, restricciones, índices, `JSONB`, permisos para `append-only`; mismo motor que las fuentes que se observan (reduce herramientas); persistencia y reconstrucción|Volumen de producción no medido (H5)|Si una instalación real supera la capacidad medida bajo condiciones controladas|
|Adquisición e integración|**Python** (versión estable soportada)|Ya usado en toda la investigación; ecosistema PostgreSQL y Odoo (XML-RPC/ORM); pruebas existentes reutilizables|Rendimiento de construcción en Python puro|Si el perfil controlado identifica un cuello de botella computacional|
|Proyección de navegación|**Estructuras en memoria** (diccionarios/listas de adyacencia) derivadas del almacén|Probadas en 10.03/10.04 (A2); memoria al 100 % ≈ 0,5 GB con 6,3·10⁵ observaciones; reconstruibles|Memoria por instalación; reconstrucción en arranque|Si la memoria o el arranque exceden presupuesto medido|
|Serialización|JSON canónico UTF-8; huella SHA-256|Determinista, auditable|Tamaño (≈ 82–84 MB al 100 %)|Si el tamaño limita|
|Evidencia|Ficheros inmutables + huellas en BD (o almacén de objetos si la evidencia lo exige)|Evita BLOB en BD; verificación independiente|Custodia y copias (obligación pendiente del titular)|—|
|Rust|**No en v0.1**|Solo si un perfil controlado identifica una necesidad computacional concreta (p. ej. conteo de recorridos a gran escala)|Complejidad de dos lenguajes|Tras mediciones controladas|
|Motores adicionales (BD de grafos, índice de búsqueda, cola de mensajes)|**No**|Sin necesidad demostrada; cada uno añade operación, coste y superficie de ataque|—|Con un requisito medido que PostgreSQL + memoria no cubra|
## Decisiones iniciales frente a optimizaciones posteriores
**Iniciales (v0.1):** PostgreSQL + Python + proyección en memoria + JSON canónico. **Posteriores (condicionadas a medición controlada):** índices o vistas materializadas para consultas frecuentes; proyección persistente; extensión en Rust para el conteo/longitud de recorridos; particionado por instalación; consultas recursivas SQL como alternativa a la proyección para alcanzabilidad.
## Aislamiento y seguridad
Una base y un rol de escritura únicos para el Observation Engine; roles de solo lectura para consulta; `REVOKE UPDATE, DELETE` sobre tablas de observación y evidencia; datos de instalaciones separados por `inst` y, si hay material sensible, por esquema. El aislamiento efectivo comprobado con una identidad no autorizada **sigue pendiente del titular** y no se declara cumplido.
