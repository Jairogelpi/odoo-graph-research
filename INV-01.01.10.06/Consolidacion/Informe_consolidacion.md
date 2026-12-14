# Informe de consolidación científica del Incremento 1 · 14 de diciembre de 2026

Estado de partida: `dc55b6f` **ya estaba publicado** en `origin/main` (se subió tras tu «sí» a la pregunta de publicar, antes de esta orden); no se ha publicado nada más. Este informe, la matriz y la nota de seguridad están **sin commit** hasta tu decisión (ver «Decisiones»). No se ha iniciado el Incremento 2 ni elegido licencia; no se ha tocado el historial, el material confidencial ni permisos.

## A. Reproducibilidad (`verificar_repositorio.py --reproducir`)
- **Entorno:** Python 3.14.10, Windows 11; copia temporal de los 15 verificadores históricos sobre los archivos **versionados** (`git ls-files`) de `dc55b6f`; ninguna ejecución en la raíz ni contra Docker/Odoo (comprobado: ningún verificador usa Docker salvo con `--docker`, que no se pasó). Duración: **39,9 s**. `PYTHONHASHSEED=0`. Salida completa en el directorio temporal de sesión (no versionada).
- **Resultado:** 26 OK, 13 NO_COMPROBADO, 1 AVISO, **0 FALLO**. De los 15 verificadores: **9 OK** (`verificar_huellas`, `06.06.03`, `07.07 síntesis`, `07.01`, `08.01`, `08.02`, `09.01`, `10.02`, `10.03`) y **6 NO_COMPROBADO** (`verificar_general` y `verificar_referencias` de 07.03–07.06 y `07.07/verificar_evidencias`).
- **Clasificación de los 6:** ninguno es fallo científico. `verificar_general` da 61 fallos en copia pública, todos por **ausencia de material no publicado** (`Pilotos/`, `Fuentes/`, `../odoo-enterprise-docker`: 11 enlaces del registro apuntan fuera del repositorio) y por el chequeo «el manifiesto lista exactamente los ficheros publicables». Los `verificar_referencias` fallan con `FileNotFoundError` sobre `Fuentes/`. Eso es **fallo de reproducibilidad histórico por dependencia de material reservado**, no de infraestructura (la infraestructura funcionó) ni científico.
- **Desviación/consecuencia:** el repositorio público **no se puede verificar íntegramente por un tercero**: el manifiesto general incluye archivos que no se publican. `verificar_general` pasa en esta máquina solo porque el material existe. Propuesta (no ejecutada): modo «público» del verificador con manifiesto de los ficheros publicables. Bloqueante solo para afirmar «reproducible por terceros».
- **Producto:** 39 pruebas + aceptación pública en clon limpio (cierre del Incremento 1); los dos valores de hash y recuentos idénticos en las dos ejecuciones.

## B. Validez científica
**Método y límites.** Análisis automático sobre `KNOWLEDGE_REGISTER.md` (183 filas K01–K183, sin huecos ni duplicados), `OPEN_QUESTIONS.md` y todos los `.md` versionados (excluyendo `Corte_anterior/`), más lectura de las filas señaladas. **No se re-evaluó cada conclusión contra sus datos** (eso exige revisión humana o por pares: sigue siendo el principal límite).

**Clasificación (partición exclusiva de las 183 filas; corregida en Fase 0, ver `Fase0_reconciliacion.md`):** A demostrada en su alcance 43 · B parcial nivel 3: 51 · C parcial nivel 2 (estático, sin ejecución): 79 · D no evaluada: 5 (K59, K137, K138, K139, K145) · E evidencia privada/no publicada, sin nivel asignable: 5 (K16–K20) = **183**. «Refutada» **no es una clase**, es una marca ortogonal sobre 2 filas ya contadas (K18 en E, K111 en A). La versión anterior de este informe sumaba 185 por presentar esa marca como clase.

**Hallazgos de trazabilidad**
1. **Límite por conclusión:** 167 de 183 filas **no tienen columna «Límite»** (la tabla la define; solo K01–K15 y alguna más la rellenan). Es el hallazgo más importante: el alcance de cada conclusión no está acotado fila a fila.
2. **Evidencia no enlazable:** 109 filas no contienen ningún enlace a archivo (citan códigos como `H1; C15.`; la cifra anterior de 113 era errónea por leer solo la columna de evidencia); 5 (K16–K20) apuntan fuera del repositorio. Los enlaces a archivos existen (0 rotos en las filas con enlace).
3. **Conclusiones que exceden o pueden exceder la evidencia:** (a) K84 y K95 enuncian comportamientos del ORM como generales a partir de lectura estática de **una** versión (20.0+e); K39, K57, K113 con lenguaje universal en nivel 2; (b) K18 («35–53 % de reutilizaciones incorrectas», H11 refutada) no es verificable públicamente; (c) K137/K139 presentan como «contrato» lo que son hipótesis de diseño; (d) la **evaluación 10.04 bloque B** fue ejecutada por el agente de diseño **no ciego** (declarado): no puede citarse como validación independiente; (e) **K183**: la coincidencia del inventario reconstruido demuestra **fidelidad de ida y vuelta de la persistencia**, no que el contrato modele bien Odoo (adaptador y referencia comparten contrato y función de reconstrucción).
4. **Q:** 122 identificadores, 1–122 sin huecos, **todos citados**; pero solo 36 tienen fila o encabezado propio en `OPEN_QUESTIONS.md`; **86 se citan sin definición estructurada** (Q16–Q122 casi todos): se definen en prosa en informes. No hay duplicados detectables, pero **no hay tabla única verificable**.
5. **REQ:** 86 identificadores en 10 familias, numeración 1..N **sin huecos** por familia; solo 7 tienen definición marcada en negrita; **REQ-REL-01 se define dos veces**; REQ-FIS-01..11, REQ-AUD-01..06 y otros solo se citan. Además, K145: los **122 requisitos históricos no se localizaron** (declarado). Hay que distinguir 122 Q (preguntas) de «122 requisitos históricos»: la coincidencia numérica no implica relación.
6. **Aviso metodológico:** el recuento por «nivel declarado» presupone que los niveles están bien asignados; no se auditó cada asignación.

## C. Consolidación de la especificación 10.05
Ver [Matriz M1–M11](Matriz_M1_M11.md). **Conclusión:** la fe de erratas **no es suficiente**; se recomienda una **revisión consolidada y versionada** (rev.1) en carpeta nueva, dejando intactos los documentos de 10.05. Pendiente de autorización.

## D. Seguridad
Ver [nota](Seguridad_dominio_verificador.md): revela solo el dominio de la organización (no una dirección ni un secreto); recomendación S2 (árbol, sin historial); reescritura del historial **no autorizada ni hecha**. No se accedió al contenido confidencial ni se modificaron permisos.

## E. Control económico
**Fuentes y límites.** No hay registro de facturación en la sesión. Uso la transcripción local de la sesión (`.jsonl`; 933 respuestas del modelo + 1 subagente de 17) y reparto los 55,79 USD **proporcionalmente a un peso relativo de tokens** (lectura de caché 0,1 · escritura de caché 1,25 · entrada 1 · salida 5, razones habituales de precios; no verifico la tarifa vigente). Es una **estimación de reparto, no una factura**. Las 6 h 56 min **no se pueden reconciliar**: la unión de segmentos con actividad suma ≈ 12 h 22 min de reloj (incluye esperas de procesos en segundo plano) sobre un intervalo de 37 h 46 min; la cifra de 6 h 56 min no figura en la transcripción.

**Volumen:** 1,68 M tokens de salida; 4,1 M de escritura de caché; 201,8 M de lectura de caché (contexto medio ≈ 200 k tokens por turno). **Peso por tipo:** lectura de caché **60 %**, salida 25 %, escritura de caché 15 %, entrada <1 %. Subagentes: 1,7 %.

| Tramo (hora local aprox.) | Peso | USD aprox. | Fase probable (por commits) |
|---|---|---|---|
| 12-dic 19:10–21:44 | 42,0 % | 23,4 | fases 01–09 (investigación inicial) |
| 12-dic 22:18–22:29 / 13-dic 00:45–00:50 | 4,6 % | 2,5 | transiciones |
| 13-dic 01:34–02:58 | 11,1 % | 6,2 | INV-00.04 (auditoría) |
| 13-dic 11:05–16:30 | 26,0 % | 14,5 | 00.04.01, 10.01–10.04 (hasta congelación) |
| 13-dic 17:14–20:37 | 1,5 % | 0,8 | esperas/ejecución 10.04 A |
| 13-dic 21:22–22:41 | 6,5 % | 3,6 | resultados 10.04 y 10.05 |
| 13-dic 23:21–14-dic 01:16 | 5,3 % | 3,0 | OGC-001 (producto) |
| 14-dic 08:42–08:57 | 3,0 % | 1,7 | decisión de cierre y auditoría |

La asignación de fases es aproximada (los límites de los tramos no coinciden exactamente con los commits). El cierre de esta consolidación no está incluido.

**Operaciones redundantes identificadas (de este historial)**
1. **Contexto largo repetido:** el 60 % del coste es releer ~200 k tokens por turno. Palanca principal: sesiones y fases más cortas, compactar antes, no re-leer salidas grandes.
2. **Repeticiones evitables:** congelación del código 10.04 hecha dos veces (`6da2e26`→`9175500`) por un fallo del arnés que una verificación previa habría cazado; parada indebida del orquestador y reanudación; aceptación del clon ejecutada dos veces (la primera detenida por memoria); verificadores generales ejecutados varias veces tras cada cambio de manifiesto.
3. **Esperas con sondeo:** varios avisos de «sin noticias» y esperas con procesos auxiliares; usar un solo proceso en segundo plano y un único aviso.
4. **Subagentes:** el coste es marginal (1,7 %); no es la palanca.

**Reducir coste sin bajar el rigor:** (a) un `Makefile`/script único de verificación (fórmula única: pruebas + aceptación + verificadores) en lugar de ejecuciones manuales repetidas; (b) lista de comprobación previa a congelar (pre-freeze) automatizada; (c) medir y registrar tiempos y memoria en el propio script de aceptación; (d) cerrar cada fase con un resumen versionado y empezar sesión nueva, para no arrastrar el contexto; (e) ejecutar los verificadores caros solo al cerrar fase, y los baratos en cada commit; (f) fijar el modelo de ingesta por trozos antes de escalar. Ninguna reduce validaciones; todas reducen repeticiones y contexto.

## Bloqueantes y decisiones
**Bloqueantes (para sus fines respectivos):**
- Afirmar «reproducible por terceros»: falta un modo de verificación público (A).
- Citar K16–K20/H11 como evidencia pública: están fuera del repositorio.
- Usar la coincidencia de hashes como validación semántica del modelo: no procede (B.3e).
- Cualquier uso o evaluación del material confidencial; publicar el producto; despliegue empresarial: siguen sin autorización.
- Iniciar el Incremento 2 sin la revisión consolidada: **no bloqueante técnicamente**, pero recomendable (C).

**No bloqueantes:** columna «Límite» (167 filas), tabla verificable de Q/REQ, definición duplicada de REQ-REL-01, medición de memoria (M10), `--docker`/otros caminos no ejecutados.

**Decisiones pendientes del titular:** (1) ¿redactar la revisión consolidada rev.1 de 10.05 (sí/no)? (2) ¿Saneamiento S2, S3 u omitir (nota de seguridad)? (3) ¿Añadir el modo público de verificación y la tabla de Q/REQ? (4) ¿Completar la columna «Límite» de las 167 filas (trabajo de revisión humana)? (5) ¿Commit y publicación de estos tres documentos (hoy sin commit)? (6) Licencia, copia cifrada, aislamiento efectivo: sin cambios, siguen pendientes. (7) ¿Autorizas el Incremento 2 (sigue sin iniciar)?
