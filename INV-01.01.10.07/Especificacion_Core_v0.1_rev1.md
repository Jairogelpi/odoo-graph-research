# Especificación de Odoo Graph Core v0.1 · revisión consolidada rev.1

**Estado:** consolidación posterior al Incremento 1 (producto `odoo-graph-core`, commit `186af37`, local y privado). **No sustituye ni modifica** los documentos sellados de 10.05 (`INV-01.01.10.05/`, commit `114e9e0`); los complementa y, donde se indica, **los supersede para el Incremento 2** (§8). Trazabilidad individual a la evidencia: `Trazabilidad_M1_M11.md`. Verificación mecánica: `verificar_rev1.py`.

**Etiquetas.** `[N-…]` requisito normativo · `[D-…]` decisión arquitectónica · `[R-…]` resultado experimental (con evidencia y alcance) · `[H-…]` hipótesis o incertidumbre pendiente. Evidencia: `EV-1` pruebas del producto (39 pruebas, commit `186af37`); `EV-2` `Resultados_aceptacion.json` (datos públicos 07.01/08.02); `EV-3` `docs/ADR_I1.md`; `EV-4` experimento M10 (`resultados_M10/`); `EV-5` documentos sellados de 10.05. La evidencia `EV-1..3` reside en un repositorio **privado y local**: solo es comprobable por el titular (hashes en la trazabilidad).

## 1. Invariantes (obligatorios para el Incremento 2)
| ID | Invariante | Comprobación vigente (EV-1/2) |
|---|---|---|
| I-ID | La identidad de una entidad es la tupla estructurada `(inst, tipo, clave)`; ningún id generado por la base participa en identidad ni en hashes | `test_identidad_estructurada_sin_colisiones`, E02 |
| I-FID | Todo valor se conserva exactamente (enteros arbitrarios; `1`≠`1.0`≠`"1"`≠`true`; null≠ausente; Unicode sin normalizar); lo no representable se rechaza | `test_valores_identidad.py` (21 casos), `test_jsonb_auxiliar…` |
| I-DET | Los hashes semánticos no dependen del orden de ingesta de capturas ni de observaciones | `test_orden_de_ingesta_no_altera_huellas`, B20 (EV-2) |
| I-INM | El conocimiento persistido es de solo añadir: ni UPDATE, DELETE ni TRUNCATE para roles de aplicación ni para el propietario (salvo superusuario/DDL: límite declarado) | `test_update_delete_truncate_…` (3 roles × 16 tablas) |
| I-ATOM | Una captura se incorpora entera o no se incorpora | `test_fallo_a_mitad_deja_la_base_intacta`, restricciones diferidas |
| I-AISL | Ninguna referencia puede cruzar instalaciones (FK compuestas con `inst`); el aislamiento es **lógico**, no autorización | `test_relacion_incompleta_y_referencias_cruzadas` |
| I-REC | Todo lo derivado (inventario, proyecciones) es reconstruible solo desde lo persistido y reproduce los hashes de referencia, también tras reiniciar la instancia | EV-2 (B19, reinicio) — **fidelidad de ida y vuelta, no validez semántica** |

## 2. Requisitos normativos consolidados
- **[N-ID-1]** Entidad `(inst, tipo, clave)` en columnas separadas; FK compuestas incluyen `inst`. *(M2; sustituye la regla de identificador concatenado y la prohibición de U+001F de EV-5.)*
- **[N-ID-2]** Acto de captura = `(inst, captura_key)`, `captura_key` asignada por el productor, estable e independiente del contenido y del orden de ingesta. Misma clave con contenido distinto ⇒ rechazo; mismo contenido con otra clave ⇒ otro acto con soporte propio. *(M3; sustituye la identidad de captura basada en contenido de EV-5 D5.)*
- **[N-ID-3]** `obs_hash = sha256(registro canónico)` y `rel_hash = sha256(["rel", tipo, participantes ordenados por rol, atributos])`, ambos verificados por `CHECK`. *(M4)*
- **[N-ID-4]** En una relación, el orden de roles es canónico; **dentro de un mismo rol el orden relativo es significativo** y los participantes repetidos se conservan. *(M9)*
- **[N-VAL-1]** El valor exacto es texto canónico (JSON UTF-8, claves ordenadas, sin espacios); `jsonb` es solo auxiliar de consulta y **no** es fuente de verdad. *(M1)*
- **[N-VAL-2]** Dominio: null, bool, int de precisión arbitraria, float binary64 finito, str UTF-8 sin NUL ni sustitutos aislados, listas y objetos de claves str; profundidad ≤ 64. Se rechaza todo lo demás; lectura JSON estricta (sin claves duplicadas ni constantes NaN/Infinity). *(M8)*
- **[N-ING-1]** Ingesta atómica por captura (una transacción; commit solo tras las restricciones diferidas); idempotente; con recibo. *(M6)*
- **[N-ING-2]** Integridad en la base: `CHECK` de hash, FK compuestas, restricciones diferidas (relación completa, observación con detalle, captura completa). *(M4)*
- **[N-SEC-1]** Roles separados: administrador (solo bootstrap), migrador (propietario/DDL), ingesta (INSERT+SELECT; TEMPORARY), lector (SELECT); ninguno de aplicación es superusuario; PUBLIC sin acceso. Toda tabla nueva **debe** recibir los mismos disparadores y privilegios. *(M7)*
- **[N-VER-1]** `schema_version` con FK a `esquema_migracion`; migraciones aditivas con checksum; no se editan las ya aplicadas. *(M5)*
- **[N-EXP-1]** Exportación y verificación se hacen desde PostgreSQL con conexión no autocommit (cursor de servidor); `verificar` recomputa registros y hashes y compara con lo almacenado.

## 3. Decisiones arquitectónicas
- **[D-1]** Claves naturales en todo el esquema (sin `bigint` generado). *(M1/M2; sustituye la convención `*_id bigint generado` de EV-5 `Modelo_de_datos.md`.)*
- **[D-2]** Monolito modular con almacén PostgreSQL; proyecciones en memoria derivadas; sin motores adicionales. *(EV-5, vigente.)*
- **[D-3]** La unidad atómica de incorporación es la **captura**, no el lote de capturas. *(M6)*
- **[D-4]** Catálogo de tipos de entidad/relación/roles cerrado y versionado por migración (11 tipos, 12 relaciones del contrato común público). *(M5)*
- **[D-5]** Variantes de ingesta (p. ej. por trozos) **no** se adoptan sin resultado experimental favorable y equivalencia comprobada (§5, M10).

## 4. Contratos
**C-IDENT** (identidad): entradas = cadenas no vacías sin NUL; salidas = tuplas; sin dependencia de orden. **C-VAL** (valores): `canon(v)` determinista; `desde_texto(canon(v)) == v` con igualdad de tipo. **C-ING** (ingesta): `ingerir(conn, CapturaIn, [Obs]) → Recibo`; errores del contrato (`ErrorContrato` y derivados) **antes** de escribir; `CapturaReutilizada` si cambia el contenido; deja la base sin cambios ante cualquier error. **C-EXP** (lectura): `capturas`, `observaciones` (ordenadas por `"C"`), `huellas`, `verificar` (lanza `IntegridadFallida`). **C-ROL** (permisos): matriz rol × operación de §1/N-SEC-1.

## 5. Resultados experimentales
- **[R-1]** Con datos públicos (4 capturas, 634 647 observaciones, 47 876 entidades, 59 198 relaciones, 119 114 participantes; 0 duplicados, 0 rechazos): conjunto persistido = entrada (`9ea07322…59a6`); inventario reconstruido desde PostgreSQL = referencia B10 (`98aebaeb…056b`); reingesta idempotente; permutación sin cambio de hashes; sin cambios tras reiniciar la instancia; repetido en clon limpio con resultado idéntico salvo tiempos. *(EV-2.) Alcance: una máquina, un contrato, datos del laboratorio; fidelidad de persistencia, no validez semántica del modelo.*
- (M10, memoria de ingesta: resultado R-2 en §5.1.)

### 5.1 M10 — resultado
**[R-2]** Experimento M10 (protocolo congelado antes de ejecutar; 55 corridas válidas; `Resultados_M10.md`, EV-4): la ingesta actual de una captura de hasta 202 152 observaciones tiene un pico RSS de ≈ 0,52 GiB, lineal (≈ 2,42 MB por 1 000 observaciones, R² = 0,99998). Por la regla fijada, **en ese alcance no se requiere límite ni lotes**. La variante por trozos de 10 000 es equivalente (mismo conjunto persistido, 0 divergencias) y usa ≈ 17–20 % del pico, con ≈ 25 % más de tiempo (margen mínimo; H5 no cumplida en una celda). **No se extrapola** a más de 202 152 observaciones, a otro contrato, versión, plataforma o concurrencia. La causa de la detención del sistema durante la aceptación del clon **no** está establecida (hipótesis: el proceso conservaba 634 647 observaciones a la vez; no medido). M10: **resuelto solo para ese alcance; abierto para el resto** (`[H-1]`).

## 6. Hipótesis e incertidumbres pendientes
- **[H-1]** Escala por encima de 202 152 observaciones por captura, otras plataformas y concurrencia: **no medido**.
- **[H-2]** Validez semántica del contrato (que modele correctamente Odoo): **no evaluada**; el adaptador y la referencia comparten contrato.
- **[H-3]** API de ocho estados, soporte negativo puro, contradicción frente a incompatibilidad, soporte de Belnap, proyecciones: **diseñados en EV-5, no implementados**.
- **[H-4]** Inmutabilidad frente a superusuario o propietario con DDL: **fuera de garantía** (sin sellado externo).
- **[H-5]** Roles de cardinalidad > 1 con datos reales de Odoo (los datos públicos solo tienen cardinalidad 1).

## 7. Precondiciones, contratos y criterios de aceptación del Incremento 2
**Precondiciones (P)**: **P1** autorización expresa del titular y entorno local con datos públicos o sintéticos. **P2** adoptar esta rev.1 como base; los documentos sellados quedan como histórico. **P3** resolver `[H-3]` en lo que afecte a la API antes de escribirla (contradicción vs incompatibilidad). **P4** decisión sobre M10 registrada (§5.1). **P5** fijar dependencias con archivo de bloqueo reproducible (deficiencia de I1: solo hay rangos en `pyproject.toml`). **P6** mecanismo de migración que extienda disparadores y privilegios a las tablas nuevas (`INCOMP-3`). **P7** licencia, copia cifrada y aislamiento efectivo siguen **pendientes del titular** y no son condición técnica.
**Criterios de aceptación (A)**: **A1** no regresión: las 39 pruebas de I1 y la aceptación pública dan los mismos hashes (`9ea07322…59a6`, `98aebaeb…056b`). **A2** cada invariante I-* se comprueba también sobre las tablas nuevas (las pruebas de inmutabilidad enumeran las tablas desde el catálogo, no desde una lista fija). **A3** cada uno de los 8 estados de respuesta es alcanzable con una prueba y ninguno se confunde con otro. **A4** toda proyección es reconstruible desde lo persistido y su hash no depende del orden de ingesta. **A5** el límite de memoria de ingesta queda documentado según §5.1. **A6** reproducible desde clon limpio (pruebas + aceptación + reinicio). **A7** ninguna escritura rechazada deja cambios parciales. **A8** los resultados se informan con su alcance y sin extrapolar.

## 8. Incompatibilidades con la implementación existente (INCOMP)
- **INCOMP-1** `ingerir` exige una lista materializada de observaciones: cualquier ingesta por trozos exige API nueva (§5.1).
- **INCOMP-2** El exportador (`observaciones`, `huellas`, `verificar`) usa cursor de servidor y **falla con conexiones autocommit** (`NoActiveSqlTransaction`; hallado en el humo de M10). Debe documentarse o corregirse.
- **INCOMP-3** `0003_inmutabilidad_y_permisos.sql` protege una lista **fija** de 16 tablas y concede privilegios sobre las existentes: las tablas del Incremento 2 **no** quedan protegidas automáticamente (violaría I-INM).
- **INCOMP-4** El contrato de entrada admite `contrato_version == '1.0'` (literal) y catálogos cerrados: nuevos tipos, relaciones o estados requieren migración y nueva versión de contrato.
- **INCOMP-5** `Modelo_de_datos.md` sellado define tablas (justificación, derivación, estados) **no implementadas**; su DDL conserva ids generados y `jsonb` como fuente de valor (superado por M1/M2).
- **INCOMP-6** Dependencias sin archivo de bloqueo y etiqueta de imagen `postgres:17` sin resumen (digest): la reproducibilidad exacta depende de versiones del momento (registradas: Python 3.14.10, psycopg 3.3.10, pydantic 2.14.4, PostgreSQL 17.12).

## 9. Qué documentos sellados siguen vigentes
| Documento 10.05 | Estado respecto a rev.1 |
|---|---|
| `ADR_0001_Arquitectura`, `Arquitectura_logica`, `Arquitectura_fisica` | Vigentes |
| `Especificacion_formal_definitiva` | Vigente salvo I-ID-3/D5 y la regla U+001F (M2, M3, M9) |
| `Modelo_de_datos` | **Superado** en identidad, valores, integridad y versionado (M1–M5) |
| `Contratos_de_componentes`, `Estrategia_observacion_reconciliacion` | Vigentes salvo ingesta atómica y inmutabilidad (M6, M7) |
| `Especificacion_API` | Vigente; **no implementada** (Incremento 2) |
| `Protocolo_aceptacion`, `Plan_incremental`, `Registro_limitaciones` | Ampliados por M8, M10, M11 y §7 |
