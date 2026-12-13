# Reconciliación histórica (INV-00.04)
**Alcance real:** se revisaron el [índice y la auditoría de INV-00.03](../INV-00.03/Informe.md) (74 documentos indexados, todos presentes en la máquina del titular y fuera del repositorio), el consolidado [CONSOLIDADO_INV-00_a_INV-03.03](../../odoo-enterprise-docker/proyecto_odoo/INV-03.03_trabajo/entregables/CONSOLIDADO_INV-00_a_INV-03.03.md) y los informes NV-03.2.2 y NV-03.2.3. **No se re-ejecutó nada ni se verificó cada cifra**: se citan como declaradas por esas fuentes. Las series L, VC, RC1, OBS, Rebind, GEN-01 y CMP-01 están **indexadas pero no revisadas** en esta auditoría.
## 1. Estado de las fuentes
|Serie|Documentos indexados|Revisado en INV-00.04|Observación|
|---|---|---|---|
|INV-00 … INV-03.03 (proyecto Odoo)|49 (A1–A49)|consolidado + índice|resultados negativos conservados abajo|
|L (agentes y decisiones)|6 (A50–A55)|no|pendiente|
|NV / Odoograph (specs 001–007)|13 (A56–A68)|NV-03.2.2, NV-03.2.3 (de 13)|resto pendiente|
|Rebind|6 (A69–A74)|no|pendiente; el directorio `rebind/` local no se publica|
|GEN-01, CMP-01|sin entrada propia en el índice|no|clasificación AUD-02 pendiente|
|VC, RC1, OBS|solo menciones en el índice|no|pendiente|
|**122 requisitos históricos (R-001…R-122)**|—|**no localizados**|0 coincidencias de `R-NNN` en los 74 documentos; hace falta la fuente original (H-12)|
## 2. Lo que se conserva (resultados negativos y restricciones, según el consolidado)
|Tema|Resultado histórico declarado|Condiciona la arquitectura|
|---|---|---|
|Generalización|el enrutador y el motor IR **no generalizaron** a necesidades desconocidas (0/40, INV-02.05)|el núcleo no debe suponer que una capacidad compilada cubre peticiones nuevas|
|H11 (adquirir capacidades reduce inferencia)|**refutada**; 35–53 % de reutilizaciones incorrectas|no justificar el núcleo por ahorro de inferencia|
|H11-V (reutilización verificada)|**refutada**; 38 % incorrectas, coste ≈ 2,3×|idem|
|Compilador de capacidades|solo dentro del catálogo y para publicaciones propias; estructuras no cubiertas|el compilador no es una capacidad general|
|Sandbox|filtro AST = lista negra; solo lectura impuesta por el envoltorio de laboratorio; «no apto para producción»|no reutilizar como frontera de seguridad|
|Seguridad de la confianza|`inv0303_trust`: firmante suplantable, evidencias sin aislamiento por compañía, parámetros certificados no aplicados|bloqueo para ejecutar operaciones (conocimiento ≠ autoridad)|
|Atribución|identidad de agente y autoría completa no demostradas (INV-00.03 §2)|procedencia ≠ atribución|
|Recuperación|rollback acotado; restauración de laboratorio|la recuperación debe tratarse como requisito, no como supuesto|
|NV-03.2.2/3|la citación literal no implica el filtro; cero estados no es consistencia; nodos huérfanos; el extractor solo cubre listados de contactos; abstención 4/4; oráculo acotado a una entidad|contrato de observación: una cita auténtica no prueba la afirmación; estados desconocidos explícitos|
|Nunca medido|ahorro de horas frente a la personalización convencional|no afirmarlo|
## 3. Requisitos derivados de los antecedentes (nuevos, no incorporados automáticamente)
Se proponen **como hipótesis a contrastar**, no como decisiones: separar conocimiento de autoridad (SEC); cero estados ≠ consistencia (REQ-AUD-04); abstención explícita ante lo desconocido (REQ-OBS-03); no equiparar procedencia con atribución.
## 4. Pendiente
Revisar L, Rebind, VC, RC1, OBS, GEN-01, CMP-01 y las 11 specs restantes de NV; localizar los 122 requisitos; clasificar GEN-01/CMP-01 (AUD-02); detectar duplicidades (AUD-03). **Requiere que el titular indique las fuentes o autorice una revisión acotada.**
