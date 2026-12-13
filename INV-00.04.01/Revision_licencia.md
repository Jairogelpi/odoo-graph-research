# Revisión de derechos de redistribución del contenido publicado (INV-00.04.01)
Estado provisional: **todos los derechos reservados** (README). No se ha elegido licencia abierta ni se ha modificado contenido. Esto es una revisión técnica, **no asesoramiento jurídico**: las conclusiones deben confirmarse con la licencia de cada edición de Odoo y, si procede, con asesoría legal.
|Material publicado|Hallazgo|Riesgo|Acción propuesta (decide el titular)|
|---|---|---|---|
|Carpetas `Fuentes/` (código de Odoo)|0 archivos publicados; solo manifiestos `.sha256` (nombres de archivo y hashes)|bajo|mantener excluidas|
|Informes con fragmentos de código de Odoo|42 bloques con aspecto de código de Odoo; los mayores, verbatim del ORM: `INV-01.01.02/Informe.md` (92 líneas), `INV-01.01.04/Informe.md` (81), `INV-01.01.06.04/Informe.md` (25)|medio: la edición de origen (Community, LGPL, o Enterprise, propietaria) no está registrada en el bloque|identificar la edición y el archivo de origen; añadir aviso de atribución o sustituir por resumen y referencia de línea|
|Capturas estructurales (registro, metadatos, catálogo)|nombres de 690 modelos, 9 655 campos, 1 637 módulos y 291 definiciones declaradas de restricciones/índices; sin mensajes de error ni valores de datos|bajo–medio: son hechos estructurales, pero pueden incluir nombres de módulos y modelos Enterprise|decidir si se mantienen públicas, se resumen o se restringen las que identifican elementos Enterprise|
|Scripts propios (11 importan `odoo`)|código nuestro que usa la API de Odoo; no incorpora código de Odoo|bajo|mantener; indicar que requieren una instalación licenciada|
|Marcas|nombres «Odoo» y «Odoo Enterprise» en texto|bajo|incluir aviso de marcas de sus titulares (README ya lo indica)|
|Datos|sin filas de negocio ni credenciales (escaneo v2: 0 hallazgos)|—|—|
**Decisiones que NO se han tomado:** licencia del proyecto, retirada de fragmentos, restricción de capturas. **No se publicó ni se publicará código propietario** sin autorización.
