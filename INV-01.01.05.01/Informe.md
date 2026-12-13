# INV-01.01.05.01 — Composición efectiva de sale.order

**12 de diciembre de 2026 · Copia experimental inv0501 de inv00_lab · Odoo Enterprise 20.0+e.20261202**

**Resultado observado.** La clase del registro tenía 20 bases directas y un MRO de 66 clases. Trece declaraciones aportaban directamente a `sale.order`. Tres clases definían `action_confirm` en su propio diccionario. La primera candidata fue **`sale_management`**, seguida por `sale_crm` y `sale`. Se comprobó la resolución estática del atributo en la clase real sin ejecutar el método. Esta secuencia no demuestra qué llamadas se efectuarían al confirmar un pedido.

## 1. Seguridad del procedimiento

### Evaluación previa por lectura del código

El shell inicia servicios y obtiene un registro antes del eventual rollback del cursor (`odoo/cli/shell.py:74–76,136–148`). Crear un registro puede preparar tablas de señalización, confirmar transacciones y activar actualizaciones si hay módulos pendientes (`odoo/orm/registry.py:172–180,190–209,235–253,1097–1122`). La importación puede disparar `post_load` (`odoo/modules/module.py:536–548`). La carga contempla migraciones y llamadas de inicialización, entre ellas `_register_hook` y un vaciado de cambios (`odoo/modules/loading.py:154–182,588–598`). Por eso no se abrió un registro contra la referencia.

### Medidas aplicadas y efectos observados

- **Origen.** Se consultaron metadatos de laboratorio en transacciones de lectura. Se transfirió una copia lógica de `inv00_lab` con `pg_dump` en modo de lectura directamente a `pg_restore`. No se guardó un volcado en el escritorio ni se copió el filestore. No se usaron conexiones de producción. La copia contiene datos de la base de laboratorio mientras existe.
- **Aislamiento.** PostgreSQL 17.12 temporal en memoria, red Docker `none`, escucha en `127.0.0.1`. El cliente compartió únicamente ese espacio de red. Comprobó que la única interfaz era `lo`. El acceso TCP quedó restringido al rol desechable `lector` para `inv0501`. Sin puertos publicados, servicios externos alcanzables, configuración de producción ni montaje del socket Docker. Código y complementos montados en lectura, raíz del cliente de solo lectura y directorios temporales en memoria (laboratorio.py:25–78).
- **Acceso.** El usuario sin privilegios de administración recibió permisos SELECT y lectura predeterminada. Se comprobó en una conexión previa el destino, el rol, `transaction_read_only=on` e `is_superuser=off`. Se descartaron estados de módulo pendientes. Se usó directamente `Registry('inv0501')` en un proceso nuevo, sin iniciar el servidor ni el shell, con HTTP, cron y trabajadores desactivados (inspeccion.py:6–32). No se invocaron métodos empresariales, `action_confirm` ni `_action_confirm`.
- **Efectos.** Restaurar la copia y crear el rol requirió escrituras en el PostgreSQL desechable. Tras esa preparación, los contadores acumulados de inserciones, actualizaciones y borrados se mantuvieron en **174730 / 3839 / 37** antes y después de abrir e inspeccionar el registro. La huella del listado completo de nombres, estados y versiones de módulos tampoco cambió. Se observó un hilo Python en la muestra posterior. No se instaló ni actualizó ningún módulo. Se eliminaron ambos contenedores temporales al terminar (Ejecucion.log:1–13).
- **Límite.** Son mediciones agregadas y una comprobación previa de sesión. No equivalen a auditar cada sentencia de cada conexión, hook, caché o intento de comunicación. No se instrumentaron los hooks. La neutralización se basó en aislamiento de red y ausencia de planificadores, sin reescribir los datos de integración. El registro reconstruido no es el proceso vivo de la referencia.

## 2. Instalación e identidad de la clase

**Observación dinámica.** CPython 3.12.3, Odoo `20.0+e-20261202`, 176 módulos inicializados y 690 modelos. El registro informó `ready=True` y `loaded=True`. Las versiones que siguen proceden de `ir_module_module.latest_version` en la copia. El inventario de módulos instalados y la selección adicional de Proyectos están en [Observaciones.json](Observaciones.json), líneas 11–903.

| Módulo | Estado | Versión en la base |
|---|---|---|
| sale | Instalado | 20.0.1.2 |
| sale_crm | Instalado | 20.0.1.0 |
| sale_management | Instalado | 20.0.1.0 |
| sale_project | Sin instalar | Sin versión instalada |

La entrada `r['sale.order']` era el mismo objeto que `r.models['sale.order']` y que la primera clase del MRO. Su `pool` era idéntico a `r`. Nombre Python y `_name` coincidían en `sale.order`, el módulo Python era `odoo.orm.models`, `_original_module` era `sale` y `_setup_done__` valía verdadero. La clase era distinta de la declaración original `odoo.addons.sale.models.sale_order.SaleOrder` (JSON:904–919,1090–1114).

**Procedencia observada.** `_inherit_module` asociaba `account.document.import.mixin`, `mail.activity.mixin`, `mail.thread.subject.suggested`, `portal.mixin`, `product.catalog.mixin` y `utm.mixin` con `sale`. El valor para `base` era `spreadsheet_sale_management`. Es una fotografía de siete asociaciones. El código asigna por clave al añadir un padre (`odoo/orm/model_classes.py:215–219`), por lo que este mapa no basta para reconstruir las trece aportaciones ni su cronología.

## 3. Cuatro estructuras distintas

| Estructura | Entradas | Resultado y referencia al JSON |
|---|---:|---|
| `_base_classes__` | 20 | Tupla prevista, líneas 920–941. |
| `__bases__` | 20 | Bases Python aplicadas, líneas 942–963. Coincidieron por identidad elemento a elemento y ambas referencias apuntaban a la misma tupla en esta observación. |
| `__mro__` | 66 | Linealización completa, líneas 964–1031. Incluye la clase receptora, clases indirectas y `object`. |
| `_model_classes__` | 55 | Coincidencia por identidad y orden con el MRO filtrado por `getattr(c, 'pool', None) is None`, líneas 1032–1099. |

**Hallazgo.** El filtro excluyó 11 clases del registro. Las 55 restantes incluyen 54 clases que satisfacen `is_model_definition` y también `builtins.object`. Entre las 54 están `Model` y `BaseModel`, que no figuraban en las listas de módulos. Por tanto, contar 55 aportaciones a Ventas sería incorrecto. Esta diferencia se explica por los predicados de `odoo/orm/model_classes.py:155–162,378–382`. Las 11 clases del registro remitían al mismo registro y a su propia entrada.

### Declaraciones directas de sale.order

En la tabla, la posición empieza en cero y corresponde al MRO observado. Cada clase es una base directa y se comprobó su identidad dentro de la colección de su módulo. Las primeras doce declaran como padre el propio nombre. La última es la declaración original. Las trece coinciden como conjunto con las clases de ese nombre encontradas en la colección, sin inferir un orden de importación global (JSON:1100–1129,1130–2483).

| Posición | Módulo | Versión | Archivo y primera línea de la clase |
|---:|---|---|---|
| 1 | `spreadsheet_sale_management` | 20.0.1.0 | `spreadsheet_sale_management/models/sale_order.py:6` |
| 2 | `sale_purchase_stock` | 20.0.1.0 | `sale_purchase_stock/models/sale_order.py:7` |
| 3 | `sale_pdf_quote_builder` | 20.0.1.0 | `sale_pdf_quote_builder/models/sale_order.py:8` |
| 4 | `sale_mrp` | 20.0.1.0 | `sale_mrp/models/sale_order.py:7` |
| 5 | `sale_margin` | 20.0.1.0 | `sale_margin/models/sale_order.py:6` |
| 6 | `sale_stock` | 20.0.1.0 | `sale_stock/models/sale_order.py:16` |
| 7 | `sale_purchase` | 20.0.1.0 | `sale_purchase/models/sale_order.py:7` |
| 8 | `sale_management` | 20.0.1.0 | `sale_management/models/sale_order.py:11` |
| 9 | `sale_edi_ubl` | 20.0.1.0 | `sale_edi_ubl/models/sale_order.py:6` |
| 10 | `sale_crm` | 20.0.1.0 | `sale_crm/models/sale_order.py:7` |
| 11 | `sale_account_accountant` | 20.0.1.0 | `sale_account_accountant/models/sale_order.py:4` |
| 12 | `odoograph_capture_lab` | 20.0.1.0.0 | `/mnt/extra-addons/odoograph_capture_lab/models.py:190` |
| 13 | `sale` | 20.0.1.2 | `sale/models/sale_order.py:34` |

Rutas de complementos estándar relativas a `/opt/odoo/odoo/addons`. Las otras siete bases directas son las clases de registro de los seis padres de Ventas y `base`, situadas en las posiciones 15, 17, 21, 36, 38, 41 y 43. El JSON conserva el MRO completo, sin truncar. Las claves textuales se comprobaron únicas dentro de esta muestra. Las pruebas de identidad usan `is`, sin guardar direcciones de memoria (inspeccion.py:32–65,77–85).

## 4. Implementaciones directas de action_confirm

**Observación dinámica.** Se recorrió cada `vars(c)` del MRO y se comprobó la presencia local del nombre. `inspect.getattr_static` devolvió el mismo objeto que la primera definición encontrada. Se inspeccionaron firmas y código sin llamar a las funciones (inspeccion.py:51–82, JSON:2484–2554).

| Posición | Candidatura | Clase y módulo Python | Origen de la función |
|---:|---|---|---|
| 8 | Primera | `odoo.addons.sale_management.models.sale_order.SaleOrder` | `sale_management/models/sale_order.py:122–134` |
| 10 | Siguiente | `odoo.addons.sale_crm.models.sale_order.SaleOrder` | `sale_crm/models/sale_order.py:14–18` |
| 13 | Siguiente | `odoo.addons.sale.models.sale_order.SaleOrder` | `sale/models/sale_order.py:1623–1653` |

Las tres funciones tienen firma `(self)`. En las tres, la firma expuesta coincidió, no se detectaron decoradores sintácticos ni atributo `__wrapped__` y `inspect.unwrap` devolvió el mismo objeto. Esto no descarta sustituciones que no dejen metadatos. La clase del registro en posición 0 no contiene directamente el método.

**Lectura estática complementaria.** En `sale_management` la línea 123 delega y las líneas 125–134 contemplan un retorno temprano o una notificación ligada a la plantilla. En `sale_crm` las líneas 15–18 cambian el contexto de la delegación y actualizan la oportunidad al volver. En `sale` las líneas 1632–1653 validan, escriben y llaman al método distinto `_action_confirm`. No se observaron esos efectos. La extensión de `sale_project` estudiada anteriormente no participa en este MRO.

## 5. Contraste con las cinco investigaciones

| Fase | Clasificación | Resultado |
|---|---|---|
| 01 · Identidad | Confirmada experimentalmente | Se distinguen la declaración `SaleOrder` y la clase dinámica `sale.order` ligada al registro. |
| 02 · MetaModel | Confirmada experimentalmente | Las trece clases del modelo se encontraron por identidad en sus listas. No se observó el momento de cada inserción. |
| 03 · Selección | Dependiente de la configuración | Ventas y CRM están presentes. Proyectos está disponible en fuentes, sin instalar y ausente del MRO. La selección histórica y el orden exacto de carga no se trazaron. |
| 04 · Construcción | Confirmada experimentalmente | Coinciden la entrada del registro, el receptor del MRO, el vínculo `pool` y la procedencia original prevista. La identidad antes y después de cada extensión no se midió. |
| 05 · Preparación | Confirmada experimentalmente | Las bases previstas y aplicadas coinciden al final. El MRO y su selección filtrada tienen contenidos distintos. |
| 05 · Tres implementaciones estudiadas | Dependiente de la configuración | De las tres examinadas antes se observaron dos. Apareció además `sale_management`. El informe anterior no afirmaba que esas tres estuvieran instaladas. |
| 02–05 · Transiciones y ejecución | No comprobable con este experimento | No se observó la secuencia temporal de construcción, la activación de las guardas ante errores, el recorrido de `super()` ni los efectos de confirmar. |

Ninguna conclusión anterior comprobable quedó contradicha. Sí queda descartada para esta copia la hipótesis de que las tres implementaciones seleccionadas en el análisis estático fueran exactamente las tres presentes en el MRO.

## 6. Fuentes de conocimiento y límites

**Deducción.** El registro permite identificar la clase vigente en la muestra. Las bases muestran relaciones directas. El MRO ordena candidatos, y los diccionarios propios identifican quién define el nombre. Para atribuir una función hay que cruzar el módulo de la declaración con la ruta real de su código. El módulo Python de la clase dinámica, por sí solo, apuntaría al framework. Ni la pertenencia al MRO ni la presencia de una implementación prueban su ejecución.

**Hipótesis de producto.** Una explicación útil podría separar la aportación declarada, su lugar en la resolución y los efectos efectivamente observados. Estos atributos internos se han caracterizado para una versión concreta. Su estabilidad entre versiones queda abierta. No se ha diseñado un extractor general.

## 7. Reproducción y evidencias

En una carpeta nueva con copias de [laboratorio.py](laboratorio.py) e [inspeccion.py](inspeccion.py), ejecutar `python -B laboratorio.py` desde esa carpeta, sin optimización de Python. El segundo archivo se suministra por entrada estándar exclusivamente al cliente temporal. No ejecutarlo contra una instancia existente. Se requieren los contenedores locales de laboratorio `odoo20_db` y `odoo20_app`, las mismas imágenes y montajes y el mismo origen de laboratorio. La ejecución crea una nueva copia del estado disponible entonces. La copia observada no se conserva.

[Observaciones completas](Observaciones.json) · [Registro de controles en UTC](Ejecucion.log) · [Inventario y huellas SHA-256](Inventario.md). El registro guarda controles y contadores seleccionados, no un volcado de logs de Odoo. Las horas de los controles internos corresponden a su recogida por el proceso anfitrión.

