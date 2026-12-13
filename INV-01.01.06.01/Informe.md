# INV-01.01.06.01 — Naturaleza e identidad de un campo en Odoo 20

**12 de diciembre de 2026 · Enterprise 20.0+e.20261202 · Lectura estática y experimento de Python aislado**

## 1. Fundamentos de Python · un atributo, dos formas de acceso

Una **clase** define un tipo de objeto. Llamar a la clase crea normalmente una **instancia**. Si se hace esa llamada dentro del cuerpo de otra clase y se asigna el resultado a un nombre, el objeto queda en el espacio de nombres de la clase que lo contiene.

Python permite que ese objeto controle cómo se lee o se asigna el atributo. Se llama **descriptor**. Tres operaciones ayudan a entender el caso estudiado.

| Momento | Operación de Python | Información disponible |
|---|---|---|
| Creación de la clase propietaria | `descriptor.__set_name__(owner, name)` | Python comunica la clase que contiene el objeto y el nombre que recibió en su cuerpo. Este aviso por sí solo no convierte al objeto en descriptor. |
| Lectura | `descriptor.__get__(instance, owner)` | En el acceso ordinario por la clase, la instancia es `None`. En el acceso por una instancia, el descriptor recibe el objeto concreto. El método decide qué devolver. |
| Asignación por una instancia | `descriptor.__set__(instance, value)` | El descriptor recibe al destinatario y el valor propuesto. Puede controlar qué hace con él. |

Un descriptor que implementa lectura y asignación es un **descriptor de datos**. En la búsqueda ordinaria tiene prioridad sobre una entrada homónima del diccionario de la instancia. El atributo pertenece a la clase, pero una lectura puede producir valores distintos para instancias distintas.

## 2. Experimento aislado y reproducible

**Experimento · CPython 3.12.3.** [descriptor.py](descriptor.py) usa únicamente `sys` y `typing`. Las líneas 8–23 implementan los tres métodos. Las líneas 25–34 definen un tipo genérico especializado y una clase propietaria. Las líneas 36–51 comprueban identidades, asignan dos referencias ficticias e introducen deliberadamente una entrada homónima en el diccionario de una instancia.

Para repetirlo desde la carpeta del informe con Python 3.12, ejecutar `python -I -S -B descriptor.py`. La ejecución documentada utilizó el intérprete del laboratorio desde PowerShell con el siguiente comando.

```powershell
Get-Content -Raw .\descriptor.py | docker exec -i -w / odoo20_app /usr/bin/python3 -I -S -B -
```

**[Salida capturada](Resultados.txt)**

```text
cpython 3.12.3
__set_name__ Pedido name
metaclase: type
jerarquia: Referencia Texto Descriptor Generic object
__get__ clase
__set__ P-01
__set__ P-02
__get__ instancia
__get__ instancia
valor a: P-01 valor b: P-02
entrada homonima: sombra
OK
```

Se observó una notificación del nombre y dos asignaciones. `vars(Pedido)['name']` recuperó el objeto almacenado directamente. La lectura `Pedido.name` pasó por `__get__` y devolvió ese mismo objeto. En cambio, `a.name` produjo `P-01` pese a la entrada `sombra`, y `b.name` produjo `P-02`. El descriptor conservó su identidad.

El diccionario `datos` y la entrada `sombra` son recursos del ejemplo. Odoo describe sus instancias como conjuntos de registros y declara ranuras propias (M:382–391). El ensayo comprueba el protocolo de Python, sin reproducir el almacenamiento del ORM.

## 3. El caso real · sale.order.name

**Observación estática.** En `odoo/addons/sale/models/sale_order.py`, S:9 importa `fields` y `models`. S:34–35 declara `class SaleOrder(models.Model)` y `_name = "sale.order"`. Dentro de esa clase aparece el siguiente fragmento íntegro (S:64–71). Las letras de las referencias remiten al [inventario de fuentes](Inventario.md).

```python
    name = fields.Char(
        string="Order Reference",
        required=True,
        copy=False,
        readonly=False,
        index="trigram",
        default=lambda s: s.env._("New"),
    )
```

**Respuesta a la pregunta científica.** La expresión de la derecha construye una instancia de `Char` que contiene la definición y participa en el acceso al atributo. La asignación de la izquierda aporta el nombre técnico `name`. El texto de un pedido concreto se obtendría después, al leer el atributo sobre un registro. La propia documentación de `Field` describe esta doble responsabilidad de definición y acceso (F:90–93).

| Argumento y línea | Significado documentado | Qué puede afirmarse de esta declaración |
|---|---|---|
| `string="Order Reference"` · S:65 | Etiqueta visible para el usuario (F:95–96). | Identifica el texto de presentación solicitado. El nombre técnico sigue siendo `name`. |
| `required=True` · S:66 | Indica que se requiere un valor (F:105). | Se declara obligatorio. No identifica por sí solo dónde se realiza cada validación. |
| `copy=False` · S:67 | Controla la copia del valor al duplicar el registro (F:139–145, T:499–501). | Se solicita excluir el valor original de la copia automática. La regla especial de `Char` para nombres solo propone su alternativa si falta la clave `copy` (T:529–534). |
| `readonly=False` · S:68 | Control de solo lectura en la interfaz (F:100–103). | El argumento no impone solo lectura. Por sí solo tampoco otorga permisos ni demuestra que una vista concreta sea editable. |
| `index="trigram"` · S:69 | Solicitud de índice GIN de trigramas para búsqueda textual. La documentación excluye campos no almacenados y virtuales (F:107–115). | Se conoce la petición. No se comprobó la existencia de un índice físico. |
| `default=lambda s: s.env._("New")` · S:70 | Se admite una función que recibe un conjunto de registros y devuelve un valor (F:117–120). `env._` traduce en el idioma del entorno (A:346–359). | Se pasa la función. Su cuerpo se evaluaría al invocarla. La declaración no asigna ahora una referencia concreta ni garantiza el texto final de un pedido. |

## 4. De fields.Char a Field

**Observación estática.** La ruta de exportación y la de herencia responden a preguntas distintas.

1. S:9 incorpora el nombre `fields` desde `odoo`. El paquete público `odoo/fields/__init__.py` reexporta `Field` desde `odoo.orm.fields` y `Char` desde `odoo.orm.fields_textual` (E:1–9). No se declara allí una segunda clase `Char` ni se usa un alias `as` para esos dos nombres.
2. En `odoo/orm/fields_textual.py`, T:20 importa `Field` desde `.fields`. T:28–32 declara `BaseString(Field[str | typing.Literal[False]])`. La anotación permite expresar texto o el literal `False`. No es una segunda clase padre llamada `False`.
3. T:495–497 define `Char(BaseString)` como campo de texto habitualmente de una línea. T:520 asigna `type = 'char'`. Esta cadena es el identificador de tipo de Odoo. La expresión Python `type(objeto)` identifica la clase Python del objeto.
4. En `odoo/orm/fields.py`, F:90 declara `class Field[T]`. F:324–345 define `_by_type__` y usa `__init_subclass__` para registrar por `setdefault` subclases con tipo verdadero. F:347–356 prepara listas de atributos relacionados y descriptivos. Este trabajo se refiere al tipo de campo. Cada llamada a `Char(...)` crea una instancia de ese tipo.

**Jerarquía deducida para Python 3.12**

```text
odoo.orm.fields_textual.Char
  → odoo.orm.fields_textual.BaseString
  → odoo.orm.fields.Field
  → typing.Generic
  → object
```

Las tres primeras clases están explícitas en las fuentes. La base genérica implícita de `Field[T]` y la metaclase ordinaria `type` se deducen de la sintaxis genérica de Python 3.12 y las cabeceras, sin metaclase propia en esta cadena. El experimento reproduce esa forma de declaración (descriptor.py:8,25–29 y Resultados.txt:3–4). No se observó el MRO de Odoo en ejecución. `__init_subclass__` es un método de inicialización de subclases. `MetaModel` interviene en la clase propietaria del campo (M:228,363,6572–6575), no en la jerarquía anterior.

## 5. Qué conserva el objeto y cómo recibe su identidad

**Observación estática, en orden de construcción.**

1. **Argumentos.** `Char` hereda el constructor de `BaseString` (T:34–38,495–573). El constructor normaliza `translate` si se proporciona y no es una función invocable. S:64–71 no pasa ese argumento. Delega `string` y las demás palabras clave en `Field.__init__`.
2. **Conservación.** F:327–329 incorpora `string` al diccionario y construye `self._args__` excluyendo únicamente valores idénticos a `SENTINEL`. F:21 importa ese marcador y `frozendict` de U:125–130,1655–1663. El resultado es una vista de solo lectura sobre una copia del mapa. Esto no congela recursivamente sus valores.
3. **Nombre pendiente.** El constructor no recibe las cadenas `sale.order` ni `name` como argumentos de identidad. F:274–287 declara `_module` inicialmente en `None` y `name` y `model_name` como cadenas vacías. M:247–251,256–261,278 prepara la colección de campos y la procedencia de la clase propietaria y delega la creación de la clase en Python.
4. **Vinculación.** `Field.__set_name__(self, owner, name)` distingue la clase de definición por ausencia de un `pool` efectivo (F:394–404). En el camino de una definición nueva, F:415–421 toma `owner._name`, guarda el nombre del atributo y el módulo, y añade **el mismo objeto** a `owner._field_definitions`. F:422–429 condiciona la preparación de atributos. F:406–413 describe por separado el caso de reutilización sin argumentos.
5. **Límite temporal.** F:362–372 distingue los parámetros entregados al constructor de los atributos que se preparan después. F:428–434 contempla descartar `_args__` en la rama del registro. La existencia de los argumentos iniciales no garantiza que puedan recuperarse siempre desde un campo efectivo.

**Deducción para S:64–71.** Al finalizar el constructor se esperan seis entradas en `_args__`, incluidas `copy=False`, `readonly=False` y la función de valor predeterminado. Omitir un argumento y proporcionar explícitamente `False` son operaciones distinguibles. Con la importación ordinaria de Ventas, en la declaración se esperan `model_name == "sale.order"`, `name == "name"` y `_module == "sale"`. F:331–334 usa modelo y nombre para formar el texto `sale.order.name`. Ese texto permite localizar el campo lógico y no identifica de forma única cada objeto Python que pueda intervenir.

## 6. Qué hace el acceso al campo

**Contratos inmediatos observados.** `Char` y `BaseString` heredan de `Field` los métodos de lectura y asignación (T:28–573, F:1816–1833,1994–2030). Por ello el objeto creado por `fields.Char(...)` es un descriptor de datos.

| Expresión ilustrativa, sin ejecutar | Contrato |
|---|---|
| `vars(SaleOrder)['name']` | Consulta directa del espacio de nombres de la declaración. Permite señalar el objeto que se asignó a esa clave sin invocar su lectura. |
| `SaleOrder.name` | Cuando `record is None`, `Field.__get__` devuelve `self`, el descriptor (F:1816–1819). |
| `pedido.name` | Con una instancia del modelo, el método consulta el entorno y controla el acceso de lectura. Para varios registros solicita `ensure_one()`. Para un conjunto vacío convierte el valor nulo. Con un registro devuelve un valor convertido para el registro (F:1821–1833,1846–1850,1992 y T:148–152). |
| `pedido.name = valor` | `Field.__set__` separa registros protegidos, nuevos y restantes. Las dos primeras ramas usan `self.write` en sus respectivos contextos. La ordinaria convierte el valor y llama a `records.write({self.name: write_value})` (F:1994–2030). |

El descriptor del primer acceso es el de la clase de declaración. En un pedido real la búsqueda se realiza sobre la clase del registro. Este estudio no establece que ambos accesos utilicen el mismo objeto ni que sus propiedades finales coincidan.

## 7. Identidades que conviene separar

| Concepto | Qué identifica en este caso | Evidencia |
|---|---|---|
| Tipo de campo | Clase Python `Char` y código de tipo `'char'` | T:495,520 |
| Declaración | Una aportación concreta del código de Ventas con seis argumentos | S:64–71 |
| Objeto de campo | La instancia creada al evaluar la expresión, receptora de `__set_name__` | F:327–329,394–421 |
| Nombre técnico | La clave `name`, distinta de la etiqueta `Order Reference` | S:64–65, F:415–416 |
| Propietario | Clase de declaración `SaleOrder`, modelo técnico `sale.order` y procedencia esperada `sale` | S:34–35, M:256–261, F:415–421 |
| Valor empresarial | El resultado de leer el atributo para un pedido determinado. No se obtuvo ningún valor de pedidos | F:1816–1833,1992 |

**Conclusión demostrada por el código.** La llamada construye un objeto de definición con capacidad de mediar en lecturas y asignaciones. El nombre técnico se asocia durante la creación de la clase propietaria. La declaración, el descriptor y el valor de negocio tienen ciclos de vida distintos. Se mantiene abierta la identidad del campo efectivo.

## 8. Implicaciones para Odoo Graph

**Hipótesis de producto.** Las siguientes posibilidades requieren validación posterior.

- **Inspeccionar.** Mostrar juntos modelo, nombre técnico, etiqueta y tipo permitiría distinguir la referencia del pedido del texto que se presenta al usuario.
- **Crear.** Una solicitud de campo nuevo tendría que concretar propietario, nombre, tipo y argumentos explícitos. Una función como valor predeterminado requiere explicar cuándo se evaluaría.
- **Modificar.** Conviene diferenciar «quitar esta opción» de «fijarla en falso». En este caso, omitir `copy` podría dejar intervenir una regla que la declaración actual excluye.
- **Atribuir.** Conservar módulo, archivo, líneas y huella permitiría volver a la declaración aunque el objeto posterior ya no conserve todos los argumentos.
- **Explicar el alcance.** Cambiar la etiqueta, cambiar la regla de duplicación y cambiar la referencia de un pedido son tres intenciones distintas. Haría falta evidencia adicional para afirmar qué regla está vigente en una instalación.

## 9. Método y límites

P:2–3 identifica la distribución Enterprise del laboratorio. Se usaron utilidades de lectura y verificación SHA-256, REA para contrastar archivos y un ensayo independiente con Python estándar. No se importó ni ejecutó Odoo, no se consultaron bases de datos y no se modificaron repositorios. No se estudió la composición final de campos ni se implementó ningún componente del producto. El [inventario](Inventario.md) distingue fuentes reutilizadas y nuevas.

