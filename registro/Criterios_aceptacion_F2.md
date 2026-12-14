# Fase 2 · Criterios de aceptación y batería de defectos (CONGELADOS antes de implementar)

Presupuesto máximo autorizado: **7 USD**. Fuente de autoridad: los documentos originales; el registro es derivado y no los sustituye. Sin LLM en importación ni verificación; solo biblioteca estándar.

## Criterios
| ID | Criterio | Medida |
|---|---|---|
| C1 | Correspondencia 1:1 de entidades históricas | K = 183 (K01–K183), Q = 122 (Q1–Q122), REQ = 86; Q-S01..S16 aparte; H: cobertura recuperada documentada. Conjuntos de ids = conjuntos extraídos de las fuentes de forma independiente |
| C2 | Cero pérdidas silenciosas | Texto original de cada fila/definición recuperable desde el registro (comprobado contra la línea fuente); toda redacción declarada con su recuento |
| C3 | Cero identificadores duplicados | `clave` única en todo el registro; `rel_id` únicos |
| C4 | Cero referencias internas inválidas no declaradas | Todo extremo de relación existe o está declarado `resuelto:false` con motivo |
| C5 | Detección de la batería | 100 % de los defectos D01–D18 detectados con su código de error; 0 falsos positivos en los controles C01–C05 (deben pasar) |
| C6 | Reproducibilidad | Importación dos veces en directorios distintos ⇒ archivos byte a byte idénticos (SHA-256) e idénticos a los versionados |
| C7 | Informe cuantitativo | `cobertura.json` e informe: entidades, definiciones recuperadas y pendientes, relaciones por tipo y resueltas/no resueltas, redacciones, límites |
| C8 | Sin reclasificación | `clase`, `nivel_declarado` y `resultado_hipotesis` de cada K coinciden con `INV-01.01.10.06/Consolidacion/Clasificacion_K.csv` (43/51/79/5/5) |
| C9 | Sin contenido confidencial | Ninguna cadena del registro contiene `odoo-enterprise-docker`, `Confidencial`, `Fuentes/`, `Pilotos/`, `rebind` ni direcciones de correo |
| C10 | Sellados intactos | Sin cambios en `INV-01.01.10.05/` desde `114e9e0` |
| C11 | Ciclos | Ciclos en `depende_de` y `requisito_origen` ⇒ error; ciclos en `cita`, `evidenciada_por`, `refuta` ⇒ válidos |
| C12 | Q posteriores | Q-M10-1..5 en `Q_posteriores.jsonl`, fuera del recuento de 122 |

## Códigos de error del verificador
`E-ESQUEMA` (campo requerido ausente/tipo o enum inválido, falta `schema_version`, relación sin tipo/dirección) · `E-CLAVE-DUP` · `E-CORRESP-K` · `E-CORRESP-Q` · `E-CORRESP-REQ` · `E-REF-INVALIDA` · `E-PROC-ARCHIVO` · `E-PROC-HASH` · `E-TEXTO-ALTERADO` · `E-CICLO-PROHIBIDO` · `E-DESCONOCIDO-FORMA` · `E-PRIVADO` · `E-RECLASIF` · `E-DEF-SIN-FUENTE`. Salida: líneas `ERROR <código> <detalle>`; código de retorno 1 si hay algún ERROR.

## Batería (mutaciones sobre una copia del registro; cada una debe producir el código indicado)
| ID | Defecto | Código esperado |
|---|---|---|
| D01 | Duplicar una K (misma `clave`) | E-CLAVE-DUP |
| D02 | Eliminar una K | E-CORRESP-K |
| D03 | Añadir una K inexistente en la fuente | E-CORRESP-K |
| D04 | Relación con destino inexistente sin declarar | E-REF-INVALIDA |
| D05 | Alterar el sha256 de una procedencia | E-PROC-HASH |
| D06 | Alterar silenciosamente una celda de una K | E-TEXTO-ALTERADO |
| D07 | Ciclo Q→Q en `depende_de` | E-CICLO-PROHIBIDO |
| D08 | Campo desconocido representado con `null` | E-DESCONOCIDO-FORMA |
| D09 | Inyectar una ruta privada (`../odoo-enterprise-docker/…`) | E-PRIVADO |
| D10 | Reclasificar una K (cambiar `clase`) | E-RECLASIF |
| D11 | Relación sin `tipo` | E-ESQUEMA |
| D12 | Quitar `schema_version` a una entidad | E-ESQUEMA |
| D13 | Mover una Q-M10 al fichero de Q históricas | E-CORRESP-Q |
| D14 | Eliminar un REQ | E-CORRESP-REQ |
| D15 | Marcar `definido` una entidad sin texto de definición | E-DEF-SIN-FUENTE |
| D16 | Procedencia con archivo inexistente | E-PROC-ARCHIVO |
| D17 | Alterar un identificador histórico (K45 → K045) | E-CORRESP-K |
| D18 | Duplicar un `rel_id` | E-CLAVE-DUP |

**Controles válidos (deben pasar, rc = 0):** C01 registro limpio · C02 añadir un ciclo A→B→A de tipo `cita` · C03 añadir una relación con destino declarado `resuelto:false` con motivo · C04 una H `pendiente_de_recuperar` con definiciones vacías · C05 reimportar sin cambios (idempotente).
