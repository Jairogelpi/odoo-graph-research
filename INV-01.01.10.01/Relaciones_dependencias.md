# Formalización de relaciones y dependencias (INV-01.01.10.01)
No se asume que las relaciones binarias sean suficientes ni insuficientes: se analiza **capacidad expresiva** con un criterio que evita la trivialidad.
## 1. Capacidad expresiva sin trivialidad
Casi toda relación n-aria puede **reificarse** (convertirse en una entidad auxiliar con relaciones binarias). Por tanto «se puede codificar» no distingue candidatas. Se miden tres cosas por cada tipo de relación *R* y representación ℛ:
- **Directa**: *R* se declara sin entidades auxiliares y sus consultas son consultas simples de ℛ.
- **Reificada**: requiere entidades auxiliares; se exige que **las consultas y las respuestas no cambien** (conservación de consultas) y se mide el coste (entidades añadidas, longitud de la consulta).
- **No expresable**: alguna consulta de *Q* no puede formularse o pierde información.
Esta clasificación es teórica; las mediciones empíricas se separan ([criterios](Criterios_comparacion.md)).
## 2. Necesidades por tipo de relación
|Tipo|Necesidad|Ejemplo y evidencia|Obligatorio v0.1|
|---|---|---|---|
|Binaria dirigida|origen → destino con atributos (ondelete, columnas)|FK, many2one (07.01, 08.02; B05, B06a)|**Sí**|
|Binaria no dirigida / simétrica|sin orientación inherente|dos modelos mutuamente relacionados (par de modelos, 07.01)|Sí (vista derivada)|
|**Múltiple (n-aria)**|varios participantes con rol en **una** relación|M2M (modelo, tabla, modelo + columnas, B03); dependencia de cálculo con varios campos (B07); permiso (sujeto, acción, recurso, contexto)|M2M **Sí**; dependencia y permiso: extensibles|
|Con atributos|la relación tiene propiedades propias|FK con ON DELETE, validada, diferible (B14, F4)|**Sí**|
|Condicionada|existe solo si se cumple una condición (módulos instalados, contexto, revisión)|campos que existen según módulos; `company_dependent`|Parcial: condición = alcance|
|Temporal|válida en un intervalo de revisiones|cambios entre revisiones (B10)|Extensible; en v0.1 cada revisión es un estado|
|Inversa|dos relaciones que se corresponden|one2many ↔ many2one (B05)|**Sí**|
|De procedencia|observación respalda declaración|todo|**Sí**|
|Pseudorrelación|relación lógica sin FK por construcción (`reference`, `many2one_reference`)|B06b|**Sí** (distinta de B06a)|
|Jerárquica / de composición|`_inherits`, `_inherit`, delegación|B04|**Sí** (delegación); MRO extensible|
## 3. Tipos de dependencia (no sustituibles entre sí)
|Dependencia|Definición|Fuente de evidencia|Estado|
|---|---|---|---|
|De cálculo|el valor de *a* es función declarada de *b₁…bₙ* (conjunción)|`depends` (no extraído)|extensible|
|Física|un objeto físico requiere otro (FK, índice sobre columna, secuencia)|catálogo|v0.1|
|De procedencia|una afirmación depende de las observaciones que la respaldan|contrato|v0.1|
|Operacional|una operación depende de precondiciones/estado|operaciones|extensible|
|De autorización|una acción depende de una autorización|SEC|extensible|
## 4. Separación entre alcanzabilidad, dependencia, causalidad y efecto
|Noción|Definición|Qué evidencia la sostiene|No implica|
|---|---|---|---|
|**Alcanzabilidad**|existe un camino en un conjunto dado de relaciones|estructura (07.01, 08.02)|que haya dependencia, causa o efecto|
|**Dependencia**|relación *declarada* de la que se deduce que el valor de *a* es función de *b*|declaración o catálogo|que el cambio de *b* **ocurra** o que cambie *a* en un caso concreto|
|**Causalidad**|afirmación de que una intervención sobre *x* produce el cambio en *y* (contrafáctico)|experimento controlado (06.07)|alcanzabilidad ni dependencia declarada|
|**Efecto observado**|diferencia efectivamente medida entre dos estados tras una operación|captura antes/después|que sea el único causante|
Ejemplos: 897 FK `ON DELETE CASCADE` hacen alcanzables muchas tablas, pero ningún dato demuestra efecto (B11); una excepción no demuestra reversión (B15). La representación debe poder **marcar cuál de las cuatro** afirma cada respuesta y negar el salto entre ellas sin evidencia.
## 5. Cuestiones abiertas para 10.02
Cómo medir la conservación de consultas bajo reificación; qué formas de condición (módulos, contexto, revisión) requieren un cálculo propio y cuáles son simples filtros de alcance; cómo representar una dependencia *n*-aria cuando **no** todas sus premisas están observadas.
