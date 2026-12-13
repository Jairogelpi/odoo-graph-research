# Matriz de cobertura por modalidad de instalación (09.01)
**Regla:** solo hay evidencia propia de **una** modalidad (Odoo Enterprise instalado localmente, con código y PostgreSQL accesibles, en un laboratorio). Para las demás, las celdas son **hipótesis a verificar** o «sin evidencia»; **no se afirma compatibilidad**. Las capacidades de las plataformas alojadas proceden de conocimiento general del producto, **no verificado aquí** y sujeto a cambios; deben confirmarse con la documentación y con el titular de cada instalación antes de diseñar.
Leyenda: **E** evidencia propia · **H** hipótesis (requiere verificación) · **—** probablemente no disponible (H) · **?** sin información.
|Mecanismo|Requiere|Local (código + PostgreSQL)|Odoo.sh|Odoo Online|Módulos personalizados|
|---|---|---|---|---|---|
|M-01 Análisis estático|código fuente de la versión|**E**|H (repositorio propio accesible; el núcleo y Enterprise según licencia)|— (sin acceso al código)|**E** si el código está disponible; H en otro caso|
|M-02 Registro cargado|ejecutar Odoo con la base|**E**|H (shell del entorno)|—|**E** (ya incluye `inv00_lab`)|
|M-03 Metadatos `ir_model*`|SQL de lectura o RPC|**E** (SQL)|H|H (solo vía interfaz externa autorizada)|**E**|
|M-04 Catálogo PostgreSQL|SQL de lectura al catálogo|**E**|H (acceso a PostgreSQL desde el shell, por verificar)|— (sin acceso directo)|**E**|
|M-05 Laboratorio desechable|copia de la base y del código|**E**|H (copias/stagings del entorno)|—|**E**|
|M-06 Experimentos del ORM|ejecución en copia|**E**|H (en copia de staging)|—|**E**|
|M-07 Instrumentación (módulos propios)|instalar módulos|**E**|H|? (la instalación de código propio está restringida)|**E**|
|M-08 Digest de módulos|SQL o RPC|**E**|H|H|**E**|
|M-10 Análisis XML|código/datos de módulos|sin evidencia|H|—|sin evidencia|
|M-11 Interfaces externas (RPC)|credenciales y acceso de red|sin evidencia|H|H|sin evidencia|
**Qué puede obtenerse solo con interfaces externas (H):** la lista de modelos, campos y sus atributos mediante los modelos `ir.model`/`ir.model.fields` (≈ M-03) y, según permisos, restricciones reflejadas; **no** se obtendrían `column_type`, objetos de tabla, MRO, catálogo físico ni código. Por tanto la propiedad OB06, OB18, OB21–OB24 quedaría «no observable» (no «inexistente»).
**Condición para promover una celda H a E:** una observación con el procedimiento del [protocolo de validación](Protocolo_validacion.md) en esa modalidad, con autorización del titular.
