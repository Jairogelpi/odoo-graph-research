# INV-01.01.06.06.02 · Resolución, ejecución y propagación de los campos `related`

12 de diciembre de 2026 · Odoo Enterprise 20.0+e-20261202 · **investigación exclusivamente estática**: no se ejecutó nada ni se modificó Odoo. Continúa [06.01](../INV-01.01.06.06.01/Informe.md).

[Diagrama](Diagrama.md) · [Matriz de condiciones](Matriz.md) · [Protocolo propuesto](Protocolo_propuesto.md) · [Inventario](Inventario.md) · [Preguntas](../INV-01.01.06.06.01/Preguntas.md)

Convención: **[L]** leído literalmente, **[D]** deducido, **[H]** hipótesis. Rutas: `fields.py`, `fields_relational.py`, `models.py` en `INV-01.01.06.05.05.01/Fuentes/orm`; `registry.py` en `INV-01.01.06.05.05.02/Fuentes/orm`; casos de `sale` en `INV-01.01.06.06.01/Fuentes`. Los números de línea son los de esas copias. **No se estudia ni se mezcla Q-S15.**

## 1. Respuesta resumida

Un `related` no es una referencia: es un campo calculado cuyo `compute` recorre una cadena de campos. [L] Sus propiedades dependen de **cuatro decisiones independientes** (`store`, `readonly`, buscabilidad de cada eslabón, `related_sudo`) y su valor puede **diferir** del de origen en tres ventanas: caché sin invalidar (no almacenado), recálculo pendiente hasta el siguiente flush o lectura (almacenado) y valor copiado en la base (almacenado ya persistido). El cálculo, los disparadores y la búsqueda se resuelven con **privilegios distintos** a los del lector: `compute_sudo` en el cálculo, `any!` en la búsqueda y `sudo` en el recorrido de disparadores; **no** en la comprobación de acceso al campo de proyección, que usa al usuario. [L]

## 2. Resolución

### 2.1 Construcción de la cadena [L] (`fields.py:642-668`)

`setup_related` divide `related` por `.` y, para cada nombre, comprueba que haya modelo alcanzable (`ValueError` si el eslabón anterior no es relacional), que el campo exista (`KeyError`) y que esté configurado (`field.setup` si no). `field_seq` conserva los objetos `Field` de cada eslabón y `related_field` es el último. El tipo se compara solo en el último eslabón. Los eslabones intermedios pueden ser many2one o x2many; `_compute_related` toma `[:1]` en cada salto (`fields.py:760-762`). Una comprobación de tipos no implica la misma forma: no se contrastan `comodel_name`, `selection` ni precisión (§3 de 06.01).

### 2.2 Relaciones vacías [L]

Un eslabón vacío da un recordset vacío; leer un campo en un recordset vacío devuelve el valor nulo del tipo (`fields.py:1831-1833`: «null record → null value»). Así `show_sol_numbers` de un pedido sin compañía sería `False`. En la práctica `sale.order.company_id` es obligatorio (`sale_order.py:73-75`), de modo que el caso vacío solo se da con registros nuevos aún sin valor. [D] Para `salesman_id` (`order_id.user_id`) puede darse: `user_id` no es obligatorio y entonces el valor es un recordset vacío. [H]

### 2.3 Herencia y extensiones [L]

- Las definiciones se acumulan por herencia de modelos (`_base_fields__`, `_args__`): los campos `related` conservan `_base_fields__` para poder reconfigurarse incrementalmente (`fields.py:432-434`). Una extensión puede redeclarar `related`, `store`, `readonly`, `related_sudo`, etc.
- `_inherits` produce campos `related` con `inherited=True`, que **siempre** tienen `inverse` y heredan `required` del destino (`fields.py:675, 711-717`).
- Un módulo puede sustituir `_compute_related`, `_process_related`, `_search_related` o `_inverse_related`: la clase `Field` define el gancho `_process_related` sin transformación (`:795`); en este árbol, solo las x2many sobrescriben `_compute_related` para forzar `sudo` (`fields_relational.py:620-623`). No se inventariaron sobrescrituras en módulos adicionales. [H]
- Campos `manual` (creados por Studio) sin `_base_fields__` fuerzan reconfigurar el modelo entero al cambiar su destino (`registry.py:558-562`).

## 3. Ejecución: los mecanismos sintetizados

|Mecanismo|Disponible si [L]|Qué hace [L]|Contexto|
|---|---|---|---|
|`compute`|siempre (`fields.py:674`)|recorre un campo cada vez para todos los registros, `[:1]` por salto, asigna `value[related_field.name]` (`:731-774`)|`compute_sudo` (por defecto `True`): se ejecuta en `sudo` (`compute_value`, `:2087-2089`)|
|`inverse`|`inherited`, o **ambos** (el campo y el destino) editables, es decir, ninguno `readonly` (`:675`: `inherited or not (self.readonly or field.readonly)`)|camina hasta el penúltimo eslabón y asigna el destino solo si ambos reales o ambos nuevos (`:799-813`)|`write` llama a `determine_inverse` con el usuario (no `sudo`) (`models.py:3959-3967`)|
|`search`|`not store` y todos los eslabones buscables (`store`, `search` o `compute_sql`, `:1030-1031`) (`:690-692`)|reescribe a `any`/`any!` anidados, con «o nulo» en many2one no obligatorios; operador negativo con valor no nulo → `NotImplemented` (`:815-851`)|`any!` si `compute_sudo` (`:846`)|
|`compute_sql`|`not store` y **cada eslabón** con `column_type` y (`store` **o** `compute_sql` propio), sin `_access_domain_heavy` en los intermedios (`:677-689`). Un eslabón no almacenado pero con `compute_sql` propio es válido|encadena `sql[fname]` (`:776-793`)|`sudo` de la tabla si `compute_sudo` y el entorno no es ya `su` (`:782-785`)|

**Diferencias relevantes.** (1) El `compute` y la búsqueda no recorren la misma ruta: el primero accede objeto a objeto con la caché; la segunda produce un dominio con `any` y se resuelve en SQL. [D] (2) `search` y `compute_sql` solo existen si **no** es `store`; en un almacenado se busca la columna. (3) `inverse` es una condición sobre `readonly` del campo y del destino, no sobre `store`. (4) La disponibilidad de cada mecanismo es **propiedad del campo en el registro de modelos**, no de su declaración.

### Casos [D]

|Propiedad|`sale.order.show_sol_numbers` (principal)|`sale.order.line.salesman_id` (contraste)|
|---|---|---|
|Cadena|`company_id` → `show_sol_numbers` (res.company)|`order_id` → `user_id`|
|Declaración|solo `related`|`related`, `string`, `store=True`, `precompute=True`|
|`store` / `readonly`|no / sí|sí / sí (por defecto; sin `readonly` declarado)|
|`compute`|`_compute_related`|`_compute_related`|
|`inverse`|no (`readonly` y no `inherited`)|no (ídem)|
|`search`|`_search_related` si ambos eslabones almacenados|no sintetizado: se busca la columna|
|`compute_sql`|`_compute_sql_related` si cumple la condición de §3|no sintetizado: se lee la columna|
|`compute_sudo`|`True`|`True`|

(`salesman_id` no tiene `readonly=False`; por tanto, no hay `inverse`.) [D] La lectura de `res_company.py:77-79` confirma que el destino es un Boolean almacenado, sin cálculo ni `groups`.

## 4. Propagación y persistencia

### 4.1 Dependencias generadas y explícitas [L]

`get_depends` devuelve `[self.related]` (la ruta completa) salvo que se declare `depends` (`fields.py:600-618`); `resolve_depends` expande **cada prefijo** de la ruta como dependencia (`:974-981`). Para `show_sol_numbers`: `(company_id,)` y `(company_id, show_sol_numbers)`. Un `related` con `depends=["order_id.currency_id"]` (como `currency_id` en `sale_order_line.py:57-61`) sustituye la dependencia generada. Si un eslabón no es buscable se emite una advertencia: sin él no se sabe qué registros recalcular (`:964-972`).

### 4.2 Qué ocurre al modificar [L]

`write` llama a `modified(fnames)` tras escribir (`models.py:3935-3951`) y luego ejecuta los `inverse`. `modified` recorre el árbol de disparadores con `_modified`, que ejecuta `self.sudo().with_context(active_test=False)` (`:6380`), y por cada campo dependiente:

- **almacenado** (`compute` y `store`): lo marca para recalcular (`tomark`) (`:6335-6341`);
- **no almacenado**: invalida su caché solo para esos registros (`_invalidate_cache`) (`:6343-6346`). El árbol filtra por `select`: un no almacenado **solo se recorre si tiene datos en caché** (`:6368-6372`).

La travesía hacia atrás usa los inversos del many2one (`field_inverses`) o, si no hay, `search([(field,'in',ids)])` (`:6395-6420`): es la forma de encontrar los pedidos cuya compañía cambió. [L]

### 4.3 Cambio en una relación intermedia

Cambiar `company_id` de un pedido dispara `(company_id,)` sobre ese registro: se invalida/recalcula `show_sol_numbers` de **ese** pedido. Cambiar `show_sol_numbers` de una compañía dispara `(company_id, show_sol_numbers)` y, hacia atrás, los pedidos de esa compañía. [D] Cambiar la **definición** (no el dato) de un campo de la cadena reconfigura sus dependientes vía `field_setup_dependents` (`registry.py:556-571`).

### 4.4 Almacenado frente a no almacenado

|Aspecto|No almacenado (`show_sol_numbers`)|Almacenado (`salesman_id`)|
|---|---|---|
|Valor|calculado al leer, en caché de transacción|columna en la base|
|Creación|sin valor persistido|`precompute=True` actúa **solo en `create`** y exige `store`: calcula antes del `INSERT` los campos que faltan en `vals`; en un campo `readonly`+`precompute` (como `salesman_id`) el valor aportado se **descarta** y se calcula (`models.py:4274-4280, 4303-4330`; `fields.py:495-500`). No interviene en `write`|
|Cambio de origen|invalida la caché del dependiente (si estaba en caché)|marca para recalcular; se resuelve en el siguiente `flush`/lectura (`fields.py:1835-1836`, `recompute`)|
|Puede diferir del origen|mientras la caché no se invalide (K48 para otros campos)|hasta el recálculo; y en la columna si algún cambio no pasó por `modified`|
|Búsqueda|reescritura `any` con el destino|columna|
|Inicialización|—|SQL directo `UPDATE … FROM` si `x.y`, destino almacenado sin `compute` (`:723-729, 853-880`)|

[D] Un valor almacenado es una **copia**; el no almacenado, una **proyección**. La consistencia de la copia depende de que toda modificación del origen pase por el ORM (`modified`). Una escritura SQL directa no la propaga. [H]

## 5. Autorización: qué privilegio interviene en cada paso

|Paso|Identidad / comprobación [L]|
|---|---|
|Acceso al campo de proyección|`check_field_access(self,'read')` con el **usuario**, sobre `groups` del campo; `groups` se copia del destino si no se declara (`fields.py:1823, 883-886`; `models.py:2703-2735`)|
|Cálculo (no almacenado o recálculo almacenado)|`records.sudo()` si `compute_sudo`; por defecto **sí** para `related` (`fields.py:482, 2087-2089`): se ignoran las reglas de registro y los `groups` de los campos de la cadena|
|Recorrido de eslabones|el mensaje de `AccessError` «Implicitly accessed through…» indica que, **sin** `sudo`, el acceso a cada eslabón sí se comprobaría (`:763-772`)|
|Búsqueda sobre el campo|`any!` si `compute_sudo`, `any` si no (`:846`)|
|SQL (`compute_sql`)|`table._sudo()` si `compute_sudo` y no `su` (`:782-785`)|
|Disparadores (`modified`)|`sudo` y `active_test=False` (`models.py:6380`)|
|Edición (`inverse`)|`determine_inverse` con el **usuario**: la escritura en el destino sí está sujeta a sus permisos de escritura; un `AccessError` en un campo heredado se reenvía con «Implicitly accessed…» (`models.py:3963-3977`)|
|x2many en la cadena|`_compute_related` se fuerza a `sudo` (`fields_relational.py:620-623`)|

[D] Con `compute_sudo=True`, que el usuario pueda leer `sale.order.show_sol_numbers` **no** implica que pueda leer `res.company` ni su campo `show_sol_numbers`; el valor se obtiene con privilegios elevados. Por el contrario, escribirlo (si hubiera `inverse`) exigiría permiso de escritura sobre el destino. Distinciones requeridas: (a) `compute_sudo`/`related_sudo`, (b) `groups` del campo de proyección (copiados del destino si no se declaran), (c) permisos del campo de origen, (d) reglas de registro, (e) condiciones de edición. Ninguna se ha contrastado. [H] Se trata aquí como funcionamiento normal del ORM; no se evalúa su seguridad.

## 6. Preguntas Q16–Q22: estado

|ID|Estado tras esta fase|
|---|---|
|Q16 (búsqueda ≡ lectura en `show_sol_numbers`)|Abierta. Caminos distintos (§3); protocolo propuesto E-REL-1.|
|Q17 (invalidación al cambiar el destino)|Parcialmente respondida **en el código**: §4.2–4.4. Falta contrastar.|
|Q18 (condiciones reales de `search`/`compute_sql`)|Abierta; `_access_domain_heavy` de `res.company` no leído.|
|Q19 (herencia real de propiedades)|Abierta; `groups`, `string`, `help` copiados si no se declaran.|
|Q20 (x2many, registros nuevos)|Abierta; `[:1]`, `sudo` forzado en x2many, condición real/nuevo.|
|Q21 (cambio de definición intermedia)|Parcialmente respondida: `field_setup_dependents`. Falta contrastar.|
|Q22 (privilegio de `compute_sudo`)|Respondida **estáticamente** en §5. Su evaluación de seguridad queda fuera.|

Ninguna se cierra: la fase es estática.

## 7. Qué necesitaría Odoo Graph

Para **explicar la procedencia**: cadena ordenada de eslabones (modelo, campo, tipo, cardinalidad, obligatoriedad), destino, y qué decisiones sintetizaron cada mecanismo. Para **destinos de modificación**: existencia de `inverse`, registro y campo que se escribirían y la condición «ambos reales o ambos nuevos». Para **impactos**: dependencias generadas y explícitas, disparadores por prefijo, eslabones no buscables, `store`/`precompute`. Para **inconsistencias**: ventana de divergencia (caché, recálculo pendiente, copia almacenada), vigencia y versión del registro. Para **autorización**: separar identidad del lector, `groups` del campo, `compute_sudo`, reglas de registro de cada eslabón y permisos de escritura del destino; **no inferir** acceso a la cadena desde el acceso a la proyección. Identidad: distinguir **el mismo concepto empresarial** reproducido (`show_sol_numbers` es la configuración de la compañía visible en el pedido) del dato propio del modelo.

## 8. Límites

Solo código de esta versión; no se leyeron `res.company`, `_access_domain_heavy`, `ir.model.fields` manuales ni módulos distintos de `sale`. Sin ejecución: todo lo deducido es hipótesis. No se estudian traducciones, `company_dependent` ni escritura SQL directa.
