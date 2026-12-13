# INV-01.01.05 — Composición de modelos, herencia y resolución de métodos

**12 de diciembre de 2026 · Odoo Enterprise 20.0+e.20261202 · CPython 3.12.3**

**Si cinco módulos modifican el mismo método, ¿cuál se ejecuta?** Para un método ordinario, Python encuentra la primera implementación según el orden de resolución de la clase del registro. Las demás intervienen si el código les da paso. Cada llamada cooperativa a `super()` busca la siguiente implementación desde su propia posición. Un retorno anticipado puede interrumpir el descenso y aun así permitir que se ejecute el trabajo posterior de quien ya había delegado. El experimento de la sección 4 reproduce esa diferencia. El orden concreto de `inv00_lab` sigue sin observarse.

Las referencias breves remiten a archivos y líneas del inventario de la sección 7. Las observaciones de Odoo proceden exclusivamente del código.

## 1. Aplicación de las bases

**Observación estática.** La búsqueda literal de `_prepare_setup(` en los archivos Python de `/opt/odoo` y `/mnt/extra-addons` devolvió dos llamadas directas, ambas en `setup_model_classes`, además del comentario C:222 y la definición C:353.

| Momento | Llamada y motivo |
|---|---|
| Carga | Tras `registry.load(package)`, en una operación de actualización puede solicitarse preparación incremental (L:182–189). L:472–473 marca la carga y pide preparación completa. |
| Selección del trabajo | `Registry._setup_models__` marca todas las clases si `model_names is None`. En modo incremental incluye descendientes y puede invalidar clases adicionales. Acaba llamando a `model_classes.setup_model_classes(env)` (R:467–477,505–533,558–575). C:240–242 ya había marcado el modelo afectado y sus descendientes. |
| Primera llamada directa | C:321–331 toma el registro del entorno y prepara `ir.model` antes de añadir modelos manuales, porque esa operación puede necesitar comportamientos sobrescritos. La adición depende de `registry._init_modules`. |
| Segunda llamada directa | C:333–336 toma una lista de las clases que hay entonces en el registro y llama a `_prepare_setup` para cada una. Puede volver a pasar por `ir.model`. La guarda interna decide qué trabajo procede. |

**Código íntegro · C:353–370**

```python
def _prepare_setup(model_cls: type[BaseModel]):
    """ Prepare the setup of the model. """
    if model_cls._setup_done__:
        assert model_cls.__bases__ == model_cls._base_classes__
        return

    # changing base classes is costly, do it only when necessary
    if model_cls.__bases__ != model_cls._base_classes__:
        model_cls.__bases__ = model_cls._base_classes__

    # reset those attributes on the model's class for _setup_fields() below
    for attr in ('_rec_name', '_active_name'):
        discardattr(model_cls, attr)

    # reset properties memoized on model_cls
    model_cls._constraint_methods = models.BaseModel._constraint_methods
    model_cls._ondelete_methods = models.BaseModel._ondelete_methods
    model_cls._onchange_methods = models.BaseModel._onchange_methods
```

| Líneas C | Explicación |
|---|---|
| 353–355 | Recibe una clase del registro y consulta su marca `_setup_done__`. |
| 356–357 | Si ya está preparada, exige que las bases aplicadas coincidan con las previstas y retorna. Si difieren con aserciones activas, se produce `AssertionError`. Con aserciones desactivadas el retorno se mantiene. |
| 359–361 | Si queda trabajo, compara las tuplas. Solo asigna `__bases__` cuando difieren. Python debe aceptar la nueva jerarquía. Aquí no se captura un posible `TypeError`. |
| 363–365 | Aunque las bases ya coincidan, en la rama pendiente intenta eliminar `_rec_name` y `_active_name` de la clase para su configuración posterior. `discardattr` ignora `AttributeError` (C:147–152). |
| 367–370 | Restablece desde `BaseModel` las tres propiedades memorizadas de restricciones, borrado y cambios. Esta función no pone la marca a verdadero. |

**Lo que sigue.** C:338–350 separa las pasadas de `_setup`, `_setup_fields`, ordenación de escritura y `_post_model_setup__`. En C:375–382, `_setup` omite las clases ya preparadas y guarda en `_model_classes__` una selección del MRO con `pool` ausente o `None`. Esa selección excluye clases de registro y no representa el MRO completo. C:461 pone `_setup_done__ = True` antes de C:463–464 y de las pasadas siguientes. Por sí sola la marca no acredita la finalización de todo el registro.

## 2. Composición de contribuciones

**Observación estática.** El orden de los nodos depende de fase, profundidad y nombre de ordenación (G:224–225). Dentro de cada módulo, R:458–464 recorre la lista de declaraciones. Para cada una, C:179–190,207–223 aplica estas operaciones.

1. Copia los padres declarados y añade `base` salvo para el propio modelo `base`. Si el nombre propio aparece entre los padres, recupera la clase existente.
2. Inicia `LastOrderedSet` con la declaración actual. Cuando encuentra el nombre propio, incorpora una a una las bases **previstas** anteriores. Para cualquier otro padre incorpora su clase de registro tras comprobarla.
3. Convierte el conjunto en una tupla y la asigna a `_base_classes__`. El constructor puede acumular varias aportaciones antes de cambiar las bases Python.

**Por qué importa la última inserción.** `OrderedSet` usa las claves de un diccionario y las itera en orden (T:1015–1026,1041–1045). `LastOrderedSet.add` primero elimina el elemento y después lo inserta (T:1066–1070). Un elemento repetido acaba una sola vez, en su última posición. El constructor inicial usa `dict.fromkeys`. Aquí recibe únicamente la declaración actual.

**Deducción simbólica.** Supóngase un modelo `m`, distinto de `base`, y declaraciones distintas A, B, C y D procesadas en ese orden. R₀ representa la clase del registro de `base` y P la de otro padre `p`. Se supone que existen y que las validaciones anteriores pasan. Las letras de esta tabla son símbolos locales.

| Aportación | Padres procesados | Secuencia de inserciones, antes de eliminar repetidos | Tupla prevista |
|---|---|---|---|
| A define `m` sin padres explícitos | `base` | A, R₀ | (A, R₀) |
| B extiende `m` | `m, base` | B, A, R₀, R₀ | (B, A, R₀) |
| C extiende `m` | `m, base` | C, B, A, R₀, R₀ | (C, B, A, R₀) |
| D declara `_name = 'm'` y `_inherit = ['m', 'p']` | `m, p, base` | D, C, B, A, R₀, P, R₀ | (D, C, B, A, P, R₀) |

En la última fila, volver a insertar R₀ la desplaza detrás de P. Si D declarara los mismos padres en orden inverso, la tupla prevista sería (D, P, C, B, A, R₀). La posición de `m` determina dónde se intercala el bloque previo. Para calcular el MRO aún hacen falta las jerarquías completas de esas clases y comprobar que Python admite la combinación.

## 3. Fundamentos de Python 3.12

**Herencia múltiple y C3.** `__bases__` enumera padres directos. `__mro__` contiene la linealización completa que se utiliza para la búsqueda ordinaria. En la resolución estándar, para una clase Z con padres B₁…Bₙ, C3 antepone Z a la mezcla de los MRO de cada padre y la lista ordenada de padres directos. Se elige de izquierda a derecha la primera cabeza que no aparezca en la cola de ninguna lista. Se retira de las cabezas donde figure y se repite. Si quedan elementos sin candidato admisible, la jerarquía es inconsistente. Se preservan el orden local y la precedencia ya establecida en los antecesores. [Python 3.12, explicación de C3](https://docs.python.org/3.12/howto/mro.html).

**Atributos y métodos.** En la búsqueda ordinaria de una instancia, Python localiza la primera definición del nombre en el MRO. Un descriptor de datos tiene prioridad sobre el diccionario de instancia. Después se considera el atributo de instancia, si existe, y después el descriptor sin escritura o el atributo de clase. Una función Python ordinaria se enlaza al receptor mediante el protocolo de descriptores. Una clase que no define el método se atraviesa sin invocarla. [Python 3.12, protocolo de descriptores](https://docs.python.org/3.12/howto/descriptor.html).

**Delegación.** En un método ordinario, `super()` equivale a `super(__class__, self)`. Inicia la búsqueda después de la clase léxica donde se escribió el método dentro del MRO del receptor. Puede alcanzar una clase hermana. No ejecuta automáticamente todas las implementaciones. El código decide si delega, cuántas veces, con qué receptor y qué devuelve. Si la llamada retorna normalmente, continúa la instrucción posterior del llamador. [Python 3.12, super](https://docs.python.org/3.12/library/functions.html#super).

## 4. Experimentos reproducibles

**Experimento aislado.** [Código completo](experimentos.py) y [salida capturada](resultados.txt). Solo se importa `sys`. La ejecución utilizó el intérprete del contenedor existente, con directorio de trabajo `/`, sin importar Odoo, cargar `site` ni escribir bytecode. El programa comprueba al principio y al final que `odoo` no figura en `sys.modules`.

Para repetir desde PowerShell en esta carpeta con el contenedor disponible, ejecutar

```powershell
Get-Content -Raw .\experimentos.py | docker exec -i -w / odoo20_app /usr/bin/python3 -I -S -B -
```

También puede ejecutarse con un CPython 3.12 independiente mediante `python -I -S -B experimentos.py`. Los signos `+` y `-` indican entrada y retorno. Los dos booleanos de cada prueba indican si se solicitó cortar y qué devolvió el método.

```text
cpython 3.12.3
bases A
MRO Modelo A object
bases E D C B A
MRO Modelo E D C B A object
False True E+ D+ C+ B+ A B- C- D- E-
True True E:fin
bases C E D B A
MRO Modelo C E D B A object
True True C+ E:fin C-
bases Izquierda Derecha
MRO Diamante Izquierda Derecha Raiz object
TypeError Cannot create a consistent method resolution order (MRO) for bases Izquierda, Derecha
OK
```

- **Cinco implementaciones** (experimentos.py:7–65). El objeto ya existía antes de cambiar las bases. Conservó su clase. Al cooperar todas, la entrada fue E, D, C, B, A y la vuelta siguió el orden inverso. Con corte en E solo quedó `E:fin`. Al adelantar C, el mismo corte produjo `C+ E:fin C-`. Los tres casos devolvieron `True`.
- **Diamante y conflicto** (experimentos.py:67–82). La raíz compartida apareció una sola vez. Combinar el diamante con otro que exigía la precedencia opuesta produjo el `TypeError` capturado. Las aserciones finalizaron con `OK`.

Estos resultados prueban el mecanismo de Python para esas clases artificiales. No reproducen el registro de una base de Odoo.

## 5. Caso real · sale.order.action_confirm

**Observación estática.** Se examinaron la declaración original y dos extensiones disponibles. Las tres clases Python se llaman `SaleOrder` y derivan directamente de `models.Model`. Las rutas permiten distinguirlas. La presencia de estos archivos no acredita instalación ni orden de ejecución.

### Ventas · `sale` · S:34–45,1623–1653

En `odoo/addons/sale/models/sale_order.py` se declara `_name = "sale.order"`. Los padres en `_inherit` son `account.document.import.mixin`, `mail.activity.mixin`, `mail.thread.subject.suggested`, `portal.mixin`, `product.catalog.mixin` y `utm.mixin`.

- S:1632–1637 comprueba cada pedido y lanza `UserError` si hay mensaje de error. Valida la distribución analítica de las líneas. La versión local de la comprobación admite los estados `draft` y `sent` (S:1660–1666).
- S:1639 llama a `write` con los valores preparados. El auxiliar local propone estado `sale` y fecha actual (S:1668–1676).
- S:1643–1648 copia el contexto, elimina `default_name` y `default_user_id`, llama a `_action_confirm()` con ese contexto y solicita el bloqueo de los pedidos seleccionados.
- S:1650–1653 solicita el correo si se activó `send_email` y devuelve `True`.

**No llama a `super().action_confirm()`.** La llamada a `_action_confirm()` abre otra búsqueda sobre otro nombre de método. S:1678–1679 documenta ese punto de extensión entre la confirmación y el bloqueo o envío. No se siguieron sus implementaciones.

### CRM · `sale_crm` · K:7–18

En `odoo/addons/sale_crm/models/sale_order.py`, `SaleOrder` declara `_inherit = 'sale.order'` (K:7–8). Su manifiesto declara `sale` y `crm` como dependencias (X:17).

- **Antes y durante la delegación** (K:14–15). Construye un contexto sin `default_tag_ids` y pasa el conjunto obtenido mediante `with_context` a `super(SaleOrder, ...).action_confirm()`. M:5506–5534 muestra que el contexto proporcionado se usa para la nueva versión del conjunto de registros.
- **Después** (K:16–18). Si la llamada retorna normalmente, recorre el `self` original, invoca `order.opportunity_id._update_revenues_from_so(order)` por pedido y devuelve el resultado recibido. No comprueba aquí que el resultado sea verdadero ni que haya cambiado el estado. Una excepción propagada impediría alcanzar ese bucle.

### Proyectos · `sale_project` · J:12–13,313–317

En `odoo/addons/sale_project/models/sale_order.py`, `SaleOrder` declara `_inherit = 'sale.order'`. Sus dependencias directas son `sale_management`, `sale_service` y `project_account` (Y:11).

- **Antes** (J:314–316). Si hay exactamente un pedido, el contexto contiene un valor verdadero en `create_for_project_id` y el estado ya es `sale`, devuelve `True` sin delegar. El comentario indica que ese pedido ya se confirmó al crearlo.
- **Otra rama** (J:317). Retorna directamente `super().action_confirm()`. No añade trabajo posterior.

**Deducción condicional.** Si CRM hubiese delegado y Proyectos alcanzase el retorno anticipado, el bucle posterior de CRM aún podría ejecutarse. Si Proyectos se alcanzase primero y cortase antes de CRM, esa ruta no entraría en CRM. Son dos escenarios de control de flujo, sin afirmar que ambos órdenes sean posibles con los manifiestos reales ni que alguno se produzca en la instalación de referencia.

## 6. Barreras y riesgos

| Situación | Barrera o mecanismo demostrado | Riesgo que queda por comprobar |
|---|---|---|
| Omitir `super()` o retornar antes | Python admite ambas decisiones. Las comprobaciones de C:186–219,248–278 no exigen delegación. J:314–317 muestra una excepción deliberada. | Una extensión mal situada podría omitir validaciones o acciones posteriores. Hay que distinguir el corte intencional de una omisión accidental. |
| Alterar la precedencia | Odoo ordena módulos y reúne bases. Python acepta órdenes distintos si son coherentes (G:224–225, C:207–223, experimento:54–65). | Dos recorridos pueden devolver el mismo valor y producir efectos diferentes, incluso con las mismas implementaciones. |
| Dependencias incompatibles | G:257–278 retira nodos ante dependencias ausentes o recursión al calcular profundidad. C:186–190,208–210 rechaza modelos requeridos ausentes. C:248–278 limita tabla, abstracción y transitoriedad. | Superar esas guardas no acredita que las firmas, el contexto, los valores de retorno o los efectos de dos extensiones sean compatibles. |
| MRO imposible | Python rechaza precedencias contradictorias con `TypeError`. C:360–361 solicita el cambio de bases sin resolver localmente ese conflicto. | El experimento demuestra un conflicto al crear una clase Python. No se provocó un fallo de carga de Odoo ni se evaluó su recuperación. |

## 7. Conclusiones demostradas

1. **Código Odoo.** La lista de contribuciones produce una tupla prevista. Su aplicación se difiere y se condiciona al estado de preparación y a la diferencia entre tuplas (C:207–223,353–365).
2. **Python aislado.** Las bases directas y el MRO son estructuras distintas. En el diamante la raíz compartida figura una sola vez. Un orden incoherente puede impedir crear la clase.
3. **Código y experimento.** El MRO permite identificar la siguiente implementación candidata. Para conocer las llamadas realmente efectuadas hay que considerar delegación, condiciones, retornos y excepciones. En particular, recibir `True` no permite reconstruir la cadena.
4. **Límite.** No se ha observado el registro ni el comportamiento de `inv00_lab`. No se importó ni ejecutó Odoo, no se consultó su base de datos y no se modificaron sus archivos.

### Inventario de evidencias

P:2–3 identifica la distribución. REA verificó el informe precedente con `inspect_artifact` (evidencia `ev_f747d703bbd60ae5681b491166f84c89a7368427393e4d3c8050522b15c39c27`). Su SHA-256, `0674e977a57ffa0039e4da2f1ebb8b0dd75e908fff8e44590ad63af3103ca9c6`, coincide con el cálculo local. REA también inventarió el código experimental y su salida antes de guardar este informe (evidencia `ev_71c8d9054706b1531bd37db87393d45e640427a89c8790eb1bcd2294de3307bc`). La lectura de Odoo se realizó sobre los archivos locales. Las únicas pruebas dinámicas fueron de Python independiente.

En la lista, la primera letra identifica el archivo citado. La columna 4 indica coincidencia con INV-01.01.04, la 3 con INV-01.01.03 y N una huella nueva para esta fase. Se comprobaron las ocho huellas reutilizadas. Rutas relativas a `/opt/odoo`.

```text
P 4 d37b96c64e21f6be9209655cdcfa3976534370c5030a2b82256167437aa1bde9  PKG-INFO
C 4 c5d1f08d2edf0be0cc6933c75887b6c778aa9f68c7364e3e717901cac834392b  odoo/orm/model_classes.py
R 4 a05ad54a2f75cb3e43c71564e39339ee3c302cf828fad216340ee7ed807e5c89  odoo/orm/registry.py
M 4 0a2e01f5b7cc8367085a1f4b66a8d3a80663785b9bed5787d3551e03941badd7  odoo/orm/models.py
T 4 caa41d67f07128dc089dfe0f449c004dceb6f94abc135ac19ea24c110a14fbb6  odoo/tools/misc.py
L 3 87758ad06cd28b24b2c67eb85ff0aa3b47f699c93cb91c60a9981af20547525c  odoo/modules/loading.py
G 3 584f0e71063b36211147bc8190a5e348d0674153ba7b981d71179a85d753b8c5  odoo/modules/module_graph.py
S 4 e08e3cdec2910f4308319a5b63c6d0f13212fa5a1632919caef93754f0c8666b  odoo/addons/sale/models/sale_order.py
K N a1dada346e89c02b571e0d9dd5c48598696351313dbeb375fce16602d690a33a  odoo/addons/sale_crm/models/sale_order.py
J N 8c3e475dd9c17182f586b57480cfc0c63eccd216cbede0e671a2a51bdae748b7  odoo/addons/sale_project/models/sale_order.py
X N a6d83d9aa81122ad1d0818c268ff358320c1e1bc65172bcad809efa8a584fb67  odoo/addons/sale_crm/__manifest__.py
Y N e6f93e71441ec9951c56a849134ab050396a40d6997f2afaf118a15bab6b54c2  odoo/addons/sale_project/__manifest__.py
```

Huellas SHA-256 de los dos archivos adjuntos al informe

```text
95118ec698aa66a2f069b9b9489c2f94f54f1c75dba8e2456afaddfb56f81756  experimentos.py
bce31f342e8ec63fc7888c0810c4fb47ae1fed0980b4dca623ce61884a38ed67  resultados.txt
```

## 8. Preguntas abiertas

- ¿Qué declaraciones de `sale.order` participaron en la preparación de una base concreta y cuáles eran las bases previstas y aplicadas al terminar?
- ¿Qué clases del MRO real definen directamente `action_confirm` y qué módulos las aportan?
- ¿Qué implementaciones se alcanzan para un pedido individual o un lote, según el contexto y el estado? ¿Qué operaciones se ejecutan al volver de cada delegación?
- ¿Qué parte del comportamiento visible procede de la llamada separada a `_action_confirm`?

Estas preguntas requieren evidencia adicional. No se realizaron pruebas sobre Odoo.

## 9. Implicaciones para Odoo Graph

**Información necesaria según los hallazgos.** Para justificar una afirmación sobre un método concreto hace falta identificar la base y la versión de sus módulos, las declaraciones y sus ubicaciones, el orden de incorporación, las bases aplicadas y el MRO completo. Para explicar una ejecución particular se necesita además distinguir qué clase define cada método, qué llamada delega, qué contexto recibe, qué condición puede acortar el recorrido y qué trabajo queda al retorno.

**Hipótesis de producto pendientes de validación**

| Objetivo | Propuesta que convendría evaluar |
|---|---|
| Explicar el comportamiento | Separar la primera implementación candidata, las rutas posibles y una ejecución observada. |
| Atribuirlo a módulos | Vincular cada implementación con módulo, archivo, líneas y huella. Las tres clases estudiadas comparten el nombre Python. |
| Proponer una extensión compatible | Contrastar requisitos de entrada, firma, delegación, contexto y retorno. Evaluar si el punto de extensión específico cubre el objetivo antes de intervenir en la confirmación completa. |
| Detectar omisiones | Señalar ramas que evitan la delegación o cambian el receptor y pedir evidencia del efecto esperado. La ausencia de `super()` por sí sola no prueba un defecto. |
| Visualizar la resolución | Mostrar por separado las bases directas, el MRO y el recorrido de ida y vuelta. Marcar los cortes condicionales y los métodos auxiliares como llamadas distintas. |

