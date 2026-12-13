# Matriz de cobertura efectiva de los extractores (INV-00.04)
Distingue lo **estudiado** (09.01, matriz de observabilidad OBxx) de lo **realmente extraído** por los extractores existentes. Extractores: **E07** = [07.01 extraer.py](../INV-01.01.07.01/extraer.py) (solo campos relacionales); **E08R** = [08.02 extraer_registro.py](../INV-01.01.08.02/extraer_registro.py); **E08M** = [extraer_metadatos.py](../INV-01.01.08.02/extraer_metadatos.py); **E08F** = [extraer_fisico.py](../INV-01.01.08.02/extraer_fisico.py). Campos de captura citados por su nombre real. Cobertura: **C** completa para el alcance de la propiedad · **P** parcial · **N** no extraída.
|OB|Propiedad estudiada|Extraída realmente (extractor → campo de la captura)|Normalización|Cobertura observada|Limitaciones|Cambio necesario|
|---|---|---|---|---|---|---|
|OB01|Existencia de modelo|E07 `models[].name`; E08R `modelos[].nombre`; E08M `ir_model`|orden por nombre|**C** (690)|solo modelos del registro cargado con los módulos instalados|—|
|OB02|Abstracto/transitorio/`_auto`|E07 `abstract,transient,auto`; E08R `abstracto,transitorio,auto`|booleanos|**C**|—|—|
|OB03|Módulos|E07 `module` (**primer** módulo, `_module`) y `fields[].modules` (`_modules`); E08R `campos[].modulos`; E08M `modulos`|—|**P**|la convención `_modules[0]` ≠ autoría; no hay módulo por modelo en E08R|extraer `_module` y lista completa por modelo y campo con su orden|
|OB04|Herencia (`_inherit`, MRO) y composición (`_inherits`)|E07 `models[].inherits` (`_inherits`), `ir_model_inherit`; E08M `ir_model_inherit`|—|**P**|**no se extrae `_inherit` por clase, ni el MRO, ni qué clase aporta cada atributo**; `ir_model_inherit` es el reflejo persistido|extraer `registry[model].__bases__`/MRO y procedencia por atributo|
|OB05|Campos efectivos|E08R `campos[]` **solo** si son almacenados con `column_type` o relacionales; E07 solo relacionales|—|**P**|los campos no almacenados y no relacionales **no** se capturan|extraer todos los campos con su estado de almacenamiento|
|OB06|Almacenado y `column_type`|E08R `almacenado, tipo_columna, tamano`|tupla|**C** (para los almacenados)|—|—|
|OB07|Cálculo (`compute`, `depends`, `store`)|E07 `compute` (booleano, solo relacionales), `store`; **`depends` no se extrae**|—|**N/P**|no hay grafo de dependencias de recálculo en ninguna captura de 07/08; las cifras de dependencias de 06.07 proceden de otra investigación|extraer `field.depends`, `compute` por nombre de método y `recursive`/`context_dependent`|
|OB08|`related`|E07 `related` (booleano); E08R no|—|**P**|solo el booleano; no el camino `related`|extraer `related` como cadena|
|OB09|Valor por defecto|no extraído|—|**N**|—|análisis de código|
|OB10|`required`/`NOT NULL`|E08R `requerido`; E08F `columnas[].4 notnull`|—|**C**|`required` dinámico (callable) no se evalúa|—|
|OB11|Traducible/`company_dependent`|E08R `traducible, company_dependent`|—|**C**|—|—|
|OB12|Comodelo y tipo|E07 `comodel,type`; E08R `comodelo,tipo`|—|**C** (relacionales)|dominios, contexto y `ondelete` por campo cubiertos aparte|—|
|OB13|`ondelete` ORM|E07/E08R `ondelete` = **valor efectivo** en el registro (`field.ondelete`); no la declaración original del código|—|**C como efectiva; N como declarada**|**corrección:** es propiedad **efectiva**; la declaración sintáctica original y los casos con `Selection` `ondelete` (diccionarios con funciones, direcciones de memoria) requieren análisis de código|etiquetar «efectiva»; conservar procedencia|
|OB14|`ON DELETE` físico|E08F `restricciones[].9` (deltype)|códigos pg|**C**|—|—|
|OB15|Efecto real del borrado|no extraído (exige datos/ejecución)|—|**N**|—|experimento|
|OB16|Tabla M2M|E07/E08R `relacion, columna1, columna2`; E08F|ternas|**C**|—|—|
|OB17|Almacenamiento compartido|derivado en el analizador (X03)|—|**C** (derivado)|no es campo de captura|extraer como relación explícita|
|OB18|Constraint/Index declarados|E08R `objetos_tabla[]` (clave, nombre, clase, definicion, error, modulo)|—|**C** (declaración)|—|—|
|OB19|`@api.constrains`|no extraído|—|**N**|—|análisis de código|
|OB20|`ir_model_constraint/relation`|E08M|—|**C**|—|—|
|OB21|Índices|E08F `indices[]` (nombre, am, único, primario, válido, parcial, indexdef, comentario, columnas)|OID quitado|**C como captura; P como comparación**|el analizador compara solo por nombre (A01–A04)|comparar definición efectiva|
|OB22|Vistas / sin modelo|E08F `relaciones[]` (relkind) y `viewdef` hash|—|**P**|de la vista solo el hash, no su definición|extraer definición normalizada|
|OB23|Columnas sin campo|derivado (X12)|—|**C**|causa sin determinar|—|
|OB24|PK M2M, nombres acortados|E08F|—|**C**|—|—|
|OB25|OID|E08F `.0` (oid)|se retira del inventario normalizado|**C**|estabilidad no garantizada|—|
|OB26|Topología|derivada de E07|—|**C**|—|—|
|OB27–OB29|Operaciones, transacciones, efectos indirectos|ninguno de los extractores|—|**N**|series 06.07 no son un extractor|observadores dinámicos (posteriores)|
|OB30|Búsqueda|ninguno|—|**N**|—|análisis de código|
|OB31|Acceso/reglas/multicompañía|ninguno|—|**N**|—|fuera de alcance|
|OB32|Vistas XML, acciones, menús|ninguno|—|**N**|—|análisis XML|
|OB33|Personalizaciones (`manual`, Studio)|E08R `manual`; E08M `ir_model_fields.state`|—|**P**|no se extraen vistas/acciones personalizadas|extender|
|OB34|Evolución entre revisiones|E08M módulos (digest)|—|**P**|una sola revisión; digest insuficiente (H-17)|huella de código, campos, físico|
|OB35|Datos de negocio|excluidos|—|—|por diseño|—|
**Lectura.** Cobertura **realmente implementada**: C en OB01, OB02, OB06, OB10–OB12, OB14, OB16, OB18, OB20, OB23–OB26 (14 de 35); parcial en OB03–OB05, OB08, OB21–OB22, OB33–OB34; (OB13 solo como efectiva y OB17 solo derivada se cuentan aparte); sin extractor en OB07 (`depends`), OB09, OB15, OB19, OB27–OB32. La matriz 09.01 («25/35») describe **observabilidad teórica**, no cobertura medida: la implementada es menor. **El extractor del registro de 08.02 no debe usarse como extractor completo de Odoo.**
