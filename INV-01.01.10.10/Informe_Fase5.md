# Fase 5 · Eficiencia de investigación · B0 frente a B1

Última fase de consolidación. **No publicada.** Tareas, referencias, reglas, recuperación y arnés congelados en `5940f7f` antes de ejecutar; 16 sesiones (`claude-sonnet-5-5`, sesiones nuevas, orden con semilla 20261214), una por par tarea-condición, sin repeticiones ni descartes.

## Decisión
**NO se adopta B1 como sustituto del procedimiento actual. Adopción limitada:** como índice opcional de localización, verificando en las fuentes. Motivo del no: la regla congelada exige cobertura de evidencia ≥ B0 y B1 obtuvo **0,938 frente a 1,000** (T4). La parte «limitada» se apoya en **una sola observación por tipo de tarea** y es por tanto débil.

## Resultados individuales
| Tarea | Exactitud B0→B1 | Cobertura B0→B1 | Omisiones críticas B0/B1 | Contexto B0→B1 (tokens) | Coste B0→B1 (USD) | Segundos | ¿B1 cumple en la tarea? |
|---|---|---|---|---|---|---|---|
| T1 recuperación | 1,00→1,00 | 1,00→1,00 | 0/0 | 138 899→95 501 (−31 %) | 0,154→0,085 | 31→29 | sí |
| T2 límites | 0,75→1,00 | 1,00→1,00 | 0/0 | 86 807→47 829 (−45 %) | 0,120→0,089 | 27→22 | sí |
| T3 hipótesis | 1,00→1,00 | 1,00→1,00 | 0/0 | 125 869→166 893 (**+33 %**) | 0,150→0,154 | 28→42 | no (más contexto) |
| T4 decisión | 1,00→1,00 | 1,00→**0,50** | 0/0 | 146 364→109 535 (−25 %) | 0,153→0,103 | 44→87 | no (cobertura) |
| T5 requisitos | 1,00→1,00 | 1,00→1,00 | 0/0 | 187 822→135 314 (−28 %) | 0,217→0,157 | 36→33 | sí |
| T6 contradicción | 1,00→**0,75** | 1,00→1,00 | 0/0 | 111 163→107 005 (−4 %) | 0,141→0,123 | 105→37 | no (exactitud) |
| T7 repetir experimento | 0,60→0,80 | 1,00→1,00 | **1**/0 | 313 390→81 238 (−74 %) | 0,257→0,098 | 39→38 | sí |
| T8 falta información | 0,80→0,80 | 1,00→1,00 | 0/0 | 261 075→157 041 (−40 %) | 0,229→0,214 | 53→41 | sí |

## Agregados
| Métrica | B0 | B1 |
|---|---|---|
| Exactitud media | 0,894 | 0,919 |
| Cobertura media | 1,000 | 0,938 |
| Omisiones críticas | 1 | 0 |
| Citas inexistentes (automático) | 0 | 0 |
| **Tokens de contexto procesados (total)** | 1 371 389 | 900 356 (**−34 %**) |
| Coste estimado CLI (USD) | 1,42 | 1,02 (**−28 %**) |
| Latencia total (s) | 363 | 328 (−10 %) |
| Llamadas a herramientas (media) | 11,1 | 7,8 |
Tokens de entrada, creación y lectura de caché, salida y razonamiento, contexto inicial y máximo y texto recuperado por sesión: `resultados/evaluacion.json`. El contexto **no** son tokens facturados; el ahorro económico (−28 %) es menor que el de contexto y es una estimación del cliente, no una factura. La recuperación va incluida en coste y latencia de cada sesión; **no** incluye construir ni mantener `registro/`.

## Causas de lo que B1 no alcanza (sin optimizar sobre estas tareas)
- **T4:** B1 citó la modificación M1 y la decisión de cierre, pero no las pruebas ni el ADR del segundo grupo de evidencia; B0 sí. La métrica es coincidencia literal. Hipótesis, no probada: el registro no enlaza M1 con sus pruebas y el agente no abrió la matriz completa.
- **T6:** B1 no dijo que la observación original no se investigó más en su momento (punto no crítico).
- **T3:** identificador ambiguo (5 entidades H11): la recuperación trajo más contexto que leer los documentos.
- **T8:** ambas omiten que lo pendiente son obligaciones del titular (no crítico).

## Aptitud y juez
Ninguna omisión crítica compartida. La única (T7, B0, punto 2) es **dudosa**: la respuesta de B0 sí dice que se conserva la ingesta actual y que los trozos no se adoptaron; el juez la marcó como no cumplida, probablemente por no decir «experimental». **No se ha cambiado la puntuación.** Si se contara como cumplida: B0 0,919 de exactitud y 0 omisiones; la decisión no cambia (depende de la cobertura). El juez evaluó cada respuesta una vez, sin conocer la condición (rutas de `registro/` y menciones a la recuperación enmascaradas; el estilo podría delatarla).

## Rentabilidad
Ahorro medido ≈ **0,05 USD por tarea** de este tamaño (0,178→0,128), muy lejos del escenario hipotético de 3 USD por tarea. Con ~4–5 USD gastados en esta fase harían falta del orden de cien tareas parecidas para amortizarla, sin contar el mantenimiento del registro. No se extrapola a sesiones interactivas largas como las de esta investigación: no se midieron.

## Desviaciones del protocolo
1. Tras congelar, el arnés se corrigió (`arnes_v2.py`, el usado desde la 3.ª sesión; `arnes.py` se conserva tal como se congeló): no reconocía la línea de resultado de la CLI. Solo cambió ese análisis (comando, prompts, orden y tareas, iguales). Las 2 primeras sesiones (T5 B0 y B1) ya habían terminado con éxito y **se conservan sin repetirse**.
2. Antes de congelar se corrigió la referencia de T3 (había más de dos H11).
3. 19 llamadas de Bash denegadas en total (10 B0, 9 B1; `ls`, `cd`, `sed`…, una de ellas `recuperar.py`): ambas condiciones tienen la misma restricción. Sin accesos fuera del directorio de cada condición.
4. Las salidas crudas versionadas tienen la ruta de usuario sustituida por `<home>`; los originales quedan en el equipo, con sus huellas en `resultados/originales_huellas.txt`.

## Indicador de reutilización de contexto
**Desconocido** (no hay definición verificable). No se ha usado. Los campos de caché se informan como telemetría.

## Limitaciones
n = 8, una ejecución por celda: solo descriptivo, sin variabilidad medida. Tareas, referencias y B1 del mismo autor; juez del mismo modelo; el registro sale del mismo corpus. Cobertura literal. Sin revisión independiente. `evaluar.py` vuelve a llamar al juez: las métricas automáticas son reproducibles; los puntos juzgados, no necesariamente.

## Coste de la fase
Sesiones 2,44 USD (CLI) + juez 0,18 + prueba de humo 0,01 = 2,64 USD medidos por la CLI; mi sesión de preparación y análisis ≈ 1,5–2,7 USD estimados (dos tasas de reparto). **Total ≈ 4–6 USD** de 21 autorizados. No es facturación.

## Cierre de la consolidación
Fases 0–5 terminadas. No se abren más fases. Siguen pendientes del titular: licencia, copia cifrada, comprobación de acceso con identidad no autorizada y autorización del Incremento 2.
