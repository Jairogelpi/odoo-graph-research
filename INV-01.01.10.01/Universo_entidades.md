# Universo de entidades y relaciones (INV-01.01.10.01)
Criterio para decidir **qué es una entidad** (y no una propiedad, un valor o una relación): una cosa es **entidad** solo si cumple (E1) tiene identidad propia independiente de su portador, (E2) puede ser sujeto u objeto de varias relaciones o tener ciclo de vida/versiones propias, y (E3) las consultas necesitan referirse a ella directamente. Si no, es **propiedad** (atributo con valor), **valor** o **relación** (n-aria con atributos). *No se convierte automáticamente cada concepto en nodo.* El **estado epistémico** (observado, inferido, hipotético…) es un *atributo de la declaración*, no una entidad.
Clases: **O** obligatoria para v0.1 · **X** necesaria para extensibilidad (debe poder incorporarse sin rediseñar) · **P** posterior · **—** no entidad.
|Familia|Entidad/propiedad/relación (criterio)|Clase|Evidencia y requisitos|Observaciones|
|---|---|---|---|---|
|Instalación|entidad (E1–E3: raíz de alcance y de identidad local)|**O**|09.01 contrato; REQ-OBS-07, REQ-AUD-02|identidad externa a Odoo (asignada por el observador)|
|Revisión|entidad (tupla: versión, módulos, huella de código, personalizaciones, estructura, momento)|**O**|REQ-AUD-02; H-17|el digest de módulos no basta|
|Captura|entidad (bytes originales + herramienta + contexto + ventana temporal)|**O**|REQ-OBS-01/02, REQ-AUD-01|ancla de toda evidencia|
|Observación|entidad (E2: varias afirmaciones dependen de ella)|**O**|contrato 09.01|nunca se sobrescribe|
|Evidencia|entidad = contenido verificable por hash (archivo, posición)|**O**|REQ-OBS-01; B14|—|
|Módulo|entidad (pertenece a la instalación; `_modules`)|**O**|07.01; OB03|la convención `_modules[0]` ≠ autoría|
|Modelo|entidad (nombre lógico del registro)|**O**|07.01, 08.02; B01|abstracto/transitorio/concreto = propiedades|
|Clase (Python)|entidad **no observada hoy**|**X**|OB04 N; B01|se representa como `no observado`; no se inventa|
|Declaración (fuente)|entidad (fichero, línea, edición de origen)|**X**|OB09/OB19; H-15|requiere análisis de código (no existe extractor)|
|Campo|entidad (modelo, nombre); tipo, almacenado, `required`… = propiedades|**O**|07.01, 08.02; OB05–OB13|solo almacenados y relacionales extraídos|
|Método|entidad|**X**|OB07/OB30|no extraído|
|Relación lógica (many2one, one2many, many2many, reference…)|**relación con atributos** (comodelo, ondelete, columnas) y roles|**O**|07.01; B05, B06a/b|no se reifica por defecto|
|Dependencia de cálculo|**relación n-aria** (un calculado depende de varios campos a la vez)|**X**|B07; OB07|no extraída hoy|
|Objeto físico: tabla, columna|entidad (esquema, nombre)|**O**|08.02; B01, B18|el esquema es parte de la identidad local|
|Restricción, índice, secuencia, vista|entidad (definición efectiva como propiedades estructurales; comportamiento y estado separados)|**O**|08.02; B12|F7/F8 históricos comparaban nombres: no basta|
|Correspondencia lógico–física|**relación** (muchos a muchos)|**O**|B02, B03; X02/X03/X15–X17|no es función|
|Contexto|entidad (usuario/rol, compañía, idioma, modo)|**X**|contrato; OB31|solo el rol de lectura se observó|
|Operación|entidad (intención, ejecución)|**X**|B15; 06.07.07|fuera de v0.1|
|Efecto, resultado|entidad/relación (observado vs posible)|**X**|B11, B15|—|
|Estado (de operación, de revisión)|propiedad con dominio finito, no nodo|**X**|[operaciones](Modelo_operaciones.md)|—|
|Autorización|**relación n-aria** (sujeto, acción, recurso, contexto) + autoridad que la concede|**X**|SEC; B13|conocimiento ≠ autoridad|
|Vista, acción, automatización, agente|tipos de entidad futuros|**P**|B16; OB32|deben entrar por extensión conservadora|
|Hipótesis, inferencia, afirmación|**estado epistémico** de una declaración (con premisas), no entidad independiente|**O** (como estados)|[conocimiento](Modelo_conocimiento.md)|—|
**Resumen v0.1 (O):** instalación, revisión, captura, observación, evidencia, módulo, modelo, campo, relación lógica, tabla, columna, restricción/índice/secuencia/vista, correspondencia lógico–física, y los estados epistémicos. **Extensibles (X):** clase, declaración, método, dependencia de cálculo, contexto, operación, efecto, autorización.
