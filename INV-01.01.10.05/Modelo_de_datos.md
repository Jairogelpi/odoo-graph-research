# Modelo de datos y contrato de datos de Core v0.1
Esquema lógico en PostgreSQL (propuesta; no implementado). Convenciones: `*_id` bigint generado; `hash` = SHA-256 hex del registro canónico; `schema_version` en cada fila; las tablas marcadas **AO** son *append-only* (sin `UPDATE` ni `DELETE` para ningún rol de aplicación).
```sql
CREATE TABLE instalacion   (inst text PRIMARY KEY CHECK (inst !~ E'\\x1f'), descripcion text, schema_version int NOT NULL);
CREATE TABLE revision      (inst text REFERENCES instalacion, rev text, creada timestamptz, PRIMARY KEY (inst, rev));
CREATE TABLE contexto      (contexto_id bigint PRIMARY KEY, inst text, parametros jsonb NOT NULL);           -- compañía, idioma, usuario…
CREATE TABLE evidencia     (evidencia_id bigint PRIMARY KEY, sha256 char(64) UNIQUE NOT NULL, ubicacion text, bytes bigint);     -- AO
CREATE TABLE captura       (captura_id bigint PRIMARY KEY, inst text REFERENCES instalacion, rev text, orden int NOT NULL,
                            evidencia_id bigint REFERENCES evidencia, herramienta jsonb, contexto_id bigint REFERENCES contexto,
                            ventana tstzrange, estatus text CHECK (estatus IN ('observacion','hipotesis')), cobertura jsonb NOT NULL,
                            UNIQUE (inst, orden), FOREIGN KEY (inst, rev) REFERENCES revision);                                  -- AO
CREATE TABLE entidad       (inst text, tipo text, clave text, PRIMARY KEY (inst, tipo, clave));              -- identidad: nada más (D3)
CREATE TABLE observacion   (obs_id bigint PRIMARY KEY, captura_id bigint REFERENCES captura,
                            clase char(1) CHECK (clase IN ('E','P','N','R')), hash char(64) NOT NULL, localizador text,
                            UNIQUE (captura_id, hash));                                                                             -- AO; dedupe (I-OBS-2)
CREATE TABLE obs_propiedad (obs_id bigint PRIMARY KEY REFERENCES observacion, inst text, tipo text, clave text,
                            propiedad text NOT NULL, valor jsonb NOT NULL, polaridad char(1) CHECK (polaridad IN ('+','-')),
                            FOREIGN KEY (inst, tipo, clave) REFERENCES entidad);                                                   -- AO (clase P/N)
CREATE TABLE obs_existencia(obs_id bigint PRIMARY KEY REFERENCES observacion, inst text, tipo text, clave text,
                            FOREIGN KEY (inst, tipo, clave) REFERENCES entidad);                                                   -- AO (clase E)
CREATE TABLE tipo_relacion (tipo_rel text PRIMARY KEY, roles jsonb NOT NULL, schema_version int NOT NULL);  -- roles: [{rol,min,max}]
CREATE TABLE relacion      (rel_id char(64) PRIMARY KEY, tipo_rel text REFERENCES tipo_relacion, atributos jsonb NOT NULL);     -- ι(rel) = hash (D21)
CREATE TABLE participante  (rel_id char(64) REFERENCES relacion, posicion int, rol text NOT NULL,
                            inst text, tipo text, clave text, PRIMARY KEY (rel_id, posicion),
                            FOREIGN KEY (inst, tipo, clave) REFERENCES entidad);                                                    -- tabla genérica: sin firma por tipo
CREATE TABLE obs_relacion  (obs_id bigint PRIMARY KEY REFERENCES observacion, rel_id char(64) REFERENCES relacion);              -- AO (clase R)
CREATE TABLE justificacion (just_id bigint PRIMARY KEY, naturaleza text CHECK (naturaleza IN ('declaracion','observacion','inferencia','hipotesis')),
                            metodo text, premisas jsonb, cobertura text, valida jsonb);
CREATE TABLE correspondencia(corr_id bigint PRIMARY KEY, origen_inst text, origen_tipo text, origen_clave text,
                            destino_inst text, destino_tipo text, destino_clave text, regla text NOT NULL, version text NOT NULL,
                            premisas jsonb NOT NULL, just_id bigint REFERENCES justificacion);                                     -- I-COR-1
CREATE TABLE derivacion    (der_id bigint PRIMARY KEY, regla text NOT NULL, version text NOT NULL, premisas jsonb NOT NULL,
                            conclusion jsonb NOT NULL, estado text CHECK (estado IN ('vigente','invalidada')), invalidada_por bigint);
CREATE TABLE hipotesis_continuidad(hip_id bigint PRIMARY KEY, a_inst text, a_tipo text, a_clave text, b_inst text, b_tipo text, b_clave text,
                            motivo text, evidencia_id bigint REFERENCES evidencia, estado text CHECK (estado IN ('abierta','retirada')));
```
La *entidad* contiene solo identidad (separación identidad/contenido). Los **respaldos, incompatibilidades y proyecciones no se almacenan como verdad**: se calculan o se reconstruyen (las derivaciones sí se guardan, con premisas, para trazabilidad y para retirarlas).
## Serialización canónica (R-SER-1)
Registro = objeto JSON UTF-8 con claves ordenadas, sin espacios, números según la gramática de JSON sin normalización (`1` ≠ `1.0`), listas en orden canónico declarado por tipo (participantes por rol estable y posición; soportes por `(orden de captura, localizador)`). La huella de una observación = SHA-256 del registro sin su `obs_id`. La huella del almacén para un alcance = SHA-256 de la concatenación ordenada de huellas de observaciones del alcance.
## Versionado y migraciones
`schema_version` por fila y por tipo de relación. Migraciones **aditivas y hacia delante** (nuevas columnas/tablas/tipos); un cambio incompatible crea un `schema_version` nuevo y una *reproyección* desde las observaciones, nunca la edición de observaciones. Toda migración lleva prueba de reconstrucción (la huella del alcance no cambia salvo cambio declarado).
## Validación de entradas
Rechazo (con error) de: separador reservado en `inst`/`clave`; tipo o rol desconocido; participante fuera de la cardinalidad del tipo; valor no JSON; observación sin captura; captura con `id` repetido y contenido distinto. Entradas válidas con campos desconocidos se rechazan, no se ignoran.
## Reconstrucción
`reconstruir(alcance)` regenera proyecciones y comprueba su huella; `exportar(alcance)` devuelve el conjunto canónico de observaciones, cuya huella debe coincidir con la del inventario de entrada (B19). Las evidencias históricas no se modifican.
