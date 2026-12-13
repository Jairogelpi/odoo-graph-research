# Reproducción desde el clon remoto (INV-00.04.01)

|Dato|Valor|
|---|---|
|Repositorio|`https://github.com/Jairogelpi/odoo-graph-research`|
|Commit clonado|`2934fb807968647bdcc58d35813cfa3baa673572` (rama `main`)|
|Archivos versionados|414|
|Entorno|Windows 11 (MINGW64), Python 3.14.10, git 2.56.1.windows.1, `core.autocrlf=true` (configuración global del equipo)|
|Carpeta|temporal nueva, borrada tras el registro|
|Orden|`python -B INV-00.04/verificar_repositorio.py --reproducir`|
|Resultado|{'OK': 21, 'NO_COMPROBADO': 14, 'NO_PUBLICO': 2, 'AVISO': 1}|
|Árbol de trabajo tras la ejecución|limpio: `git status` sin cambios; 0 de 414 archivos con hash distinto antes/después; sin `__pycache__`|
|Evidencias modificadas|**ninguna**: los verificadores históricos se ejecutan en una copia temporal|

**Lectura:** 0 FALLO. No equivale a «todo verificado»: los estados `NO_COMPROBADO` y `NO_PUBLICO` siguen siendo pendientes o restringidos por diseño. Detalle completo en [Reproduccion_remoto.json](Reproduccion_remoto.json).

|Estado|Comprobación|Detalle|
|---|---|---|
|NO_COMPROBADO|archivos publicados fuera del manifiesto general|193 (cubiertos, si lo están, por manifiestos propios de su carpeta)|
|NO_COMPROBADO|enlaces rotos en instantáneas históricas (Corte_anterior/, escritos para otra raíz; se conservan sin modificar|427|
|NO_PUBLICO|enlaces .md a material restringido no publicado (Fuentes/Confidencial/Pilotos)|18|
|NO_COMPROBADO|enlaces .md a archivos fuera del repositorio (carpetas hermanas del escritorio)|81; no reproducibles desde un clon|
|NO_COMPROBADO|identificadores Q y REQ: definición verificable por máquina|se definen en prosa («Se abren Q23–Q30», «**REQ-REL-01** …»), sin tabla: no se pueden detectar duplicados ni huecos automáticamente|
|NO_COMPROBADO|correspondencia afirmación–evidencia–conclusión|requiere revisión humana o por pares; ningún verificador automático la establece|
|AVISO|patrón «ruta_usuario» en 414 archivos de texto (todas las extensiones, incl. .jsonl)|candidatos: ['INV-01.01.01/Informe.md', 'INV-01.01.02/Informe.md', 'INV-01.01.05.01/Inventario.md', 'REA_INV-00.03.json']|
|NO_PUBLICO|ACL de Confidencial|la carpeta no existe en este árbol (clon): no hay nada que comprobar|
|NO_COMPROBADO|acceso efectivo con identidad no autorizada|bloqueo del titular (no realizado)|
|NO_COMPROBADO|copia cifrada de recuperación|bloqueo del titular (no realizado)|
|NO_COMPROBADO|licencia del proyecto|decisión del titular pendiente; no se selecciona ninguna|
|NO_COMPROBADO|INV-01.01.06.05.05.04/verificar_general.py (copia temporal)|depende de material no publicado: fallos: 61|
|NO_COMPROBADO|INV-01.01.06.07.03/verificar_referencias.py (copia temporal)|depende de material no publicado: FileNotFoundError: [Errno 2] No such file or directory: '<USUARIO>\\AppData\\Local\\Temp\\inv0004_tmp|
|NO_COMPROBADO|INV-01.01.06.07.04/verificar_referencias.py (copia temporal)|depende de material no publicado: FileNotFoundError: [Errno 2] No such file or directory: '<USUARIO>\\AppData\\Local\\Temp\\inv0004_tmp|
|NO_COMPROBADO|INV-01.01.06.07.05/verificar_referencias.py (copia temporal)|depende de material no publicado: FileNotFoundError: [Errno 2] No such file or directory: '<USUARIO>\\AppData\\Local\\Temp\\inv0004_tmp|
|NO_COMPROBADO|INV-01.01.06.07.06/verificar_referencias.py (copia temporal)|depende de material no publicado: FileNotFoundError: [Errno 2] No such file or directory: '<USUARIO>\\AppData\\Local\\Temp\\inv0004_tmp|
|NO_COMPROBADO|INV-01.01.06.07.07/verificar_evidencias.py (copia temporal)|depende de material no publicado: FileNotFoundError: [WinError 3] El sistema no puede encontrar la ruta especificada: 'Pilotos'|

**Límites:** un solo entorno (Windows con autocrlf activado); no se probó en Linux ni con `autocrlf` desactivado en un clon remoto (sí en clones locales, en INV-00.04); el equipo que ejecuta es el del titular, no un tercero.
