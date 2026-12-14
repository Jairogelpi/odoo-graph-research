# Fase 3 · Reproducibilidad pública · definiciones, alcance y límites

## Niveles de verificación
| Nivel | Qué contiene | Quién lo ejecuta |
|---|---|---|
| Repositorio científico público | código, protocolos, resultados públicos, registro de conocimiento (`registro/`) | cualquiera |
| Manifiesto público | `INV-01.01.10.08/Manifiesto_publico.sha256`: SHA-256 de los archivos versionados | cualquiera |
| Verificador público | `python INV-01.01.06.05.05.04/verificar_general.py --publico` | cualquiera, desde un clon |
| Entorno interno | repositorio de producto, pilotos, fuentes no publicadas | titular |
| Manifiesto interno cifrado | inventario y hashes privados, **fuera** del repositorio público (ver `Manifiesto_interno_cifrado.md`; no generado) | titular |
| Verificador interno | `verificar_general.py` sin argumentos y los verificadores con dependencias privadas, con acceso autorizado | titular |

## Definiciones
- **Integridad criptográfica:** cada archivo versionado tiene el hash registrado en el manifiesto. Demuestra que el contenido no cambió; **no** demuestra que sea correcto ni que su resultado sea reproducible.
- **Reproducibilidad pública:** un tercero que solo dispone del clon público ejecuta los verificadores y obtiene el diagnóstico declarado (OK o NO_COMPROBADO_PÚBLICO por dependencia declarada), sin acceso a material privado.
- **Reproducibilidad interna:** la comprobación que solo puede hacerse con material no publicado; la realiza el titular y no se presenta como reproducible por terceros.
- **Dependencia privada:** material no publicado necesario para un verificador concreto; figura en `Dependencias_privadas.json` (lista cerrada) y se nombra solo por categoría.

## Estados
OK · FALLO · NO_COMPROBADO_PÚBLICO · ERROR_ENTORNO · AVISO (definidos en `Criterios_F3.md`). Una dependencia **pública** ausente o alterada es FALLO; nunca NO_COMPROBADO_PÚBLICO.

## Qué puede comprobar un tercero
| Resultado | Cómo |
|---|---|
| Integridad de todos los archivos versionados | manifiesto público |
| 9 verificadores históricos + `verificar_rev1`, `verificar_clasificacion_K`, `verificar_registro`, batería y prueba complementaria de la Fase 2 | ejecución directa (OK) |
| Seguridad de publicación y enlaces | `verificar_repositorio.py` |
| 6 verificadores con dependencia privada | **no reproducible**: queda NO_COMPROBADO_PÚBLICO; solo evidencia documental y la comprobación interna del titular |
| Licencia, copia cifrada y acceso efectivo con identidad no autorizada | pendientes del titular; no verificables por terceros |

## Dependencias privadas (por categoría)
| Verificador | Categoría que le falta |
|---|---|
| `INV-01.01.06.05.05.04/verificar_general.py` (modo interno) | inventario y evidencia no publicados; su equivalente público es `--publico` |
| `INV-01.01.06.07.03` · `07.04` · `07.05` · `07.06` `/verificar_referencias.py` | código fuente de terceros no redistribuido |
| `INV-01.01.06.07.07/verificar_evidencias.py` | capturas de pilotos no publicadas |

## Manifiesto público: alcance y exclusiones
Incluye todo archivo versionado (`git ls-files`) con hash sobre contenido con fin de línea normalizado a LF (texto) o sobre los bytes (binarios). Excluye: el propio manifiesto, `Informe_Fase3.md` y `resultados_F3.json` (se generan después de comprobar el manifiesto). Debe regenerarse (`python -B generar_manifiesto_publico.py`) cuando cambie cualquier archivo versionado; un manifiesto desactualizado se diagnostica como FALLO a propósito. Los manifiestos y documentos sellados no se modifican; solo se regeneró `Manifiesto_general.sha256` porque cambió `verificar_general.py` (+2 líneas para `--publico`).

## Limitaciones
1. El manifiesto prueba integridad frente a la copia versionada; no hay firma criptográfica ni sellado de tiempo.
2. «Sin FALLO» no equivale a «verificado científicamente».
3. Los verificadores se ejecutan en el propio clon; si un verificador futuro escribiera en el árbol, el verificador público lo señala como AVISO.
4. La clasificación NO_COMPROBADO_PÚBLICO exige que todas las evidencias del fallo mencionen elementos de la lista declarada; es una heurística sobre texto de salida.
