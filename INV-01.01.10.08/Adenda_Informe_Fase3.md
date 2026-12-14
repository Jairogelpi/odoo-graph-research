# Adenda al informe de la Fase 3 · corrección de la clasificación NO_COMPROBADO_PÚBLICO

Commit de la corrección: **`4cc1477`** (sobre `056780e`, que se conserva intacto, igual que `Criterios_F3.md`, `resultados_F3.json` con el 10/10 del intento 2 y el 7/10 del intento 1 descrito en el informe). Verificado: `Criterios_F3.md` coincide con su manifiesto de congelación; `git diff 056780e HEAD` sin cambios en esos dos archivos; `INV-01.01.10.05` sin cambios desde `114e9e0`.

## Defecto (limitación 1 del informe) y reproducción previa a la corrección
La regla de `82cab77` marcaba NO_COMPROBADO_PÚBLICO si cada línea de evidencia contenía **como subcadena** el nombre de un elemento privado. Reproducción con `pruebas_clasificacion_F3.py --solo-v1`, antes de tocar el código: **16 de 19 escenarios mal clasificados**, entre ellos **las 13 rutas públicas** con «Fuentes» en el nombre (`…/Fuentes.sha256`, `INV-00.03/Fuentes_SHA256.txt`), un archivo público sintético con «Piloto» en el nombre y el caso de dependencia pública y privada ausentes a la vez. En todos, el resultado debía ser FALLO y se obtenía NO_COMPROBADO_PÚBLICO. El resultado global ya era FALLO por el manifiesto; el defecto afectaba al diagnóstico individual.

## Corrección
`verificacion_publica.clasificar`: se extraen de cada línea de evidencia las rutas normalizadas (destino de «enlace A -> B»; sin prefijo del clon) y se aplican reglas explícitas, por línea:
1. ruta pública ausente o alterada (según el manifiesto) ⇒ **FALLO**, aunque aparezca junto a una privada ausente;
2. ruta no versionada y no declarada ⇒ FALLO (dependencia desconocida);
3. línea sin ruta privada declarada ⇒ FALLO;
4. ruta privada declarada **presente** y aun así falla ⇒ FALLO;
5. solo si todas las líneas citan rutas privadas declaradas y ausentes ⇒ NO_COMPROBADO_PÚBLICO.
Los elementos de `Dependencias_privadas.json` son ahora **nombres exactos de componente de ruta**, no subcadenas; `Pilotos` se declaró explícitamente junto a `Piloto`. No se amplió la lista salvo ese nombre exacto (ya cubierto por `.gitignore`).

## Resultados
| Prueba | Resultado |
|---|---|
| Complementarias (S1 `Fuentes.sha256` ausente · S2 público con «Piloto» · S3 privada ausente · S4 pública y privada ausentes · S5 desconocida · S7 las 13 rutas · S8 enlace desde archivo público presente · S6 los seis verificadores con sus salidas reales) | **20/20**; un primer ensayo de S6 falló (leía «Informe.md» de «enlace Informe.md -> …» como dependencia) y se corrigió tratando solo el destino del enlace como dependencia, antes de cerrar |
| Regresión de la batería congelada T1–T10 sobre `4cc1477` (`resultados_F3_regresion.json`) | **10/10**; T2: OK 23 · NO_COMPROBADO_PÚBLICO 7 · AVISO 1 · 0 FALLO; T7: los 6 exactos |

Una dependencia pública obligatoria ausente o alterada produce ahora FALLO en el diagnóstico individual (S1, S2, S4, S7) y en el global (manifiesto, T5/T6).

## Limitaciones residuales
La extracción de rutas es un análisis de texto de la salida de cada verificador: una ruta citada con un formato no previsto se considera desconocida y da FALLO (error en el lado seguro, pero puede exigir ampliar la extracción). Un verificador con dependencia privada que falle por un motivo ajeno y no cite rutas también da FALLO. Sin revisión independiente.

## Coste
Fase 3 completa ≈ **2,6 USD estimado** (55 respuestas desde la autorización, ≈ 4,1 % del peso de la sesión), **cota inferior**: la transcripción puede no incluir las últimas respuestas y no se puede comprobar el coste efectivo; el margen frente a los 3 USD autorizados es pequeño y no queda garantizado.
