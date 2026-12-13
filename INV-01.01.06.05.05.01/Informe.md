# INV-01.01.06.05.05.01 · Naturaleza y vinculación de los métodos personalizados de búsqueda

12 de diciembre de 2026 · Odoo Enterprise 20.0+e-20261202 (`release.py:15,43`) · **Investigación exclusivamente estática**

[Diagrama](Diagrama.md) · [Inventario de fuentes](Inventario.md) · [Preguntas abiertas](Preguntas.md) · [Cierre de la fase anterior](../INV-01.01.06.05.04.03/Cierre.md)

Convención: **[O]** observación (se lee en el código local), **[D]** deducción de varias observaciones, **[H]** hipótesis sin contrastar, **[G]** garantía expresa (documentada en el propio código). Las rutas son relativas a `odoo/` en la imagen `odoo20_app`; copia local con huellas en [Fuentes/](Fuentes). No se ejecutó nada: ningún comportamiento descrito aquí está demostrado por ejecución.

## 1. Respuesta corta

**No hay ningún mecanismo general que garantice la equivalencia entre buscar con `Field.search` y calcular el campo para cada registro y evaluar la condición.** Ambas rutas son código distinto, escrito por manos distintas, y el ORM no las compara. La equivalencia, cuando existe, es una propiedad que el desarrollador del campo debe mantener. Aún no podemos afirmar que se cumpla para ningún campo concreto: solo podemos señalar dónde puede romperse.

**`sale.order.prepayment_amount` no admite búsqueda personalizada.** Su declaración (`addons/sale/models/sale_order.py:154-160`) tiene `compute` e `inverse`, sin `search` ni `store`. [O] Como `compute` sin `store` deja `store=False` (`orm/fields.py:489`), no tiene columna y tampoco `compute_sql`. Su `_description_searchable` es falso (`fields.py:1030-1031`) y buscarlo falla en la optimización con «Field has no SQL representation because it is not stored» (`domains.py:1021-1022`). [D] La pregunta de ejemplo («pedidos con anticipo superior a 500») **no puede traducirse a búsqueda sobre ese campo**. Hay que reformularla sobre campos con representación SQL, por ejemplo `prepayment_percent` y `amount_total`, y eso exige además un producto de dos columnas que `Domain` no expresa directamente. [H]

## 2. Naturaleza del parámetro `search`

**[O] Definición.** Atributo de `Field` declarado como `search: str | Callable[[BaseModel, str, Any], DomainType] | None = None` (`fields.py:301`). Su documentación está en `fields.py:153-178`.

**[G] Contrato documentado** (`fields.py:153-178`):
- El método recibe `(operator, value)`.
- Antes de llamarlo se ejecutan optimizaciones básicas: `=` pasa a `in`, y en booleanos el operador es `in`/`not in` con valor `[True]`.
- Debe devolver un dominio que **sustituye** a la condición `(campo, operador, valor)`.
- Debe devolver `NotImplemented` si no soporta el operador. El ORM puede entonces reintentar con otro operador equivalente.
- Un campo **almacenado** también puede tener `search`: se invoca para reescribir la condición.

**[O] Referencias admitidas.** Nombre de método (`str`) o callable. `determine()` (`fields.py:67-84`) resuelve el nombre con `getattr(records, needle)`, es decir, por el modelo efectivo en la MRO, no por la clase donde se declaró el campo. Rechaza con `TypeError` los nombres que empiezan por `__` (`needle.__name__.find('__')` vale 0). `Field.determine_domain` (`fields.py:2113-2115`) es el único punto de invocación. [D]

**[O] Valor por defecto.** `None`. No hay valor implícito para campos calculados: un campo `compute` sin `search` ni `store` simplemente no es buscable (ver §1).

**[O] Reglas de configuración.** En `_get_attrs` (`fields.py:440-513`):
- Los atributos se componen sobre las definiciones previas: `attrs.update(field._args__)` por cada definición base, y después las propias (`fields.py:445-455`). **Una redefinición de un campo en un módulo posterior hereda `search` si no lo vuelve a indicar, y lo sustituye si lo indica.** [D]
- Si hay `compute` y no `store`: `store=False`, `readonly` por defecto es `not inverse` (`fields.py:485-493`). `search` no se toca.
- Un tipo de campo incompatible descarta todos los atributos acumulados (`fields.py:446-450`).

**[O] Relación con otros atributos.**

| Atributo | Relación con `search` |
|---|---|
| `compute` | Independiente. Declarar uno no obliga a declarar el otro. En la práctica (§4) los desarrolladores los emparejan a mano. |
| `inverse` | Independiente. `search` no se entera de si existe. |
| `store` | `_description_searchable = store or search or compute_sql` (`fields.py:1031`). Un campo almacenado con `search` pasa por el método (`domains.py:1009`). |
| `related` | Si el campo relacionado no está almacenado y todos los eslabones son buscables, el ORM **asigna** `search = _search_related` (`fields.py:690-692`), sustituyendo la declaración. [D] |
| `compute_sql` | Alternativa a `search` para generar SQL (`fields.py:1031`). No se estudia aquí. |

## 3. Mecanismo de búsqueda (solo lo necesario)

Recorrido de `Model.search(domain)` hasta `Field.search` [O]:

1. `models.py:4895-4909`: `_search` convierte a `Domain`, añade el filtro de `active` si procede y llama a `domain.optimize_full(self)`.
2. `domains.py:1009-1017`: en nivel `FULL`, si `field.search` y el nombre coincide, aplica primero la simplificación de tautología booleana (`1010`), y luego llama a `_optimize_field_search_method` (`1041`).
3. `domains.py:1041-1115`, en este orden:
   a. Si el entorno no es `su`, comprueba permiso de lectura del campo (salvo `any!`). Si el campo tiene `compute_sudo`, ejecuta la búsqueda en `sudo`.
   b. Para operadores `any`/`not any` sobre relacionales, convierte el subdominio en `Query`.
   c. Llama a `field.determine_domain(model, operator, value)`. Un `NotImplementedError` o `UserError` equivale a `NotImplemented`.
   d. Si da `NotImplemented` y el operador tiene inverso, **prueba el operador inverso y niega el resultado** (`~Domain(...)`).
   e. Compatibilidad para `any!`.
   f. Compatibilidad `in`/`not in`: descompone en un `=`/`!=` por valor y combina con OR/AND.
   g. Si nada funciona, lanza `UserError` «Unsupported operator on …».
4. El dominio devuelto sustituye a la condición (`Domain(computed_domain, internal=True)`), se vuelve a optimizar (`1017`) y entra en el `WHERE` junto al resto.

**Qué recibe el método [O]:** `self` es el modelo (en `sudo` si hay `compute_sudo`), `operator` ya normalizado y `value` ya optimizado. **Qué devuelve [G]:** un dominio, o `NotImplemented`. **Excepciones [O]:** `_search_invoice_ids` ejecuta SQL directo durante la optimización (`sale_order.py:812-850`), con lo que el resultado es una **instantánea de ids** en el momento de optimizar.

**Campos almacenados y no almacenados [D].** El almacenado sin `search` se traduce a SQL sobre su columna (`fields.py:1432-1520`). El no almacenado sin `search` ni `compute_sql` falla (`domains.py:1021-1022`). El no almacenado con `search` se reescribe en dominio y pasa a SQL a través de **otros** campos.

## 4. Caso nativo: `sale.order.is_expired`

**Justificación.** Es el único campo de Ventas del tipo que importa para nuestra pregunta: declara `compute` **y** `search` sobre un campo no almacenado (`sale_order.py:465-467`). Los otros dos campos con `search` de Ventas no sirven para comparar A con B: `invoice_ids` ejecuta SQL (§3), e `is_unfulfilled` **no tiene `compute`** (§5).

| Aspecto | Observación |
|---|---|
| Declaración | `Boolean(compute="_compute_is_expired", search="_search_is_expired")` (`sale_order.py:465-467`). Sin `store`. |
| Cálculo | `state in ("draft","sent") and validity_date and validity_date < today`, con `today = fields.Date.context_today(self)` (`sale_order.py:1114-1121`). |
| Dependencias | **Ninguna declarada**: no hay `@api.depends` sobre `_compute_is_expired` (línea 1113 vacía). [O] |
| Búsqueda | Devuelve `[("state","in",("draft","sent")),("validity_date","<","today")]` si `operator == "in"`, y `["!","&"] + eso` en cualquier otro caso (`sale_order.py:1123-1127`). **No usa `value`** (`# noqa: ARG002`). |
| Operadores | Solo llega `in`/`not in` con `[True]` o `[False]` si se cumple la garantía de `fields.py:153-160`. Con otro valor booleano el método ignora el valor. [D] |
| Dominio resultante | Para `('is_expired','=',True)`: `state in (draft,sent) AND validity_date < 'today'`. Para `False`: la negación. |
| Excepciones | Nunca devuelve `NotImplemented`: acepta cualquier operador. [O] |

**Deducciones sobre equivalencia (A frente a B).**

- **Valores nulos.** B da `False` si `validity_date` es nulo (`and validity_date`). Para A, la negación pasa por `DomainCondition._negate`, que para desigualdades añade «o es nulo» cuando el campo no tiene valor falsy (`domains.py:897-909`, `_INVERSE_INEQUALITY` en `160`). [D] Es coherente con B **si** `["!","&",…]` se niega por `_negate`. Esto es la única parte con soporte directo en código. No está demostrado por ejecución.
- **Fecha «hoy».** A resuelve `"today"` con `parse_date` (`tools/date_utils.py:129-185`), que usa `Date.context_today(env['base'], dt)`. B usa `fields.Date.context_today(self)`. Ambos con la zona horaria del entorno (`fields_temporal.py:141-156`). [O] Los **instantes** son distintos: A al optimizar, B al calcular y quedar en caché. Si un registro se calcula antes de medianoche y se filtra después, difieren. [D]
- **Caché.** `_compute_is_expired` no declara dependencias y el campo no está almacenado, así que no hay mecanismo de recomputación por cambio de `state` o `validity_date`. [D] El valor cacheado puede quedar obsoleto en la misma transacción. [H] No contrastada.
- **Evaluación en memoria.** `filtered_domain` (`models.py:5732-5741`) usa `Domain._as_predicate` (`domains.py:1119`). El nivel mínimo para generar el predicado es `DYNAMIC_VALUES` (`domains.py:1123`), **por debajo de `FULL`, donde se invoca `search`** (`domains.py:1009`). [O] Por tanto el predicado en memoria evalúa el **valor calculado del campo** con `filter_function` (`domains.py:1168`), no llama al método `search`. [D] Hay dos rutas independientes.
- **Operador no soportado.** Nunca ocurre aquí (§ tabla). Para `is_unfulfilled` sí (§5).
- **Permisos y compañías.** A: el campo se lee con el entorno de usuario y las reglas de registro se añaden a la consulta externa (`models.py:4889-4919`); B: la lectura aplica las mismas reglas por registro. No se observa ninguna dependencia de compañía en `is_expired`. [D] Sin evidencia de diferencia, pero tampoco de equivalencia.
- **Redondeo.** No aplica a un booleano de fechas.

## 5. Contraste: `is_unfulfilled` y `invoice_ids`

- **`is_unfulfilled`** (`sale_order.py:468-470`, `1129-1143`): `Boolean(search=…, store=False)`, **sin `compute`**. Una búsqueda en el árbol de addons de la imagen no encontró ningún otro `compute` ni redefinición. [O] Solo hay búsqueda; no existe un valor «calculado» con el que compararla. [D] La pregunta A=B **no tiene segundo término**. El método devuelve `NotImplemented` salvo `=`/`!=` (`1130-1131`) y usa `Domain.custom(to_sql=…)`, que **no tiene predicado en memoria** conocido en lo leído. [H]
- **`invoice_ids`** (`sale_order.py:364`, `812-850`): rechaza todos los operadores negativos y trata `False` en un caso aparte, con un comentario que explica por qué la traducción ingenua no es equivalente. [O] Es evidencia en el propio código de que la traducción puede **diferir** de la semántica natural y de que el autor lo gestiona a mano.

## 6. Garantías frente a responsabilidades

| Garantía expresa del ORM [G/O] | Responsabilidad del desarrollador [D] |
|---|---|
| Normalización previa de operadores y booleanos. | Que `search` y `compute` expresen la misma regla. |
| Reintento con el operador inverso y negación. | Que la negación sea correcta con nulos y con operadores múltiples. |
| Combinación `in`/`not in` por valores si falla el conjunto. | Declarar `@api.depends` si se quiere que el valor cacheado sea coherente. |
| Error claro «Unsupported operator» si nada sirve. | Devolver `NotImplemented` en lugar de un dominio incorrecto para operadores no soportados. |
| Comprobación de acceso al campo y `sudo` si `compute_sudo`. | Contexto, compañías y permisos dentro del método (p. ej. SQL directo). |
| **Ninguna comparación entre `search` y `compute`.** | Toda la equivalencia. |

## 7. Implicaciones para Odoo Graph

El futuro sistema necesita, **por cada campo**, conocimiento que el ORM no centraliza:

1. **Descubrir si una condición es expresable como búsqueda.** Para cada campo: `store`, `compute_sql`, `search` efectivo (resuelto sobre la MRO, no sobre la declaración), `related` y si éste es buscable. Ejemplo: `prepayment_amount` → no buscable (§1).
2. **Generar consultas correctas.** Operadores admitidos *por campo*. El código estático solo da una cota: el método puede aceptar más o menos de lo que parece (`is_unfulfilled`: solo `=`/`!=`; `is_expired`: cualquiera, ignorando el valor).
3. **Explicar la traducción.** Registrar la cadena: condición original → normalización → método → dominio devuelto → SQL. Cada paso está identificado en §3.
4. **Detectar operadores no soportados.** Distinguir `NotImplemented` del método (soportado por contrato) del `UserError` final (§3.g). Un compilador no debería suponer que un operador es válido porque el método existe.
5. **Verificar equivalencia semántica.** No hay oráculo estático. Haría falta una comparación empírica A frente a B en entorno aislado, con control de fecha, nulos, permisos y compañías, y marcar como **«equivalencia no demostrada»** el resto.
6. **Abstenerse.** Cuando el campo carezca de `compute` (como `is_unfulfilled`), de dependencias declaradas (como `is_expired`), use SQL directo o dependa del instante, el sistema debe **abstenerse de prometer** que la búsqueda coincide con el valor visible.

## 8. Límites

Solo código estático de esta imagen. No se conoce qué módulos están instalados en una base concreta, ni se ha ejecutado una sola búsqueda. Lo que parece negación correcta (§4) es una lectura. No se estudió el compilador de dominios completo, `compute_sql`, `_search_related` en profundidad, ni `group_expand`. Ninguna conclusión se extrapola a otras versiones.
