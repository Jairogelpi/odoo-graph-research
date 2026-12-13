# INV-01.01.10.05 · Selección arquitectónica y especificación definitiva de Odoo Graph Core v0.1
**Estado:** especificación publicada. **No se implementa el producto.** Sin material privado del benchmark; el bloque B se cita solo en agregado.
|Entregable|Documento|
|---|---|
|Decisión arquitectónica (ADR)|[ADR_0001](ADR_0001_Arquitectura.md)|
|Síntesis científica de la fase 10|[Síntesis](Sintesis_cientifica_fase10.md)|
|Especificación formal definitiva|[Especificación formal](Especificacion_formal_definitiva.md)|
|Arquitectura lógica / física|[Lógica](Arquitectura_logica.md) · [Física y stack](Arquitectura_fisica.md)|
|Modelo de datos|[Modelo de datos](Modelo_de_datos.md)|
|Contratos de componentes|[Contratos](Contratos_de_componentes.md)|
|Especificación de API|[API](Especificacion_API.md)|
|Observación y reconciliación|[Estrategia](Estrategia_observacion_reconciliacion.md)|
|Protocolo de aceptación|[Protocolo](Protocolo_aceptacion.md)|
|Plan incremental|[Plan](Plan_incremental.md)|
|Matriz requisito → componente → prueba|[Matriz](Matriz_requisito_componente_prueba.md)|
|Limitaciones|[Registro](Registro_limitaciones.md)|
|Cierre de la fase fundacional|[Propuesta](Propuesta_cierre_fase_fundacional.md)|
## Resumen
Arquitectura **híbrida con una sola fuente de verdad**: almacén relacional canónico (PostgreSQL, append-only), observaciones inmutables, relaciones n-arias con roles en tabla genérica, proyección de multigrafo reconstruible, semántica de Belnap con ocho estados de respuesta explícitos y consultas estructuradas. Stack inicial: PostgreSQL + Python + proyección en memoria; Rust y motores adicionales, solo ante una necesidad medida.
## Qué respalda y qué no
Respalda: identidad cualificada, abstención explícita, reconstrucción y determinismo (pruebas públicas). **No respalda**: superioridad experimental de la arquitectura ni de ninguna candidata, validación independiente, validación de Odoo en general, garantías temporales ni de escala.
Se detiene aquí. Siguiente paso, si el titular lo autoriza: Incremento 1 del plan.
