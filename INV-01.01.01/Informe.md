# INV-01.01.01 — Naturaleza e identidad de un modelo en Odoo 20

**12 de diciembre de 2026 · Investigación de solo lectura**

En esta copia, `SaleOrder` es el nombre de una clase Python, `sale.order` identifica el modelo y `Sales Order` es su descripción. La declaración permite demostrar que la clase define el modelo. Por sí sola no determina la clase completa que utiliza una base concreta.

## 1. Entorno identificado

**[O] Fuente primaria.** El contenedor `odoo20_app` monta el volumen local `odoo20_src` en `/opt/odoo` con escritura deshabilitada. Dentro del volumen, `PKG-INFO:2–3` identifica el paquete `odoo 20.0+e.20261202`. El arranque del 12 de diciembre a las 00:36:20 registra `20.0+e-20261202`. Incluye Ventas (`odoo/addons/sale/__manifest__.py:116`, LGPL-3) y Web Enterprise (`odoo/addons/web_enterprise/__manifest__.py:4,96`, OEEL-1). No se identificó una distribución Community 20 independiente en las ubicaciones examinadas.

**Procedencia de todas las citas [O].** Las rutas de código son relativas a `/opt/odoo`. La búsqueda de `.git` en ese árbol no produjo resultados. Rama y commit de origen desconocidos. No se puede determinar si hay cambios locales respecto al original. El montaje de solo lectura describe el acceso actual. Las huellas al final de esta sección identifican los archivos examinados, sin acreditar su origen Git.

**[D] Despliegue.** `C:\Users\User\Desktop\odoo-enterprise-docker` carece de repositorio Git raíz. En `odoo20/docker-compose.yml:42–43,58,87–88` constan imagen, contenedor y volumen. `odoo20/config/odoo.conf:14` incluye `/opt/odoo/odoo/addons` y `/mnt/extra-addons`. La ruta de Descargas de `odoo20/.env:1` ya no existe. REA inspeccionó el directorio de configuración sin ejecutarlo, mediante `inspect_artifact`, evidencia `ev_e789a119a595fd93be59cf0dce8be9f9b97c4ce6925f3165a3e4f185fa821fd1`. Los hallazgos de Python proceden de lectura directa.

**[G] Laboratorio.** El repositorio auxiliar `C:\Users\User\Desktop\odoo-enterprise-docker\odoo-graph` está en la rama `codex/nv03-semantic`, commit `397a4664e2a1dd880672dec1addf531ecb7e1dc9`. Git mostró un directorio sin seguimiento, `specs/007-extraccion-estructura/`, y ningún cambio en archivos seguidos. Su `README.md:3–5` identifica `inv00_lab`. Confirmé su existencia en `odoo20_db` consultando únicamente `pg_database` en una transacción de solo lectura. El commit de [G] corresponde a la investigación previa, no al código de Odoo.

**Intérprete observado.** `odoo20/Dockerfile:32` invoca `python3`. En el contenedor, `/proc/1/exe` apunta a `/usr/bin/python3.12` y `python3 -B -V` devuelve **3.12.3**. Lo corrobora `/var/lib/dpkg/status:7238–7247`. Las verificaciones de Docker, Git y PostgreSQL son observaciones del entorno sin número de línea.

<details>
<summary>Huellas SHA-256 de las fuentes principales [O]</summary>

```text
d37b96c64e21f6be9209655cdcfa3976534370c5030a2b82256167437aa1bde9  PKG-INFO
e08e3cdec2910f4308319a5b63c6d0f13212fa5a1632919caef93754f0c8666b  odoo/addons/sale/models/sale_order.py
487a1457a7783840993c3a8b79643c9951367da41ee9b724220622b01c9bb0a5  odoo/models/__init__.py
0a2e01f5b7cc8367085a1f4b66a8d3a80663785b9bed5787d3551e03941badd7  odoo/orm/models.py
2c645b7fb46aa0a8d11473dee03433e27d44b54f114f52d4bad070e053545668  odoo/addons/mail/models/mail_thread.py
```
</details>

## 2. Código fuente relevante

**Observación [O].** `odoo/addons/sale/__init__.py:6` importa `models` y `odoo/addons/sale/models/__init__.py:3–20` incluye `sale_order`. Estos son los fragmentos de `odoo/addons/sale/models/sale_order.py:9,34–49` (en adelante **S**).

```python
from odoo import SUPERUSER_ID, api, fields, models

class SaleOrder(models.Model):
    _name = "sale.order"
    _explanation = "Represents a customer quotation that can be converted into a sales order. Used"
    " to manage pricing, product quantities, and status"
    _inherit = [
        "account.document.import.mixin",
        "mail.activity.mixin",
        "mail.thread.subject.suggested",
        "portal.mixin",
        "product.catalog.mixin",
        "utm.mixin",
    ]
    _description = "Sales Order"
    _order = "date_order desc, id desc"
    _check_company_auto = True
    _mail_post_access = "read"
```

## 3. Explicación técnica de cada elemento

**Lectura del código [O].** **M** designa `odoo/orm/models.py`. Las siguientes interpretaciones se limitan a la declaración y al significado documentado en las fuentes.

| Elemento | Significado y evidencia |
|---|---|
| `SaleOrder(models.Model)` | Una clase Python con una base directa explícita, `models.Model` (S:34). |
| `_name` y `_description` | Nombre técnico en notación de puntos y etiqueta descriptiva, respectivamente (S:35,46 y M:428–429). |
| `_explanation` | Explicación extensa prevista por M:430. En S:36 el valor termina en «Used». La línea 37 es otra expresión de cadena independiente, sin continuación de la asignación. Lo confirma el análisis sintáctico con Python 3.12.3, sin importar Odoo. |
| `_inherit` | Con `_name` explícito, declara seis modelos padres por nombre (S:38–45 y M:434–443). La cabecera Python solo cita una base. Queda por determinar qué aporta cada padre. |
| `_order` | Orden predeterminado de búsqueda por fecha descendente y, en caso de empate, identificador descendente (S:47 y M:470). |
| `_check_company_auto` | Activa la comprobación de coherencia de empresa al crear o escribir en relaciones con `check_company=True` (S:48 y M:493–497). |
| `_mail_post_access` | Declara lectura como acceso requerido sobre el documento para publicar mensajes (S:49 y `odoo/addons/mail/models/mail_thread.py:98,147`). No demuestra los permisos efectivos de un usuario. |

Inmediatamente después, S:51–54 declara una restricción que exige fecha cuando el estado es `sale`. S:56–60 define `_rec_names_search` como propiedad. Devuelve `name` y añade `partner_id.name` si el contexto activa `sale_show_partner_name` (M:469).

## 4. Jerarquía de clases encontrada

**Observación [O].** El objeto `models.Model` usado en S:9,34 se importa en `odoo/models/__init__.py:7–14` desde `odoo.orm.models`. Las líneas M:363,6572,6575 muestran la relación exacta.

```python
class BaseModel(metaclass=MetaModel):
    # …
AbstractModel = BaseModel

class Model(AbstractModel):
    # …
```

- **`object`** es la raíz implícita de Python. `BaseModel` no especifica otra base en M:363.
- **`BaseModel`** aporta el comportamiento común. Su documentación describe una instancia como un conjunto ordenado de registros, incluso cuando contiene uno solo (M:363–391). **`AbstractModel` es un alias de esa misma clase** (M:6572).
- **`Model`** especializa la base para modelos persistentes ordinarios. Declara `_auto=True`, `_abstract=False` y `_register=False` para la propia base (M:6575–6588).
- **`SaleOrder`** hereda directamente de `Model` y aporta la declaración de Ventas (S:34–49).
- **`MetaModel`** deriva de `type` y actúa como metaclase de `BaseModel` (M:228–235,363). Interviene al crear las clases. No es un eslabón entre `SaleOrder` y `Model`.

**Diferencia con una clase Python ordinaria.** En una clase creada por `type` sin lógica adicional, asignar `_name` solo define un atributo. Aquí `MetaModel.__new__` prepara colecciones, deduce el módulo cuando procede, normaliza el nombre y traslada `_inherit` a `_inherit__` (M:247–278). Su inicializador agrupa las definiciones por módulo (M:280–291). Este paso es distinto de disponer ya de un modelo efectivo en una base.

## 5. Conclusiones demostradas

1. **La declaración de Ventas define el modelo.** El criterio de M:293–294 exige una clase concreta cuyo nombre no figure entre sus padres. `SaleOrder` cumple ambos requisitos (M:6588 y S:34–45). Esto identifica una definición sin afirmar que sea la única contribución.
2. **El valor de `_register` de la base no excluye automáticamente a sus subclases.** M:255,286 consulta el diccionario de la declaración con valor predeterminado verdadero. `SaleOrder` no declara `_register` en su cuerpo (S:34–2940).
3. **La definición y la clase de una base de datos son conceptos distintos.** M:234–235,315–319 los distingue expresamente. M:376–380 documenta que la composición depende de los módulos instalados. No se inspeccionó esa composición en `inv00_lab`.

## 6. Preguntas abiertas

- ¿En qué momento se reúnen las clases agrupadas por módulo para construir la clase de `sale.order` en una base determinada?
- ¿Qué otras declaraciones contribuyen en `inv00_lab` y en qué orden se resuelven sus campos y métodos?
- ¿Qué evidencia permitiría atribuir un atributo efectivo a su declaración de origen cuando varias clases lo redefinen?

## 7. Implicaciones preliminares para Odoo Graph

**Hipótesis de trabajo.** Para explicar un cambio a una persona de negocio podría ser útil distinguir tres preguntas. ¿Qué modelo reconoce Odoo? ¿Qué archivo declara el comportamiento? ¿Qué comportamiento está vigente en su instalación? El caso estudiado justifica esa distinción conceptual. Queda abierta la forma de representarla.

