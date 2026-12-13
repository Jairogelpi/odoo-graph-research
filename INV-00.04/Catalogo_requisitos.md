# Catálogo unificado de requisitos (INV-00.04)

Generado por [catalogo_requisitos.py](catalogo_requisitos.py) desde los .md versionados ([CSV](Catalogo_requisitos.csv)). **La clasificación es provisional y por familia** (REGLAS en el script); no sustituye la reconciliación individual (AUD-01). No hay requisitos «rechazados» todavía. «Obligatorio v0.1» no obliga a implementar el producto: v0.1 = núcleo estructural y de solo lectura ([09.01](../INV-01.01.09.01/Arquitectura_adquisicion.md)).

**Total: 80 identificadores** (69 con texto individual localizado; 11 sin él). Por clase: {'Pendiente de validación': 8, 'Obligatorio v0.1': 28, 'Obligatorio para extensibilidad': 35, 'Fase posterior': 9}.

|Familia|Clase|n|Criterio|
|---|---|---|---|
|CAU|Pendiente de validación|3|causal; separado hasta AUD-01|
|CONS|Pendiente de validación|1|sin texto localizado|
|FIS|Obligatorio v0.1|11|representación física|
|INV|Pendiente de validación|4|invariantes empresariales (AUD-04)|
|OBS|Obligatorio para extensibilidad|1|contrato de observación|
|OBS|Obligatorio v0.1|8|contrato de observación|
|REL|Obligatorio para extensibilidad|27|semántica de relaciones y operaciones; REL-01..04 V01|
|REL|Fase posterior|1|semántica de relaciones y operaciones; REL-01..04 V01|
|REL|Obligatorio v0.1|4|semántica de relaciones y operaciones; REL-01..04 V01|
|SEC|Obligatorio para extensibilidad|7|conocimiento ≠ autoridad; bloquea ejecutar operaciones|
|SRCH|Fase posterior|8|búsqueda|
|TOP|Obligatorio v0.1|5|topología estructural|

## Requisitos nuevos de esta auditoría (propuestos)
|ID|Requisito|Clase|
|---|---|---|
|REQ-AUD-01|Consistencia temporal: las capturas de una misma observación comparable declaran su ventana temporal y el modo de consistencia (instantánea única, secuencial, concurrente); una contradicción solo se interpreta como tal si la consistencia lo permite.|V01|
|REQ-AUD-02|La revisión de una observación distingue: versión de Odoo, módulos, código de módulos (huella), personalizaciones/campos manuales, estructura física y momento; el digest de módulos no basta.|V01|
|REQ-AUD-03|El reconciliador compara definiciones efectivas (columnas, método, predicado, validez) y no solo nombres ni comentarios; distingue esquemas.|V01|
|REQ-AUD-04|Toda verificación declara su tipo (integridad documental, reproducibilidad, validez científica, seguridad) y distingue «no comprobado» de «correcto».|V01|
|REQ-AUD-05|Distinguir propiedad declarada en el código de propiedad efectiva en el registro (p. ej. `ondelete`) y conservar ambas procedencias.|EXT|
|REQ-AUD-06|El núcleo debe poder incorporar vistas, automatizaciones y agentes sin rediseñar la identidad ni la procedencia.|EXT|
