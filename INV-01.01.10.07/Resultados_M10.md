# Resultados del experimento M10 (memoria de la ingesta)

Protocolo, código y análisis congelados **antes** de ejecutar (commit `Fase 1: protocolo, codigo y analisis del experimento M10 congelados…`; `experimento_M10/Manifiesto_congelacion_M10.sha256`). Datos brutos: `resultados_M10/corridas.jsonl` (57 líneas: 55 corridas válidas + 2 de calentamiento descartadas; 0 errores, 0 omitidas por memoria); análisis determinista: `resultados_M10/analisis.json`; entorno: `corridas_entorno.json` (Python 3.14.10, psycopg 3.3.10, pydantic 2.14.4, PostgreSQL 17.12 en Docker, Windows 11, 15,66 GB de RAM, 3,45 GB libres al empezar, producto `186af37`). Sin desviaciones del protocolo.

## Resultados por celda (mediana de 5 corridas; pico incremental = pico RSS en la ventana de ingesta − RSS inicial)
| Variante | N observaciones | Pico incremental (MB) [mín–máx] | CV | Pico total (MB) | Tiempo total (s) | RSS final − inicial (MB) |
|---|---|---|---|---|---|---|
| actual | 10 000 | 28 [28–29] | 1,5 % | 72 | 2,3 | 26 |
| actual | 25 000 | 66 [66–66] | 0,1 % | 110 | 5,5 | 57 |
| actual | 50 000 | 126 [126–126] | 0,1 % | 170 | 11,1 | 102 |
| actual | 100 000 | 247 [247–247] | 0,1 % | 291 | 18,6 | 189 |
| actual | 202 152 | **493 [492–495]** | 0,2 % | **537 (0,52 GiB)** | 39,1 | 365 |
| trozos 10 000 | 25 000 | 33 [33–35] | 1,9 % | 77 | 5,8 | 31 |
| trozos 10 000 | 50 000 | 40 [35–41] | 6,9 % | 83 | 9,4 | 32 |
| trozos 10 000 | 100 000 | 51 [50–52] | 1,2 % | 95 | 23,0 | 38 |
| trozos 10 000 | 202 152 | 86 [60–87] | **12,8 %** | 130 | 48,7 | 48 |
| trozos 50 000 | 100 000 | 136 [135–136] | 0,3 % | 180 | 19,7 | 106 |
| trozos 50 000 | 202 152 | 159 [159–171] | 3,5 % | 203 | 57,6 | 123 |

## Hipótesis (criterios fijados antes)
| H | Criterio | Resultado | Veredicto |
|---|---|---|---|
| H1 | actual: crecimiento lineal, R² ≥ 0,95, pendiente > 0 | pendiente **2,42 MB por 1 000 observaciones**, R² = 0,99998 (25 corridas) | **Cumple** |
| H2 | N ≥ 100 000: pico de trozos(10 000) ≤ 50 % del de actual; pendiente ≤ 25 % | razones 0,21 (100 k) y 0,17 (202 k); razón de pendientes 0,11 | **Cumple** (R² de trozos = 0,92: su crecimiento no es limpiamente lineal) |
| H3 | mismo hash de observaciones y recuentos que actual; 0 divergencias | 1 hash distinto por N en los 5 N (incluye ambas variantes); divergencias totales 0 | **Cumple** |
| H4 | N ≥ 100 000: tiempo trozos(10 000) ≤ 1,25 × actual | 1,242 y 1,247 | **Cumple por margen mínimo (0,003)**: sin margen para ruido |
| H5 | CV por celda < 10 % | CV máximo 12,8 % en trozos(10 000), N = 202 152 (corrida 1: 60 MB; las otras 4: 85–87 MB) | **No cumple** en 1 celda de 11 |

**Notas de interpretación.** (1) H5 falla en una celda: no se interpreta ninguna diferencia menor que el rango de esa celda; la diferencia H2 (86 frente a 493 MB) lo supera con holgura. (2) La corrida atípica (60 MB) es la corrida 1 de su celda; su causa **no se ha investigado**. (3) El texto de H4 no precisaba la variante; el análisis congelado evaluó trozos(10 000). Para trozos(50 000) la razón de tiempo es 1,06 (N = 100 000) y **1,47** (N = 202 152), esta última **fuera** del umbral que se habría aplicado; se informa sin reinterpretar el criterio. (4) La base de datos creció más con la variante por trozos (223 frente a 191 MB a N = 202 152) con el mismo contenido (H3): causa **no investigada**. (5) La memoria del contenedor PostgreSQL (muestreo burdo cada ~1 s; máximos 409–472 MB) no tiene criterio de decisión. (6) Tras la ingesta actual el RSS no vuelve al inicial (+365 MB a N = 202 152): comportamiento del asignador, no probado como fuga.

## Conclusión (solo dentro del alcance evaluado)
- **Medido:** en esta máquina (Windows 11, Python 3.14.10) la ingesta actual de una captura de hasta **202 152 observaciones** del contrato público tiene un pico RSS de **≈ 0,52 GiB** y crece ≈ **2,42 MB por 1 000 observaciones** (lineal, R² = 0,99998, variabilidad ≤ 1,5 %). Por la regla fijada (pico ≤ 2 GiB y H1 cumplida): **en este alcance no se requiere límite ni procesamiento por lotes.**
- La variante por trozos de 10 000 produce **el mismo conjunto persistido** (H3) con ≈ 17–20 % del pico, con un coste de tiempo del orden del 25 % más; es una **alternativa equivalente con menor memoria**, no adoptada (D-5).
- **No se resuelve:** (a) la **causa** de la detención del sistema durante la aceptación del clon: ese proceso mantenía las 4 capturas (634 647 observaciones) y las estructuras de investigación a la vez, lo que este experimento **no** midió; la memoria libre en aquel momento era ≈ 3,9 GB. Es una hipótesis plausible, no demostrada. (b) Cualquier valor fuera de N ≤ 202 152, otro contrato, otra versión o plataforma, concurrencia o memoria del servidor PostgreSQL. **No se extrapola.** M10 queda **resuelto solo para la ingesta de una captura de ≤ 202 152 observaciones y abierto para el resto**.
- Corrección: `docs/Limitaciones_I1.md` del producto afirma que «la captura mayor pública tiene ~260 k observaciones»; la cifra medida es **202 152**. El documento del producto no se ha modificado (commit `186af37` cerrado); queda como errata a corregir en el producto.
- Hallazgo lateral: el exportador falla con conexiones autocommit (INCOMP-2).
