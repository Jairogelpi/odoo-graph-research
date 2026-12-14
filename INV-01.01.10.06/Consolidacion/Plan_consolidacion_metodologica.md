# Plan de la fase de consolidación metodológica (propuesta; sin implementar salvo Fase 0)

**Estado:** Fase 0 resuelta provisionalmente (`Fase0_reconciliacion.md`, `Clasificacion_K.csv`, `verificar_clasificacion_K.py`: 0 fallos). Las Fases 1–5 **esperan autorización, una a una**. Restricciones: no iniciar el Incremento 2; no publicar nada; no tocar documentos sellados ni el historial; licencia, copia cifrada y acceso con identidad no autorizada siguen pendientes; no inventar definiciones retrospectivas; no reclasificar K automáticamente; no reducir el rigor para ahorrar coste. Principio de método: **el resultado de una hipótesis y la solidez de su evidencia son dimensiones independientes** (una hipótesis refutada puede ser conocimiento demostrado); los registros las guardan en campos distintos.

**Orden (una fase cada vez, sin cambios estructurales simultáneos):** 1 → 2 → 3 → 4 → 5. La Fase 1 es la dependencia directa del Incremento 2.

## Fase 1 · Especificación consolidada 10.05 rev.1 (inmediata)
1. **Entregables:** nueva carpeta (p. ej. `INV-01.01.10.07/`) con la especificación rev.1 y su tabla de cambios: cada M1–M11 con ID, texto sellado que sustituye, prueba y estado (`demostrada en I1` / `especificada` / `no medida`); sección de **precondiciones e invariantes del Incremento 2** (I-ID, I-FID, I-DET, I-INM, I-ATOM, I-AISL, I-REC) con la prueba que cada uno exige; protocolo del experimento M10 (captura pública mayor, 202 152 observaciones; pico de memoria del proceso y de PostgreSQL muestreado cada 0,5 s; 5 repeticiones; ingesta actual frente a trozos de 10 k/50 k; criterio de decisión fijado de antemano). M10 **no** se da por demostrado.
2. **Dependencias:** `Matriz_M1_M11.md`, resultados del Incremento 1 (`186af37`), `Fase0`. No depende del registro de la Fase 2: la trazabilidad usa los IDs M y los nombres de prueba, que la Fase 2 importará.
3. **Aceptación:** (a) 11/11 M con fila trazable y sin afirmación nueva sin prueba o sin marca `no medida`; (b) comprobación mecánica de que **ningún** documento de 10.05 cambia (hashes del manifiesto); (c) cada invariante cita una prueba existente o una prueba por escribir marcada como tal; (d) coherencia interna: ninguna regla de rev.1 contradice otra (lista de contradicciones M2/U+001F resuelta explícitamente).
4. **Pruebas previstas:** verificación de hashes de los sellados; script que extrae IDs M y comprueba que cada uno aparece en la tabla y en la matriz; lectura cruzada invariante→prueba contra los nombres reales de `tests/` del producto (solo comprobar que existen).
5. **Riesgos:** reabrir decisiones ya aprobadas (mitigación: rev.1 solo integra M1–M11); mezclar hechos con propuestas (mitigación: columna de estado); redacción extensa que encarezca la fase (mitigación: tabla de cambios + referencias a secciones, no reescribir lo que no cambia).
6. **Coste estimado:** 40–60 respuestas ≈ **3–5 USD**; ejecutar el experimento M10 (decisión aparte) ≈ +1 USD.
7. **Condiciones de cierre:** criterios (a)–(d) en verde, commit local, lista explícita de lo que rev.1 **no** resuelve (8 estados, Belnap, proyecciones).

## Fase 2 · Integridad del conocimiento científico
1. **Entregables:** `registro/` en JSON Lines (Q, H, protocolo, evidencia, K, REQ, enlaces) con `id` único, `version`, `estado` (`definido` | `pendiente_de_recuperar` | `reservado`), `fuente_documental`, `alcance`, `limitaciones`, `nivel_evidencia`, **`resultado_hipotesis` y `disponibilidad_evidencia` como campos separados**, `visibilidad`; importador determinista; verificador (ids únicos, referencias resolubles, hashes de evidencia, duplicados por id y texto normalizado, K sin alcance o sin `pendiente`, REQ sin origen, ciclos).
2. **Dependencias:** Fase 1 (para importar M/REQ nuevos) y `Clasificacion_K.csv`. 
3. **Aceptación:** importación 1:1 de 183 K, 122 Q y 86 REQ (conteos exactos); 100 % de detección de una batería de defectos inyectados con 0 falsos positivos sobre el registro limpio; salida byte a byte reproducible; informe de pendientes con cifras (hoy: 167 K sin límite; 86 Q y 79 REQ sin definición propia). Sin clasificar nada nuevo: el nivel se copia.
4. **Pruebas:** defectos sintéticos (id duplicado, referencia inexistente, hash alterado, ciclo, K sin alcance), prueba de determinismo (2 ejecuciones), prueba de conteos.
5. **Riesgos:** definiciones irrecuperables (se informan como `pendiente_de_recuperar`, no se rellenan); H sin lista autoritativa (se declara); coste de revisión humana de los 167 límites (fuera de esta fase salvo decisión).
6. **Coste:** 60–90 respuestas ≈ **4–7 USD**.
7. **Cierre:** criterios en verde y commit local; los pendientes quedan cuantificados.

## Fase 3 · Reproducibilidad pública
1. **Entregables:** `Manifiesto_publico.sha256` (solo versionados) y descripción del manifiesto interno (rutas sin contenido; hashes cifrados fuera del repo si el titular lo decide); modo `verificar_general --publico`; tabla de dependencias privadas de los 6 verificadores no comprobables y su estado esperado `NO_COMPROBADO_PÚBLICO`; definiciones de **integridad, reproducibilidad pública y reproducibilidad interna**.
2. **Dependencias:** ninguna dura; se beneficia de la Fase 2 (visibilidad pública/privada).
3. **Aceptación:** un clon limpio del repositorio público pasa el modo público con 0 fallos; los 9 verificadores OK siguen OK; los 6 documentados con su dependencia exacta; ningún archivo privado ni su hash en el manifiesto público; el modo interno sigue pasando aquí.
4. **Pruebas:** clon limpio en directorio temporal; prueba negativa (añadir un archivo privado a la lista pública debe fallar); doble ejecución determinista.
5. **Riesgos:** filtrar rutas o hashes privados (mitigación: prueba negativa y revisión de la lista); modificar manifiestos sellados (se crean nuevos, no se editan).
6. **Coste:** 25–40 respuestas ≈ **1,5–3 USD**.
7. **Cierre:** criterios en verde, commit local.

## Fase 4 · Saneamiento de seguridad
1. **Entregables:** `verificar_repositorio.py` con patrón de correo **genérico** y dominios vigilados leídos de variable de entorno o archivo ignorado; manifiesto general regenerado. **Sin reescribir el historial.**
2. **Dependencias:** ninguna.
3. **Aceptación:** el dominio ya no aparece en `HEAD` (`git grep -i` = 0); el detector conserva el comportamiento: mismos hallazgos antes y después salvo el dominio, y detección de correos sintéticos de dominios arbitrarios y de los configurados; `verificar_general` 0 fallos.
4. **Pruebas:** casos positivos/negativos del patrón; comparación de resultados antes/después.
5. **Riesgos:** perder detección (mitigación: prueba comparativa); el dominio sigue en el historial (declarado, decisión del titular).
6. **Coste:** 10–15 respuestas ≈ **0,5–1 USD**.
7. **Cierre:** criterios en verde, commit local.

## Fase 5 · Eficiencia de investigación (B0 frente a B1)
1. **Entregables:** procedimiento de recuperación selectiva (clausura de dependencias por identificador sobre el registro de la Fase 2); 8 tareas de solo lectura con respuesta de referencia y conjunto mínimo de evidencia **fijados antes** desde el registro; script de medición (tokens de la transcripción, coste estimado por pesos, latencia, cobertura, exactitud, omisiones críticas, citas inexistentes); informe comparativo.
2. **Dependencias:** Fase 2 (índice) y, para la medición de coste, aclarar qué mide el indicador de reutilización de contexto de la herramienta (hoy no se extraen conclusiones de él).
3. **Aceptación (fijada antes):** B1 ≥ B0 en exactitud y cobertura, **0 omisiones críticas adicionales**, menos tokens de contexto; si B1 pierde en rigor, **no se adopta** aunque ahorre. n=8 por condición: solo comparación descriptiva con todos los datos.
4. **Pruebas:** tareas con respuesta conocida, orden aleatorizado con semilla registrada, sesión nueva por ejecución, mismo modelo y parámetros.
5. **Riesgos:** las tareas las diseña el equipo que propone B1; n pequeño; dependencia de la calidad del registro; coste de las ejecuciones B0.
6. **Coste:** 16 ejecuciones ≈ 10–16 USD (B0 ≈ 1–2 USD cada una, B1 ≈ 0,2–0,5) + 3–5 USD de preparación; **reducida a 5 tareas ≈ 7–11 USD**.
7. **Cierre:** informe con datos completos y decisión explícita adoptar/no adoptar.

## Totales y control
Total estimado **≈ 21–37 USD** (central ≈ 28) y ≈ 190–290 respuestas; base: ≈ 0,06 USD/respuesta observado (estimación de reparto, no factura). Tope propuesto **35 USD**; al 80 % se informa y se detiene lo no esencial. Cada fase: commit local, resumen versionado y sesión nueva para no arrastrar contexto. **Cierre de la consolidación:** criterios de las fases autorizadas en verde, informe con cifras antes/después y dictamen explícito; las ideas nuevas van a una lista de espera, no a esta fase.

## Decisiones que necesito
1. ¿Autorizas solo la **Fase 1** ahora (y cuánto de ella: con o sin ejecutar el experimento M10)?
2. ¿Tope de 35 USD para toda la consolidación, o presupuesto solo para la Fase 1 (≈ 5 USD)?
3. ¿Commit local de los documentos de consolidación (siguen sin commit)?
4. Para Fase 3 y 5, decisiones pendientes: modo del manifiesto interno; Fase 5 de 8 o 5 tareas.
