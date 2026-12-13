# Informe · INV-00.04 · Auditoría de suficiencia científica, reproducibilidad y preparación de Odoo Graph Core

13 de diciembre de 2026. Auditoría local del repositorio de trabajo y de la versión publicada (385 archivos). **No se repitieron experimentos del ORM, no se tocó Odoo, no se investigaron Q-S15 ni Q44, no se publicó nada nuevo** (los cambios están solo en el disco local). Documentos: [Inventario](Inventario.md) · [Matriz de reproducibilidad](Matriz_reproducibilidad.md) · [Registro de hallazgos](Registro_hallazgos.md) · [Revisión de verificadores](Revision_verificadores.md) · [Evaluación del analizador](Evaluacion_analizador.md) · [Matriz de extractores](Matriz_extractores.md) · [Reconciliación histórica](Reconciliacion_historica.md) · [Catálogo de requisitos](Catalogo_requisitos.md) · [Benchmark](Benchmark_representacion.md) · [Matriz de bloqueos](Matriz_bloqueos.md) · [Decisión GO/NO-GO](Decision_GO_NOGO.md).

## 1. Resumen
La auditoría externa se **confirma en lo esencial** y se amplía: 20 hallazgos (3 críticos, 8 altos). El más grave no estaba en la lista: **los hashes de los manifiestos no se reproducían desde un clon** (H-01) porque 224 de 385 archivos difieren entre el repositorio y el disco por la conversión de fin de línea; se corrigió localmente. No se hallaron credenciales ni términos sensibles en los 386 archivos ni en el historial.
**Decisión:** fase 10 **GO condicionado** (benchmark aprobado + conjunto reservado + autorización de publicar la corrección); implementar v0.1 **NO-GO**; operaciones empresariales **NO-GO**. Lista de preparación: 3 sí, 3 parciales, 1 no ([detalle](Decision_GO_NOGO.md)).

## 2. Recuentos verificados (cifras de la auditoría externa)
|Cifra|Externa|Verificada|Explicación|
|---|---|---|---|
|Archivos publicados|385|**385**|`git ls-files` antes de esta auditoría|
|Entradas del manifiesto general|266|**266** (únicas)|—|
|Entradas presentes en GitHub|221|**221**|—|
|Entradas ausentes|45|**45**: todas de `Pilotos/`/`Piloto/` (existen en local)|el manifiesto las lista aunque el repositorio las excluye (H-02)|
|Publicados fuera del manifiesto|164|**164**|investigaciones anteriores (24 carpetas) y 4 de la raíz|
|`Fuentes/` / `Confidencial/` publicados|0 / 0|**0 / 0**|—|
Además: 247 archivos solo locales (202 restringidos, 45 pilotos). Clasificación y desglose en [Inventario_completo.csv](Inventario_completo.csv) (la clasificación es una heurística por ruta).

## 3. Hallazgos principales
1. **Reproducibilidad (H-01):** corregida con `.gitattributes` (`* -text`) y renormalización; 0 diferencias entre blob y disco. **Pendiente de publicar.** La verificación v2 en copia temporal pasa los verificadores de 07.01, 08.02, 09.01 y 06.07.08.
2. **Verificadores (H-03…H-06):** el general trataba un `icacls` fallido como correcto, no analizaba `.jsonl`; el de 08.01 da un **falso positivo** si faltan las fuentes; varios abortan sin material restringido. De 5 pruebas negativas sobre históricos, 2 detectan; el v2 detecta 8 de 8. Los históricos se conservan.
3. **Analizador de 08.02 (H-07, H-08):** de 20 mutaciones sobre copias de las capturas **8 no se detectan**: índice homónimo con otra definición (4), definición física distinta con comentario intacto (2), esquemas distintos (1), y diferencias hexadecimales en la normalización post hoc. **El ejemplo de la auditoría externa (índice con otra columna) no se detectaría.** Los veredictos históricos no cambian, pero F7/F8 deben leerse como coincidencia de nombres y comentarios.
4. **Extractores (H-10, H-11):** cobertura implementada completa en 14 de 35 propiedades frente a la observabilidad teórica de 25; falta `depends`, MRO, campos no almacenados y procedencia por atributo. OB13 corregido a «efectiva».
5. **Antecedentes (H-12):** los 122 requisitos históricos **no se localizaron** en los 74 documentos indexados; solo se revisaron el consolidado INV-00→03.03 y NV-03.2.2/3; el resto sigue pendiente.
6. **Seguridad (H-15, H-18):** sin README ni licencia (README preparado; **la licencia es del titular**); copia cifrada y aislamiento efectivo siguen sin hacerse.
7. **Diseño (H-16, H-17):** consistencia temporal de capturas e identidad de revisión → nuevos REQ-AUD-01/02.

## 4. Qué se entrega
Verificador v2 (cuatro tipos separados, `NO_COMPROBADO` explícito), pruebas negativas, catálogo de 80 requisitos (clasificación provisional por familia) + 6 propuestos, benchmark de 18 problemas con hash, matriz de bloqueos y decisión. **No se creó el conjunto reservado** (debe hacerlo otra persona).

## 5. Límites de esta auditoría
No se leyó cada línea de los 385 archivos; la clasificación de archivos y requisitos es heurística; la validez científica (afirmación ↔ evidencia) no se auditó de forma individual; los resultados de los verificadores v2 son del equipo del titular (Windows, `core.autocrlf` activo); los antecedentes se citan, no se reverificaron; el benchmark fue diseñado con conocimiento de las capturas de desarrollo.
