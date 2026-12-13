# Informe · INV-01.01.06.07.08 · Síntesis formal de los campos relacionales y consolidación del modelo de campo

12 de diciembre de 2026. Sin experimentos nuevos, sin modificar Odoo, sin implementar componentes. Documentos: [Modelo de campo](Modelo_campo.md) · [Modelo de relación](Modelo_relacion.md) · [Catálogo operacional](Catalogo_operacional.md) · [Catálogo de propiedades](Catalogo_propiedades.md) · [Matriz de evidencias](Matriz_evidencias.md) · [Matriz de requisitos](Matriz_requisitos.md) · [Contradicciones y límites](Contradicciones_limitaciones.md) · [Cobertura de la fase 06](Cobertura_fase06.md) · [Propuesta de fase 07](Propuesta_fase07.md) · [Preguntas](Preguntas.md) · [Requisitos nuevos](Requisitos_candidatos.md) · [Inventario](Inventario.md).

## 0. Aceptación y registros obligatorios

- INV-01.01.06.07.07 se acepta **dentro de su alcance experimental**. 07.07·H17a permanece **refutada**; su explicación causal (un `search` dentro de `modified` fuerza el vaciado previo) es **hipótesis no contrastada** (K111, Q71).
- **Capturar una excepción empresarial no garantiza una reversión efectiva** (K115). El resultado de `_check_company` es local, de un caso y de una transacción en que la excepción se capturó y se confirmó; no afirma que las peticiones normales de Odoo confirmen operaciones fallidas.
- La serie **no fue una evaluación ciega** (K114): predicciones fijadas desde el mismo código y pilotos previos con resultados cercanos. 21/22 mide respaldo de las hipótesis del protocolo.
- Preguntas generales abiertas: Q23–Q78. Con respuesta local parcial y no evaluadas se distinguen en la [Cobertura](Cobertura_fase06.md). Q-S15 y Q44 no investigadas.

## 1. Auditoría del conocimiento (K01–K112)

Resultado en [Contradicciones y límites](Contradicciones_limitaciones.md) (K113):
- **7** contradicciones/refinamientos/correcciones registrados (C-1…C-7), de los cuales una refutación parcial (C-1), un refinamiento (C-2), una promoción (C-3) y una corrección (C-4).
- **6** grupos de duplicados conceptuales, resueltos con una ficha canónica y alias; **ningún K se borra ni se reasigna**.
- Generalizaciones no respaldadas: se acotan K104, K109, K111 a su instalación y casos.
- Dependencias: el bloque 06.07 depende de 06.07.01 (K70–K74); 06.07.07 contrasta K75–K103; lo experimental de `related` (K65–K69) y de búsqueda (K45–K51) son independientes del bloque relacional.

## 2. Modelos

- **Campo:** 16 dimensiones (D1–D16), 9 comunes y varias específicas por tipo; metadato de evidencia incluido (D16).
- **Relación:** cinco estados (declarada, efectiva, persistida, observada, autorizada) y 15 dimensiones por mecanismo. No se reduce a una arista: PK por tabla, colecciones que omiten conexiones persistidas, tres canales de borrado y efectos derivados sin llamada al registro afectado.
- **Operacional:** 13 familias; intención ≠ ejecución ≠ resultado; siete estados de una operación (REQ-REL-32).
- **Evidencia:** ocho clases. De 112 afirmaciones: 71 DC, 26 RL, 6 CE, 2 RF, 4 DO, 1 RE, 1 HI, 1 DE (K01–K112; la matriz añade K113–K115, de síntesis).

## 3. Lo que condiciona el producto (síntesis)

|Conocimiento|Consecuencia|Evidencia|
|---|---|---|
|Identidad lógica ≠ física (PK por tabla)|el grafo guarda campo y tabla por separado|K105|
|Colección observada ⊂ persistida|las consultas declaran su universo|K108|
|Orden efectivo ≠ solicitado|compilar con verificación posterior|K107|
|Cascada física sin métodos del hijo|análisis de impacto con tres canales|K109|
|Recálculo sin llamada|observar efectos derivados|K110|
|Validación puntual; excepción sin reversión demostrada|contrato transaccional y verificación del estado final|K111, K115|

## 4. Requisitos

32 identificadores REQ-REL (más REQ-CONS-01) agrupados por finalidad en la [Matriz](Matriz_requisitos.md); **uno nuevo** (REQ-REL-32, amplía REQ-REL-27 y REQ-REL-30). Redundancias resueltas por referencia cruzada.

## 5. Fase 07

Alcance propuesto en [Propuesta](Propuesta_fase07.md): topología agregada a nivel de modelo, contraste de tres fuentes a escala de instalación, propiedad por módulo, herencia por delegación y relaciones sin FK. Sin repetir Many2one/One2many/Many2many ni comandos.

## 6. Límites

Esta fase no añade evidencia: reorganiza la existente. Nada se promueve de nivel. Pendientes del titular: copia cifrada de recuperación y comprobación del aislamiento con identidad no autorizada.
