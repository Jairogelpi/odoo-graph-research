# Protocolo · INV-01.01.07.01 · Topología global de una instalación (Revisión 1, congelada)

Fase 07 original. Alcance aprobado en [Propuesta de 06.07.08](../INV-01.01.06.07.08/Propuesta_fase07.md): T1 grafo a nivel de modelo, T2 contraste de tres fuentes, T3 propiedad por módulo, T4 delegación, T5 aristas sin FK y pseudorrelacionales. **No se repiten** experimentos de Many2one, One2many, Many2many ni comandos.

## 1. Naturaleza
**Extracción de solo lectura**, no experimento: una copia desechable y aislada (sin red, datos de la instalación del laboratorio, sin filestore), registro cargado sin actualizar módulos, consultas con el rol `lector` (solo lectura). Se hace **dos veces en dos laboratorios distintos** para comprobar determinismo (P9). Sin identidades no autorizadas; sin Q-S15 ni Q44. Los resultados describen **esta instalación**.

## 2. Fuentes comparadas
Registro en ejecución (campos, `_inherits`, `_modules`); metadatos persistidos (`ir_model_fields`, `ir_model_inherit`, `ir_model_data`, `ir_module_module[_dependency]`); catálogo de PostgreSQL (FK con acción, tablas).

## 3. Definiciones (fijadas antes de ver datos)
- **Modelo concreto:** `_auto` y no abstracto. Nodos del grafo = modelos concretos (se cuentan aparte los transitorios).
- **Arista del grafo:** campo relacional Many2one/One2many/Many2many del registro, no heredado por delegación, con origen y destino concretos. Se agregan por par (origen, destino).
- **Cascada física:** FK de PostgreSQL entre tablas de modelos concretos con acción `c`; arista destino→origen (borrar el destino borra el origen). Cierre = modelos alcanzables.
- Atribución de módulo de un campo: primer elemento de `_modules`; propietario de un modelo: módulos de su `ir.model.data`.

## 4. Predicciones congeladas (clasificación: respaldada / refutada)
|ID|Predicción|Criterio de refutación|
|---|---|---|
|P1|Los Many2one almacenados (no `company_dependent`, no heredados, modelo concreto) son 2 294, como en 06.07.07|cifra distinta|
|P2|Sin divergencias entre registro y `ir_model_fields` en tipo, comodelo, `ondelete` (Many2one almacenado), tabla y columnas (Many2many almacenado) y `store`|alguna divergencia|
|P3|Los conjuntos de campos relacionales no heredados coinciden en registro y metadatos persistidos|elementos en un solo lado|
|P4|Sin FK solo los 8 `action_id` de 06.07.07; toda tabla Many2many existe y tiene sus dos FK|otro conjunto|
|P5|El conjunto de cascadas deducido de FK de PostgreSQL es igual al del registro (`ondelete='cascade'` con FK existente)|conjuntos distintos|
|P6|Al menos el 99 % de los campos relacionales evaluados tiene un módulo declarante que es (o depende transitivamente de) un propietario del modelo destino|< 99 %|
|P7|Los pares (modelo, padre) de `_inherits` del registro coinciden con `ir_model_inherit`|diferencia|
|P8|Los campos con `delegate=True` coinciden con los campos de `_inherits`|diferencia|
|P9|Dos extracciones en laboratorios distintos son idénticas|diferencia|

T1 (métricas del grafo) y T5 (pseudorrelacionales, sin FK, `company_dependent`, no almacenados) son **exploratorios**: se describen sin predicción y no generan respaldo.

## 5. Orden de ejecución y análisis
`python laboratorio.py Extraccion_1.json`, luego `Extraccion_2.json`; `python analizar.py Extraccion_1.json Extraccion_2.json`. Si el código se modifica tras congelar, se crea una revisión nueva conservando esta. Archivos congelados: `Protocolo.md`, `extraer.py`, `analizar.py` (`Congelado.sha256`); `laboratorio.py` verifica sus hashes antes de ejecutar.

## 6. No evaluado
Aristas no basadas en campos (vistas, acciones, reglas, automatizaciones: fase 09); PostgreSQL más allá de FK/tablas (fase 08); autorización; comportamiento dinámico (no se ejecutan operaciones).

## 7. Límites
Una instalación, un conjunto de módulos; un grafo de **posibilidades declaradas**, no de datos: una arista existente no implica filas conectadas. El registro puede contener módulos de la empresa o de terceros.

## 8. Revisión 2 (antes de obtener datos)
La ejecución de la Revisión 1 falló en la primera consulta SQL (`ir_model_fields.modules` no es una columna almacenada) **sin producir ningún dato**. La Revisión 2 solo sustituye esa columna por `NULL` en `extraer.py` (la atribución de módulo usa `_modules` del registro, como estaba definido). Predicciones, criterios y análisis no cambian. La Revisión 1 se conserva en `Revision1/` y su fallo consta en `Ejecucion.log`.
