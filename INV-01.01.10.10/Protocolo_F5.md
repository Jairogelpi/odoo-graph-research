# Fase 5 · B0 frente a B1 · protocolo CONGELADO antes de ejecutar

Última fase de consolidación. Presupuesto máximo total 21 USD. No se publica sin autorización. No se modifica `registro/`.

- **Base de ambas condiciones:** `git archive a58437a` (sin `.git`, sin este directorio ni las referencias). **B0** (procedimiento actual): documentos, sin `registro/`. **B1:** lo mismo más `registro/` y `recuperar.py`, y la instrucción de recuperación.
- **Igualdad:** `claude -p`, `claude-sonnet-5-5`, esfuerzo medium, `--safe-mode`, sin MCP, mismas herramientas (Read, Grep, Glob, Bash limitado a `python recuperar.py`), tope 1 USD por sesión, sesión nueva; orden aleatorio, semilla 20261214. Texto exacto en `arnes.py`.
- **Sin repeticiones ni descartes:** cada par tarea-condición se ejecuta una vez; un tope o error cuenta como resultado.
- **Exactitud:** fracción de puntos de `tareas.json` cumplidos, juzgados por una sesión evaluadora sin herramientas que no conoce la condición (una respuesta por llamada, orden aleatorio).
- **Cobertura de evidencia:** fracción de grupos de `evidencia` citados en la respuesta (basta una alternativa por grupo; coincidencia literal). Automática.
- **Omisión crítica:** punto marcado crítico no cumplido. **Cita inexistente:** ruta citada que no es sufijo de ningún archivo de la base ni aparece en ningún documento, línea fuera de rango, o K/Q/REQ inexistente. Automática.
- **Contexto (primaria):** tokens de entrada procesados por sesión = entrada + creación de caché + lectura de caché de todas las peticiones. Secundarias: contexto inicial, máximo, texto recuperado por herramientas. **No** son tokens facturados.
- **Económico:** `total_cost_usd` de la CLI (estimación del cliente, no factura), aparte del contexto. **Latencia:** duración de la sesión.
- **Indicador de «reutilización de contexto» de la herramienta:** su definición es **desconocida**; no se usa. Los campos `cache_read/creation` se informan como telemetría, sin inferir ahorro de ellos.
- **Adopción:** B1 solo si, en el agregado y sin omisiones críticas nuevas en ninguna tarea: exactitud ≥ B0, cobertura ≥ B0, 0 citas inexistentes en B1 y menos tokens de contexto. «Adopción limitada»: cumple solo en tipos de tarea identificables. Una omisión crítica compartida deja la tarea **no apta** en ambas. n = 8: descriptivo, sin inferencia estadística.
- **Sesgos declarados:** tareas, referencias y B1 son del mismo autor; el evaluador es el mismo modelo; `registro/` se construyó a partir del mismo corpus.
