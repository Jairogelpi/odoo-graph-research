# INV-01.01.02 — Descubrimiento de declaraciones mediante MetaModel

**12 de diciembre de 2026 · Odoo Enterprise 20.0+e.20261202 · Lectura estática**

**Respuesta breve.** Odoo recibe una clase en construcción, prepara su espacio de nombres y deja que Python cree la clase. Durante esa creación, los campos y objetos de tabla se anotan en listas de la clase. Después, `MetaModel.__init__` incorpora la **clase Python** a una lista del módulo. En el caso estudiado se espera `_module_to_models__['sale'].append(SaleOrder)`. La clave es el módulo de procedencia. La condición que comprueba si la clase define un modelo concreto se evalúa después (M:247–313).

## 1. Código fuente relevante

**Observación directa.** Las letras de las referencias identifican archivos de `/opt/odoo` en `odoo20_app`. Los números indican líneas del original. La sección 6 recoge sus huellas. M corresponde a `odoo/orm/models.py` y S a `odoo/addons/sale/models/sale_order.py`.

### MetaModel completa · M:228–319

```python
class MetaModel(type):
    """ The metaclass of all model classes.
        Its main purpose is to register the models per module.
    """
    _module_to_models__: defaultdict[str, list[MetaModel]] = defaultdict(list)

    pool: Registry | None
    """Reference to the registry for registry classes, otherwise it is a definition class."""

    _field_definitions: list[Field]
    _table_object_definitions: list[TableObject]
    _name: str
    _register: bool  # need to define on each Model, default: True
    _log_access: bool  # when defined, add update log columns
    _module: str | None
    _abstract: bool
    _auto: bool
    _inherit__: list[str] | None

    def __new__(meta, name, bases, attrs):
        # this prevents assignment of non-fields on recordsets
        attrs.setdefault('__slots__', ())
        # this collects the fields defined on the class (via Field.__set_name__())
        attrs.setdefault('_field_definitions', [])
        # this collects the table object definitions on the class (via TableObject.__set_name__())
        attrs.setdefault('_table_object_definitions', [])

        if attrs.get('_register', True):
            # determine '_module'
            if '_module' not in attrs:
                module = attrs['__module__']
                assert module.startswith('odoo.addons.'), \
                    f"Invalid import of {module}.{name}, it should start with 'odoo.addons'."
                attrs['_module'] = module.split('.')[2]

            _inherit = attrs.get('_inherit')
            if _inherit and isinstance(_inherit, str):
                attrs.setdefault('_name', _inherit)
                attrs['_inherit'] = [_inherit]

            if not attrs.get('_name'):
                # add '.' before every uppercase letter preceded by any non-underscore char
                attrs['_name'] = re.sub(r"(?<=[^_])([A-Z])", r".\1", name).lower()
                _logger.warning("Class %s has no _name, please make it explicit: _name = %r", name, attrs['_name'])

            assert attrs.get('_name')

        if '_inherit' in attrs:
            attrs['_inherit__'] = attrs.pop('_inherit')

        return super().__new__(meta, name, bases, attrs)

    def __init__(self, name, bases, attrs):
        super().__init__(name, bases, attrs)

        if '__init__' in attrs and len(inspect.signature(attrs['__init__']).parameters) != 4:
            _logger.warning("The method %s.__init__ doesn't match the new signature in module %s", name, attrs.get('__module__'))

        if not attrs.get('_register', True):
            return

        # Remember which models to instantiate for this module.
        if self._module:
            self._module_to_models__[self._module].append(self)

        if not self._abstract and self._name not in self._inherit:
            # this class defines a model: add magic fields
            def add_default(name, field):
                if name not in attrs:
                    setattr(self, name, field)
                    field.__set_name__(self, name)

            # make sure `id` field is still a `fields.Id`
            if not isinstance(self.id, Id):
                raise TypeError(f"Field {self.id} is not an instance of fields.Id")

            if attrs.get('_log_access', self._auto):
                from .fields_relational import Many2one  # noqa: PLC0415
                add_default('create_uid', Many2one(
                    'res.users', string='Created by', readonly=True))
                add_default('create_date', Datetime(
                    string='Created on', readonly=True))
                add_default('write_uid', Many2one(
                    'res.users', string='Last Updated by', readonly=True))
                add_default('write_date', Datetime(
                    string='Last Updated on', readonly=True))

    @property
    def _inherit(cls):
        if getattr(cls, 'pool', None) is not None:
            raise AttributeError("Registry Class shouldn't access attribute '_inherit'. Please use issubclass instead")
        return cls._inherit__
```

### Dónde se llenan las dos listas locales

**Observación directa.** Las líneas M:249–253 preparan los contenedores. Los métodos siguientes contienen las escrituras. Se reproducen las ramas que incorporan los objetos. F:394–414 establece antes que `is_model_definition` equivale a `getattr(owner, 'pool', None) is None` y separa el caso especial `self._args__ is None`, que retorna sin llegar a esta rama.

**F:415–421 · `odoo/orm/fields.py`, dentro de `Field.__set_name__`**

```python
        self.model_name = owner._name
        self.name = name

        if is_model_definition:
            assert '_base_fields__' not in self._args__
            self._module = owner._module
            owner._field_definitions.append(self)
```

**T:41–51 · `odoo/orm/table_objects.py`, dentro de `TableObject`**

```python
    def __set_name__(self, owner, name):
        # database objects should be private member fo the class:
        # first of all, you should not need to access them from any model
        # and this avoid having them in the middle of the fields when listing members
        assert name.startswith('_'), "Names of SQL objects in a model must start with '_'"
        assert not name.startswith(f"_{owner.__name__}__"), "Names of SQL objects must not be mangled"
        self.name = name[1:]
        if getattr(owner, 'pool', None) is None:  # models.is_model_definition(owner)
            # only for fields on definition classes, not registry classes
            self._module = owner._module
            owner._table_object_definitions.append(self)
```

## 2. Explicación instrucción por instrucción

**Lectura del código.** Las operaciones son observables en las líneas citadas. Sus efectos se deducen de la semántica de Python bajo las condiciones indicadas.

### Preparación y creación de la clase

| Líneas M | Instrucción y efecto |
|---|---|
| 228–232 | `MetaModel(type)` especializa la creación de clases. `defaultdict(list)` crea un diccionario compartido en la metaclase. Al consultar una clave ausente mediante corchetes, se crea una lista vacía. |
| 234–245 | Las anotaciones describen los atributos esperados. Por sí solas no asignan valores. Por ejemplo, anotar `pool` no instala un registro. |
| 247–249 | `__new__` recibe la metaclase, el nombre Python, las bases y el espacio de nombres. `setdefault('__slots__', ())` conserva una declaración explícita. Si falta, la subclase no introduce por defecto un diccionario de instancia propio. |
| 250–253 | Cada `setdefault` conserva la colección explícita si existe. En su ausencia prepara dos listas nuevas e independientes para los descriptores de esta declaración. |
| 255 | `attrs.get('_register', True)` consulta las entradas locales. Si el resultado es falso, omite la preparación de módulo y nombre y la normalización de cadenas. La creación de la clase continúa en 275. |
| 257–261 | Si falta la clave `_module`, lee `__module__`, comprueba el prefijo `odoo.addons.` con `assert` y toma el tercer componente al separar por puntos. Una clave explícita, incluso vacía, evita esa deducción. |
| 263–266 | Lee `_inherit`. Solo una cadena no vacía entra en la rama. `setdefault` usa esa cadena como `_name` si la clave falta. Después la envuelve en una lista de un elemento. Las listas y tuplas pasan sin conversión. |
| 268–273 | Si el nombre sigue ausente o tiene valor falso, inserta un punto delante de cada mayúscula ASCII precedida por un carácter distinto de guion bajo, convierte a minúsculas y registra un aviso. El `assert` exige un resultado verdadero. No comprueba unicidad. |
| 275–276 | Si existe `_inherit`, `pop` retira la clave y guarda el mismo valor en `_inherit__`, incluso si se omitió el bloque de 255. Si falta, estas líneas no crean esa clave. |
| 278 | Delega en `type.__new__` y devuelve la clase creada. Python llama a los métodos `__set_name__` de los descriptores presentes en el cuerpo durante esta operación. |

En F:403–421 se verifica el propietario, se distingue la definición por ausencia de un `pool` efectivo, se asignan modelo y nombre de campo y se añade el descriptor con su módulo. En T:45–51 se exige un nombre privado sin la transformación de nombres privados de Python, se quita el primer guion bajo y, para una definición, se guarda módulo y objeto. Los `self` de F y T son los descriptores respectivos.

### Inicialización de la clase creada

| Líneas M | Instrucción y efecto |
|---|---|
| 280–281 | `self` es ahora la clase creada. Se delega la inicialización de la clase en `type.__init__`. |
| 283–284 | Si el cuerpo declara su propio `__init__`, inspecciona el número de parámetros. Un recuento distinto de cuatro genera un aviso. No comprueba aquí sus nombres ni llama a ese constructor. |
| 286–287 | Si `_register` local tiene valor falso, termina. La clase y sus descriptores ya han pasado por la creación. |
| 290–291 | Si `self._module` tiene valor verdadero, añade la clase al final de la lista del módulo. No busca duplicados ni comprueba todavía si define un modelo. Un módulo vacío omite el añadido, pero no causa un retorno. |
| 293–294 | Evalúa primero `not self._abstract`. Solo si se cumple, comprueba que `self._name` no esté entre los padres. Esta condición abre el bloque de campos automáticos. |
| 295–298 | `add_default` comprueba la presencia del nombre en `attrs`. Si falta, asigna el descriptor a la clase con `setattr` y llama expresamente a `__set_name__` porque la clase ya está creada. |
| 300–302 | Comprueba que `self.id` siga siendo una instancia de `Id`. De lo contrario lanza `TypeError`. Aquí no crea el campo. La incorporación a la lista precede a esta comprobación. |
| 304–305 | Consulta `_log_access` local con `self._auto` como valor predeterminado. Cuando el resultado es verdadero, importa `Many2one` dentro de la rama. |
| 306–313 | En orden, propone `create_uid`, `create_date`, `write_uid` y `write_date`. Los identificadores son relaciones con `res.users` y las fechas son `Datetime`. Los cuatro candidatos son de solo lectura. Cada argumento se construye antes de que `add_default` decida si asignarlo. |
| 315–319 | La propiedad `_inherit` devuelve `cls._inherit__` si `pool` falta o es `None`. Con cualquier otro valor lanza `AttributeError` y remite a `issubclass`. |

## 3. Entradas y salidas de MetaModel

| Momento | Entrada | Salida o efecto |
|---|---|---|
| `__new__(meta, name, bases, attrs)` | Metaclase, nombre Python como cadena, tupla de bases Python y diccionario del cuerpo, incluidas las entradas que proporciona Python. | Modifica `attrs` y devuelve el objeto clase que crea la base de la metaclase (M:247–278). |
| `__init__(self, name, bases, attrs)` | La clase recién creada y los argumentos de construcción. `attrs` ya refleja las operaciones de `__new__`. | Retorno `None`. Puede añadir la clase a una lista y agregar descriptores a la clase (M:280–313). |

**Tres colecciones con contenidos distintos**

| Identificador | Pertenece a | Contiene |
|---|---|---|
| `_module_to_models__` | `MetaModel` | Listas de objetos clase agrupadas por `_module` (M:232,290–291). |
| `_field_definitions` | Cada declaración, por defecto | Objetos campo, incluidos los automáticos que se añadan (M:251,295–298 y F:415–421). |
| `_table_object_definitions` | Cada declaración, por defecto | Objetos de tabla declarados, como restricciones e índices (M:253 y T:41–51). |

**Dos usos de la herencia declarada.** En el cuerpo, `_inherit` es la entrada del autor. Después de M:275–276, `_inherit__` es el almacenamiento interno con dos guiones bajos finales. La lectura de `Clase._inherit` pasa por la propiedad de la metaclase. En cambio, `bases` contiene objetos clase Python. La lista de nombres técnicos no sustituye a `bases` en M:278.

## 4. Reconstrucción estática del caso SaleOrder

**Deducción condicionada, sin traza de ejecución.** Se supone que Python importa la declaración por la ruta ordinaria, que el cuerpo termina sin errores y que no hay alteraciones externas. A:6 y B:3–20 sustentan la ruta esperada. S:34–2940 delimita el cuerpo examinado para las comprobaciones de ausencia.

| Paso y entrada | Instrucción y transformación | Resultado esperado | Líneas |
|---|---|---|---|
| 1. `class SaleOrder(models.Model)` | Python seleccionaría la metaclase de la base. `Model` deriva de `AbstractModel`, alias de `BaseModel`. | `meta = MetaModel`, `name = 'SaleOrder'`, `bases = (models.Model,)` y `attrs` con los miembros locales. | S:9,34–49 · E:7–14 · M:363,6572–6575 |
| 2. Faltan las tres claves auxiliares | Los tres `setdefault` preparan el espacio de nombres. | `__slots__ = ()`, `_field_definitions = []` y `_table_object_definitions = []` en ese instante. | S:34–2940 · M:249–253 |
| 3. Faltan `_register` y `_module` locales | `get` devuelve verdadero por defecto. Del `__module__` esperado, `odoo.addons.sale.models.sale_order`, se toma el componente de índice 2. | `_module = 'sale'`. La consulta no inserta `_register=True` en el diccionario. | A:6 · B:3–20 · S:34–2940 · M:255–261,6587 |
| 4. `_name = 'sale.order'` y una lista de seis padres | La lista no entra en la rama de cadena. El nombre tiene valor verdadero, así que se omiten la expresión regular y el aviso. | Se conserva el nombre explícito. No hay que inferirlo de `SaleOrder`. | S:35,38–45 · M:263–273 |
| 5. Existe la clave `_inherit` | `pop` retira la clave y la asignación conserva el objeto lista. | `_inherit__` conserva los seis nombres en el orden original. La lectura por la propiedad los devolvería en la clase de definición. | S:38–45 · M:275–276,315–319 |
| 6. Espacio de nombres preparado | `super().__new__` crea la clase. Los descriptores de campo reciben el propietario y su nombre. | Entre otros, `name` y `create_date` quedarían en `_field_definitions` como objetos campo de `sale.order`, módulo `sale`. | M:278 · S:64–71,106–108 · F:394–421 |
| 7. Restricción e índice dentro del mismo paso de creación | Los métodos `__set_name__` validan los nombres y eliminan el primer guion bajo del nombre interno. | En `_table_object_definitions` se esperan los objetos llamados `date_order_conditional_required` y `date_order_id_idx`. | S:51–54,497 · E:27 · T:41–51,88,118–126,150 |
| 8. Clase creada, sin `__init__` propio | Se inicializa la clase. La comprobación de firma se omite y el segundo `get('_register', True)` permite continuar. | No se espera el aviso de firma ni el retorno anticipado. | S:34–2940 · M:280–287 |
| 9. `self._module = 'sale'` | Acceso a la lista y `append(self)`. | Se añadiría el objeto clase `SaleOrder` a `MetaModel._module_to_models__['sale']`. Se desconoce la posición absoluta. | M:232,290–291 |
| 10. `_abstract=False` por herencia y nombre propio ausente de la lista | La conjunción de M:293 resulta verdadera. | Entra en el bloque de definición concreta y prepara `add_default`. | M:293–298,6588 · S:35,38–45 |
| 11. `id` heredado de `BaseModel` | `Id.__get__` devuelve el descriptor al acceder desde la clase. Se comprueba su tipo. | Se espera que pase la comprobación sin crear otro `id`. | S:34–2940 · M:62,300–302,514 · I:88,102–108 |
| 12. Falta `_log_access` local y se hereda `_auto=True` | Se evalúan las cuatro propuestas con la guarda `name not in attrs`. | Se añadirían `create_uid`, `write_uid` y `write_date`. Se conserva el `create_date` local con `index=True`. | S:106–108,34–2940 · M:295–298,304–313,6586 · F:415–421 |

Los seis padres de S:38–45 son, en orden, `account.document.import.mixin`, `mail.activity.mixin`, `mail.thread.subject.suggested`, `portal.mixin`, `product.catalog.mixin` y `utm.mixin`. Ninguno coincide con `sale.order`. Los pasos 6 y 7 agrupan los efectos por tipo de descriptor. No implican dos recorridos distintos de la clase.

## 5. Conclusiones demostradas

**Observaciones directas**

- La **identidad Python** procede de la cabecera (`SaleOrder`, S:34). La **identidad técnica** se declara con `_name` (`sale.order`, S:35). La **procedencia** se conserva en `_module`, que puede deducirse de `__module__` (M:257–261). La etiqueta `Sales Order` de S:46 no participa en las decisiones de M:247–319.
- La incorporación por módulo y el tratamiento de una definición concreta tienen condiciones separadas. En M:290–291 se añade la clase. En M:293 se consulta si es concreta y si su propio nombre está ausente de los padres.
- M:434–443 documenta la extensión en el sitio cuando se omite `_name` y se designa un modelo mediante `_inherit`. M:263–266 explica cómo una cadena no vacía puede suministrar ese nombre.

**Deducciones estáticas**

| Condición al llegar a M:293 | Qué puede concluirse |
|---|---|
| Clase concreta y nombre propio ausente de los padres | Odoo la trata como definición a efectos de los campos automáticos. Es el caso esperado de `SaleOrder`. |
| Clase concreta y nombre propio presente entre los padres | Es compatible con una contribución al mismo modelo. Omite el bloque automático. La lista del módulo puede contenerla igualmente. |
| Clase abstracta | El primer operando basta para omitir el bloque. Ese hecho por sí solo no permite clasificarla como extensión. |

**Límite del criterio.** Este fragmento no consulta si el modelo ya existe, no demuestra que haya una única definición y no asigna una etiqueta explícita de «contribución». Inferir existencia previa solo por la pertenencia del nombre a la lista excedería la evidencia.

## 6. Limitaciones

**Procedencia comprobada.** P:2–3 identifica la distribución. REA inspeccionó en modo estático `C:\Users\User\Desktop\odoo-enterprise-docker\odoo20\config` mediante `inspect_artifact` (evidencia `ev_ecabdad895c2ab3f649a9b6293b1b870940efb386146928638ed9d28570aa2df`). La huella del archivo local coincide con C en el contenedor. C:14 incluye `/opt/odoo/odoo/addons`. La prueba del comportamiento de la metaclase procede del código leído directamente. La distribución carece de metadatos Git según INV-01.01.01. Las huellas identifican los bytes examinados y no acreditan un commit de origen.

**SHA-256 de archivos completos** · Rutas relativas a `/opt/odoo` salvo C.

```text
P  d37b96c64e21f6be9209655cdcfa3976534370c5030a2b82256167437aa1bde9  PKG-INFO
M  0a2e01f5b7cc8367085a1f4b66a8d3a80663785b9bed5787d3551e03941badd7  odoo/orm/models.py
S  e08e3cdec2910f4308319a5b63c6d0f13212fa5a1632919caef93754f0c8666b  odoo/addons/sale/models/sale_order.py
F  990bc91296bba15e52a63dad0dda583a537f5acf08cd6a2c91403fa852929dac  odoo/orm/fields.py
T  23a9c603efd16cd4bae080ff88c02bd0f05df193dc473c9e6886051e5eb7d7a1  odoo/orm/table_objects.py
I  55c5088053d74c3b69c6a515e2096ed26a0542e43646bc036888a19de1111598  odoo/orm/fields_misc.py
E  487a1457a7783840993c3a8b79643c9951367da41ee9b724220622b01c9bb0a5  odoo/models/__init__.py
A  ae543a19e9ac72e6ae2e0a845c350bf37846fb85d94bb6c69a0f721a66715320  odoo/addons/sale/__init__.py
B  9dff98586078c6cda57d6e302ea5e34b08d4b2caac2756f64fcea5f6fc1ace12  odoo/addons/sale/models/__init__.py
C  5560dc694fb67fc5792ca0c0d4a9f6065ac244c0ea46e71c24aebaa16102e326  /etc/odoo/odoo.conf
```

**Sin observación dinámica.** No se importó ni ejecutó Odoo, no se consultó la base de datos y no se alteraron los archivos de origen. Se usaron utilidades de lectura en el contenedor existente. No se verificaron el valor real de `__module__` en un proceso, la activación de los `assert`, el contenido previo o final de las listas, la identidad en memoria de los objetos ni el éxito de una importación concreta. Tampoco se determinó qué declaraciones están vigentes en `inv00_lab`.

## 7. Nuevos requisitos potenciales para Odoo Graph

**Hipótesis de producto, pendientes de validación**

- Para explicar de dónde procede un comportamiento podría ser útil conservar por separado clase Python, ruta de importación, módulo de Odoo, nombre técnico y ubicación en el archivo.
- Para evitar atribuciones incorrectas convendría distinguir valores explícitos, deducidos, heredados y añadidos automáticamente. La diferencia entre `create_date` y `write_date` ofrece un caso de comprobación.
- Para comunicar el grado de certeza sería útil distinguir una declaración encontrada en código, su incorporación prevista a una colección y su presencia comprobada en una instalación.

## 8. Preguntas abiertas para la siguiente investigación

1. ¿Qué código consume `_module_to_models__` y qué determina el orden en que considera sus declaraciones?
2. ¿Dónde se verifica que una contribución al mismo nombre técnico tenga una definición disponible?
3. ¿Cómo se resuelven varias declaraciones del mismo campo y cómo se conserva la procedencia de la que prevalece?
4. ¿Qué evidencia permitiría comprobar qué declaraciones de `sale.order` participan en una base concreta?

Estas preguntas quedan abiertas. La investigación termina en las colecciones de definiciones.

