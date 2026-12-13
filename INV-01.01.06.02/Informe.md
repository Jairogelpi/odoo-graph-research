# INV-01.01.06.02 — Construcción y preparación de una definición de campo

**12 de diciembre de 2026 · Odoo Enterprise 20.0+e.20261202 · Lectura estática**

**Respuesta.** Odoo conserva primero los argumentos que pasan el filtro de `Field.__init__`. Cuando conoce el propietario y el nombre, prepara un diccionario de atributos, aplica las reglas del tipo y lo incorpora al objeto. Las propiedades ausentes pueden seguir obteniéndose de la clase. En la declaración original de `sale.order.name` se espera que se conserven los seis valores proporcionados, incluida la función de valor predeterminado. El caso que mejor explica el proceso es `copy=False`. La presencia de esa clave impide que `Char` genere una función de copia para el campo `name`.

[Tabla de transformación](Tabla.md) · [Inventario de evidencias](Inventario.md). Las letras de las referencias identifican los archivos del inventario.

## 1. Del código a los argumentos conservados

**Observación directa.** S:9,34–35,64–71 sitúa la declaración en `SaleOrder` del módulo de Ventas. E:5,9 y T:20,28,495 permiten seguir el nombre público hasta `Char`, `BaseString` y `Field`.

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

1. **Entrada en `BaseString.__init__`** (T:34–38). `string` es un parámetro con valor predeterminado `SENTINEL`. Aquí recibe la etiqueta. Los otros cinco argumentos entran en `kwargs`. Si existe `translate` y no es invocable, se sustituye por `bool(valor)`. Si es invocable se mantiene. En este caso la clave falta, por lo que delega en `Field.__init__` sin ese cambio.
2. **Filtro de `Field.__init__`** (F:327–329). Reincorpora `string` a `kwargs` y excluye únicamente los valores que sean el propio objeto `SENTINEL`. U:125–130 lo identifica como miembro de una enumeración. La prueba es de identidad. No elimina valores solo porque sean falsos.
3. **Conservación.** F:21,329 y U:1655–1663 muestran que `frozendict` devuelve una vista de solo lectura de una copia del mapa. Los valores conservan sus referencias. El constructor no ejecuta la función de S:70.

**Deducción estática.** Justo al terminar el constructor, `_args__` contiene las seis claves de la declaración. La clave `string` tiene etiqueta, pero el atributo `self.string` todavía puede resolverse al `None` de la clase. Análogamente, `required` se resolvería a `False` y `copy` a `True` hasta instalar los valores locales. `name` y `model_name` parten de cadenas vacías, `_module` de `None` y `_modules` de una tupla vacía (F:274–311,362–367). Un argumento guardado y un atributo ya preparado son evidencias diferentes.

## 2. Decisiones de Field.__set_name__

**Observación directa.** M:247–251,255–261,278 prepara la lista del propietario, establece el módulo cuando corresponde y delega la creación de la clase. F:394–434 contiene cuatro caminos relevantes.

### Entrada común y reutilización

- **F:394–404.** Recibe `owner` y `name`. Si ya está disponible `_models`, una aserción exige que el propietario sea instancia de `MetaModel`. El caso inicial de importación permite que `_models` aún no exista. Si `getattr(owner, 'pool', None) is None`, considera al propietario una clase de definición.
- **F:406–413.** La condición es `self._args__ is None`. Un mapa vacío no la satisface. La rama verifica mediante aserciones que el propietario es de registro, que el objeto es compartible, que dispone de módulo salvo las excepciones `id` y `display_name`, y que tanto el modelo como el nombre coinciden con los anteriores. Retorna sin volver a preparar ni añadir a la lista. Esta señal identifica el camino de reutilización previsto, no la edad del objeto ni cuántas veces se ha utilizado.
- **F:415–416.** Si conserva argumentos, escribe `self.model_name = owner._name` y `self.name = name`. A partir de aquí decide según el propietario.

### Definición con argumentos, compartible o no compartible

**F:418–423.** La aserción excluye `_base_fields__` en los argumentos de una declaración. Copia `owner._module` a `self._module` y añade el propio campo a `owner._field_definitions`. Si era compartible, deja de serlo cuando `related` tiene valor verdadero o el parámetro `_shareable` tiene valor falso. Al omitir este último se usa `True` en la prueba.

**F:424–427.** Si continúa siendo compartible, llama a `self._setup_attrs__(owner, name)`. Si no lo es, omite esa preparación para ahorrar memoria. El comentario F:386–392 explica que se conservan los argumentos y la identidad necesarios para una construcción posterior. En ambos caminos de definición se conserva `_args__`.

### Clase de registro con argumentos

**F:428–434.** Llama a `_setup_attrs__` sin la condición anterior y retira `_args__` del diccionario de instancia. Si el campo no es relacionado, retira además `_base_fields__`. Para relacionados conserva este último por la preparación incremental. F:375–384 explica el ahorro de memoria. Al eliminar la entrada local de `_args__` vuelve a quedar disponible el valor de clase `None` de F:274.

**Caso estudiado.** Con la importación ordinaria de Ventas, se deducen `model_name='sale.order'`, `name='name'` y `_module='sale'`. La declaración no activa las condiciones que deshabilitan la preparación directa. Se espera, por tanto, la rama de definición compartible. Esto no demuestra que el objeto vaya a compartirse en un registro concreto.

## 3. Cómo se preparan los atributos

**Orden de llamadas deducido de las implementaciones.** Los identificadores `_setup_attrs__` y `_get_attrs` tienen terminaciones distintas en esta distribución.

```text
Field.__set_name__                           F:427
  Char._setup_attrs__                        T:524–527
    Field._setup_attrs__                     F:522–547
      Char._get_attrs                        T:529–534
        Field._get_attrs                     F:440–520
```

### 3.1. Construir el mapa provisional

**F:440–463.** `Field._get_attrs` abre un diccionario y una lista de módulos. F:445–454 contiene la entrada a la combinación de varias aportaciones mediante `_base_fields__`. La definición aislada carece de esa clave y el bucle recorre una secuencia vacía. Se deja fuera el algoritmo de combinación. F:455 copia las entradas de `_args__`. F:456–463 añade la procedencia disponible, fija modelo y nombre, toma el último módulo si existe y genera la tupla de módulos. Para este caso se espera `('sale',)`.

**F:465–520.** Las reglas siguientes son condicionales. No se activan en los seis argumentos de S:64–71.

| Líneas F | Dependencia, comprobación o cambio |
|---|---|
| 466–470 | Para el nombre técnico `state` se propone `copy=False` si falta la clave. Un parámetro explícito `_shareable` verdadero genera un aviso. El valor heredado de clase no basta para ese aviso. |
| 471–475 | `compute_sql` verdadero genera avisos si falta un cálculo verdadero o si no se ha proporcionado la clave `compute_sudo`. |
| 476–493 | Las ramas `related` y `compute` pueden aportar valores de almacenamiento, copia, lectura y modo de cálculo. La primera retira `compute` y avisa si era verdadero. En la segunda, almacenamiento, lectura e inversa condicionan los valores propuestos. |
| 494–500 | Un `precompute` solicitado sin cálculo o relación, o sin almacenamiento en la otra rama, se desactiva con aviso. |
| 501–512 | `company_dependent` activa avisos sobre obligatoriedad, traducción y tipos admitidos. Puede aportar valores de copia, índice, precarga y contexto. |
| 513–520 | Si existen `depends` o `depends_context`, mueve sus valores a nombres internos con guion bajo y los convierte en tuplas. Devuelve el mapa. |

### 3.2. Aplicar la regla específica de Char

**T:529–534.** `Char._get_attrs` recibe el mapa ya elaborado. Para `name` o `x_name`, si `attrs.get('translate', False) in (True, False)` y falta la clave `copy`, añade `mark_as_copy(self.name)`. La presencia de la clave se comprueba después de las reglas generales. En la declaración original ya vale `False`, por lo que no se genera la función. T:18 y C:954–978 identifican la fábrica. La función devuelta contempla un sufijo traducible de copia. No se ejecutó.

### 3.3. Instalar el mapa y completar valores

- **F:522–531.** `Field._setup_attrs__` detecta claves para las que `hasattr(self, key)` es falso y, si las hay, las conserva en `_extra_keys__`. Después `self.__dict__.update(attrs)` instala el mapa. No copia indiscriminadamente todos los valores de clase. Las seis claves del ejemplo ya existen como atributos de `Field` (F:290–311).
- **F:533–535.** Desactiva `prefetch` si falla el almacenamiento, falta tipo de columna o el campo es manual. Los valores de clase y el tipo de `Char` permiten deducir que aquí se mantiene `True` (F:289–291,303,319,888–891 y T:28–32,520–522,536–540). No se inspeccionó el esquema de base de datos.
- **F:537–542.** Una etiqueta con valor falso en un campo no relacionado se genera desde el nombre, retirando el sufijo `_ids` o `_id` cuando procede, sustituyendo guiones bajos por espacios y aplicando `title()`. Aquí se mantiene `"Order Reference"`.
- **F:544–547.** Si `default` no es `None` ni invocable, captura el valor en una función. La lambda declarada ya es invocable. El texto traducido depende de una llamada futura al entorno (A:346–359).
- **T:524–527.** Al regresar a `Char._setup_attrs__`, una aserción admite `size=None` o una instancia de `int`. Al evaluar el tipo de columna, T:536–540 contiene otra aserción, más estricta, que exige `None` o tipo exacto `int`. Con el tamaño omitido ambas condiciones se satisfacen.

**Límite.** El método posterior `Field.setup` contempla contrastar parámetros desconocidos con el modelo y advertir si `required` o `readonly` no son booleanos (F:554–579). Recoger claves adicionales en la preparación inicial no equivale a rechazarlas. No se siguieron las fases posteriores.

## 4. Ausencia, None, False y SENTINEL

**Deducción contrafactual.** Se conserva la declaración de S:64–71 y se cambia únicamente la propiedad indicada. Las celdas describen la salida esperada de la preparación local. No son pruebas de ejecución ni recomendaciones de valores válidos.

| Entrada | Qué queda en `_args__` para estas propiedades | `copy` preparado | `default` preparado |
|---|---|---|---|
| Argumento omitido | Clave ausente | Función de `mark_as_copy('name')` | `None` heredado |
| `None` explícito | Clave con `None` | `None` sin activar la fábrica | `None` explícito |
| `False` explícito | Clave con `False` | `False`, como en S:67 | Función que devuelve `False` |
| Objeto `SENTINEL` explícito | Clave eliminada por identidad | Igual que la omisión | Igual que la omisión |

El contraste se apoya en F:292,304,327–329,455,531,544–547 y T:529–534. El contrato de `copy` documenta booleano o función (F:139–145). Que el camino local deje pasar `None` no prueba que sea una opción admitida en fases posteriores.

**Dos matices.** Para `string`, si se omite o se proporciona `SENTINEL`, `None` o `False`, el ejemplo sin relación terminaría con la etiqueta generada `"Name"` pese a las diferencias en el mapa (F:307,327–329,537–542). Y el filtro de F:329 solo ve lo que llega hasta él. En `translate`, T:34–38 convierte antes los valores no invocables a booleanos. Por tanto, ni siquiera el marcador recibido por `BaseString` debe suponerse intacto para todas las propiedades.

## 5. Conclusiones y preguntas abiertas

**Observaciones demostradas.** La fuente separa el mapa de argumentos, la identificación por el propietario, el mapa provisional y la instalación de atributos. Los valores de clase siguen disponibles cuando ninguna regla los sustituye. La preparación de la definición puede conservar los argumentos que otra rama descartaría.

**Deducción para Ventas.** Los seis valores proporcionados se conservarían en la definición inicial. `readonly=False` coincide con el valor de clase, aunque su presencia está documentada en el código. `copy=False` sí cambia la ruta frente a la omisión. El resultado completo figura en la [tabla de transformación](Tabla.md).

**Preguntas abiertas.** ¿Qué aportaciones posteriores conservan o sustituyen cada propiedad? ¿Qué objeto termina en el registro? ¿Qué parte del origen sigue siendo recuperable si se eliminan los argumentos? Esta investigación no establece esos resultados ni el valor de un pedido concreto.

## 6. Implicaciones para Odoo Graph

**Hipótesis de producto.** Para explicar una propiedad convendría conservar el fragmento original y su ubicación, indicar si se proporcionó la clave y con qué valor, distinguir el valor de clase, registrar las normalizaciones previas y señalar la condición que generó o evitó otro valor. La propiedad efectiva necesitaría evidencia independiente de la instalación.

Ante una petición de «restablecer la copia de la referencia», el sistema debería poder explicar qué cambia entre quitar `copy=False` y escribir `copy=True`. En este caso aislado, quitarlo habilitaría una regla de generación de la referencia copiada. Escribir `True` impediría esa misma regla. La explicación tendría que advertir que falta verificar la composición final antes de prometer un resultado empresarial.

