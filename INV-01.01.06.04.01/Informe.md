# INV-01.01.06.04.01 — Identidad, composición y procedencia de campos

**Resultado.** En dos copias equivalentes de inv00_lab, las 17 propiedades examinadas coincidieron con las predicciones. La misma instalación permitió observar tres relaciones diferentes entre declaración y campo efectivo. El nombre técnico y los valores finales, por sí solos, no permiten distinguirlas.

|Campo de sale.order|Identidad observada|Lectura de la procedencia|
|---|---|---|
|name|El campo efectivo es la declaración original en ambos registros.|sale aporta los seis argumentos, incluida la misma función default.|
|expected_date|Un objeto distinto de las dos declaraciones, compartido por los registros.|sale conserva etiqueta, compute y store. sale_stock reemplaza help. El ORM deriva readonly.|
|show_sol_numbers|Cada registro tiene su propio objeto, distinto de la declaración. Ambos apuntan al mismo campo de destino.|sale declara la ruta. La etiqueta y la ayuda se explican por el campo de res.company.|

## 1. Observación dinámica

Odoo Enterprise 20.0+e.20261202, versión interna 20.0+e-20261202, Python 3.12.3. Las copias coincidieron en el inventario de módulos, con 176 instalados, incluidos sale 20.0.1.2 y sale_stock 20.0.1.0. Ambos registros indicaron ready y loaded y ambas clases de sale.order indicaron `_setup_done__` verdadero. Véanse [Observaciones.json](Observaciones.json), líneas 1–202, 639–645 y 1082–1088.

La huella de [las predicciones](Predicciones.json) se registró antes de abrir A. Se capturó A, se abrió B en el mismo proceso, se capturó B y se volvió a capturar A. Las dos instantáneas de A coinciden en los datos recogidos. Las comparaciones directas de identidad se realizaron con ambos registros vivos (inspeccion.py:85–110). Las funciones se inspeccionaron sin invocarlas. Para default se contrastó la referencia y su ubicación. Para related_field se verificó la referencia al objeto de destino.

La [matriz de identidad](Identidad.md) recoge los atributos locales y heredados, los mapas y las claves de caché. La [matriz de procedencia](Procedencia.md) separa valores declarados, predicciones, observaciones y reglas por propiedad.

## 2. Reconstrucción estática

Las claves de fuente remiten al [inventario](Inventario.md). Se recorrieron las clases de definición en orden inverso de `_model_classes__`, filtrando por MetaModel y nombre en `_field_definitions` (C:382–399, inspeccion.py:46–59). Se encontraron cuatro aportaciones directas para los tres campos. El orden deducido sitúa sale antes de sale_stock. Las comprobaciones actuales de ajustes de traducción y dependencia de compañía fueron negativas en los tres casos. Eso no descarta otras intervenciones históricas (C:401–434,449 y siguientes).

- **Reutilización.** Una única declaración compartible del propio modelo entra directamente en `_fields__` (C:435–437). Explica la identidad de name y la ausencia de descriptor local.
- **Composición.** Con varias declaraciones compartibles, la clave incluye modelo y tupla ordenada de campos. Si falta el objeto se usa el tipo de la última declaración y se pasan las bases (C:439–444). F:445–463 combina argumentos compatibles por clave y conserva el último módulo como `_module`. La asociación observada en caché para expected_date es compatible con reutilización. No se observó un acierto interno.
- **Relacionado.** F:418–427 desactiva la compartición de la declaración con related. C:445–447 construye un campo para el registro. F:428–434 retira los argumentos locales y conserva las bases del relacionado. F:642–671,699–704,883–884 explica la referencia y la transferencia de texto desde el destino.

## 3. Alcance y contraste

El registro final permite consultar valores y referencias actuales. Para atribuir una propiedad hay que recuperar también las declaraciones y aplicar las reglas. Por ejemplo, store=False en expected_date fue explícito aunque coincide con el valor que produciría la omisión. Leer únicamente el objeto compuesto ocultaría ese dato.

Las [seis hipótesis](Hipotesis.md) se sostienen en la muestra con los límites allí indicados. Se desconoce la secuencia completa de escrituras, el resultado de las funciones y el comportamiento con otras combinaciones de módulos, procesos o invalidaciones. No se ensayó ninguna reconstrucción incremental.

## 4. Evidencias y reproducción

El [registro de seguridad](Seguridad.md) describe creación, aislamiento, efectos y eliminación de las copias. Se conservan el [log](Ejecucion.log), el [controlador](laboratorio.py), la [inspección específica](inspeccion.py) y las [huellas SHA-256](Inventario.md). La investigación se cierra en esta fase.
