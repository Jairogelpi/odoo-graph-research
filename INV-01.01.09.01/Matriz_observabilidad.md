# Matriz de observabilidad (09.01)
Cada propiedad estudiada en las fases 01–08 se clasifica por **cómo puede obtenerse**. Códigos de modo: **D** directa (una fuente) · **C** combinar fuentes · **S** deducir del código · **O** ejecutar una operación · **E** experimento controlado · **X** depende de usuario/compañía/contexto · **N** no determinable con los mecanismos existentes. Una celda puede llevar varios códigos (el primero es el principal). Estado de la evidencia: **obs** observada en este programa · **ded** deducida del código sin observar · **sin** sin evidencia propia. «No observado» **no** significa «inexistente»: la columna «Si falta» indica cómo interpretar la ausencia.
|ID|Propiedad|Modo|Fuentes (M-xx)|Evidencia|Estado|Si falta|Requisito/pregunta|
|---|---|---|---|---|---|---|---|
|OB01|Existencia y nombre de un modelo en el registro|D|M-02|[07.01](../INV-01.01.07.01/Informe.md)|obs|no cargado ≠ no existe (depende de módulos instalados)|REQ-TOP-01..05|
|OB02|Modelo abstracto / transitorio / concreto (`_auto`, `_abstract`, `_transient`)|D|M-02|07.01, [08.02 F1](../INV-01.01.08.02/Matriz_predicciones.md)|obs|—|REQ-FIS-*|
|OB03|Módulo(s) que definen el modelo/campo (`_modules`, primer módulo)|D|M-02, M-03|07.01|obs|metadatos pueden estar obsoletos|Q82 parcial|
|OB04|Cadena de herencia (`_inherit`, MRO) y composición (`_inherits`)|C|M-02, M-01|[fase 05](../INV-01.01.05.01/Informe.md)|obs|el MRO efectivo solo existe con el registro cargado|—|
|OB05|Campos efectivos de un modelo (nombre, tipo, atributos)|D|M-02|07.01|obs|—|REQ-REL-*|
|OB06|Campo almacenado o no; `column_type`|D|M-02|08.02 F2|obs|—|REQ-FIS-*|
|OB07|Cálculo (`compute`, `depends`, `store`), grafo de dependencias de recálculo|C|M-02, M-01|[06.07.01–02](../INV-01.01.06.07.01/Informe.md)|obs/ded|`depends` dinámicos no se enumeran estáticamente|—|
|OB08|Campos relacionados (`related`) y delegados|D|M-02|06.07, 07.01|obs|—|—|
|OB09|Valor por defecto (`default`)|S|M-01, M-02|fase 06|ded|puede ser función; no se ejecuta|—|
|OB10|`required` (ORM) y `NOT NULL` (físico)|C|M-02, M-04|08.02 F3|obs|desalineación posible (el ORM exige en tiempo de ejecución, SQL solo si `required` almacenado)|REQ-FIS-*|
|OB11|Traducibilidad y `company_dependent` (almacenamiento `jsonb`)|C|M-02, M-04|08.02 X06|obs|—|—|
|OB12|Comodelo y tipo de relación (many2one/one2many/many2many)|D|M-02|07.01|obs|—|REQ-REL-*|
|OB13|Política de borrado `ondelete` **efectiva** en el registro (corrección de INV-00.04: no es la declaración original del código, que exige análisis de código)|D|M-02|07.01|obs|—|—|
|OB14|Política de borrado física (`ON DELETE`)|D|M-04|08.02 F4/F5|obs|FK ausente por regla (X04): no implica ausencia de relación|REQ-FIS-*|
|OB15|Efecto real de un borrado (qué registros resultan afectados)|O / E|M-06|[06.07.07](../INV-01.01.06.07.07/Informe.md)|obs (celdas)|**requiere datos y ejecución**; el catálogo no lo demuestra|—|
|OB16|Tabla relacional Many2many y sus columnas|C|M-02, M-04|08.02 F6, X02, X16|obs|tabla ausente (X02) o compartida con un modelo (X16)|Q79|
|OB17|Almacenamiento compartido entre modelos (`ir_actions`)|C|M-02, M-04|08.02 X03|obs|—|Q87|
|OB18|Restricciones SQL declaradas (`Constraint`, `Index`)|C|M-02, M-04|08.02 F7|obs|declarada ≠ existente (X08, no observado aquí)|Q83|
|OB19|Restricciones Python (`@api.constrains`)|S|M-01|fase 06|ded|no se pueden enumerar sin análisis de código; efecto exige ejecutar|—|
|OB20|Reflejo persistido de restricciones y relaciones (`ir_model_*`)|D|M-03|08.02 F9|obs|puede estar obsoleto (2 filas, artefacto del laboratorio)|Q90|
|OB21|Índices físicos y su origen (campo, objeto de tabla, otro)|C|M-02, M-04|08.02 F8, X18|obs|origen de 2 índices indeterminado|Q88|
|OB22|Vistas y objetos físicos sin modelo|D|M-04|08.02 F11, X13, X17|obs|no son errores por defecto|Q84|
|OB23|Columnas físicas sin campo en el registro|C|M-02, M-04|08.02 X12|obs|causa sin determinar|Q86|
|OB24|Orientación de la PK Many2many, nombres acortados|D|M-04, M-02|08.02 X07, X10|obs|—|Q85|
|OB25|Identificadores internos (OID) y su estabilidad|D|M-04|08.02 X14|obs local|estabilidad **no** garantizada en general|Q91|
|OB26|Topología global (pares de modelos, componentes, SCC)|C|M-02|[07.01](../INV-01.01.07.01/Topologia.md)|obs|depende del conjunto de módulos instalados|REQ-TOP-*|
|OB27|Orden y alcance de operaciones ORM (create/write/unlink, flush, caché)|O / E|M-06, M-07|fase 06.05–06.07|obs (lab)|requiere instrumentación|REQ-REL-*|
|OB28|Transacciones: excepción ≠ reversión garantizada|E|M-06|06.07.07|obs|requiere ejecución con savepoints|REQ-REL-*|
|OB29|Efectos indirectos (recálculos, automatizaciones, correo, crons)|O / E|M-07, M-06|fase 06.06–06.07|parcial|sin análisis XML ni de acciones del servidor (M-10)|—|
|OB30|Búsqueda: dominios, `_search`, `name_search`, optimizaciones|S / O|M-01, M-06|fase 06.05|obs/ded|—|—|
|OB31|Acceso, reglas de registro, multicompañía|X|—|—|sin|fuera del alcance del programa|—|
|OB32|Vistas XML, acciones, menús, datos de configuración|S|M-10 (no existe)|—|sin|brecha: no estudiado|—|
|OB33|Personalizaciones por usuario (Studio, campos manuales `manual`)|C|M-03, M-02|campo `manual` capturado en 08.02|parcial|—|—|
|OB34|Evolución: módulos instalados, cambios entre revisiones|C|M-08, M-02..04|07.01 y 08.02 comparten digest|parcial|requiere ≥ 2 revisiones; solo hay una instalación|—|
|OB35|Valores de datos de negocio|N|—|excluido deliberadamente|—|no se observa por diseño|—|
**Lectura.** Con M-02+M-03+M-04 se cubren por observación directa o combinada OB01–OB03, OB05–OB06, OB08, OB10–OB14, OB16–OB18, OB20–OB26 (conjunto «estructural»). OB09, OB19, OB30 exigen análisis del código (M-01 aún sin automatizar). OB15, OB27–OB29 exigen ejecutar operaciones o experimentos. OB31–OB33 y OB35 no están cubiertas. OB07 y OB29 son cobertura parcial.
