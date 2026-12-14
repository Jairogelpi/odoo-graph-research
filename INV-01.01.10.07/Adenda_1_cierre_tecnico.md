# Adenda 1 a la especificación Core v0.1 rev.1 · cierre técnico posterior a la Fase 1

Adenda **trazable** a `Especificacion_Core_v0.1_rev1.md` (que no se modifica) y a `Trazabilidad_M1_M11.md`. No toca documentos sellados de 10.05. Producto: commit `922080b` (local y privado; sucesor de `186af37`).

## 1. Estado de las incompatibilidades afectadas
| ID rev.1 | Estado resultante | Qué se hizo | Evidencia |
|---|---|---|---|
| INCOMP-2 (exportador falla con conexiones autocommit) | **Corregida** | `observaciones()` abre su propia transacción alrededor del cursor de servidor (funciona con autocommit y dentro de una transacción) | Prueba nueva `test_exportador_funciona_con_conexion_autocommit`; 40 pruebas pasan |
| INCOMP-6 (dependencias sin bloqueo; imagen sin digest) | **Corregida** | `requirements.lock` (`pip freeze --all`: psycopg 3.3.10, pydantic 2.14.4, pytest 9.2.0, etc.); `docker-compose.yml` fija `postgres:17@sha256:97fb5337…f1a9` (PostgreSQL 17.12); README actualizado | Archivos en `922080b` |
| Errata de `Limitaciones_I1.md` («~260 k observaciones») | **Corregida** (cifra real 202 152) | Texto corregido con referencia a M10 | `docs/Limitaciones_I1.md` en `922080b` |
| INCOMP-1, INCOMP-3, INCOMP-4, INCOMP-5 | **Siguen abiertas** | No se tocaron (son decisiones del Incremento 2) | — |

**No regresión.** Aceptación pública repetida tras los cambios: `Resultados_aceptacion.json` idéntico al de `186af37` salvo `adaptador_s` e `ingesta_s` (tiempos); conjunto de observaciones `9ea07322…59a6`, hash de exportación canónica `f2768698…4113`, inventario reconstruido `98aebaeb…056b` = referencia, reingesta idempotente, B20 en verde, y sin cambios tras reiniciar la instancia. Se ejecutó una sola vez, sin reinicios del proceso.

## 2. Decisión M10 (registrada)
1. **Se conserva la ingesta actual** (`ingerir`) dentro del alcance validado: capturas de **hasta 202 152 observaciones** del contrato público, en la máquina y versiones medidas (pico ≈ 0,52 GiB; ≈ 2,42 MB por 1 000 observaciones).
2. **La variante por trozos se mantiene como alternativa experimental** (equivalente en el conjunto persistido, menor memoria, mayor tiempo); **no se adopta** ni forma parte del Core.
3. **No se extrapolan garantías** fuera del rango medido (más observaciones, otro contrato, versión, plataforma, concurrencia, memoria del servidor).

## 3. Cuestiones abiertas no bloqueantes (anomalías de M10; sin nuevos experimentos)
- **Q-M10-1** Corrida atípica de 60 MB (corrida 1 de trozos(10 000), N = 202 152; las otras 4: 85–87 MB; CV 12,8 % > criterio H5).
- **Q-M10-2** La base crece más con la variante por trozos (223 frente a 191 MB a N = 202 152) con el mismo contenido persistido.
- **Q-M10-3** Con trozos de 50 000 el tiempo sube a 1,47 × a N = 202 152.
- **Q-M10-4** El RSS no vuelve al inicial tras la ingesta actual (+365 MB a N = 202 152): comportamiento del asignador, no probado como fuga.
- **Q-M10-5** Causa de la detención del sistema durante la aceptación del clon: no establecida (hipótesis: el proceso mantenía 634 647 observaciones a la vez; no medido).
Estas cuestiones **no** se resuelven con nuevos experimentos en esta fase; solo se trasladan al registro de la Fase 2.

## 4. Estado final de las precondiciones P1–P7 de rev.1 §7
| P | Contenido | Estado |
|---|---|---|
| P1 | Autorización expresa del titular y entorno local con datos públicos o sintéticos | **Reservada al titular** (pendiente: no hay autorización del Incremento 2) |
| P2 | Adoptar rev.1 como base | **Pendiente de decisión del titular** (la rev.1 y esta adenda existen y verifican) |
| P3 | Resolver contradicción frente a incompatibilidad (H-3) antes de la API | **Pendiente** (técnica, no iniciada; primera tarea del Incremento 2) |
| P4 | Decisión M10 registrada | **Satisfecha** (§2) |
| P5 | Dependencias con archivo de bloqueo | **Satisfecha** (`requirements.lock`, imagen por digest) |
| P6 | Mecanismo de migración que extienda disparadores y privilegios a tablas nuevas (INCOMP-3) | **Pendiente** (técnica; diseño del Incremento 2) |
| P7 | Licencia, copia cifrada y comprobación de acceso con identidad no autorizada | **Reservada al titular**; no cumplidas |
