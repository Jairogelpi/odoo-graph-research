# Fase 2 · Informe final · Registro estructurado de conocimiento

Estado: **cerrada localmente, sin publicar.** Criterios y batería congelados antes de implementar (`a1e08c1`; `Manifiesto_congelacion_F2.sha256`, sin cambios). Los documentos originales siguen siendo la fuente de autoridad; el registro es derivado y se regenera con `python -B registro/importar_registro.py`. Sin LLM, solo biblioteca estándar.

## Resultados frente a los criterios congelados
| Criterio | Resultado |
|---|---|
| C1 correspondencia 1:1 | K 183/183, Q 122/122, REQ 86/86 (391 entidades históricas), Q-S 16/16, comprobado con extracción independiente en el verificador |
| C2 sin pérdidas silenciosas | Texto de cada fila K y de cada definición recuperable y comprobado contra la línea fuente; 12 redacciones en 5 filas K, todas declaradas (destinos de enlace no publicados) |
| C3 sin duplicados | 0 `clave` y 0 `rel_id` duplicados |
| C4 referencias | 0 inválidas; 2 extremos no resueltos declarados (`ambigua`) |
| C5 batería | **18/18 defectos detectados con su código; 0/5 falsos positivos** |
| C6 reproducibilidad | dos importaciones en directorios distintos: 10 archivos idénticos byte a byte entre sí y con lo versionado |
| C7 informe cuantitativo | `cobertura.json` y este documento |
| C8 sin reclasificación | `clase`, `nivel_declarado`, `resultado_hipotesis`, `disponibilidad_evidencia` iguales a `Clasificacion_K.csv` (43/51/79/5/5) |
| C9 sin contenido confidencial | 0 coincidencias de los patrones congelados en el registro público |
| C10 sellados | `INV-01.01.10.05` sin cambios desde `114e9e0` |
| C11 ciclos | 0 ciclos en `depende_de` y `requisito_origen`; los ciclos en `cita` se aceptan (control C02) |
| C12 Q posteriores | Q-M10-1..5 en `Q_posteriores.jsonl`, fuera de las 122 |

## Métricas
Entidades: K 183 · Q 122 (+5 posteriores) · Q-S 16 · REQ 86 · H 87 recuperadas · protocolos 21 · evidencias 85. Relaciones: 159 (`evidenciada_por` 89, `depende_de` 46, `cita` 11, `requisito_origen` 8, `refuta` 5).
Definiciones: K 183 definidas; Q 118 definidas y 4 pendientes (Q98–Q101); REQ 7 definidas y **79 pendientes de recuperar**; Q-S 15/1; H 86/1 (H17 sin posición de definición). 167 K no tienen columna Límite: se representan como `desconocido` con motivo, sin inventar contenido.

## Limitaciones (no ocultar)
1. **H:** no hay inventario autoritativo. Identidad `(carpeta, id)` y «definición» se infieren por patrón de línea; muchas líneas de informes y matrices son referencias. Cobertura: 9 carpetas, 34 ids distintos. No se resuelven referencias a H salvo las hipótesis refutadas citadas en su fila.
2. **Q con definición:** 118 por patrón de fila en cualquier documento, **incluidas copias históricas `Corte_anterior`**; solo 35 tienen fila propia en el `OPEN_QUESTIONS.md` vigente (la auditoría anterior daba 36). Por eso la «definición» es el texto original en su procedencia exacta, no un texto normalizado.
3. **REQ:** 79 de 86 sin definición recuperable; permanecen `pendiente_de_recuperar`. Los REQ definidos varios por línea no generan `requisito_origen`; las filas Q-S no generan relaciones (el esquema v1 no admite ese origen).
4. **Relaciones `cita`:** solo 11 (referencias textuales K/Q/REQ dentro de filas); el registro no pretende ser exhaustivo en citas.
5. **Controles congelados C02/C03** usan relaciones con procedencia vacía y deben pasar; por eso el verificador emite solo un AVISO ante relaciones sin procedencia. El importador siempre la incluye (159/159).
6. **Hash de procedencia** normalizado a fin de línea LF; si cambia un documento fuente, `E-PROC-HASH` indica que hay que regenerar (comportamiento intencionado).
7. D09, D12 y D16 producen además otros códigos secundarios (p. ej. `E-TEXTO-ALTERADO`); el criterio exigía el código esperado y se cumple.
8. La clasificación de enlaces (archivo/externo/no publicado) usa «rastreado por Git» como criterio de publicable; no se contrastó con la Fase 0 enlace a enlace.
9. Sin revisión independiente; el verificador reutiliza `comun.py` (redacción y hash) del importador, aunque extrae las correspondencias de forma independiente.

## Coste
≈ 1,1 USD estimado (12 respuestas registradas tras la autorización, ≈ 1,7 % del peso de la sesión; cota inferior porque la transcripción puede no incluir las últimas respuestas). Tope autorizado: 7 USD. No superado.

## Dictamen
**Fase 2: CUMPLE sus criterios congelados (C1–C12), con las limitaciones anteriores.** El registro es utilizable como base de consulta para la Fase 5, no como sustituto de los originales. No se iniciaron las Fases 3–5 ni el Incremento 2; la Fase 2 no está publicada.
