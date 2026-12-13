# Especificación de la revisión v3 (cambios de contrato y de primitivas) · INV-01.01.10.03.01
v1/v2 se conservan en [INV-01.01.10.03/prototipos](../INV-01.01.10.03/prototipos/) con sus manifiestos y resultados. v3 está en [prototipos_v3](prototipos_v3/).
## Qué compara el experimento
**Tres implementaciones de relaciones sobre una infraestructura común** (capa A3: contrato, almacén de entidades/propiedades/negaciones, consultas generales, reconciliación, serialización de lo común). **No** compara tres formalismos completos en todas sus dimensiones.
## Contrato v3
|Elemento|v2|v3|
|---|---|---|
|Observaciones|`E`, `P`, `R`|`E`, `P`, **`N`** (observación negativa explícita), `R`|
|Participantes de `R`|tupla en el orden recibido|**orden canónico estable por rol** (ordenación estable por nombre de rol: se conserva el orden relativo dentro de un mismo rol); se admiten roles y participantes repetidos|
|Identidad de sujeto|`tipo:clave`|`(instalación, tipo:clave)`: el ámbito por defecto es la instalación de la primera captura; las demás se califican con `@instalación`; el **esquema** forma parte de la clave|
|Captura|…|+ `estatus` (`observacion` por defecto | `hipotesis`)|
|Identidad de instancia de relación|contenido (tipo, participantes, atributos), hash de 16 hex en A2|contenido; SHA-256 completo en A2; instancias idénticas desde capturas distintas = **una** instancia con varios soportes|
|Propiedades físicas|—|+ `tabla`, `esquema` en restricciones; `esquema` en índices (identidad física completa)|
## Primitivas (semántica común, verificada contra la referencia)
`vecinos(su, rt, de, a)`: una entrada por (instancia, posición `i` con `parts[i] = (de, su)`, posición `j ≠ i` con rol `a`). `alcanzables`: cierre por `vecinos` en ≥ 1 paso, excluye el origen, `pred(attrs)` filtra pasos. `rels(su, rt, rol)`: una entrada por instancia en la que participa `su` (con el rol indicado si se da). `instancias(rt)`. Una operación que una candidata no implemente debe lanzar `NoSoportado` (nunca devolver vacío); ninguna lo necesita hoy. A1 lanza `EsquemaIncompatible` (subclase) si un tipo recibe otra firma de roles: es una **propiedad declarada** de A1 (haría falta DDL).
## Conocimiento y reconciliación
|Operación|v3|
|---|---|
|`valores`|respaldo Belnap por **valor** (soportes positivos vs. negativos explícitos); `I` = valores positivos distintos de una propiedad univaluada; hipótesis aparte; ausencia = abstención; revisiones distintas sin indicar = «no comparable»|
|`cobertura(r, clave, rev, inst)`|por alcance; niveles distintos entre revisiones sin indicar = «no comparable»|
|`correspondencias(…, rev)`|usa la cobertura de esa revisión|
|`constituyentes`|cada elemento derivado con `regla` (CORR-1), `version` y `premisas`|
|`reconciliar_restricciones`|identidad física (esquema, tabla, nombre); la tabla de la fila = tabla del modelo o tablas de relación de sus Many2many|
|`diff_detallado`|entidades, propiedades **y relaciones**; clase (añadido/eliminado/modificado/**no comparable** si la cobertura no es completa), antes/después y soportes de ambos lados|
## Límites de v0.1 con abstención explícita
Sin motor de permisos, automatizaciones ni ejecución (B13, B15 y B11 siguen siendo `no observable`); no se modela la ventana temporal en la comparabilidad (solo revisión e instalación); el esquema de las filas de metadatos se asume `public` (supuesto del contrato, no observado).
