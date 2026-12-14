# Trazabilidad individual M1–M11 → evidencia original

Cada fila: requisito rev.1 → texto sellado de 10.05 que modifica (archivo:línea) → hallazgo → evidencia original (producto, commit `186af37`; hashes SHA-256 del archivo en ese commit) → estado. Análisis detallado de cada M (invariantes, impacto, pruebas, consecuencias): `../INV-01.01.10.06/Consolidacion/Matriz_M1_M11.md`.

## Evidencia original
| ID | Archivo (repositorio de producto, privado) | SHA-256 en `186af37` |
|---|---|---|
| EV-1a | `tests/test_ingesta.py` | `8a9e19161ba16a0fab388857432949eba86d5e0dc190da7d12a31715a75368ef` |
| EV-1b | `tests/test_valores_identidad.py` | `7b3b05bc28e42d135c2f3db1525383f4be8bc10892180359f60cae1da1e0124e` |
| EV-1c | `tests/test_seguridad_restricciones.py` | `b5ccea4ecb97fccf09a45b1ed51639ff0b3fe2b5d94f1ef98cf1f47835e8c173` |
| EV-1d | `tests/test_adaptadas_investigacion.py` | `08eb0fcbd506146d52c2e841e04f4efaae3dffdccec8e9cc8e5d7784b7c88da3` |
| EV-2 | `resultados/Resultados_aceptacion.json` | `84b4a39f453ab404329595944bf3469525366e13576394aed4d36e1647af560d` |
| EV-3 | `docs/ADR_I1.md` | `5d25439adbe9ff5d827e65fc23dcdd426475569952a2b9a76ce75b30696de5f5` |
| EV-3b | `docs/Limitaciones_I1.md` | `337693678546c9e2c7900d73f8473a7199f96a829a6972a8dde3afe42a3a44e8` |
| EV-4 | `INV-01.01.10.07/resultados_M10/` (repositorio científico, público al publicarse) | ver `Resultados_M10.md` |
| EV-5 | `INV-01.01.10.05/*` sellados | `INV-01.01.10.05/Manifiesto.sha256` |

## Matriz
| M | Requisitos rev.1 | Texto sellado que modifica | Hallazgo | Pruebas (EV-1) y ADR (EV-3) | Estado |
|---|---|---|---|---|---|
| M1 | N-VAL-1, D-1, I-FID | `Modelo_de_datos.md:2` (ids `bigint` generados), `:6,:9,:17,:22` (`jsonb` como valor) | `jsonb` iguala `1` y `1.0`; los ids generados dependen del orden | `test_jsonb_auxiliar_no_es_fuente_de_verdad`, `test_valores_identidad.py` · I1-01, I1-02 | demostrada en I1 |
| M2 | N-ID-1, I-ID | `Modelo_de_datos.md:4,:43` (separador U+001F); `Especificacion_formal_definitiva.md:7` (I-ID-1); `Matriz_requisito_componente_prueba.md:7` (I-ID-3) | Con columnas separadas no hay concatenación que proteger | `test_identidad_estructurada_sin_colisiones`, `test_e02_sin_colision_por_concatenacion`, `test_homonimos_e_instalaciones` · I1-03 | demostrada en I1 |
| M3 | N-ID-2 | `Especificacion_formal_definitiva.md:9` (D5, identidad de captura con `huella_contenido`); `Modelo_de_datos.md:8,:13-15` | La identidad del acto debe ser independiente del contenido | `test_reingesta_idempotente_y_conflicto`, `test_actos_distintos_mismo_contenido_se_conservan` · I1-04 | demostrada en I1 |
| M4 | N-ING-2, N-ID-3, I-ATOM, I-AISL | `Modelo_de_datos.md:13-15,:22` (integridad por convención) | SQL directo podía violar integridad | `test_restricciones_sql`, `test_relacion_incompleta_y_referencias_cruzadas` · I1-05..07 | demostrada en I1 |
| M5 | N-VER-1 | `Modelo_de_datos.md:21` (`schema_version int` sin tabla de control) | Referencia colgante | `test_migraciones_desde_vacio_y_checksum` · I1-08 | demostrada en I1 |
| M6 | N-ING-1, D-3, I-ATOM | `Estrategia_observacion_reconciliacion.md:5` (`ingerir` transaccional, sin semántica de commit) | Hay que confirmar tras las restricciones diferidas | `test_fallo_a_mitad_deja_la_base_intacta` · I1-11 | demostrada en I1 |
| M7 | N-SEC-1, I-INM | `Contratos_de_componentes.md` (inmutabilidad como propiedad del almacén) | Depende del rol; propietario/superusuario pueden saltarla | `test_update_delete_truncate_rechazados_y_sin_cambios`, `test_lector_no_inserta_y_ingesta_no_hace_ddl`, `test_roles_no_son_superusuario_ni_propietarios` · I1-09, I1-10, `Limitaciones_I1.md` | demostrada en I1 (límite declarado) |
| M8 | N-VAL-2, I-REC | `Protocolo_aceptacion.md` (criterios sin dominio de valores ni reinicio) | Sin dominio explícito se aceptarían NaN/NUL | `test_rechazo_no_representables`, `test_lectura_estricta`, EV-2 (reinicio) · I1-13 | demostrada en I1 |
| M9 | N-ID-4 | `Especificacion_formal_definitiva.md:31` (R-SER-1, «listas en orden canónico declarado») | Dentro de un mismo rol el orden es significativo | `test_hash_relacion_orden_y_repetidos` | demostrada en I1 (solo roles de cardinalidad 1 en datos reales: H-5) |
| M10 | R-2, H-1, A5 | `Registro_limitaciones.md:9` (L6: memoria medida con n=5 y volumen del laboratorio, no de la ingesta del Core) | Un intento de aceptación fue detenido por el sistema por memoria baja; el pico de la ingesta no estaba medido | EV-4 (`experimento_M10/Protocolo_M10.md` congelado antes de ejecutar; `Resultados_M10.md`) | resuelta solo en el alcance evaluado (≤ 202 152 observaciones); abierta fuera |
| M11 | R-1 | `Propuesta_cierre_fase_fundacional.md`, `Informe.md` («especificado, no implementado») | Incremento 1 implementado y verificado con datos públicos | EV-2 · `Decision_cierre_Incremento1.md` (K183) | demostrada en I1 (fidelidad de persistencia; H-2 no evaluada) |
