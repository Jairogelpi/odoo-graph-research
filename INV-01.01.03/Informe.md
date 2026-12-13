# INV-01.01.03 — Consumo de declaraciones y registro de modelos por instalación

**12 de diciembre de 2026 · Odoo Enterprise 20.0+e.20261202 · Análisis estático**

**Respuesta.** La presencia de `SaleOrder` en la lista de `sale` no demuestra que `sale.order` esté disponible en una base concreta. Odoo selecciona módulos para la base, comprueba sus dependencias y recorre los nodos admitidos. Solo entonces `Registry.load` consulta la lista del módulo y pasa cada declaración al constructor junto con el registro elegido. La lectura permite localizar esa llamada, pero no confirmar su resultado en `inv00_lab`.

## 1. Localización de los consumidores

**Observación directa.** Búsqueda recursiva literal de `_module_to_models__` con `grep -rnIF` en los archivos de texto de `/opt/odoo` y `/mnt/extra-addons` del contenedor `odoo20_app`. La configuración X:14 incluye ambos directorios de complementos. Se encontraron cuatro líneas, todas en la distribución. Las letras remiten a las rutas y huellas de la sección 7.

| Archivo y líneas | Clase y función | Clasificación y efecto |
|---|---|---|
| `odoo/orm/models.py:228–232` | Cuerpo de `MetaModel` | **Declaración e inicialización** de `_module_to_models__` como `defaultdict(list)`. |
| `odoo/orm/models.py:280–291` | `MetaModel.__init__` | **Acceso y escritura** en 291. Si no se ha retornado por `_register` y hay módulo, los corchetes obtienen o crean la lista y `append(self)` la modifica. |
| `odoo/orm/registry.py:435,458–464` | `Registry.load` | **Lectura e iteración de carga** en 459 con `.get(module.name, [])`. Entrega cada clase al registro mediante la llamada de 461. |
| `odoo/addons/test_base/tests/test_orm/test_schema.py:10,28–37` | `TestReflection.test_models_fields` | **Lectura e iteración de prueba** en 32. Accede por corchetes a `'test_base'`, filtra por prefijo y compara nombres con datos reflejados. Si faltase la clave, los corchetes podrían crear una lista vacía. Esta prueba no se ejecutó. |

**Eliminaciones y modificaciones.** La búsqueda no mostró borrado, vaciado, sustitución ni reordenación explícitos de esta colección. El alcance es textual. No excluye accesos indirectos mediante alias o nombres construidos dinámicamente. Las eliminaciones de nodos de G:311–317 y de registros de R:266–269 afectan a otras estructuras.

## 2. Naturaleza y responsabilidad de Registry

**Observación directa.** `Registry` se declara como `Mapping[str, type["BaseModel"]]` en R:86–90. El contrato asocia nombres técnicos con **clases** de modelos para una base. Coinciden la anotación de R:115, el diccionario de R:294 y los accesos de R:402–408. El comentario de R:294 dice «instance», pero la firma de lectura devuelve un tipo de modelo.

| Estructura | Clave o elemento | Qué permite saber |
|---|---|---|
| `MetaModel._module_to_models__` (M:232,286–291) | Nombre del módulo → lista de clases declaradas | Qué declaraciones ha reunido el proceso Python por procedencia. No hay clave de base. |
| `Registry.registries` (R:93–111) | Nombre de base → registro en caché LRU | Qué registro se reutiliza en ese proceso. Puede estar en construcción (R:165–169). |
| `registry.models` (R:289–294,395–408) | Nombre técnico → clase del modelo | Qué clase devuelve ese registro para el nombre. Si falta, la consulta por corchetes lanza `KeyError`. |
| `registry._init_modules` (R:313, L:147–148,234–235) | Conjunto de nombres de módulos | Qué módulos se omiten en una nueva pasada por ese registro. |

`Registry(db_name)` intenta reutilizar una entrada. `Registry.new` acepta además `update_module`, `install_modules`, `upgrade_modules`, `reinit_modules`, `new_db_demo` y `lock_wait` (R:99–129). La inicialización guarda `db_name` y configura la conexión a esa base (R:317–322). La referencia a una base aparece antes de que se seleccione una declaración individual.

**Deducción estática.** La separación entre ambos diccionarios permite que un mismo proceso conserve declaraciones importadas y construya registros diferentes según cada base. La existencia de un registro en caché tampoco prueba que esté listo. R:290–291 inicializa `loaded` y `ready` a falso, y R:279–287 marca `ready` al final del recorrido satisfactorio.

## 3. Funciones relevantes y explicación instrucción por instrucción

Las instrucciones siguientes se leyeron en el código. Las consultas y llamadas descritas corresponden a lo que haría Odoo. No se ejecutaron en esta investigación.

### 3.1. Elegir el registro y el modo de carga

| Referencia | Operación |
|---|---|
| R:99–111 | `Registry.__new__` exige nombre de base, lo anota en el hilo y, bajo bloqueo, busca el registro. Si existe actualiza `last_used` y lo devuelve. Si falta llama a `cls.new(db_name)`. |
| R:153–169,289–294,313,317–318 | `Registry.new` rechaza la construcción recursiva indicada por la guarda. Crea el objeto, llama a `init` y lo publica provisionalmente bajo el nombre de la base. El diccionario de modelos y el conjunto de módulos inicializados empiezan vacíos. |
| R:172–180 | La solicitud de instalar, actualizar o reinicializar módulos activa `update_module`. Se abre el cursor del registro. |
| R:186–209 | En una base inicializada, si aún está en carga ordinaria, consulta estados pendientes. Una retirada pendiente o un módulo pendiente cuyo manifiesto sea instalable puede forzar el modo de actualización. |
| R:235–248 | Ejecutaría `load_modules` en un contexto nuevo con el registro, el cursor y las opciones. El código contempla varias pasadas por desinstalaciones. |

### 3.2. Seleccionar nombres para esa base

| Referencia | Operación de `load_modules` |
|---|---|
| L:320–357 | Recibe el registro y el cursor, prepara las rutas y comprueba la inicialización de la base. Si falta y no hay actualización, lanza `ImportError`. En modo de actualización contempla inicializarla. |
| L:359–364,379–388 | Crea `ModuleGraph(cr, mode=...)`, incorpora primero `base` y falla si no puede cargarlo. Construye el entorno, comprueba `registry is env.registry` y llama a `load_module_graph`. |
| L:399–424 | En actualización revisa la lista de módulos y las peticiones de instalación, actualización y reinicialización. Estas operaciones pueden cambiar la selección posterior. |
| L:40,429–435 | Incorpora los módulos forzados. En esta distribución `_FORCED_MODULES = ('base',)`. |
| L:437–446 | Consulta nombres en `ir_module_module` según los estados de la tabla siguiente. Excluye nombres ya presentes. Si no quedan candidatos sale del bucle. En otro caso llama a `graph.extend(module_list)`. |
| L:448–453 | Guarda el tamaño de `registry.updated_modules`, llama a `load_module_graph` y termina si ese tamaño no cambia. Si cambia, vuelve a consultar. |

| Modo efectivo | Estados candidatos de la consulta L:438–442 |
|---|---|
| `load` | `installed`, `to upgrade`, `to remove` |
| `update` | `installed`, `to upgrade`, `to remove`, `to install` |

La tabla describe la consulta de esa etapa. La presencia de `to remove` muestra que participar en una pasada y permanecer disponible después son cuestiones distintas. Los estados de la tabla tampoco garantizan que el nodo pase los filtros siguientes.

### 3.3. Resolver dependencias y establecer el orden

| Referencia | Operación |
|---|---|
| G:211–222,230–237,141–163 | `ModuleGraph` conserva modo, cursor y nodos por nombre. `extend` invalida propiedades calculadas, descarta nombres existentes y crea cada `ModuleNode` con su manifiesto y valores iniciales. |
| G:238–247,249–255 · U:81,500–502 | Retira nodos sin manifiesto instalable. La condición de módulo importado cambia el tratamiento del aviso. El valor predeterminado de `installable` es verdadero, pero una versión incompatible puede desactivarlo. |
| G:257–269 · U:471–475 | `_update_depends` convierte los nombres de `manifest['depends']` en referencias a nodos ya presentes. Ante una dependencia ausente registra el problema y retira el nodo. En este paso no incorpora automáticamente el nombre que falta. |
| G:271–278,311–317 | `_update_depth` evalúa la profundidad. Si encuentra `RecursionError`, retira el nodo. `_remove` retira también los dependientes enlazados, de forma recursiva. |
| G:280–309 | `_update_from_database` consulta los nombres supervivientes. Descarta `uninstallable` y, en modo `load`, también `to install` y `uninstalled`. Guarda los datos de las filas conservadas, entre ellos identificador, estado y versión. |
| G:224–225 | `__iter__` ordena los nodos por la tupla exacta `(p.phase, p.depth, p.order_name)`. La consulta SQL de L:442 no determina ese orden. |

**Primera clave, fase** (G:183–199). `base` tiene fase 0. En carga ordinaria los demás tienen fase 1. En actualización se toma el máximo de las fases de las dependencias con dos incrementos posibles por dependencia. Se suma uno si solo uno de ambos nodos está en `to install` y otro si la dependencia es `base`.

**Segunda y tercera claves** (G:165–181). Para módulos ordinarios, la profundidad es cero sin padres o uno más que la mayor profundidad de sus dependencias. El desempate usa el nombre. Los módulos con prefijo `test_` tienen reglas especiales para ambas claves. Esta distinción importa porque el código usa `order_name` aunque el comentario de G:206–209 resuma la clave como nombre.

### 3.4. Importar el paquete y consumir la lista

| Referencia | Operación |
|---|---|
| L:115–132,143–148 | `load_module_graph` toma `env.registry`, comprueba el cursor y enumera los nodos desde 1. Lee nombre e identificador. Si el nombre figura en `registry._init_modules`, salta el nodo. |
| L:154–173 | En actualización determina la operación en orden de prioridad, instalación, actualización o reinicialización. Ejecutaría la preparación previa que corresponda. La llamada a `load_openerp_module(package.name)` está fuera de ese condicional. |
| U:527–541 | Forma `odoo.addons.{module_name}`. Si ya figura en `sys.modules`, retorna al llamador. Si falta, `__import__` inicia la importación Python, durante la cual pueden ejecutarse las declaraciones de clase. |
| U:543–570 · L:175–182 | Tras una importación nueva puede invocarse `post_load`. Los errores se propagan. En instalación se comprueba `pre_init_hook` antes de `registry.load(package)`. El retorno por importación previa no evita esa llamada. |
| R:435–454 | `Registry.load` recibe un `ModuleNode`, importa la referencia local a `models`, comprueba con `assert` que el registro no esté listo, limpia cachés y restablece propiedades calculadas. |

**Punto de consumo exacto · R:458–464**

```python
        model_names = []
        for model_def in models.MetaModel._module_to_models__.get(module.name, []):
            # models register themselves in self.models
            model_cls = model_classes.add_to_registry(self, model_def)
            model_names.append(model_cls._name)

        return model_names
```

- **458.** Prepara la lista de nombres que devolvería esta llamada.
- **459.** Selecciona por nombre de módulo. Si falta la clave, `.get` devuelve una lista vacía sin insertar la clave en el `defaultdict`. Recorre los elementos en el orden de la lista, sin ordenar por nombre técnico, deduplicar ni volver a evaluar `_register`.
- **461.** Entrega el registro actual y una declaración concreta a `model_classes.add_to_registry`. Su firma está en C:165. **Aquí termina el seguimiento de la construcción.**
- **462–464.** El contrato visible del llamador es recoger `_name` de cada clase devuelta y retornar la lista. No se ha inspeccionado cómo el llamado compone la clase ni se presupone que termine correctamente.

## 4. Recorrido estático desde el módulo hasta el registro

**Deducción estática.** El flujo de una construcción nueva combina tres órdenes independientes.

1. **Orden de los módulos de la base.** `Registry.new` proporciona registro y cursor a `load_modules`. Este carga primero `base`, selecciona candidatos y amplía el conjunto de nodos. `load_module_graph` recorre los admitidos según fase, profundidad y nombre de ordenación (R:239–248, L:359–388,437–453,143–148 y G:224–225).
2. **Orden de descubrimiento en Python.** Al importar el paquete por primera vez, los cuerpos de clase que llegan a `MetaModel.__init__` pueden añadir sus clases al final de la lista del módulo. Si el paquete ya está importado, el cargador puede reutilizar esa lista sin volver a ejecutar los cuerpos (U:536–548 y M:286–291).
3. **Orden de consumo en el registro.** El cargador llama a `registry.load(package)` y este recorre directamente la lista existente. El nodo selecciona la lista y el receptor de la llamada determina el registro que se pasa junto a cada declaración (L:130,173–182 y R:458–464).

Hay dos comprobaciones distintas. Encontrar el paquete en `sys.modules` evita repetir la importación Python. Encontrar el módulo en `registry._init_modules` omite el procesamiento de ese nodo en la pasada actual. Confundirlas impediría explicar por qué un módulo ya importado puede procesarse para otro registro.

## 5. Reconstrucción del caso SaleOrder

**Escenario condicional.** Se usa `inv00_lab` como nombre de referencia. No se presupone que tenga Ventas instalado ni que se haya construido un registro nuevo.

| Paso | Condición y resultado esperado | Evidencia |
|---|---|---|
| 1. Base | Si se construyera un registro nuevo para `inv00_lab`, su cursor determinaría qué filas de módulos se consideran. Una reutilización directa del registro podría evitar toda esta ruta. | R:99–111,161–169,180,317–318 |
| 2. Candidatura | `sale` no está en la tupla forzada. En el recorrido ordinario estudiado, su nombre tendría que entrar en la selección de estados y superar los filtros del grafo. | L:40,429–446 · G:230–247,280–309 |
| 3. Dependencias | El manifiesto declara exactamente `sales_team`, `account_payment` y `utm` como dependencias directas. Deben estar representadas en el grafo y mantenerse admitidas. El comentario de D:13 no añade dependencias directas. | D:11–15 · G:257–278,311–317 |
| 4. Turno | En modo `load` su fase sería 1, su profundidad sería uno más que la máxima de sus dependencias y su clave de desempate sería `sale`. Si ya figurase en `_init_modules`, se saltaría. | G:165–189,224–225 · L:143–148 |
| 5. Declaración | Si hubiera que importar `odoo.addons.sale`, el inicializador incluye `models` y este incluye `sale_order`. Allí se declara `SaleOrder(models.Model)` con `_name = "sale.order"`. La ruta de importación ordinaria permite deducir `_module = 'sale'`. | U:536–541 · A:6 · B:3–20 · S:34–45 · M:255–261,286–291 |
| 6. Localización | Si el paquete se procesara sin errores, `registry.load(package)` usaría `package.name == 'sale'`. La consulta equivalente es `MetaModel._module_to_models__.get('sale', [])`. Una lista ausente o vacía no produciría llamadas. | L:173–182 · R:435,458–461 |
| 7. Asociación | Si la iteración alcanzara el objeto clase `SaleOrder`, la llamada equivaldría a `model_classes.add_to_registry(registry, SaleOrder)`. El bucle no filtra por `'sale.order'` ni separa las definiciones de las extensiones. | R:39,459–462 · C:165 |

**Frontera precisa.** En L:182 el módulo ya está asociado al registro receptor. En R:461 se reúnen por primera vez en este recorrido de consumo **esa declaración individual y ese registro** como argumentos de la misma llamada. La posición exacta de `SaleOrder`, el resultado de la llamada y la disponibilidad final quedan pendientes.

## 6. Conclusiones demostradas

**Observaciones directas.** La escritura M:291 solo recibe la clave de módulo. La selección L:438–446 consulta estados de una base. La lectura R:459 usa el nombre del módulo seleccionado. La consulta pública R:402–404 busca un nombre técnico en el diccionario de un registro concreto.

**Deducción estática sobre la suficiencia de la evidencia.** Supóngase que la lista de `sale` contiene `SaleOrder`. Si la selección de una base no incluye `sale`, el recorrido descrito no visita ese nodo. Incluso si lo incluye, una dependencia ausente puede retirarlo antes de la iteración (G:257–269). En ambos casos la lista de Python puede permanecer intacta. Por tanto, su contenido por sí solo no permite afirmar disponibilidad. Tampoco una omisión en una pasada demuestra ausencia, porque el módulo podría haberse procesado en otra anterior (L:147–148,234–235).

Para acreditar la presencia en un registro listo habría que identificar la base, comprobar el estado de ese registro y verificar allí la resolución de `'sale.order'` (R:113–115,279–287,402–404). Eso aún no demostraría los permisos de un usuario ni todos los comportamientos del modelo.

## 7. Límites y preguntas abiertas

Se leyeron los archivos de la distribución identificada en P:2–3 mediante utilidades de texto y cálculo de huellas. No se importó ni ejecutó Odoo, no se consultó la base de datos y no se modificaron repositorios. No se inspeccionó el cuerpo de `add_to_registry`. Las referencias corresponden a esta copia local sin metadatos Git, identificada por SHA-256.

**Preguntas pendientes de observación o investigación posterior**

- ¿Qué estado tiene `sale` en la base de referencia y qué nodos sobreviven en una carga concreta?
- ¿Se reutilizan el registro o la importación del paquete? ¿Qué orden y contenido reales tiene la lista de `sale` cuando se consulta?
- ¿Llega `SaleOrder` a la llamada de R:461 y qué clase queda accesible bajo `sale.order` cuando el registro está listo?

### Huellas SHA-256 de los archivos completos

Rutas relativas a `/opt/odoo` salvo X. C se identificó por su firma. El cálculo de su huella cubre el archivo completo.

```text
P  d37b96c64e21f6be9209655cdcfa3976534370c5030a2b82256167437aa1bde9  PKG-INFO
M  0a2e01f5b7cc8367085a1f4b66a8d3a80663785b9bed5787d3551e03941badd7  odoo/orm/models.py
R  a05ad54a2f75cb3e43c71564e39339ee3c302cf828fad216340ee7ed807e5c89  odoo/orm/registry.py
C  c5d1f08d2edf0be0cc6933c75887b6c778aa9f68c7364e3e717901cac834392b  odoo/orm/model_classes.py
L  87758ad06cd28b24b2c67eb85ff0aa3b47f699c93cb91c60a9981af20547525c  odoo/modules/loading.py
G  584f0e71063b36211147bc8190a5e348d0674153ba7b981d71179a85d753b8c5  odoo/modules/module_graph.py
U  6f219fd607f78fb0d45fffc5492c7d673a2b0db9e04cfb6010f4a9611c66e819  odoo/modules/module.py
D  6d5ef0d7b79ca0be7cb3349b5730c048772a01cb9ffc5fd4d9d3807c5aaeae5b  odoo/addons/sale/__manifest__.py
A  ae543a19e9ac72e6ae2e0a845c350bf37846fb85d94bb6c69a0f721a66715320  odoo/addons/sale/__init__.py
B  9dff98586078c6cda57d6e302ea5e34b08d4b2caac2756f64fcea5f6fc1ace12  odoo/addons/sale/models/__init__.py
S  e08e3cdec2910f4308319a5b63c6d0f13212fa5a1632919caef93754f0c8666b  odoo/addons/sale/models/sale_order.py
X  5560dc694fb67fc5792ca0c0d4a9f6065ac244c0ea46e71c24aebaa16102e326  /etc/odoo/odoo.conf
T  06d4701bde2bfab8824398b13ca6d2373817e83a4d74b8ba4464491c5048e569  odoo/addons/test_base/tests/test_orm/test_schema.py
```

## 8. Implicaciones potenciales para Odoo Graph

**Hipótesis de producto.** Una consulta empresarial como «¿está disponible Ventas en esta instalación?» podría requerir separar la existencia del código, la selección del módulo, el procesamiento de la declaración y la presencia comprobada en el registro de la base. Cada afirmación podría llevar su evidencia y su grado de certeza.

Para explicar por qué una funcionalidad no aparece, podría ser útil conservar el modo de carga, las dependencias y el motivo de una omisión. Una lista vacía, una dependencia ausente y una inicialización previa conducen a explicaciones diferentes. Queda abierta la forma de representar esta información.

