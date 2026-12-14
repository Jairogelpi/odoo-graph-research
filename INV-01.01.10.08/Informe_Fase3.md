# Fase 3 · Reproducibilidad pública · Informe final

Estado: **cerrada localmente, sin publicar.** Criterios y pruebas congelados en `a9e1d85` (`Criterios_F3.md`; `Manifiesto_congelacion_F3.sha256` verifica que no cambiaron). Candidato evaluado: **`82cab77`**. El modo público es `python INV-01.01.06.05.05.04/verificar_general.py --publico`.

## Resultados experimentales (se conservan los dos intentos)
**Intento 1 · sobre `2aa264e` + manifiesto regenerado: 7/10.**
| Prueba | Resultado | Causa |
|---|---|---|
| T1 clon limpio · T3 doble ejecución · T4 N1 · T5 N2 · T6 N3 · T9 manifiesto y sellados · T10 clon sin cambios | OK | — |
| T2 verificación pública (OK 23 · FALLO 1 · NO_COMPROBADO_PÚBLICO 6 · AVISO 1) | FALLO | tabla de dependencias privadas incompleta (defecto de configuración) |
| T7 estado de los 6 (NCP = 5) | FALLO | misma causa |
| T8 modo interno (rc previo = 1, actual = 1; 1821 líneas) | FALLO | interferencia: la copia temporal de la versión previa, puesta en la misma carpeta, figuraba como fichero extra y hacía fallar ambas ejecuciones (defecto del procedimiento de prueba) |

**Intento 2 · sobre `82cab77`: 10/10** (`resultados_F3.json`): T1, T2 (OK 23 · NCP 7 · AVISO 1 · 0 FALLO · 0 ERROR_ENTORNO), T3 (31 líneas idénticas), T4, T5, T6, T7 (NCP = 6 exactos, 15 verificadores `.py` OK), T8 (1820 líneas, rc 0), T9, T10.
Conclusión correcta: **la implementación corregida supera la batería de aceptación**; no que la inicial fuera correcta ni una validación independiente.

## Modificaciones entre intentos (commit `82cab77`) y su justificación
1. `Dependencias_privadas.json`: para `verificar_general.py` (modo interno) se añadieron `Piloto` (singular) y `rebind` a `elementos_privados`. **Evidencia preexistente de que son privadas:** `.gitignore` las excluye (`**/Piloto/`, `rebind/`; último cambio `c43a566`, 2026-12-13); el patrón restringido de `verificar_repositorio.py` incluye `Pilotos?|rebind` desde `c1dc4b6` (2026-12-13); 0 de 665 rutas versionadas contienen esos nombres. No se reclasificó ningún archivo público. El fallo T2 listaba exactamente `INV-01.01.06.06.03/Piloto/*` y `rebind/README.md`.
2. `pruebas_F3.py` (T8): cada versión se ejecuta por separado y se ignoran solo las líneas de la propia huella de `verificar_general.py`, la copia temporal y la comprobación «lista exactamente…» que esa copia provoca. **Se conserva el criterio F3-8** (modo interno sin cambios de comportamiento: mismas comprobaciones y resultado): el intento 2 exige además rc 0 y 1820 líneas comparables idénticas.
3. Se regeneró `Manifiesto_publico.sha256` (665 archivos). Los criterios y los códigos de estado no se tocaron.

## Cobertura
Verificadores ejecutados en el clon: 23 OK, 6 NO_COMPROBADO_PÚBLICO (más 1 de `verificar_repositorio`: elementos no publicados por diseño), 1 AVISO (pendientes propios de `verificar_repositorio`). Manifiesto público: 665 archivos. Modo interno intacto salvo la regeneración declarada de `Manifiesto_general.sha256` (cambió `verificar_general.py`, +2 líneas); ningún otro manifiesto ni documento sellado cambió.

## Qué puede reproducir un tercero y qué no
Detalle en `Reproducibilidad_publica.md`. Puede comprobar integridad de los 665 archivos, los 9 verificadores históricos comprobables, los de la consolidación (rev.1, clasificación K, registro, batería) y la seguridad de publicación. **No puede reproducir** los 6 verificadores con dependencia privada (`NO_COMPROBADO_PÚBLICO`), ni licencia, copia cifrada ni acceso efectivo con identidad no autorizada. El manifiesto interno cifrado está **documentado, no generado**.

## Limitaciones (incluida la comprobación pedida sobre dependencias públicas)
1. **Etiqueta por verificador, agujero parcial:** el patrón `Fuentes` coincide por subcadena con 13 archivos públicos versionados (`…/Fuentes.sha256`, `INV-00.03/Fuentes_SHA256.txt`, …). Si un verificador con dependencia declarada fallara por faltar uno de ellos, podría etiquetarse NO_COMPROBADO_PÚBLICO. **El resultado global no queda oculto:** el manifiesto público marca como FALLO cualquier archivo versionado ausente o alterado (probado en T5 y T6) y el código de retorno es 1. Deducido del código y de la lista de rutas; **no probado con un caso real**. Arreglo propuesto, no aplicado: atribuir a lo privado solo las evidencias que no mencionen una ruta versionada, y añadir una prueba negativa N4.
2. Integridad sin firma ni sellado de tiempo; «sin FALLO» no es validez científica.
3. La clasificación NO_COMPROBADO_PÚBLICO es una heurística sobre texto de salida.
4. La verificación pública completa tarda unos 5 minutos (la batería de la Fase 2 se ejecuta dentro); las 10 pruebas, más de 15.
5. Sin revisión independiente.

## Coste
≈ 1,9 USD estimado (42 respuestas desde la autorización, ≈ 2,9 % del peso de la sesión; cota inferior). Tope: 3 USD. No superado.

## Dictamen
**Fase 3: CUMPLE los criterios congelados en el segundo intento (10/10), con las limitaciones anteriores y el primer intento conservado como evidencia.** No publicada; Fases 4–5 e Incremento 2 sin iniciar.
