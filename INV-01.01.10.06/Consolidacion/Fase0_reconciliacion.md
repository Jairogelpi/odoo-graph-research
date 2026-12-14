# Fase 0 · Integridad de la auditoría: reconciliación de 183 entradas K

**Causa de la discrepancia (185 frente a 183):** el informe presentó «refutadas» (2) como una quinta clase junto a demostradas/parciales/no evaluadas/sin nivel, pero K18 y K111 ya estaban contadas (K18 entre las 5 sin nivel asignable; K111 entre las 43 demostradas). Era un **error de presentación**, no de recuento de filas. No hay duplicados ni huecos en K01–K183.

**Partición exclusiva (determinista, `Clasificacion_K.csv`, una fila por K):**
| Clase | Filas |
|---|---|
| A · Nivel 4 declarado (demostrada en su alcance) | 43 |
| B · Nivel 3 (parcial: formal/documental/desarrollo/arquitectura) | 51 |
| C · Nivel 2 (estático/comprendido, sin ejecución) | 79 |
| D · No evaluada (nivel 1 o hipótesis de diseño) | 5 |
| E · Sin nivel asignable (evidencia fuera del repositorio) | 5 |
| **Total** | **183** |
Marcas ortogonales (columnas del CSV, no clases): hipótesis refutada (K18, K111); sin límite explícito (167); evidencia fuera del repo (K16–K20); enlace a archivo no publicado (K20); sin enlace a archivo (109).

**Ausente, privada o insuficiente (definiciones operativas)**
- **Evidencia ausente:** la fila declara no tener evidencia propia (K138, K145).
- **Evidencia privada/no publicada:** existe pero no es verificable públicamente: K16–K20 (fuera del repositorio), K52 (detalle bajo acceso restringido, Q-S15) y las 61 referencias de `verificar_general` a `Pilotos/`/`Fuentes/`/`../odoo-enterprise-docker` en copia pública.
- **Evidencia insuficiente:** existe y es pública pero no ejecuta lo que la conclusión afirma: clase C (reconstrucción estática de una versión), K59 (deducido de un caso), K137/K139 (diseño), y generalizaciones señaladas (K39, K57, K84, K95, K113).

**Límites:** la clasificación usa el nivel declarado en cada fila; no audita que el nivel esté bien asignado ni reclasifica nada. Cifras del informe corregidas: «sin enlace a archivo» pasa de 113 a 109. Las cifras 167/183 sin límite, 86/122 Q sin definición propia y 79/86 REQ sin definición marcada se confirman con el método descrito (la de Q cuenta filas/encabezados de `OPEN_QUESTIONS.md`; las definiciones en prosa de los informes **no** se contaron).

## Correcciones registradas (con causa)
| Cifra anterior | Corregida | Causa |
|---|---|---|
| Suma 185 | **183** | Error de presentación: «refutadas» (2) se listó como clase, pero K18 (clase E) y K111 (clase A) ya estaban contadas. Ahora es una columna independiente (`resultado_hipotesis`). |
| 113 «sin enlace a archivo» | **109 sin ningún enlace Markdown** y **113 sin enlace a archivo del repositorio** | La cifra 113 salía de mirar solo la columna de evidencia. Al verificarla con el verificador nuevo resultaron **tres definiciones distintas con conjuntos distintos**: columna de evidencia (113, incluye K20 y excluye K18), fila entera con cualquier enlace (109) y fila entera solo con archivos del repositorio (113: añade K16–K19, que solo enlazan fuera del repo). El «109 → sustituye 113» que escribí antes era incorrecto como causa y como regla: **no son la misma magnitud**. Se informan ambas con su definición; el 59,6 % del titular corresponde a la primera (109/183). |

## Dimensiones separadas en `Clasificacion_K.csv`
`nivel_declarado` (nivel que escribe la fila) · `clase_exclusiva` (A–E, partición; deriva del nivel) · `resultado_hipotesis` (`refutada` solo si la fila lo dice; **`no_registrado_en_la_fila` no significa «no refutada»**) · `disponibilidad_evidencia` (`publica` 175 · `privada` 6 [K16–K20, K52] · `ausente` 2 [K138, K145]) · `suficiencia_segun_nivel` (`ejecutada` 43 · `parcial` 51 · `sin_ejecucion` 81 · `insuficiente` 3 · `no_valorable` 5; **derivada mecánicamente del nivel**, no es una valoración nueva) · referencias documentales (`n_enlaces_archivo`, `n_enlaces_externos`, `n_enlaces_no_publicados`) · `sin_limite`. Una entrada sin enlace a archivo **no** se interpreta como sin evidencia (hay 109/113 en esa situación y su evidencia puede estar en códigos H/C o en el texto).

## Verificador
`verificar_clasificacion_K.py` (solo biblioteca estándar, determinista): cada K una vez en el registro y en el CSV, ids contiguos K01–K183, clases exhaustivas y excluyentes, recuentos esperados (43/51/79/5/5, 2 refutadas, 167 sin límite, 109 y 113), CSV idéntico a su derivación, doble derivación con el mismo hash (`842f6f21…d305`). Probado con 3 defectos inyectados (K duplicado, K faltante, clase alterada): los 3 detectados (rc=1); el CSV limpio da 0 fallos.
