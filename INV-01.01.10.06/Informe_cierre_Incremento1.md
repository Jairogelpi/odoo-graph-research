# Informe de cierre y auditoría del Incremento 1 (OGC-001) · 14 de diciembre de 2026

**Dictamen: APTO CON CONDICIONES para iniciar el Incremento 2** (ver §8). Ningún pendiente es bloqueante técnico del Incremento 2 en entorno local con datos públicos o sintéticos; sí lo son para cualquier uso fuera de ese ámbito.

## 1. Estado del repositorio científico
| Comprobación | Evidencia (comando → resultado) |
|---|---|
| `a049621` está en `origin/main` | `git fetch` + `git branch -r --contains a049621` → `origin/main`; `HEAD` = `origin/main` = `a0496214f9773fb572b448bade552a9d298b310f` |
| Repositorio limpio | `git status -sb` → `## main...origin/main` sin cambios (antes de esta auditoría) |
| Verificadores | `verificar_general` → `fallos: 0`; `verificar_repositorio` → 0 FALLO (17 OK, 8 NO_COMPROBADO, 1 AVISO) |

## 2. Los 8 NO_COMPROBADO y el AVISO
| # | Elemento | Veredicto | Motivo |
|---|---|---|---|
| 1 | 388 archivos fuera del manifiesto general | **Aceptable** | Los cubren manifiestos propios de carpeta (60 OK). No verificado archivo a archivo en esta auditoría |
| 2 | 427 enlaces rotos en `Corte_anterior/` | **Aceptable** | Instantáneas históricas escritas para otra raíz; se conservan intactas por diseño |
| 3 | Q y REQ sin tabla verificable por máquina | **Riesgo bajo, no bloqueante** | Duplicados/huecos solo detectables a mano; mitigable con una tabla en el Incremento 2 |
| 4 | Correspondencia afirmación–evidencia–conclusión | **Riesgo aceptado** | Requiere revisión humana o por pares; ningún verificador la establece. Sigue siendo el principal límite de validez |
| 5 | Acceso efectivo con identidad no autorizada | **Riesgo pendiente (titular)** | Ver §5. Bloquea cualquier uso del material confidencial por terceros |
| 6 | Copia cifrada de recuperación | **Riesgo pendiente (titular)** | Procedimiento propuesto en `Procedimiento_copia_recuperacion.md`; no ejecutado |
| 7 | Licencia | **Decisión reservada al titular** | No se elige ninguna. Bloquea publicar el repositorio de producto |
| 8 | Verificadores históricos en copia temporal (`--reproducir`) | **Pendiente, no bloqueante** | No ejecutado en esta auditoría: coste y efectos no evaluados; conviene ejecutarlo antes de un cierre de fase |
| A | AVISO `ruta_usuario` en 609 archivos | **Aceptable con matiz** | Contiene `C:\Users\User` (nombre genérico, sin datos personales). Matiz: el propio verificador (`INV-00.04/verificar_repositorio.py`, patrón `correo_personal`) publica en claro el **dominio de la organización del titular**; no es una dirección de correo ni un secreto, pero es información del titular en un repositorio público. Reescribir el historial sería destructivo y **no se hace sin decisión del titular** |

## 3. Trazabilidad
Cadena: `Decision_cierre_Incremento1.md` ← K183 (`KNOWLEDGE_REGISTER`) ← este informe. Se añadieron solo las referencias necesarias, por inserción de bytes, respetando la función de cada documento: `RESEARCH_MAP` (sección 10.06 con enlaces), `PRODUCT` (párrafo «Tras el Incremento 1», sin cambiar objetivos), `COVERAGE_MATRIX` (fila 10.06 con cubierto/no cubierto). Estaba obsoleta la frase de `RESEARCH_MAP` «especificado, no implementado… pendiente de autorización»; se conserva por ser historia de 10.05 y se acota en la sección nueva. `OPEN_QUESTIONS` no se modifica: no se resolvió ni abrió ninguna pregunta (las del Incremento 2 ya constan).

## 4. Commit 186af37 del producto
- `git diff 5097946 186af37` → solo `MANIFIESTO.sha256` y `docs/Resultados_I1.md`. **5097946 es exactamente el commit clonado** en el que pasaron 39 pruebas y la aceptación pública completa; el código, migraciones, fixtures y pruebas son idénticos en `186af37`.
- Manifiesto de `186af37` (extraído con `git archive`): `sha256sum -c` sin diferencias.
- No hay `.env` ni exportaciones en el árbol versionado; sin credenciales; sin referencias al titular. Árbol de trabajo limpio.
- Límite: las pruebas se ejecutaron sobre `5097946`, no se re-ejecutaron literalmente sobre `186af37` (los contenedores de desarrollo ya se habían eliminado).
- Un primer intento de aceptación en clon fue detenido por el sistema por memoria baja; se repitió con resultado idéntico (salvo tiempos). Ver M10.

## 5. Aislamiento del material confidencial (solo metadatos; no se abrió su contenido)
| Vector | Resultado |
|---|---|
| Archivos versionados | `git ls-files` sin rutas `Confidencial/`, `Fuentes/`, `Pilotos/`, `rebind/`, `.claude/`, `.env`, `.zip`. Sí versionados: `Paquete_evaluador_reservado/` (código y ejemplo mínimo de 155 B) y `Compromisos_conjunto_reservado.sha256` (solo el hash del ZIP y el recuento) |
| `.gitignore` | Cubre `Confidencial/`, `Fuentes/`, `Pilotos/`, `Piloto/`, `rebind/`, `.claude/`; `git status --ignored` los lista como ignorados |
| Historial Git | `git log --all --name-only`: ninguna ruta confidencial en ningún commit (única coincidencia: `Mediciones_piloto_v3.json`, medición, no material de piloto). Búsqueda de claves/tokens/contraseñas en el árbol: 0 resultados. Autoría: solo la cuenta noreply de GitHub |
| Documentación y artefactos | El correo del titular no aparece en el árbol ni en el historial; sí el dominio (ver AVISO). Repositorio de producto: sin referencias al titular ni material confidencial; fixtures = capturas públicas con hash en manifiesto |
| Material privado del Bloque B y ZIP reservado | Fuera de ambos repositorios (carpeta del escritorio) |
| ACL de `Confidencial/` | `icacls`: solo Administradores, SYSTEM y el usuario propietario; sin grupos generales |
| **No verificado** | (a) acceso efectivo con una identidad no autorizada (NO_COMPROBADO #5; no se ejecuta sin autorización); (b) el **contenido** del historial no se comparó con el material confidencial (no se accedió a él), solo nombres de ruta y patrones; (c) copias fuera de la carpeta (sincronización en la nube, papelera, copias de seguridad del sistema) |

## 6. Copia de recuperación cifrada
`Procedimiento_copia_recuperacion.md`: propuesta con criterio de verificación de restauración y de paso del verificador a OK. No ejecutada.

## 7. Modificaciones a la especificación 10.05
`Modificaciones_especificacion_10_05.md` (M1–M11), como fe de erratas sin tocar los documentos sellados de 10.05.

## 8. Clasificación de pendientes y dictamen
| Pendiente | Clase |
|---|---|
| Licencia y derechos del código | **Reservado al titular**; bloquea publicar el repo de producto |
| Copia cifrada de recuperación | **Reservado al titular** (ejecución); no bloquea el Incremento 2 local con datos públicos |
| Comprobación de aislamiento efectivo del material confidencial | **Reservado al titular**; bloquea cualquier uso o evaluación con ese material |
| Dominio de la organización en el verificador público / limpieza de historial | **Reservado al titular** (decisión sobre reescritura) |
| Autorización de datos no públicos, Odoo real o despliegue | **Bloqueante** si se pretende; hoy no autorizado |
| Fe de erratas M1–M11 adoptada como base del Incremento 2 | **Condición** (no bloqueante) |
| Límite de memoria/ingesta por lotes (M10) | No bloqueante; diseñar en Incremento 2 |
| Inmutabilidad frente a superusuario/propietario | No bloqueante; declarada |
| `--reproducir` de verificadores históricos; tabla Q/REQ | No bloqueantes |
| Revisión por pares de afirmación–evidencia–conclusión | No bloqueante; riesgo de validez permanente |

**Dictamen: APTO CON CONDICIONES.** Condiciones: (1) el Incremento 2 requiere autorización expresa y se limita a entorno local con datos públicos o sintéticos; (2) parte de la fe de erratas M1–M11; (3) el repositorio de producto no se publica ni se licencia sin decisión del titular; (4) las tres obligaciones del titular siguen declaradas como **no cumplidas**.
