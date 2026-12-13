# INV-01.01.04 — Construcción de las clases del registro de Odoo 20

**12 de diciembre de 2026 · Enterprise 20.0+e.20261202 · Investigación estática**

**Respuesta.** Odoo comprueba si el nombre técnico figura entre los padres. Si figura, recupera la clase existente del registro y la modifica. Si no figura, crea una clase nueva cuya única base Python inicial es la declaración recibida. En ambos caminos reúne las bases previstas, inicializa atributos y guarda la clase bajo el nombre técnico. La aplicación de las bases previstas a Python queda diferida (C:179–245,353–361).

## 1. Implementación de add_to_registry

**Observación directa.** `Registry.load` entrega su propio registro y cada clase de definición a `model_classes.add_to_registry(self, model_def)`. Después recoge el atributo `_name` del resultado (R:458–464). La función devuelve un objeto clase. No devuelve una instancia de pedido ni una cadena.

**Fuente íntegra de la función** · `odoo/orm/model_classes.py:165–245` (C). Las claves de archivo y huellas están en la sección 7.

```python
def add_to_registry(registry: Registry, model_def: type[BaseModel]) -> type[BaseModel]:
    """ Add a model definition to the given registry, and return its
    corresponding model class.  This function creates or extends a model class
    for the given model definition.
    """
    assert is_model_definition(model_def)

    if hasattr(model_def, '_constraints'):
        _logger.warning("Model attribute '_constraints' is no longer supported, "
                        "please use @api.constrains on methods instead.")
    if hasattr(model_def, '_sql_constraints'):
        _logger.warning("Model attribute '_sql_constraints' is no longer supported, "
                        "please define models.Constraint on the model.")

    # all models except 'base' implicitly inherit from 'base'
    name = model_def._name
    parent_names = list(model_def._inherit)
    if name != 'base':
        parent_names.append('base')

    # create or retrieve the model's class
    if name in parent_names:
        if name not in registry:
            raise TypeError(f"Model {name!r} does not exist in registry.")
        model_cls = registry[name]
        _check_model_extension(model_cls, model_def)
    else:
        model_cls = type(name, (model_def,), {
            'pool': registry,                       # this makes it a model class
            '_name': name,
            '_register': False,
            '_original_module': model_def._module,
            '_inherit_module': {},                  # map parent to introducing module
            '_inherit_children': OrderedSet(),      # names of children models
            '_inherits_children': set(),            # names of children models
            '_fields__': {},                        # populated in _setup()
            '_fields_update_order__': {},           # populated in _post_model_setup__()
            '_table_objects': frozendict(),         # populated in _setup()
        })
        model_cls._fields = MappingProxyType(model_cls._fields__)

    # determine all the classes the model should inherit from
    bases = LastOrderedSet([model_def])
    for parent_name in parent_names:
        if parent_name not in registry:
            raise TypeError(f"Model {name!r} inherits from non-existing model {parent_name!r}.")
        parent_cls = registry[parent_name]
        if parent_name == name:
            for base in parent_cls._base_classes__:
                bases.add(base)
        else:
            _check_model_parent_extension(model_cls, model_def, parent_cls)
            bases.add(parent_cls)
            model_cls._inherit_module[parent_name] = model_def._module
            parent_cls._inherit_children.add(name)

    # model_cls.__bases__ must be assigned those classes; however, this
    # operation is quite slow, so we do it once in method _prepare_setup()
    model_cls._base_classes__ = tuple(bases)

    # determine the attributes of the model's class
    _init_model_class_attributes(model_cls)

    check_pg_name(model_cls._table)

    # Transience
    if model_cls._transient and not model_cls._log_access:
        raise TypeError(
            "TransientModels must have log_access turned on, "
            "in order to implement their vacuum policy"
        )

    # update the registry after all checks have passed
    registry[name] = model_cls

    # mark all impacted models for setup
    for model_name in registry.descendants([name], '_inherit', '_inherits'):
        registry[model_name]._setup_done__ = False

    safe_checker.add_hook(model_cls, None)  # Optimization to serialize recordset(s) faster
    return model_cls
```

## 2. Entidades participantes

| Entidad | Identidad y función | Evidencia |
|---|---|---|
| `model_def` | Objeto clase Python que aporta una definición o extensión. El predicado exige que sea instancia de `models.MetaModel` y que `pool` falte o valga `None`. | C:37–45,155–157,170 |
| `model_cls` | Clase creada para el registro o recuperada de él. Sus instancias representan conjuntos de registros. `is_model_class` comprueba únicamente que `pool` sea distinto de `None`. | C:47–52,160–162,189–204 |
| `name` | Cadena tomada de `model_def._name`. Sirve de clave y, en la rama de creación, también de nombre Python de la clase dinámica. | C:180,192–194,238 |
| `registry` | Receptor asociado a una base por `db_name`. Mantiene `models`, un diccionario de nombres técnicos a objetos clase. | R:86–90,294,317,402–408 |
| Bases Python | `__bases__` contiene las clases directas actualmente aplicadas. `_base_classes__` guarda la tupla que Odoo prevé aplicar durante la preparación. | C:192,207–223,353–361 |
| Padres declarados | `model_def._inherit` contiene nombres técnicos. El constructor copia esos nombres y, excepto para `base`, añade `'base'`. Los resuelve en el registro receptor. | C:179–183,208–219 |

**Deducción estática.** Los dos predicados son asimétricos. La prueba de clase del registro no verifica el tipo de `pool` ni que exista una entrada en el diccionario. Una clase recién creada ya satisface ese predicado en C:193, antes de que C:238 la publique. Además, la propiedad de la metaclase rechaza leer `_inherit` sobre una clase con `pool` distinto de `None` mediante `AttributeError` (M:315–319). El constructor lee ese atributo de la declaración.

## 3. Explicación instrucción por instrucción

### Entrada y bifurcación

| Líneas C | Instrucción y efecto observable en el código |
|---|---|
| 165–170 | Recibe `registry: Registry` y `model_def: type[BaseModel]`. La anotación de retorno es `type[BaseModel]`. El `assert` comprueba la definición con C:155–157. Una entrada incompatible da `AssertionError` si las aserciones están activas. |
| 172–177 | Dos comprobaciones independientes con `hasattr` avisan sobre `_constraints` y `_sql_constraints`. Estas ramas escriben avisos y permiten continuar. |
| 179–183 | Lee el nombre, copia `_inherit` a una lista y agrega el padre implícito salvo para el propio `base`. La copia mantiene intacta la lista de origen. Aquí no se eliminan repeticiones. |
| 186–190 | Si el nombre aparece en la lista, exige una entrada previa. Recupera el objeto con `registry[name]` y llama a `_check_model_extension`. |
| 191–204 | En el otro caso, `type(name, (model_def,), {...})` crea una clase derivada de la declaración. El constructor añade después una vista de solo lectura sobre el diccionario interno de campos. |

**Metaclase, deducción por la jerarquía Python.** La llamada escrita es `type(...)`. Para `SaleOrder`, Python seleccionaría `MetaModel` por la base suministrada. S:9,34 y F:7–14 remiten a `Model`, que hereda de `AbstractModel`, alias de `BaseModel`, cuya metaclase es `MetaModel(type)` (M:228,363,6572–6575). El espacio de nombres dinámico contiene `_register=False`. Se preparan `__slots__`, `_field_definitions` y `_table_object_definitions`, se omite la rama de M:255 y el inicializador retorna en M:286–287 antes del `append` de M:291. Crear la clase del registro no la vuelve a añadir a la lista de declaraciones.

### Atributos propios de una clase nueva

| Líneas C | Asignación y propósito |
|---|---|
| 193–195 | `pool = registry` vincula la clase con su registro. `_name = name` conserva la identidad técnica. `_register = False` evita el redescubrimiento. |
| 196–197 | `_original_module` recibe `model_def._module`. `_inherit_module` empieza vacío y asociará nombres de padres con módulos. |
| 198–199 | `_inherit_children` empieza como `OrderedSet()` y `_inherits_children` como `set()`. Son colecciones separadas de nombres de hijos. |
| 200–204 | `_fields__` y `_fields_update_order__` empiezan como diccionarios vacíos. `_table_objects` recibe `frozendict()`. `_fields` es un `MappingProxyType` sobre `_fields__`, una vista de solo lectura que refleja cambios del diccionario subyacente. |

### Bases previstas y relaciones entre modelos

| Líneas C | Instrucción y efecto |
|---|---|
| 207 | Crea `LastOrderedSet([model_def])`. Su `add` descarta primero el elemento y lo vuelve a insertar. Si se repite, cuenta la posición de la última inserción (C:16–21, T:14 y L:1066–1070). |
| 208–211 | Recorre los nombres en orden. Cada uno debe existir en el registro, incluido el padre implícito. Si falta, lanza `TypeError`. Si existe, recupera la clase. |
| 212–214 | Para el nombre del propio modelo, añade las bases previstas que ya tenía la clase, una por una. Así evita añadir la clase como base de sí misma. |
| 215–219 | Para otro padre llama a `_check_model_parent_extension`, añade la clase del padre, asigna `_inherit_module[parent_name] = model_def._module` y anota al hijo en `parent_cls._inherit_children`. |
| 221–223 | Convierte el conjunto ordenado en `tuple` y lo guarda en `_base_classes__`. La asignación a `__bases__` se pospone por su coste. |
| 225–226 | Invoca `_init_model_class_attributes(model_cls)` tanto al crear como al extender. |

### Inicialización de atributos y cierre

| Líneas C | Instrucción y efecto |
|---|---|
| 281–289 | El auxiliar exige una clase con `pool`. Toma el nombre como descripción inicial, sustituye puntos por guiones bajos para la tabla, parte de `_auto` para `_log_access` y abre dos acumuladores vacíos. |
| 291–298 | Recorre las bases previstas en orden inverso. Solo para definiciones, avisa si falta la descripción y el nombre propio no está en sus padres. Usa descripción y tabla cuando tienen valor verdadero. Para `_log_access`, `getattr` conserva incluso un valor explícito falso. |
| 300–309 | Para todas las bases combina `_inherits` mediante `update` y concatena los elementos de `_depends` por nombre. Solo asigna cada acumulador si contiene entradas. |
| 311–318 | Usa `model_cls.pool` para anotar al modelo en `_inherits_children` de los padres de `_inherits`. Recalcula recursivamente los atributos de los hijos de `_inherit_children`. Son mecanismos diferenciados. |
| 228 | `check_pg_name` valida la cadena de tabla. U:16,94–99 exige el patrón `^[a-z_][a-z0-9_$]*$` sin distinguir mayúsculas y una longitud máxima de 63 caracteres. Cada incumplimiento produce `ValidationError`. No comprueba aquí la existencia física de la tabla. |
| 230–235 | Si `_transient` es verdadero y `_log_access` falso, lanza `TypeError`. |
| 237–238 | `registry[name] = model_cls` llega a `Registry.__setitem__`, que ejecuta `self.models[model_name] = model` (R:406–408). Esta es la escritura en el diccionario. |
| 240–242 | `registry.descendants([name], '_inherit', '_inherits')` incluye el propio modelo y los descendientes alcanzables por ambas colecciones. R:417–433 usa una cola y evita revisitas. A cada clase encontrada se le asigna `_setup_done__ = False`. |
| 244–245 | `safe_checker.add_hook(model_cls, None)` asigna a ese tipo el manejador por defecto `_hook_nop` (C:22, E:3, H:348–349,675). Devuelve `model_cls`. |

**Frontera posterior.** C:353–361 comprueba si la preparación ya estaba hecha. En caso pendiente, solo cambia `__bases__` cuando difiere de `_base_classes__`. C:333–350 sitúa después la configuración de modelos, campos y orden de actualización. El retorno de la función estudiada no acredita que esas fases hayan terminado.

## 4. Creación frente a modificación

**Observación directa.** El primer criterio es `name in parent_names` (C:186). La existencia de la clave se comprueba explícitamente en la rama de extensión.

| ¿Nombre propio entre los padres? | ¿Existe en el registro? | Resultado si las demás comprobaciones pasan |
|---|---|---|
| No | No | Crea una clase y la incorpora (C:191–204,238). |
| No | Sí | Crea otra clase y sobrescribe la entrada al llegar a C:238. La función no contiene una guarda específica contra esta duplicidad (R:406–408). |
| Sí | Sí | Recupera y modifica el mismo objeto clase. Conserva sus bases previstas al procesar el nombre propio y vuelve a asignar la entrada (C:186–190,212–214,238). |
| Sí | No | `TypeError` en C:187–188. No se crea una clase de reserva. |

**Otras condiciones de rechazo**

- **Extensión del mismo nombre** (C:248–270). `_check_model_extension` lanza `TypeError` si `model_def._table` tiene valor verdadero, incluso si coincide con la tabla actual. También rechaza convertir una clase abstracta en concreta o cambiar `_transient` en cualquiera de los dos sentidos. La comprobación de abstracción no es simétrica.
- **Padre de `_inherit` ausente** (C:208–210). Se lanza `TypeError` con los nombres del modelo y del padre. Para un padre distinto, C:273–278 también rechaza con `TypeError` que una clase abstracta herede de una concreta.
- **Padre de `_inherits` ausente** (C:311–314 y R:402–404). El acceso es directo por clave. Si falta, se deduce un `KeyError` sin conversión local al `TypeError` del bucle anterior.
- **Otras guardas** (C:170,228–235,283). Se aplican las aserciones y validaciones de la sección 3. No hay un bloque local que capture todas las excepciones procedentes de las operaciones auxiliares.

**Deducción sobre fallos parciales.** Aunque la escritura en el diccionario se sitúa después de las comprobaciones, C:218–219 ya puede haber modificado relaciones con padres anteriores. En una extensión se trabaja sobre el mismo objeto recuperado. La función no muestra una reversión local de esas mutaciones. El tratamiento global de una carga fallida queda fuera del alcance.

## 5. Reconstrucción estática de SaleOrder

**Escenario condicional, sin traza de ejecución.** Se supone que el receptor es un registro en construcción, que la declaración original ha sido importada por la ruta ordinaria de Ventas y que el cargador llega a R:461. No se da por hecho que esta sea la única contribución a `sale.order`.

| Paso | Entrada y decisión | Resultado esperado | Referencias |
|---|---|---|---|
| 1 | Se recibe la clase `SaleOrder(models.Model)`, con `pool` ausente o `None`. | Superaría la prueba de definición. Con importación ordinaria, `_module` sería `'sale'`. | S:9,34–35 · M:255–261,363,6572–6575 · C:155–157,170 |
| 2 | `_name` vale `'sale.order'`. Se copian los seis nombres de `_inherit` y se añade `'base'`. | Ninguno coincide con `'sale.order'`. Se elige creación incluso si la clave ya existiese. | S:35–45 · C:179–192 |
| 3 | Se llama a `type` con la declaración como única base inicial. | Nuevo objeto distinto de `SaleOrder`. Se esperan `__name__ == 'sale.order'`, `_name == 'sale.order'`, `__bases__ == (SaleOrder,)`, `pool is registry` y `_original_module == 'sale'`. | C:192–204 · M:228,247–255,286–291 |
| 4 | Deben encontrarse las siete clases de padres. La clase creada hereda inicialmente `_abstract=False` de `Model`. | Se añadirían las clases de esos padres y se anotarían las relaciones. Faltar uno impediría concluir la llamada. | S:34–45 · M:6586–6588 · C:207–223,273–278 |
| 5 | La definición declara `_description = "Sales Order"`. No redefine `_table` ni `_log_access`. | Se esperan `_description == 'Sales Order'`, `_table == 'sale_order'`, `_log_access == True` por `_auto` y `_transient == False`. La tabla satisface la validación del nombre. | S:34–49,34–2940 · M:422,464,6586–6588 · C:281–309,228–235 · U:16,94–99 |
| 6 | Si las comprobaciones y accesos auxiliares terminan correctamente, se guarda la clase, se marca la preparación pendiente y se registra el manejador. | En ese instante, la clase devuelta sería el objeto de `registry.models['sale.order']`, con `_setup_done__ == False`. | C:237–245 · R:406–408,417–433 |

**Tupla prevista al terminar esta aportación.** En la notación siguiente, `r` designa el registro receptor. Es una reconstrucción simbólica de `_base_classes__` a partir de S:38–45 y C:179–183,207–223, suponiendo que las siete claves resuelvan a clases distintas.

```text
(SaleOrder,
 r['account.document.import.mixin'],
 r['mail.activity.mixin'],
 r['mail.thread.subject.suggested'],
 r['portal.mixin'],
 r['product.catalog.mixin'],
 r['utm.mixin'],
 r['base'])
```

La primera posición es la declaración original. Las demás son clases del registro. La tupla no describe el orden final de resolución de métodos. Nuevas contribuciones pueden modificarla antes de que C:360–361 la aplique.

## 6. Conclusiones demostradas

1. **La declaración conserva su identidad.** En creación, Odoo la usa como base de otra clase. En extensión, recupera una clase ya vinculada al registro (C:186–204).
2. **El vínculo y la publicación ocurren en momentos distintos.** La clase nueva recibe `pool` en C:193. La asignación a `registry.models` llega por C:238 y R:406–408.
3. **La procedencia tiene límites.** `_original_module` se inicializa al crear la clase. `_inherit_module[parent_name]` se escribe por padre distinto y puede sobrescribirse al procesar otra declaración. Ninguno de estos dos atributos constituye por sí solo un historial completo de aportaciones (C:196–197,215–219).
4. **La clase registrada puede estar pendiente de preparación.** El propio constructor marca ese estado. Las bases previstas y las bases directas aplicadas son observaciones diferentes (C:221–223,240–242,353–361).

## 7. Límites y preguntas abiertas

**Evidencia y método.** P:2–3 identifica la distribución en `odoo20_app`. Se leyeron los archivos de `/opt/odoo` sin importar ni ejecutar Odoo y sin consultar bases de datos. REA inspeccionó la carpeta de INV-01.01.03 con `inspect_artifact` y registró la evidencia `ev_1625f770008efc9c394f071aad4f7a04e265a4d1699b03fad4b9908fec5dace0`. El SHA-256 de su `Informe.md` coincide con el calculado directamente, `4615d53b75e714477e84e078b1cfedcf608d5e52a60eb3cf0f36bdfc62cce21d`. REA acredita el archivo de referencia empleado. Los hallazgos de Python proceden de lectura estática.

Se cotejaron P, C, R, M y S con INV-01.01.03 y F con INV-01.01.02. **Las seis huellas coinciden.** U, T, L, E y H se documentan en esta fase. La copia de distribución identificada en las fases anteriores carece de metadatos Git. Se citan las líneas del contenido local.

**SHA-256 de los archivos completos** · Rutas relativas a `/opt/odoo`.

```text
P  d37b96c64e21f6be9209655cdcfa3976534370c5030a2b82256167437aa1bde9  PKG-INFO
C  c5d1f08d2edf0be0cc6933c75887b6c778aa9f68c7364e3e717901cac834392b  odoo/orm/model_classes.py
R  a05ad54a2f75cb3e43c71564e39339ee3c302cf828fad216340ee7ed807e5c89  odoo/orm/registry.py
M  0a2e01f5b7cc8367085a1f4b66a8d3a80663785b9bed5787d3551e03941badd7  odoo/orm/models.py
S  e08e3cdec2910f4308319a5b63c6d0f13212fa5a1632919caef93754f0c8666b  odoo/addons/sale/models/sale_order.py
F  487a1457a7783840993c3a8b79643c9951367da41ee9b724220622b01c9bb0a5  odoo/models/__init__.py
U  8b85491c3d370c7d4e45851c510ae133596408f3f51e2f47f9e7463df07e07e6  odoo/orm/utils.py
T  19ec3249e558aa081ee0f1e86bb8415c7af53be80d1d1198b20a96e6f4e341bb  odoo/tools/__init__.py
L  caa41d67f07128dc089dfe0f449c004dceb6f94abc135ac19ea24c110a14fbb6  odoo/tools/misc.py
E  15d0c7844a1e55cd243036296048218da699fea8af6d81fa13ef2f1e664f019d  odoo/tools/safe_eval/__init__.py
H  9f3321280b356510badd069f7c951681f6f355500ce83b117eba58c05a281927  odoo/tools/safe_eval/runtime.py
```

**Pendiente de observación.** No se verificaron los objetos en memoria, las declaraciones efectivamente procesadas, su orden, los padres disponibles o la clase resultante en `inv00_lab`. Tampoco se verificó la existencia física de tablas.

- ¿Qué otras declaraciones llegan para el mismo nombre y qué información de procedencia permanece después de cada llamada?
- ¿Qué diferencias existen entre las bases previstas y las aplicadas en una instalación concreta?
- ¿Qué evidencia permitiría atribuir un comportamiento observado a una contribución concreta una vez terminada la preparación?

La resolución completa de herencias, los campos efectivos, las dependencias de cálculo y la inicialización de tablas quedan fuera del estudio.

## 8. Implicaciones para Odoo Graph

**Hipótesis de producto, sin decidir una representación.**

| Problema | Implicación potencial |
|---|---|
| Identificar el comportamiento efectivo | Asociar cualquier afirmación a una base y a un estado de preparación. Una clave en el registro todavía puede representar una clase pendiente de configuración. |
| Atribuir funcionalidades | Conservar la declaración, su módulo y el orden de las aportaciones cuando se conozca. El módulo original no basta para atribuir un método concreto. |
| Incorporar extensiones nativas | Distinguir una ampliación que incluye el nombre propio en los padres de una nueva definición que reutiliza una clave. La segunda puede reemplazar la entrada. |
| Anticipar incompatibilidades | Diferenciar padres ausentes, redefinición de tabla, incompatibilidad de abstracción y cambio de transitoriedad. Cada caso tiene una condición comprobable distinta. |
| Distinguir cambios declarados de efectivos | Separar lo escrito en el código, lo aceptado por el constructor y lo comprobado después de la preparación. Así se evitaría presentar como activo un cambio meramente previsto. |

