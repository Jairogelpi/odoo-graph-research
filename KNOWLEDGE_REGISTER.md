# Registro de conocimiento

[Producto](PRODUCT.md) · [Mapa](RESEARCH_MAP.md) · [Conocimiento](KNOWLEDGE_REGISTER.md) · [Cobertura](COVERAGE_MATRIX.md) · [Preguntas](OPEN_QUESTIONS.md) · [Auditoría](INV-00.03/Informe.md)

## Escala de madurez de una afirmación

1. **Identificado.** Se conoce la pregunta y el dato que falta.
2. **Comprendido.** Existe una explicación fundamentada en fuentes.
3. **Contrastado.** Se comparó el código con el entorno efectivo.
4. **Validado.** Existe un experimento reproducible con condiciones y resultado delimitados.
5. **Generalizado.** Se conocen y han contrastado los límites entre configuraciones.
6. **Incorporado.** Una capacidad del producto lo verifica de forma repetible.

La escala se aplica a cada afirmación bajo sus condiciones. Los resultados negativos se conservan. Una función completa puede seguir pendiente aunque uno de sus componentes esté validado. La revisión de archivos no equivale a repetir un ensayo.

## Evidencia directa de la serie actual

|ID|Nivel|Afirmación|Evidencia|Límite|
|---|---|---|---|---|
|K01|3|Clase Python, nombre técnico y clase de registro tienen identidades distintas.|[Informe](INV-01.01.01/Informe.md)|La declaración sola no identifica una instalación.|
|K02|2|MetaModel agrupa declaraciones por módulo y recibe aportaciones mediante __set_name__.|[Informe](INV-01.01.02/Informe.md)|La inserción concreta se reconstruyó estáticamente.|
|K03|2|Registry.load consume declaraciones tras seleccionar módulos y dependencias de la base.|[Informe](INV-01.01.03/Informe.md)|La disponibilidad del paquete no demuestra instalación.|
|K04|2|add_to_registry distingue extensión por pertenencia del nombre a los padres y difiere aplicar las bases.|[Informe](INV-01.01.04/Informe.md)|No se registraron todas las etapas intermedias.|
|K05|2|El MRO ordena candidatos y super puede continuar o detener la cadena.|[Informe](INV-01.01.05/Informe.md) · [Python](INV-01.01.05/resultados.txt)|Experimento de Python separado de Odoo.|
|K06|4|En la copia, sale.order tuvo 20 bases, 66 clases en el MRO y 13 aportaciones directas. action_confirm resolvió primero a sale_management.|[Informe](INV-01.01.05.01/Informe.md) · [Datos](INV-01.01.05.01/Observaciones.json)|Se contrastó la resolución. No se confirmó un pedido.|
|K07|2|Un descriptor distingue acceso por clase y por instancia.|[Informe](INV-01.01.06.01/Informe.md) · [Python](INV-01.01.06.01/Resultados.txt)|El ensayo Python no reproduce la transacción de Odoo.|
|K08|2|Argumentos omitidos, valores de clase y propiedades derivadas tienen distinta procedencia.|[Informe](INV-01.01.06.02/Informe.md)|El mismo valor final admite explicaciones distintas.|
|K09|2|La composición de argumentos compatibles permite sobrescribir una sola clave.|[Informe](INV-01.01.06.03/Informe.md)|_module es insuficiente para atribuir cada propiedad.|
|K10|2|Puede haber reutilización directa, composición compartida o campo propio del registro.|[Informe](INV-01.01.06.04/Informe.md)|La preparación incremental no se midió.|
|K11|4|En dos registros del mismo proceso name fue la declaración, expected_date fue un compuesto compartido y show_sol_numbers fue distinto. Coincidieron 17 propiedades.|[Informe](INV-01.01.06.04.01/Informe.md) · [Datos](INV-01.01.06.04.01/Observaciones.json)|Sin observación de un acierto de caché ni prueba entre procesos.|
|K12|3|price_subtotal conserva _compute_amount como texto. El método de sale asigna tres resultados.|[Informe](INV-01.01.06.05.01/Informe.md)|Las dependencias declaradas no enumeran todas las lecturas potenciales.|
|K13|2|El descriptor comprueba pendientes antes del valor y puede ampliar el cálculo a un lote.|[Informe](INV-01.01.06.05.02/Informe.md)|Solo se observó una línea en K15. La ampliación sigue como deducción.|
|K14|3|field_data, tocompute y field_dirty representan estados distintos. _flush extrae marcas antes del SQL.|[Informe](INV-01.01.06.05.03/Informe.md)|Se contrastó esa separación en K15. La lógica completa de savepoints sigue estática.|
|K15|4|Seis escenarios sobre una línea. Tras flush el escritor vio 180 USD y el lector 200. Tras rollback vio 200 y tras commit 180.|[Informe](INV-01.01.06.05.03.01/Informe.md) · [Datos](INV-01.01.06.05.03.01/Observaciones.json)|Sin impuestos, uid 1, descuento 10 %, pedido en borrador. Efectos adicionales con causalidad pendiente.|

K01 se contrasta con K06. K12 y K14 se contrastan con K15. De K14 se contrastó la desaparición de las marcas entre los eventos 26 y 27 de D–F. No se asigna el mismo nivel a toda rama del código. La identidad de la muestra K11 y sus límites se detallan en [procedencia](INV-01.01.06.04.01/Procedencia.md). Los seis resultados de K15 figuran en la [matriz experimental](INV-01.01.06.05.03.01/Hipotesis.md).

## Resultados históricos que condicionan decisiones

Nivel 2 documental en esta auditoría. Los autores informan de pruebas de laboratorio en varios casos. Queda por conciliar cada versión y reproducir los resultados transferibles antes de elevar su nivel en esta serie.

|ID|Antecedente|Resultado documentado|Límite para la decisión actual|
|---|---|---|---|
|K16|[Interceptor](../odoo-enterprise-docker/proyecto_odoo/INV-01.01_trabajo/entregables/INV-01.01_Interceptor_IA_nativa.md) y [memoria INV-01](../odoo-enterprise-docker/proyecto_odoo/INV-01.05_trabajo/entregables/INV-01_Memoria_consolidada.md)|Chat nativo, capacidades catalogadas, edición, aprobación y despliegue con tres identidades.|No acredita autorización empresarial universal ni resistencia a abuso.|
|K17|[Memoria INV-02](../odoo-enterprise-docker/proyecto_odoo/INV-02.05_trabajo/entregables/INV-02_Memoria_consolidada.md) y [consolidado](../odoo-enterprise-docker/proyecto_odoo/INV-03.03_trabajo/entregables/CONSOLIDADO_INV-00_a_INV-03.03.md)|Contratos tipados para un catálogo de artefactos nativos.|En INV-02.05 los enfoques B y C obtuvieron 0/40 en casos reservados. La conveniencia de la representación queda abierta.|
|K18|[INV-03.02](../odoo-enterprise-docker/proyecto_odoo/INV-03.02_trabajo/entregables/INV-03.02_Memoria.md) y [consolidado §2](../odoo-enterprise-docker/proyecto_odoo/INV-03.03_trabajo/entregables/CONSOLIDADO_INV-00_a_INV-03.03.md)|H11 quedó refutada bajo sus criterios. El consolidado registra entre un 35 % y un 53 % de reutilizaciones incorrectas.|H12 [fase 1](../odoo-enterprise-docker/proyecto_odoo/H12_trabajo/entregables/H12_Resultados_fase1.md) tampoco recomienda ampliar retrospectivamente el catálogo. Muestras y criterios distintos.|
|K19|[VC-01](../odoo-enterprise-docker/proyecto_odoo/VC-01_trabajo/entregables/VC-01_Memoria.md) y [VC-02](../odoo-enterprise-docker/proyecto_odoo/VC-02_trabajo/entregables/VC-02_Informe.md)|Versionado y restauración de configuración de IA en un módulo específico.|No prueba restauración completa de módulos y datos empresariales.|
|K20|[OBS-01](../odoo-enterprise-docker/proyecto_odoo/OBS-01_piloto/entregables/OBS-01_Informe_piloto.md), [Rebind](rebind/README.md) y [mapa de agentes](../odoo-enterprise-docker/odoo-graph/README.md)|Existen informes de observación de sesiones, captura de hooks e integración de agentes.|No hay correlación demostrada aquí entre una sesión externa y cada fila modificada en Odoo.|

## Mantenimiento

Al cerrar una investigación, registrar la proposición mínima, método, versión, instalación, evidencia enlazada, contraejemplo, alcance y pregunta pendiente. Conservar el resultado anterior si aparece una contradicción. Revisar la matriz y las capacidades afectadas antes de cambiar de nivel.

## Atribución causal · [INV-01.01.06.05.03.02](INV-01.01.06.05.03.02/Informe.md)

|ID|Nivel y tipo|Afirmación|Evidencia y frontera|
|---|---|---|---|
|K21|3 · Contraste documental con captura|F.41 y F.47 ocurrieron durante el primer flush de Cursor.commit, antes del retorno del commit de conexión. Se identifica la línea 136. La escritura de cabecera carece de clave conservada.|[EV-05302-41, 47 y 55](INV-01.01.06.05.03.02/Evidencias_F.json). F.55 no proyecta las columnas adicionales.|
|K22|2 · Reconstrucción estática|Las fórmulas de venta explican los dos precios reducidos. El margen y los totales disponen de rutas concretas. Una agregación de margen puede solicitar sincronización antes de un SELECT.|[Fuentes](INV-01.01.06.05.03.02/Inventario.md). Las pilas y las marcas de esos campos no se registraron. HIP-5302-04 y 05 siguen abiertas.|

K21 conserva el alcance de K15. La atribución causal completa continúa en nivel 1. Los códigos de evidencia, hipótesis y experimentos se conservan aunque cambien las rutas.

## EXP-5302 · Validación del 12 de diciembre de 2026

[Informe experimental](INV-01.01.06.05.03.02/Validacion/Informe.md) · [Matriz de resultados](INV-01.01.06.05.03.02/Validacion/Matriz.md) · [Evidencias](INV-01.01.06.05.03.02/Validacion/Inventario.md)

|ID|Nivel|Afirmación delimitada|Evidencia|
|---|---|---|---|
|K23|4 · Validado|En la réplica normal, W genera pendientes y R adelanta el cálculo. Tras S, la agregación de margen fuerza la escritura adicional de línea. M anticipado cambia el reparto. El barrido general escribe cabecera.|EXP-5302-03/04/06/07/08/12. Filas 27, 64 y 87 del JSONL para 03.|
|K24|4 · Validado|G permite observar cambios internos antes de decidir el cierre. B revierte el objetivo y C lo hace visible. Dos orígenes pueden compartir lote y el testigo confirmado por otra transacción sobrevive a B.|EXP-5302-02–05/10/11/15. Lecturas interior, exterior y final.|

K21 y K22 conservan sus niveles históricos. La réplica no recupera los parámetros ni las pilas ausentes de F.

## INV-01.01.06.05.04.01 · Funciones inversas · 12 de diciembre de 2026

[Informe estático](INV-01.01.06.05.04.01/Informe.md) · [Inventario](INV-01.01.06.05.04.01/Inventario.md)

|ID|Nivel|Afirmación|Evidencia estática|
|---|---|---|---|
|K25|2 · Comprendido|La composición selecciona una referencia. Un nombre se busca sobre los registros al invocarlo y una función directa recibe los registros.|Informe §§1–2. F:67–87,300,440–463,2109–2111 y C:381–447.|
|K26|2 · Comprendido|inverse influye en el readonly por defecto. La escritura agrupa por inversa y distingue protección, acceso y almacenamiento. Puede haber varios destinos.|Informe §§3 y 5. F:485–493,1994–2030, M:3873–3911,3955–3987 y account_move.py:2738–2756.|
|K27|2 · Comprendido|La inversa del anticipo de Ventas modifica el porcentaje. Con total cero elige cero, mientras que el onchange carece de esa asignación. La identidad de ida y vuelta no es universal.|Informe §§4–6. S:538–548,1286–1292,1367–1370.|

El cierre local de EXP-5302 conserva K23–24 en nivel 4 y las reservas históricas de K21–22. Ninguna observación del descuento valida la ejecución de la inversa del anticipo.

## INV-01.01.06.05.04.02 · Ciclo de las inversas · 12 de diciembre de 2026

[Informe](INV-01.01.06.05.04.02/Informe.md) · [Diagrama](INV-01.01.06.05.04.02/Diagrama.md) · [Matriz](INV-01.01.06.05.04.02/Matriz.md) · [Protocolo](INV-01.01.06.05.04.02/Protocolo.md) · [Inventario](INV-01.01.06.05.04.02/Inventario.md)

|ID|Nivel|Conocimiento delimitado|Fuentes del informe|
|---|---|---|---|
|K28|2 · Comprendido|La protección se aplica por campo e ID. El descriptor de un registro real deriva a Field.write o a write de modelo según esa protección. Compartir inverse y compartir compute forman grupos distintos.|§§2–3, F:1994–2030, M:3873–3911, R:612–621, E:443–465.|
|K29|2 · Comprendido|create puede añadir el porcentaje antes de clasificar y proteger la fila. El INSERT y la validación de almacenados preceden a la inversa. En write conjunto, la comprobación inicial de P puede preceder a otra asignación de P.|§§3–4, M:3955–3987,4134–4230,4258–4450.|
|K30|2 · Comprendido|El importe de anticipo de la declaración base es no almacenado. Una lectura de caché, un nuevo cálculo y la lectura de las columnas confirmadas de porcentaje y total acreditan hechos diferentes.|§§1 y 5, S:146–161,538–548, F:1783–1805,1912–1925.|

K25–27 mantienen nivel 2. Se desconoce el resultado experimental de la validación y la persistencia en cada ruta.

## INV-01.01.06.05.04.03 · Validación de anticipos · 12 de diciembre de 2026

[Informe](INV-01.01.06.05.04.03/Informe.md) · [Matriz](INV-01.01.06.05.04.03/Matriz.md) · [Inventario](INV-01.01.06.05.04.03/Inventario.md)

|ID|Nivel|Afirmación delimitada a EXP-5403|Evidencia|
|---|---|---|---|
|K31|4 · Validado localmente|La inversa por nombre de A alcanzó sale en los casos previstos. La protección de P distinguió la asignación de campo del write anidado.|W02, W03, W06, W07 y C01.|
|K32|4 · Validado localmente|En la edición aislada válida la restricción examinó 0,25. En ediciones conjuntas válidas y creación con A examinó 0,10 antes de la asignación de 0,25. Ambos porcentajes son admisibles.|W02, W06, W07, W15, C01, C02 y C04.|
|K33|4 · Validado localmente|Con T cero, el escritor leyó A = 50 y después de confirmar otra sesión calculó A = 0. El producto de P y T confirmados dio 0.|W10, W16 y S03.|
|K34|4 · Validado localmente|El comercial sintético y el usuario 1 coincidieron en resultados de negocio y cierre en los seis pares. El oráculo verificó el rango de P y el importe derivado en las 336 observaciones posteriores.|U01, U02, U06, U14, U17, UC01 y análisis completo.|

K25–30 conservan el nivel de sus formulaciones generales. Estos resultados no certifican cobertura universal, seguridad de una instalación ni equivalencia de todos los usuarios.

## INV-01.01.06.05.05.01 · Métodos personalizados de búsqueda · 12 de diciembre de 2026

[Informe](INV-01.01.06.05.05.01/Informe.md) · [Diagrama](INV-01.01.06.05.05.01/Diagrama.md) · [Inventario](INV-01.01.06.05.05.01/Inventario.md) · [Preguntas](INV-01.01.06.05.05.01/Preguntas.md)

Cierre documental de la fase anterior en [Cierre.md](INV-01.01.06.05.04.03/Cierre.md): recuentos 186/336/294 explicados, respaldo de K31 comprobado y verificador de huellas.

|ID|Nivel|Afirmación delimitada a Odoo 20.0+e-20261202|Evidencia|
|---|---|---|---|
|K35|2 · Reconstrucción estática|`prepayment_amount` no declara `search`, `store` ni `compute_sql`. Buscarlo falla en la optimización por falta de representación SQL. Deducido de la lectura, no ejecutado.|sale_order.py:154-160, fields.py:1030, domains.py:1021-1022.|
|K36|2 · Reconstrucción estática|El ORM invoca `Field.search` tras normalizar operadores, con reintento del inverso negado, descomposición por valores y `UserError` final. El dominio devuelto sustituye a la condición.|domains.py:1009-1115, fields.py:153-178, 2113.|
|K37|2 · Reconstrucción estática|No hay mecanismo del ORM que compare `search` con `compute`. La equivalencia es responsabilidad del desarrollador de cada campo.|Ausencia en lo leído. Ver §6 del informe.|
|K38|2 · Reconstrucción estática|`filtered_domain` construye su predicado en nivel `DYNAMIC_VALUES`, por debajo de `FULL`, donde se invoca `search`. Se deduce que evalúa el valor calculado y no el método. Sin ejecutar.|domains.py:1009, 1119-1123, 1168, models.py:5732.|
|K39|2 · Reconstrucción estática|`is_expired` tiene `compute` sin dependencias y `search` que ignora el valor. `is_unfulfilled` tiene `search` y ningún `compute`. Ejemplos de las dos formas en que A y B pueden no coincidir.|sale_order.py:465-470, 1114-1143.|

Ninguna de K35–39 es una garantía demostrada. Q-S01 a Q-S10 siguen abiertas.

## INV-01.01.06.05.05.02 · Ejecución y equivalencia de la búsqueda · 12 de diciembre de 2026

[Informe](INV-01.01.06.05.05.02/Informe.md) · [Diagrama](INV-01.01.06.05.05.02/Diagrama.md) · [Matriz](INV-01.01.06.05.05.02/Matriz.md) · [Protocolo](INV-01.01.06.05.05.02/Protocolo.md) · [Inventario](INV-01.01.06.05.05.02/Inventario.md) · [Preguntas](INV-01.01.06.05.05.02/Preguntas.md)

K35–K39 se mantienen en comprensión estática. Esta fase es también estática: no se ejecutó nada.

|ID|Nivel|Afirmación delimitada a Odoo 20.0+e-20261202|Evidencia|
|---|---|---|---|
|K40|2 · Reconstrucción estática|En un booleano con `search`, el método solo debería recibir `in`/`not in` con `[True]`: la normalización convierte `=`/`!=`, invierte `[False]`, resuelve `in []` y las tautologías antes de invocarlo. Por eso ignorar `value` en `_search_is_expired` sería correcto bajo esa condición. Deducción, sin ejecutar.|domains.py:1010, 1372-1384, 1557-1577; sale_order.py:1123-1127.|
|K41|2 · Reconstrucción estática|El ORM declara equivalencia semántica de la reescritura «en el punto dado de la transacción» (garantía expresa de optimize_full), sin comparar `search` con `compute`.|domains.py:461-470.|
|K42|2 · Reconstrucción estática|`filtered_domain` construye su predicado sin pasar por `Field.search` y evalúa el valor del campo (cálculo, caché o valor por defecto). Existe, por tanto, un camino de filtrado donde la búsqueda es imposible (`prepayment_amount`). Deducción, sin ejecutar (Q-S02).|domains.py:1009, 1119-1123, 1168; fields.py:1558-1567, 1853.|
|K43|2 · Reconstrucción estática|`is_unfulfilled` declara `search` sin `compute`. Su método solo acepta `=`/`!=`, que el ORM ha normalizado antes a `in`/`not in`: funciona por la ruta de compatibilidad. Deducción (Q-S11).|sale_order.py:468-470, 1129-1143; domains.py:1100-1106.|
|K44|2 · Reconstrucción estática|La caché de `is_expired` no se separa por contexto (sin `depends_context`) ni se invalida por dependencias (sin `depends`). Es una hipótesis sobre lo que ocurre al cambiar datos o zona en una misma transacción (Q-S03, Q-S06).|fields.py:1714-1721; sale_order.py:1114.|

Ninguna de K40–K44 es garantía demostrada. Q15, Q-S01 y Q-S02 siguen abiertas.

## INV-01.01.06.05.05.03 · Validación experimental de búsqueda y equivalencia · 12 de diciembre de 2026

[Informe](INV-01.01.06.05.05.03/Informe.md) · [Protocolo (depurado)](INV-01.01.06.05.05.03/Protocolo_depurado.md) · [Matriz](INV-01.01.06.05.05.03/Matriz.md) · [Inventario](INV-01.01.06.05.05.03/Inventario.md)

**Contraste de K35–K44.** K35 (H12), K38/K42 (H6), K40 (H1), K43 (H11) y K44 (H7, H8, H15) quedan contrastados experimentalmente en esta instalación y pasan a respaldar K45–K52. K36 se contrasta en parte (H1, H11, C15). K37 no se contrasta como afirmación general: los resultados la acotan (K45, K49). K41 es una cita del código y no se contrasta. K39 se contrasta solo en el aspecto de la caché.

|ID|Nivel|Afirmación delimitada a Odoo 20.0+e-20261202, 176 módulos, datos sintéticos|Evidencia|
|---|---|---|---|
|K45|4 · Validado localmente|En `is_expired`, `search`, `filtered_domain` y la lectura individual coincidieron con un oráculo independiente en C01–C14, composiciones con `!`, `&`, `|`, tres zonas y tres usuarios, con caché fría y un instante fijo. Coincidir en un universo de 64 pedidos y un instante no es equivalencia general.|H2–H5, H9, H10; 66 + 30 + 24 + 24 + 24 pruebas.|
|K46|4 · Validado localmente|El método de búsqueda de `is_expired` solo recibió `in`/`not in` con `[True]`. Los operadores no booleanos fallan en la normalización de tipo antes del método, tanto en `search` como en `filtered_domain`.|H1; C15.|
|K47|4 · Validado localmente|`filtered_domain` y la lectura individual no invocaron `Field.search` (0 llamadas en 123 pruebas `det`); evalúan el valor del campo.|H6.|
|K48|4 · Validado localmente|La caché caliente de `is_expired` quedó obsoleta al avanzar un día, al modificar `validity_date` y al cambiar `tz` por contexto. `search` acertó y la invalidación del campo lo corrigió. `filtered_domain` con caché caliente heredó el error.|H7, H8, H15; TA1–TA3 (6/6 cada paso).|
|K49|4 · Validado localmente|`is_unfulfilled` se resuelve en `search` por la ruta de compatibilidad (primera llamada `in`/`not in` → `NotImplemented`, después `=`/`!=`). Su lectura es el valor por defecto, de modo que lectura y `filtered_domain` no equivalen a `search` ni al oráculo. `search(False)` no es el complemento de `search(True)`.|H11; UF1–UF5.|
|K50|4 · Validado localmente|`prepayment_amount` no admite búsqueda («no SQL representation»), pero `filtered_domain` y la lectura dieron el conjunto correcto para `>`, `>=`, `<`, `=` y `!=` frente a 500, incluidos los límites exactos.|H12; PP1–PP5.|
|K51|4 · Validado localmente|Una sesión independiente no ve lo no confirmado; la propia sí lo ve al buscar. La instrumentación no cambió ids ni errores (141/141 pares); sí pudo diferir un recuento SQL.|H16, H14, H13.|
|K52|3 · Observado, mecanismo sin determinar|**Hallazgo bajo revisión confidencial (Q-S15):** una discrepancia de aislamiento entre rutas de acceso a registros observada en el laboratorio. No se confirma defecto ni vulnerabilidad ni se asigna gravedad. Detalle, evidencia y protocolo en un directorio de acceso restringido, fuera de los documentos destinados a publicación.|E-H17 (restringida).|

Ninguna de K45–K52 se generaliza a otras versiones, módulos, usuarios o transacciones concurrentes. Q15 sigue abierta.

## INV-01.01.06.05.05.04 · Revisión de EXP-5502 y evaluación confidencial de Q-S15 · 12 de diciembre de 2026

[Cierre](INV-01.01.06.05.05.04/Cierre.md) · [Revisión independiente](INV-01.01.06.05.05.04/Revision_general.md)

No se añaden afirmaciones K nuevas: la fase es de revisión y no de experimentación. La revisión independiente acota K45–K52 (ver [Revision_general.md](INV-01.01.06.05.05.04/Revision_general.md)): K45 es coherencia entre rutas frente a un oráculo transcrito del código, no corrección empresarial; H9 solo discrimina con +14 h. EXP-5502 se considera una validación sobre condiciones previamente exploradas (piloto visto antes de congelar), no una evaluación ciega.

## INV-01.01.06.06.01 · Campos `related` (estático) · 12 de diciembre de 2026

[Informe](INV-01.01.06.06.01/Informe.md) · [Inventario](INV-01.01.06.06.01/Inventario.md) · [Preguntas](INV-01.01.06.06.01/Preguntas.md)

|ID|Nivel|Afirmación (Odoo 20.0+e-20261202; solo lectura del código)|Evidencia|
|---|---|---|---|
|K53|2 · Reconstrucción estática|Un `related` es un campo del mismo tipo que su destino al que `setup_related` sintetiza `compute=_compute_related` y, según condiciones, `inverse`, `search` y `compute_sql`. Solo se compara el tipo del último eslabón.|fields.py:642-729|
|K54|2 · Reconstrucción estática|Por defecto `store=False`, `readonly=True`, `copy=False`, `compute_sudo=True` (`related_sudo`). Declarar `compute` y `related` a la vez descarta el `compute` con aviso.|fields.py:476-493, models.py:523|
|K55|2 · Reconstrucción estática|`inverse` solo si `inherited` o ni el campo ni el destino son `readonly`; `search` y `compute_sql` solo si no hay `store` y la cadena es buscable / representable en SQL y sin `_access_domain_heavy`.|fields.py:674-692|
|K56|2 · Reconstrucción estática|Atributos copiados del destino si no se declaran: `string`, `help`, `groups`, `aggregator`; comodelo, contexto y dominio en many2one; precisión en numéricos.|fields.py:700-708, 883-886; fields_relational.py:104-120; fields_numeric.py:150|
|K57|2 · Reconstrucción estática|Lectura recorre un campo cada vez para todos los registros (`[:1]` en x2many); búsqueda reescribe como `any`/`any!` anidados, con «o nulo» en many2one no obligatorio; la escritura modifica el modelo remoto si registro y destino son ambos reales o ambos nuevos.|fields.py:731-851|
|K58|2 · Reconstrucción estática|Dependencias: `[related]` y contextos de los eslabones, salvo `depends` explícito. El cierre transitivo de disparadores y `modified` determinan qué recalcular; un eslabón no buscable emite aviso. Al cambiar la definición de un campo, `field_setup_dependents` reconfigura sus `related`.|fields.py:605-618, 964-972; registry.py:556-764; models.py:6276-6410|
|K59|1 · Deducido de un caso|`sale.order.show_sol_numbers` (related `company_id.show_sol_numbers`) debería tener `search` y probablemente `compute_sql`, sin `inverse`, `compute_sudo=True`. Sin contrastar; `_access_domain_heavy` de `res.company` no leído.|sale_order.py:379; res_company.py:77|

Nada de K53–K59 se ha ejecutado ni contrastado. Hipótesis para el experimento posterior: Q16–Q22.

## INV-01.01.06.06.02 · Resolución, ejecución y propagación de `related` (estático) · 12 de diciembre de 2026

[Informe](INV-01.01.06.06.02/Informe.md) · [Diagrama](INV-01.01.06.06.02/Diagrama.md) · [Matriz](INV-01.01.06.06.02/Matriz.md) · [Protocolo propuesto](INV-01.01.06.06.02/Protocolo_propuesto.md) · [Inventario](INV-01.01.06.06.02/Inventario.md)

|ID|Nivel|Afirmación (código de Odoo 20.0+e-20261202; nada ejecutado)|Evidencia|
|---|---|---|---|
|K60|2 · Reconstrucción estática|`resolve_depends` expande cada prefijo de la ruta como dependencia: cambiar un eslabón o el destino dispara el recálculo. Un `depends` explícito sustituye al generado.|fields.py:927-990, 600-618|
|K61|2 · Reconstrucción estática|`modified` recorre los disparadores con `sudo` y `active_test=False`; los no almacenados se invalidan (solo si tienen datos en caché) y los almacenados se marcan para recalcular.|models.py:6276-6380|
|K62|2 · Reconstrucción estática|El acceso al campo de proyección se comprueba con el usuario sobre `groups` (copiados del destino si no se declaran), pero el cálculo (`compute_sudo`), la búsqueda (`any!`), el SQL y los disparadores usan privilegios elevados; el `inverse` escribe con el usuario.|fields.py:1823, 482, 782-785, 846; models.py:2703-2735, 3959-3967, 6380|
|K63|2 · Reconstrucción estática|Almacenado: copia con `precompute` en creación y recálculo diferido; no almacenado: proyección con caché de transacción. Divergencia posible: caché sin invalidar, recálculo pendiente, escritura sin pasar por el ORM (H).|models.py:4264-4330; fields.py:1835-1836|
|K64|2 · Reconstrucción estática|Relación vacía → valor nulo del tipo (recordset vacío en many2one). x2many en la cadena fuerzan `sudo` en `_compute_related`.|fields.py:1831-1833; fields_relational.py:620-623|

Hipótesis HR1–HR6 y protocolo E-REL-1 propuestos y no ejecutados.

## INV-01.01.06.06.03 · E-REL-1 · `related` contrastado · 12 de diciembre de 2026

|ID|Nivel|Afirmación|Evidencia|
|---|---|---|---|
|K65|4 · Experimento|En `show_sol_numbers` (no almacenado) la búsqueda y la lectura (fría y caliente) coinciden con el oráculo SQL en 9 condiciones, incluido un destino NULL (se comporta como falso). Dos casos, 3 repeticiones.|[Informe](INV-01.01.06.06.03/Informe.md) H1, H9|
|K66|4 · Experimento|Cambiar el destino o la relación intermedia se refleja en la lectura caliente sin recálculo pendiente (se invalida la caché de los pedidos afectados); un cambio en el antiguo destino no afecta; el commit hace visible el cambio a una sesión independiente y el rollback lo revierte.|H3, H11|
|K67|4 · Experimento|En `salesman_id` (almacenado) escribir el origen deja el recálculo pendiente (2 líneas), se resuelve en la lectura y la columna se actualiza en el flush; mover una línea sigue al pedido actual.|H4|
|K68|4 · Experimento|`precompute` + solo lectura: en la creación el valor aportado se descarta; una escritura SQL fuera del ORM deja la copia almacenada obsoleta (también tras invalidar la caché) y la búsqueda sigue a la columna.|H7, H8|
|K69|4 · Experimento|Metadatos efectivos: `show_sol_numbers` tiene `search` y `compute_sql` y no `inverse`; `salesman_id` no tiene `search`, `compute_sql` ni `inverse`; `fields_get` no expone `compute`, `inverse`, `compute_sudo`, `precompute`.|H2|

Límites: dos campos, datos sintéticos, pseudo-réplicas, oráculo con semántica declarada. H5 (acceso) es solo caracterización; Q20, Q21 no evaluadas.

## INV-01.01.06.07.01 · Naturaleza e identidad de los campos relacionales · 12 de diciembre de 2026

[Informe](INV-01.01.06.07.01/Informe.md) · [Jerarquía](INV-01.01.06.07.01/Jerarquia.md) · [Diagrama](INV-01.01.06.07.01/Diagrama.md) · [Tabla](INV-01.01.06.07.01/Tabla.md) · [Inventario](INV-01.01.06.07.01/Inventario.md) · [Preguntas](INV-01.01.06.07.01/Preguntas.md)

|ID|Nivel|Afirmación|Evidencia|
|---|---|---|---|
|K70|2 · Reconstrucción estática|Una relación no es un objeto propio: es un `Field` con `relational=True` (`_Relational`: Many2one, One2many, Many2many); el par se reconstruye en `registry.field_inverses`.|fields_relational.py:32-36; registry.py:603-609|
|K71|2 · Reconstrucción estática|Almacenamiento: Many2one = columna `int4` + FK con `ondelete`; One2many = sin columna propia (se resuelve por el inverso); Many2many = tabla `relation(column1, column2)` con nombre canónico alfabético.|:240, :303-318, :1286-1343|
|K72|2 · Reconstrucción estática|`Reference` y `Many2oneReference` no son `_Relational` (pseudorrelacionales, sin FK); solo un One2many puede enlazar con `Many2oneReference` mediante dominio adicional.|fields_reference.py:13, 58; fields_relational.py:946-980|
|K73|2 · Reconstrucción estática|Ausencia de destino: caché `None` (Many2one) o tupla vacía (x2many); `required` con `ondelete='set null'` está prohibido; `ondelete` por defecto `restrict` si requerido, si no `set null`.|:262-291, :326-349, :351-355|
|K74|2 · Reconstrucción estática|La inversión de campos es de mantenimiento de caché/invalidación, no una restricción semántica; un One2many registra `(self, inverso)` solo si el inverso es M2O/M2OReference.|:946-959, :1365-1370|

Solo observaciones y deducciones etiquetadas en el [Informe](INV-01.01.06.07.01/Informe.md); sin experimento.

## INV-01.01.06.07.02 · Many2one · 12 de diciembre de 2026

[Informe](INV-01.01.06.07.02/Informe.md) · [Matriz](INV-01.01.06.07.02/Matriz.md) · [Diagrama](INV-01.01.06.07.02/Diagrama.md) · [Inventario](INV-01.01.06.07.02/Inventario.md) · [Preguntas](INV-01.01.06.07.02/Preguntas.md)

|ID|Nivel|Afirmación|Evidencia|
|---|---|---|---|
|K75|2 · Reconstrucción estática|`ondelete` por defecto: `restrict` si requerido, si no `set null` (transitorio→no transitorio: `cascade`/`set null`); `set null`+`required` es error; la FK la crea `check_foreign_keys` salvo vistas, comodelo `_auto=False`, `ir_actions` y `company_dependent`.|fields_relational.py:262-318; registry.py:1015-1052|
|K76|2 · Reconstrucción estática|El `NOT NULL` real se lee de PostgreSQL (`not_null_fields`) y condiciona el SQL (`IS NULL OR`, `JOIN`/`LEFT JOIN`); `required` declarado no basta.|registry.py:880-906; fields_relational.py:491, 556-574|
|K77|2 · Reconstrucción estática|Vacío = `None` en caché, `NULL` en columna, recordset vacío al leer, `False` al escribir/leer; el nombre visible se evalúa en sudo.|:323-389|
|K78|2 · Reconstrucción estática|La escritura actualiza en caché los One2many inversos del antiguo y del nuevo destino; en el nuevo, solo los registros que cumplen el dominio del One2many.|:397-461|
|K79|2 · Reconstrucción estática|El borrado es un `DELETE` SQL; la cascada/`set null`/`restrict` de las FK las aplica PostgreSQL y el ORM invalida toda la caché; para `company_dependent` el ORM las emula con `jsonpath`.|models.py:3658-3792|

Deducciones y pendientes separados en el [Informe](INV-01.01.06.07.02/Informe.md); sin experimento.

## INV-01.01.06.07.03 · One2many · 12 de diciembre de 2026

[Informe](INV-01.01.06.07.03/Informe.md) · [Diagrama](INV-01.01.06.07.03/Diagrama.md) · [Matriz](INV-01.01.06.07.03/Matriz.md) · [Correcciones](INV-01.01.06.07.03/Correcciones.md) · [Inventario](INV-01.01.06.07.03/Inventario.md) · [Preguntas](INV-01.01.06.07.03/Preguntas.md)

|ID|Nivel|Afirmación|Evidencia|
|---|---|---|---|
|K80|2 · Reconstrucción estática|One2many no tiene almacenamiento propio: si el inverso es columna almacenada, las conexiones son las filas del comodelo con `inverse = id`; un One2many calculado no almacenado no tiene persistido; uno calculado con `store=True` escribe vía su inverso. (Precisa K71.)|fields_relational.py:1001-1028, 1051-1185|
|K81|2 · Reconstrucción estática|Para el caso ordinario (One2many persistido por Many2one almacenado, registros reales, sin pendientes): persistido (FK) ⊇ devuelto por el campo (persistido ∧ dominio, con inactivos, leído en sudo) ⊇ visible (acceso de lectura y `active`). Deducción; no se generaliza a calculados, nuevos ni pendientes.|:692-725, :1001-1028|
|K82|2 · Reconstrucción estática|El inverso solo se valida por existencia en la clase; el tipo (Many2one/Many2oneReference) condiciona `setup_inverses` y el agrupado de `read`.|:935-957, :1021-1024|
|K83|2 · Reconstrucción estática|En la rama almacenada-real de `One2many.write_batch`, el dominio se comprueba al crear y vincular (y en SET/CLEAR sin borrado completo); no se comprueba en SET/CLEAR con borrado completo, UPDATE, DELETE ni UNLINK. Acotado al código leído.|:1073-1085|
|K84|2 · Reconstrucción estática|`unlink(lines)` de One2many (usado por UNLINK y SET/CLEAR) borra si el Many2one inverso es `cascade`, si no lo vacía; DELETE borra siempre; las ramas nuevo/no almacenado solo tocan caché.|:1059-1063|
|K85|2 · Reconstrucción estática|`concat` elimina el par Many2one + One2many inverso al componer rutas del árbol de disparadores; el motivo no está documentado y no se infiere ausencia de propagación.|registry.py:714-722|

Reconciliación de 06.07.01/02 en [Correcciones](INV-01.01.06.07.03/Correcciones.md); solo lectura de código.

## INV-01.01.06.07.04 · Many2many · 12 de diciembre de 2026

[Informe](INV-01.01.06.07.04/Informe.md) · [Diagrama](INV-01.01.06.07.04/Diagrama.md) · [Matriz](INV-01.01.06.07.04/Matriz.md) · [Inventario](INV-01.01.06.07.04/Inventario.md) · [Preguntas](INV-01.01.06.07.04/Preguntas.md) · [Requisitos candidatos](INV-01.01.06.07.04/Requisitos_candidatos.md) · [Verificación de referencias](INV-01.01.06.07.04/Verificacion_referencias.md)

|ID|Nivel|Afirmación|Evidencia|
|---|---|---|---|
|K86|2 · Reconstrucción estática|Un Many2many almacenado se identifica por la terna `(relation, column1, column2)` registrada en `many2many_relations`; si faltan, se generan (tabla `<t1>_<t2>_rel` en orden alfabético; `<tabla>_id`); uno no almacenado no tiene tabla.|fields_relational.py:1310-1363|
|K87|2 · Reconstrucción estática|Dos campos pueden compartir la terna (hermanos) solo con mismo modelo/comodelo y esquema explícito en ambos, o con un modelo `_auto=False`; en otro caso `TypeError`. Las ternas cruzadas definen inversos.|fields_relational.py:1345-1371|
|K88|2 · Reconstrucción estática|La tabla se crea con `PRIMARY KEY(id1,id2)` e índice `(id2,id1)`; las FK (`column1` cascade; `column2` con el `ondelete` del campo, `cascade` o `restrict`) se registran solo si cada tabla es ordinaria.|fields_relational.py:1373-1429|
|K89|2 · Reconstrucción estática|Lectura: unión con la tabla relacional y el comodelo con dominio, `sudo`, `active_test=False` y orden del comodelo; después se filtra acceso y archivado. Para el caso ordinario P ⊇ D ⊇ V (deducción).|fields_relational.py:1431-1458, 692-725|
|K90|2 · Reconstrucción estática|Escritura: calcula el estado previo (en sudo si almacenado), conserva conexiones con destinos ilegibles y no compara archivados, comprueba acceso y dominio de lo añadido, inserta/borra pares y actualiza caché de hermanos e inversos y `modified`.|fields_relational.py:1460-1707|
|K91|2 · Reconstrucción estática|La tabla `sale_order_line_invoice_rel` se declara en dos campos de `sale` (`invoice_lines`, `sale_line_ids`) y se consulta por SQL directo en `sale`, `sale_subscription` y `sale_renting_intrastat`: dependencia física sin pasar por el campo.|sale_order_line.py:330-337; account_move_line.py:12-20; sale_order.py:842|

Observaciones por lectura de código; deducciones, hipótesis y pendientes separados en el [Informe](INV-01.01.06.07.04/Informe.md).

## INV-01.01.06.07.05 · Comandos relacionales · 12 de diciembre de 2026

[Informe](INV-01.01.06.07.05/Informe.md) · [Matriz de comandos](INV-01.01.06.07.05/Matriz_comandos.md) · [Matriz de condiciones](INV-01.01.06.07.05/Matriz_condiciones.md) · [Diagramas](INV-01.01.06.07.05/Diagramas.md) · [Inventario](INV-01.01.06.07.05/Inventario.md) · [Preguntas](INV-01.01.06.07.05/Preguntas.md) · [Requisitos candidatos](INV-01.01.06.07.05/Requisitos_candidatos.md) · [Verificación de referencias](INV-01.01.06.07.05/Verificacion_referencias.md)

|ID|Nivel|Afirmación|Evidencia|
|---|---|---|---|
|K92|2 · Reconstrucción estática|`Command` es un `IntEnum` (0–6) con constructores que devuelven tuplas de tres elementos sin validar; el formato real se normaliza en `_parse_write_commands` (tupla→SET, recordset→SET, falso→CLEAR).|commands:11, 35-126; fields_relational.py:810-832|
|K93|2 · Reconstrucción estática|En One2many real los comandos no se ejecutan en el orden listado: UPDATE y UNLINK sin cascada son inmediatos; DELETE, UNLINK con cascada, CREATE y LINK se acumulan y `flush` los ejecuta borrar→crear→vincular.|fields_relational.py:1059-1086, 1088-1119|
|K94|2 · Reconstrucción estática|En One2many real, LINK y SET asignan solo al último registro de origen; CREATE crea una línea por origen; CLEAR y SET solo borran/sueltan si no hubo CREATE/LINK previo (`allow_full_delete`) y únicamente líneas que cumplen el dominio.|fields_relational.py:1056, 1090-1119|
|K95|2 · Reconstrucción estática|En Many2many real todos los orígenes comparten LINK y SET, CREATE crea un único registro y los destinos ilegibles se conservan; DELETE llama a `unlink` del comodelo y las filas caen por la FK.|fields_relational.py:1497-1587|
|K96|2 · Reconstrucción estática|UPDATE escribe en el registro del comodelo sin comprobar que esté vinculado al origen (One2many y Many2many).|fields_relational.py:1093-1095, 1543-1547|
|K97|2 · Reconstrucción estática|Corrección C15: models:1385-1399 pertenece a `default_get`; no es una comprobación de permisos de `write`. Retirado de 06.07.03.|models:1317, models:1385-1399|

Observaciones por lectura de código; resultados de secuencias y excepciones son deducciones del flujo de control, pendientes de 06.07.07.

## INV-01.01.06.07.06 · Integridad, eliminación y propagación · 12 de diciembre de 2026

[Informe](INV-01.01.06.07.06/Informe.md) · [Matriz de integridad](INV-01.01.06.07.06/Matriz_integridad.md) · [Matriz de efectos](INV-01.01.06.07.06/Matriz_efectos.md) · [Diagramas](INV-01.01.06.07.06/Diagramas.md) · [Inventario](INV-01.01.06.07.06/Inventario.md) · [Preguntas](INV-01.01.06.07.06/Preguntas.md) · [Requisitos candidatos](INV-01.01.06.07.06/Requisitos_candidatos.md) · [Protocolo propuesto](INV-01.01.06.07.06/Protocolo_propuesto.md) · [Verificación de referencias](INV-01.01.06.07.06/Verificacion_referencias.md)

|ID|Nivel|Afirmación|Evidencia|
|---|---|---|---|
|K98|2 · Reconstrucción estática|El `ondelete` por defecto de un Many2one es `restrict` si es obligatorio y `set null` si no (transitorio: `cascade`/`set null`); `set null` en obligatorio lanza `ValueError`. La FK esperada se registra con ese valor.|fields_relational.py:269-285, 299-317|
|K99|2 · Reconstrucción estática|`check_foreign_keys` crea la FK si falta y la sustituye si difiere el destino o la acción, al final de la inicialización de modelos; la acción física depende de la instalación y no se ha consultado.|reg:1042-1051, 867-868|
|K100|2 · Reconstrucción estática|`unlink` ejecuta `@api.ondelete` solo sobre `self`, hace `DELETE` SQL, marca dependientes con `modified(before=True)` e invalida toda la caché; las cascadas y `set null` por FK las ejecuta PostgreSQL sin código Python sobre los afectados (deducción).|models:3658-3803|
|K101|2 · Reconstrucción estática|Los Many2one `company_dependent` aplican `restrict`/`set null` mediante SQL en `unlink` y bloquean el borrado de valores por defecto de `ir.default`.|models:3729-3784|
|K102|2 · Reconstrucción estática|`@constrains` y `_check_company` validan el estado resultante solo de los campos escritos, tras `write`/`create`; `_check_company` solo si `_check_company_auto`; no se localizó en `unlink` ni en `write_batch`.|models:1299-1314, 3989-3990, 4232-4233|
|K103|2 · Reconstrucción estática|`modified` y `_modified_triggers` propagan por el primer inverso sin dominio o por búsqueda por columna, con sudo y `active_test=False`; en creación omiten Many2one y Many2many almacenado sin inversos; los no almacenados se invalidan.|models:6276-6358, 6380-6444|

Observaciones por lectura de código; recorridos de cascada y recálculo son deducciones pendientes de 06.07.07. Aclaración sobre K97: la fila corrige 06.07.03 (C15).

## INV-01.01.06.07.07 · Validación experimental integrada · 12 de diciembre de 2026

[Informe](INV-01.01.06.07.07/Informe.md) · [Protocolo congelado](INV-01.01.06.07.07/Protocolo.md) · [Matriz de hipótesis](INV-01.01.06.07.07/Matriz.md) · [Operaciones y efectos](INV-01.01.06.07.07/Matriz_operaciones.md) · [ORM–PostgreSQL](INV-01.01.06.07.07/Comparacion_ORM_PG.md) · [Cobertura de preguntas](INV-01.01.06.07.07/Cobertura_preguntas.md) · [Inventario](INV-01.01.06.07.07/Inventario.md) · [Preguntas](INV-01.01.06.07.07/Preguntas.md) · [Requisitos candidatos](INV-01.01.06.07.07/Requisitos_candidatos.md)

|ID|Nivel|Afirmación|Evidencia|
|---|---|---|---|
|K104|4 · Experimento|En esta instalación, 2 286 de 2 294 Many2one almacenados con tabla propia tienen FK con la acción esperada, ninguno diverge y ninguno `required` carece de `NOT NULL`; 8 (`action_id`) no tienen FK.|H01a, H01b (A1)|
|K105|4 · Experimento|La PK de una tabla Many2many sigue la orientación del campo que la creó y el índice adicional es el inverso; los campos inversos comparten tabla con columnas cruzadas.|H01c, H01d (A1)|
|K106|4 · Experimento|Con varios orígenes: One2many `CREATE` crea un hijo por origen, `LINK` solo al último y `SET` desvincula los hijos de todos y asigna al último; Many2many `CREATE` crea un único registro y `LINK`/`SET`/`UNLINK`/`CLEAR` afectan a todos. Casos de `res.partner` y categorías.|H08, H09|
|K107|4 · Experimento|En One2many el orden efectivo difiere del solicitado: `[LINK x, UNLINK x]` deja `x` vinculado sin cascada y falla con `MissingError` con cascada; `CLEAR`/`SET` dependen de `CREATE`/`LINK` previos. Casos de contactos y líneas de pedido.|H05, H06|
|K108|4 · Experimento|La colección devuelta omite registros archivados (o fuera de dominio) que siguen persistidos; vincular un archivado falla en One2many y persiste en Many2many.|H02, H03|
|K109|4 · Experimento|La cascada física por FK elimina hijos y pares relacionales sin `unlink` ni `@api.ondelete` de los hijos; `set null` no escribe los hijos; `restrict` produce `ForeignKeyViolation`. Limitado a los mecanismos y modelos observados.|H12, H13, H14|
|K110|4 · Experimento|En `unlink` de una línea el orden fue `@api.ondelete`, `modified(before=True)`, `DELETE`, `invalidate_all`; tras `set null` el dependiente almacenado se recalculó.|H15, H16|
|K111|4 · Experimento|`@constrains` se evalúa cuando la fila ya está actualizada (H17a refutada), solo para los campos escritos y es puntual (un `UPDATE` SQL posterior persiste un ciclo); `_check_company` actúa tras escribir y, si la excepción se captura, el valor inválido se confirma.|H17a, H17b, H18|
|K112|4 · Experimento|Aislamiento transaccional: ninguna escritura es visible desde otra conexión antes del commit; el rollback devuelve el estado inicial; los testigos no cambian.|H19|

Nivel 4 = experimento en laboratorio aislado, pseudorréplicas, datos sintéticos, superusuario; no generaliza más allá de los casos probados.

## INV-01.01.06.07.08 · Síntesis formal de campos y relaciones · 12 de diciembre de 2026

[Informe](INV-01.01.06.07.08/Informe.md) · [Modelo de campo](INV-01.01.06.07.08/Modelo_campo.md) · [Modelo de relación](INV-01.01.06.07.08/Modelo_relacion.md) · [Catálogo operacional](INV-01.01.06.07.08/Catalogo_operacional.md) · [Catálogo de propiedades](INV-01.01.06.07.08/Catalogo_propiedades.md) · [Matriz de evidencias](INV-01.01.06.07.08/Matriz_evidencias.md) · [Matriz de requisitos](INV-01.01.06.07.08/Matriz_requisitos.md) · [Contradicciones y límites](INV-01.01.06.07.08/Contradicciones_limitaciones.md) · [Cobertura fase 06](INV-01.01.06.07.08/Cobertura_fase06.md) · [Propuesta fase 07](INV-01.01.06.07.08/Propuesta_fase07.md)

|ID|Nivel|Afirmación|Evidencia|
|---|---|---|---|
|K113|2 · Síntesis documental|Auditoría de K01–K112: 7 contradicciones, refinamientos o correcciones (C-1…C-7) y 6 grupos de duplicados conceptuales resueltos con ficha canónica; ningún K borrado ni reasignado.|[Contradicciones](INV-01.01.06.07.08/Contradicciones_limitaciones.md)|
|K114|2 · Síntesis documental|La serie 06.07.07 no fue una evaluación ciega: predicciones fijadas desde el código evaluado y cuatro pilotos previos con resultados cercanos; 21/22 mide respaldo de las hipótesis del protocolo, no corrección de Odoo.|[Contradicciones](INV-01.01.06.07.08/Contradicciones_limitaciones.md) §3|
|K115|4 · Experimento local|Capturar una excepción empresarial no garantiza reversión efectiva: con `_check_company` capturada y commit posterior, el valor inválido persistió (un caso; no se probó web/RPC ni savepoints).|K111, 07.07·H18|

Esta fase no añade evidencia experimental: K113 y K114 son registros de síntesis; K115 repite el resultado local de K111 con su alcance.

## INV-01.01.07.01 · Topología global de una instalación · 12 de diciembre de 2026

[Informe](INV-01.01.07.01/Informe.md) · [Protocolo](INV-01.01.07.01/Protocolo.md) · [Resultados](INV-01.01.07.01/Resultados.json) · [Post hoc](INV-01.01.07.01/Posthoc.json) · [Inventario](INV-01.01.07.01/Inventario.md) · [Preguntas](INV-01.01.07.01/Preguntas.md) · [Requisitos candidatos](INV-01.01.07.01/Requisitos_candidatos.md)

|ID|Nivel|Afirmación|Evidencia|
|---|---|---|---|
|K116|4 · Experimento (extracción)|En esta instalación el grafo de 514 modelos concretos (2 658 pares) es casi conexo (componente de 511) y tiene una componente fuertemente conexa de 275 modelos; `res.users` recibe aristas de 505 modelos. Grafo de posibilidades declaradas, no de datos.|[Resultados](INV-01.01.07.01/Resultados.json)|
|K117|4 · Experimento (extracción)|Cascada física: 308 aristas `cascade`, 226 `restrict`, 1 751 `set null`; cierres de cascada pequeños (≤ 44; `res.partner` 19, `res.users` 19); único ciclo entre modelos distintos `mail.activity`↔`studio.approval.request`.|[Resultados](INV-01.01.07.01/Resultados.json)|
|K118|4 · Experimento (extracción)|Registro, metadatos persistidos y PostgreSQL coinciden en 4 198 campos relacionales sin divergencias; `ir_model_fields` persiste además 242 campos delegados; `ir_model_inherit` guarda `_inherit` (544 filas) y `_inherits` (12).|P2, Posthoc|
|K119|4 · Experimento (extracción)|**Corrección de 06.07.07:** `ir_attachment_spreadsheet_mixin_rel` no carecía de PK sino de tabla: es el Many2many almacenado de un modelo abstracto (`spreadsheet.mixin`). Dos modelos (`ir.actions.actions`, `ir.actions.act_window_close`) comparten la tabla `ir_actions`.|Posthoc|
|K120|4 · Experimento (extracción)|Atribución por módulo: 3 957/3 957 campos relacionales con módulo declarante coherente con el propietario del destino; 23 % declarados por un módulo distinto; la atribución usa `_modules` del registro (no hay columna `modules` almacenada).|P6|

Las predicciones P3, P4, P5 y P7 quedaron refutadas por definiciones mal especificadas (explicadas post hoc, no congeladas).

## INV-01.01.08.01 · Correspondencia lógico–física (Odoo ↔ PostgreSQL) · 13 de diciembre de 2026

[Informe](INV-01.01.08.01/Informe.md) · [Modelo lógico–físico](INV-01.01.08.01/Modelo_logico_fisico.md) · [Matriz de correspondencias](INV-01.01.08.01/Matriz_correspondencias.md) · [Catálogo de excepciones](INV-01.01.08.01/Catalogo_excepciones.md) · [Inventario de fuentes](INV-01.01.08.01/Inventario_fuentes.md) · [Protocolo de extracción propuesto](INV-01.01.08.01/Protocolo_extraccion_propuesto.md) · [Preguntas](INV-01.01.08.01/Preguntas.md) · [Requisitos candidatos](INV-01.01.08.01/Requisitos_candidatos.md)

|ID|Nivel|Afirmación|Evidencia|
|---|---|---|---|
|K121|2 · Reconstrucción estática|`_auto_init` crea la tabla solo si `_auto` (`id SERIAL`, `PRIMARY KEY(id)`); los modelos abstractos no tienen tabla; cada campo almacenado con `column_type` crea o convierte su columna; `required` se aplica como `NOT NULL` de forma diferida.|`orm_models.py:2506-2560`, `tools_sql.py:267-290`, `orm_fields.py:1234-1297`|
|K122|2 · Reconstrucción estática|El tipo físico sale de una tabla fija por clase de campo y pasa a `jsonb` si el campo es traducible o `company_dependent`.|`orm_fields.py:889-891`, `orm_fields_misc.py:24`|
|K123|2 · Reconstrucción estática|Un Many2one crea FK solo si ambas tablas son ordinarias, el comodelo es `_auto` y su tabla no es `ir_actions`; las FK se crean o reemplazan al final de la inicialización con identidad (tabla, columna).|`orm_fields_relational.py:293-318`, `orm_registry.py:1003-1050`|
|K124|2 · Reconstrucción estática|Un Many2many crea tabla con PK `(col1,col2)`, índice `(col2,col1)` y dos FK (col1 `cascade`); un Many2many de un abstracto no crea tabla.|`orm_fields_relational.py:1373-1430`|
|K125|2 · Reconstrucción estática|`Constraint`/`Index` se aplican con un mecanismo que tolera el fallo (declarado ≠ existente) y guardan su definición en el comentario del objeto; los identificadores > 63 caracteres se acortan con crc32.|`orm_table_objects.py:27-241`, `orm_registry.py:790-822`, `tools_sql.py:776-790`|
|K126|2 · Reconstrucción estática|Propuesta de identidad física (esquema, objeto, definición completa; FK con columnas, destino, acciones y propiedades) y exclusión de los OID; procedimiento de reconciliación de tres fuentes con cuatro clases de resultado.|[Modelo lógico–físico](INV-01.01.08.01/Modelo_logico_fisico.md), [Protocolo propuesto](INV-01.01.08.01/Protocolo_extraccion_propuesto.md)|
|K127|3 · Contrastado con extracción existente (post hoc)|Los 8 `action_id` sin FK tienen comodelo `ir.actions.actions` (excluido por el código); de las 4 FK sin campo relacional ordinario, 2 son campos delegados almacenados con columna propia y 2 son de modelos `_auto=False` con tabla propia; ningún modelo abstracto tiene `_auto`.|[Informe](INV-01.01.08.01/Informe.md) §2, [Resultados 07.01](INV-01.01.07.01/Resultados.json)|

Fase 08, primer paso, estático: no se ejecutó extracción. K127 reinterpreta datos de 07.01 sin nueva observación.

## INV-01.01.08.02 · Extracción y reconciliación física de PostgreSQL · 13 de diciembre de 2026

[Informe](INV-01.01.08.02/Informe.md) · [Protocolo](INV-01.01.08.02/Protocolo.md) · [Matriz de predicciones](INV-01.01.08.02/Matriz_predicciones.md) · [Matriz de correspondencias](INV-01.01.08.02/Matriz_correspondencias_fisicas.md) · [Catálogo de discrepancias](INV-01.01.08.02/Catalogo_discrepancias.md) · [Cobertura](INV-01.01.08.02/Cobertura_preguntas.md) · [Cierre fase 08](INV-01.01.08.02/Cierre_fase08.md) · [Propuesta fase 09](INV-01.01.08.02/Propuesta_fase09.md) · [Preguntas](INV-01.01.08.02/Preguntas.md) · [Requisitos candidatos](INV-01.01.08.02/Requisitos_candidatos.md)

|ID|Nivel|Afirmación|Evidencia|
|---|---|---|---|
|K128|4 · Experimento (extracción)|En esta instalación, tipos físicos (7 188 columnas), `NOT NULL` (1 099 campos `required`), propiedades de 2 889 FK (una columna, sin acción de actualización, validadas, no diferibles) y 291 objetos de tabla declarados coinciden con lo esperado por el código.|[Matriz](INV-01.01.08.02/Matriz_predicciones.md) F2–F5, F7|
|K129|4 · Experimento (extracción)|Las correspondencias lógico–físicas no son uno a uno: 5 subtablas `ir.actions.*` con PK `id` sin secuencia ni valor por defecto, 3 Many2many cuya tabla es la de un modelo, 3 abstractos con vista homónima, 1 tabla compartida por 2 modelos, 1 Many2many sin tabla, 48 Many2one sin FK por regla.|F1, F6, [Catálogo](INV-01.01.08.02/Catalogo_discrepancias.md)|
|K130|4 · Experimento (extracción)|Hay objetos físicos sin correspondencia ORM: 12 tablas (7 `orm_signaling_*`, 5 `odoograph_*` de nuestro laboratorio), 10 vistas, 7 secuencias, 28 `ir_sequence_*`, y 7 columnas sin campo almacenado en la extracción del registro.|F11, X12|
|K131|4 · Experimento (extracción)|Los metadatos persistidos pueden quedar obsoletos (2 filas de `ir_model_constraint` del módulo `inv00_lab` sin objeto físico); 2 índices tienen patrón de campo y no proceden de `index=` ni de objetos de tabla (causa sin determinar).|F9, F8|
|K132|4 · Experimento (extracción)|Dos extracciones en dos laboratorios dan catálogo físico y metadatos idénticos byte a byte; el registro difiere solo en direcciones de memoria de funciones Python; los OID coinciden entre restauraciones en esta instalación.|F12, X14|
|K133|4 · Experimento (extracción)|Alcance de lectura verificado: el extractor físico usó un rol sin superusuario ni `CREATE` en `public`, en transacciones de solo lectura; la sonda de escritura falló.|`permisos` en la captura física|

Predicciones: 6 respaldadas, 5 refutadas (F1, F6, F8, F9, F12), 1 exploratoria. Un piloto previo informó parcialmente: no fue una evaluación ciega. «Declarado sin existir» no se observó (0/291).

## INV-01.01.09.01 · Naturaleza, cobertura y adquisición automática del conocimiento · 13 de diciembre de 2026

[Informe](INV-01.01.09.01/Informe.md) · [Mecanismos](INV-01.01.09.01/Inventario_mecanismos.md) · [Matriz de observabilidad](INV-01.01.09.01/Matriz_observabilidad.md) · [Cobertura por modalidad](INV-01.01.09.01/Matriz_cobertura_instalacion.md) · [Contrato](INV-01.01.09.01/Contrato_observacion.md) · [Arquitectura](INV-01.01.09.01/Arquitectura_adquisicion.md) · [Protocolo de validación](INV-01.01.09.01/Protocolo_validacion.md) · [Propuesta de cierre](INV-01.01.09.01/Propuesta_cierre_fase09.md) · [Preguntas](INV-01.01.09.01/Preguntas.md) · [Requisitos](INV-01.01.09.01/Requisitos_candidatos.md)

|ID|Nivel|Afirmación|Evidencia|
|---|---|---|---|
|K134|3 · Análisis documental|Tres observadores estructurales (registro, metadatos, catálogo PostgreSQL) son reutilizables y reproducibles en una instalación local; los observadores dinámicos y el laboratorio dependen del entorno.|[Mecanismos](INV-01.01.09.01/Inventario_mecanismos.md), [Componentes](INV-01.01.09.01/Componentes_reutilizables.md)|
|K135|3 · Análisis documental|De 35 propiedades estudiadas, 25 son observables directa o combinadamente, 4 se deducen del código, 4 exigen ejecución o experimento y 2 no son determinables o dependen del contexto (clasificación propuesta).|[Matriz](INV-01.01.09.01/Matriz_observabilidad.md)|
|K136|3 · Análisis documental|Los artefactos del laboratorio (4 módulos, 10 modelos, 63 campos, 24 FK, 11 tablas) se identifican en las capturas de 08.02 sin alterar sus resultados; las 2 filas obsoletas de F9 son de `inv00_lab`.|[Artefactos](INV-01.01.09.01/Artefactos_laboratorio.md)|
|K137|2 · Hipótesis de diseño|Contrato conceptual: toda observación conserva sujeto, propiedad, valor, fuente, método, contexto, alcance, revisión, momento, evidencia, limitaciones y comparabilidad; captura, normalización, interpretación y reconciliación se separan. No es el esquema definitivo.|[Contrato](INV-01.01.09.01/Contrato_observacion.md)|
|K138|1 · Sin evidencia propia|La cobertura de Odoo.sh, Odoo Online y las interfaces externas es **hipótesis**; solo la modalidad local con código y PostgreSQL tiene evidencia propia.|[Cobertura por modalidad](INV-01.01.09.01/Matriz_cobertura_instalacion.md)|
|K139|2 · Hipótesis de diseño|Alcance propuesto de v0.1: núcleo estructural y de solo lectura con evidencia, normalización y reconciliación de cinco clases; lo dinámico, XML y la detección de revisiones, posteriores.|[Arquitectura](INV-01.01.09.01/Arquitectura_adquisicion.md)|

Sin experimentos nuevos. Los puntos de 01–06.07 se citan de informes aceptados, sin reinspección. «K134» es el identificador citado por REQ-OBS-07 como referencia al principio de observación local (K128–K133 de 08.02 + K134).

## INV-00.04 · Auditoría de suficiencia científica, reproducibilidad y preparación · 13 de diciembre de 2026

[Informe](INV-00.04/Informe.md) · [Hallazgos](INV-00.04/Registro_hallazgos.md) · [Reproducibilidad](INV-00.04/Matriz_reproducibilidad.md) · [Verificadores](INV-00.04/Revision_verificadores.md) · [Analizador](INV-00.04/Evaluacion_analizador.md) · [Extractores](INV-00.04/Matriz_extractores.md) · [Antecedentes](INV-00.04/Reconciliacion_historica.md) · [Requisitos](INV-00.04/Catalogo_requisitos.md) · [Benchmark](INV-00.04/Benchmark_representacion.md) · [Bloqueos](INV-00.04/Matriz_bloqueos.md) · [Decisión](INV-00.04/Decision_GO_NOGO.md)

|ID|Nivel|Afirmación|Evidencia|
|---|---|---|---|
|K140|3 · Auditoría|Los hashes de los manifiestos no se reproducían desde un clon: 224 de 385 archivos publicados diferían por conversión de fin de línea; corregido localmente con `.gitattributes`, sin publicar.|[H-01](INV-00.04/Registro_hallazgos.md), [Matriz](INV-00.04/Matriz_reproducibilidad.md)|
|K141|3 · Auditoría|Los recuentos externos (385 / 266 / 221 / 45 / 164) se verifican; los 45 ausentes son pilotos listados en el manifiesto pero excluidos del repositorio.|[Conciliación](INV-00.04/Conciliacion_manifiesto.json)|
|K142|3 · Auditoría|El verificador general histórico tiene tres defectos (ACL fallida = correcta, `.jsonl` sin analizar, falso positivo de 08.01 sin fuentes); v2 los corrige sin modificar los históricos.|[Revisión](INV-00.04/Revision_verificadores.md)|
|K143|4 · Experimento (copias de capturas)|El analizador congelado de 08.02 no detecta índices homónimos con otra definición, definiciones físicas distintas con comentario intacto ni tablas homónimas en otro esquema (8 de 20 mutaciones); F7/F8 acreditan nombres y comentarios, no definiciones.|[Evaluación](INV-00.04/Evaluacion_analizador.md)|
|K144|3 · Auditoría|Cobertura implementada de los extractores: completa en 14 de 35 propiedades; la observabilidad de 09.01 (25/35) es teórica. OB13 es `ondelete` efectivo, no declarado.|[Matriz](INV-00.04/Matriz_extractores.md)|
|K145|1 · Sin evidencia propia|Los 122 requisitos históricos no se han localizado ni reconciliado.|[Antecedentes](INV-00.04/Reconciliacion_historica.md)|
|K146|3 · Auditoría|No hay credenciales ni términos sensibles en los 386 archivos de texto versionados ni en el historial git (1 revisión); la licencia y el acceso efectivo con una identidad no autorizada no están comprobados.|[v2](INV-00.04/Verificacion_local_v2.json)|

Decisión: fase 10 **GO condicionado**; implementar v0.1 **NO-GO** ([Decisión](INV-00.04/Decision_GO_NOGO.md)).

## INV-00.04.01 · Cierre de la auditoría y preparación de la fase 10 · 13 de diciembre de 2026

[Informe](INV-00.04.01/Informe.md) · [Reproducción remota](INV-00.04.01/Reproduccion_remoto.md) · [Benchmark rev.2](INV-00.04.01/Benchmark_representacion_rev2.md) · [Cambios](INV-00.04.01/Registro_cambios_benchmark.md) · [Criterios](INV-00.04.01/Criterios_evaluacion.md) · [Requisitos históricos](INV-00.04.01/Requisitos_historicos_estado.md) · [Licencia](INV-00.04.01/Revision_licencia.md) · [Bloqueos](INV-00.04.01/Matriz_bloqueos_rev2.md) · [Decisión](INV-00.04.01/Decision_GO_NOGO_rev2.md)

|ID|Nivel|Afirmación|Evidencia|
|---|---|---|---|
|K147|3 · Auditoría|Un clon remoto del commit `2934fb8` verificado con el verificador v2 da 0 FALLO y no modifica ningún archivo (un entorno: Windows).|[Reproducción](INV-00.04.01/Reproduccion_remoto.md)|
|K148|3 · Auditoría|Los resultados esperados del benchmark rev.2 se calculan de las capturas (no a mano); 15 pruebas son obligatorias para v0.1, 2 solo se miden y 7 son de extensibilidad futura.|[Benchmark](INV-00.04.01/Benchmark_representacion_rev2.md), [esperados](INV-00.04.01/Benchmark_esperados.json)|
|K149|3 · Auditoría|Los 122 requisitos históricos no están disponibles en ninguna fuente conocida (el número solo figura como comunicado); su indisponibilidad queda registrada y no bloquea la fase 10.|[Estado](INV-00.04.01/Requisitos_historicos_estado.md)|
|K150|3 · Auditoría|Tres informes contienen fragmentos verbatim del ORM de Odoo cuya edición de origen no está registrada; la licencia del proyecto queda provisionalmente como todos los derechos reservados.|[Revisión](INV-00.04.01/Revision_licencia.md)|

## INV-01.01.10.01 · Formalización del problema de representación · 13 de diciembre de 2026

[Informe](INV-01.01.10.01/Informe.md)

|ID|Nivel|Afirmación|Evidencia|
|---|---|---|---|
|K151|3 · Formalización|La correspondencia entre dominios (lógico–físico) no es función ni inyectiva, y la continuidad de identidad entre revisiones no se decide solo con la estructura: son hipótesis con evidencia.|[Modelo de identidad](INV-01.01.10.01/Modelo_identidad.md)|
|K152|3 · Formalización|La expresividad no se compara por «se puede codificar» (trivial por reificación): se exige conservación de consultas y se mide el coste de reificar.|[Relaciones y dependencias](INV-01.01.10.01/Relaciones_dependencias.md)|
|K153|3 · Formalización|Los estados epistémicos (declaración, observación, afirmación, inferencia, hipótesis, contradicción, ausencia observada, ausencia de observación, autorización) son distintos y no se representan con un nulo; una negación exige cobertura declarada.|[Modelo de conocimiento](INV-01.01.10.01/Modelo_conocimiento.md)|
|K154|3 · Formalización|Alcanzabilidad, dependencia, causalidad y efecto observado son nociones separadas; ninguna implica la siguiente sin evidencia.|[Relaciones y dependencias](INV-01.01.10.01/Relaciones_dependencias.md)|
|K155|3 · Gobernanza|Compromiso del conjunto reservado registrado (SHA-256 `9f9694…3f`; 15 problemas, 121 instancias sintéticas), no verificado por el agente.|[Registro](INV-00.04.01/Compromisos_conjunto_reservado.sha256)|

## INV-01.01.10.02 · Axiomatización y análisis comparativo · 13 de diciembre de 2026

[Informe](INV-01.01.10.02/Informe.md) · [Bibliografía](INV-01.01.10.02/Revision_bibliografica.md) · [Correcciones](INV-01.01.10.02/Correcciones_formalizacion.md) · [Axiomatización](INV-01.01.10.02/Axiomatizacion_minima.md) · [Propiedades](INV-01.01.10.02/Propiedades_contraejemplos.md) · [Expresividad](INV-01.01.10.02/Matriz_expresividad.md) · [Complejidad](INV-01.01.10.02/Analisis_complejidad.md) · [Arquitecturas](INV-01.01.10.02/Arquitecturas_candidatas.md) · [Protocolo 10.03](INV-01.01.10.02/Protocolo_prototipado_10_03.md)

|ID|Nivel|Afirmación|Evidencia|
|---|---|---|---|
|K156|3 · Formalización|Las observaciones forman un semirretículo (unión asociativa, conmutativa, idempotente) y el respaldo a favor/en contra es homomorfo a la unión de Belnap; comprobado exhaustivamente en un universo finito de 3 observaciones y por prueba directa.|[Propiedades](INV-01.01.10.02/Propiedades_contraejemplos.md), [JSON](INV-01.01.10.02/Verificacion_propiedades.json)|
|K157|3 · Formalización|La derivación con ausencia observada (negación por fallo con cobertura) es no monótona y no homomorfa a la unión: acumulación, derivación y reconciliación son capas distintas.|T-NAF (contraejemplo ejecutado)|
|K158|3 · Formalización|La contradicción (valor B de Belnap) no implica cualquier proposición (contraejemplo p=B,q=F); el silogismo disyuntivo y el condicional material no son reglas admisibles con B.|T-PARA, T-DS, T-MP|
|K159|3 · Formalización|Igualdad estructural no implica identidad, y la continuidad entre revisiones no se determina por contenido (dos biyecciones consistentes); la continuidad es hipótesis registrada.|T-ID1, T-ID2|
|K160|3 · Formalización|Las proyecciones binarias de una relación ternaria pueden coincidir para relaciones distintas (se pierde información); la reificación con nodo de instancia y roles es inyectiva.|T-PRO, T-REI|
|K161|3 · Formalización|Los argumentos de cálculo no determinan las condiciones de disparo; una dependencia múltiple no es una conjunción.|T-DEP|
|K162|3 · Bibliografía|17 referencias verificadas por metadatos (Crossref o segunda fuente); textos completos no releídos; Buneman 2001 y los libros no verificados.|[Bibliografía](INV-01.01.10.02/Revision_bibliografica.md)|

## INV-01.01.10.03 · Prototipos comparables de representación · 13 de diciembre de 2026

[Informe](INV-01.01.10.03/Informe.md) · [Addendum 10.02](INV-01.01.10.03/Addendum_10_02.md) · [Contrato común](INV-01.01.10.03/Contrato_comun.md) · [Candidatas](INV-01.01.10.03/Especificacion_candidatas.md) · [Resultados](INV-01.01.10.03/Resultados_desarrollo.md) · [Estructuras](INV-01.01.10.03/Inventario_estructuras.md) · [Protocolo 10.04](INV-01.01.10.03/Protocolo_10_04_propuesto.md)

|ID|Nivel|Afirmación|Evidencia|
|---|---|---|---|
|K163|3 · Experimento de desarrollo|Tres prototipos en memoria (A1 relacional con anotaciones, A2 multigrafo con instancias reificadas, A4 hipergrafo) sobre una capa común de observaciones superan las 15 pruebas obligatorias de v0.1 y las 7 futuras del benchmark rev.2 con respuestas idénticas (equivalencia observada, no demostrada); piloto no ciego.|[Resultados](INV-01.01.10.03/Resultados_desarrollo.md)|
|K164|3 · Experimento de desarrollo|El inventario físico normalizado se reconstruye con hash idéntico desde las observaciones en las tres candidatas y la serialización es estable ante permutaciones e ida y vuelta.|B19, B20, B23 en [Resultados](INV-01.01.10.03/Resultados_desarrollo.json)|
|K165|3 · Experimento de desarrollo|Las diferencias de tiempo entre candidatas quedan dentro del ruido de 5 repeticiones; la memoria separa +29/+41/+57 MB sobre una base común de 222 MB (una ejecución); la reificación afecta a 359 de 60 275 aristas.|[Mediciones](INV-01.01.10.03/Mediciones_desarrollo.json)|
|K166|3 · Experimento de desarrollo|Un sobrecoste de 3–5× en dos consultas de A2/A4 fue un defecto de implementación (sin índice por tipo), no del formalismo; corregido en v2 conservando el resultado original.|Resultados §5 y §7|
|K167|3 · Experimento de desarrollo|Las 20 mutaciones de INV-00.04 se detectan en las tres candidatas porque la representación conserva las definiciones; el fallo histórico del analizador era de reconciliación (comparaba nombres).|Resultados §3|
|K168|3 · Formalización|La acumulación de observaciones (ρ homomorfa a ⊕) vale solo con criterios de admisibilidad elemento a elemento; con un criterio dependiente del conjunto («la más reciente») falla; y la reificación exige atributos dentro de la identidad.|[Addendum](INV-01.01.10.03/Addendum_10_02.md), [JSON](INV-01.01.10.03/Verificacion_addendum.json)|

## INV-01.01.10.03.01 · Revisión técnica v3 y preparación de la evaluación formal · 13 de diciembre de 2026

[Informe](INV-01.01.10.03.01/Informe.md) · [Defectos](INV-01.01.10.03.01/Registro_defectos.md) · [Especificación v3](INV-01.01.10.03.01/Especificacion_v3.md) · [Resultados](INV-01.01.10.03.01/Resultados_desarrollo_v3.md) · [Oráculo](INV-01.01.10.03.01/Defectos_del_oraculo.md) · [Protocolo 10.04 v2](INV-01.01.10.03.01/Protocolo_formal_v2_10_04.md) · [Diferencias](INV-01.01.10.03.01/Informe_diferencias_v1_v2_v3.md)

|ID|Nivel|Afirmación|Evidencia|
|---|---|---|---|
|K169|3 · Experimento de desarrollo|Los prototipos v1/v2 de 10.03 tenían diez defectos reproducibles (roles binarios y navegación n-aria en A2; participantes repetidos; identidad entre instalaciones; polaridad e incompatibilidad; cobertura sin alcance; comparación sin relaciones; derivaciones sin regla; reconciliación por nombre), siete de ellos en la capa común y por tanto compartidos por las tres candidatas; en v3 las pruebas de reproducción pasan.|[Registro](INV-01.01.10.03.01/Registro_defectos.md)|
|K170|3 · Experimento de desarrollo|Las tres candidatas v3 coinciden con una referencia sencilla independiente en 60 semillas de entradas sintéticas (0 discrepancias); el arnés detecta fallos inyectados. Evidencia finita, no prueba.|[Diferencial](INV-01.01.10.03.01/Diferencial_v3.json)|
|K171|3 · Experimento de desarrollo|El evaluador v1/v2 aceptaba por recuentos; el v3 verifica respuestas completas y rechaza 43 de 44 respuestas incorrectas con recuentos correctos; la restante expone una limitación del oráculo (B06a no guarda motivo por campo).|[Evaluador](INV-01.01.10.03.01/Evaluador_negativas.json), [Oráculo](INV-01.01.10.03.01/Defectos_del_oraculo.md)|
|K172|3 · Experimento de desarrollo|La comparación entre capturas con relaciones, identidad física y comparabilidad detecta, identifica, clasifica y justifica las 20 mutaciones históricas en las tres candidatas (la verdad de G01 se fijó tras ver el resultado); no discrimina entre candidatas y no es un reconciliador completo.|[Resultados §4](INV-01.01.10.03.01/Resultados_desarrollo_v3.md)|
|K173|3 · Experimento de desarrollo|En el piloto v3 las diferencias entre candidatas (≲0,3 s de construcción, ≲30 MB) caen dentro de la variación entre repeticiones; las latencias v1/v2 no son comparables con las v3.|[Mediciones piloto](INV-01.01.10.03.01/Mediciones_piloto_v3.json)|
|K174|3 · Evaluación pública (10.04 A)|Con identidad siempre cualificada por instalación, ámbito explícito o abstención y orden de capturas irrelevante, las tres candidatas pasan 14/14 pruebas de defectos (incl. 4 nuevas de identidad, colisión por nombre, aislamiento de instalación y de revisión); con las mismas pruebas, v3 falla D05, D09 y las 4 nuevas.|[Informe](INV-01.01.10.04/Informe_evaluacion_funcional_publica.md), [Defectos v4](INV-01.01.10.04/resultados/Defectos_en_v4.json)|
|K175|3 · Evaluación pública (10.04 A)|El diferencial con 3 instalaciones y permutación de observaciones y capturas (60 semillas) no halla discrepancias entre A1, A2, A4 y la referencia independiente. Evidencia finita, no prueba.|[Diferencial v4](INV-01.01.10.04/resultados/Diferencial_v4.json)|
|K176|3 · Evaluación pública (10.04 A)|Un oráculo suplementario de B06a calculado desde las capturas (48 campos con motivo: 40 company_dependent, 8 ir.actions) permite rechazar la permutación de motivos; las 44 pruebas negativas del evaluador son correctas. Comparte mi lectura de la regla X04.|[Oráculo](INV-01.01.10.04/Oraculo_suplementario_B06a.json), [Negativas](INV-01.01.10.04/resultados/Evaluador_negativas_v4.json)|
|K177|3 · Evaluación pública (10.04 A)|Desde un clon limpio del commit de congelación, el benchmark rev.2 completo, la fidelidad, B16 y la reconciliación (19/19 previa + 1/1 post hoc, G01) pasan en las tres candidatas; un defecto de arnés (B10 sin `ext`) se halló y corrigió antes de medir.|[Resultados](INV-01.01.10.04/resultados/Resultados_desarrollo_v4.json), [Registro](INV-01.01.10.04/Registro_refreeze.md)|
|K178|3 · Evaluación pública (10.04 A)|En el equipo único medido, la memoria (RSS 541/562/562 MB; asignaciones 320/347/350 MB al 100 %) y el tamaño serializado difieren ≈5-9 % entre A1 y A2/A4; los tiempos presentan deriva del entorno por bloques (causa no comprobada), así que los tiempos absolutos no son interpretables. Solo 4 de 135 comparaciones son significativas y relevantes. Sin ganadora.|[Análisis](INV-01.01.10.04/resultados/Analisis_comparativo.md), [Deriva](INV-01.01.10.04/resultados/Deriva_temporal.md)|
|K179|3 · Selección arquitectónica (10.05)|La evaluación complementaria del bloque B (no ciega ni independiente; ejecutada por el agente de diseño con adaptadores que implementan parte de las semánticas) no discrimina entre A1, A2 y A4: mismas respuestas, sin incorrectas, todos los fallos son «no soportado» y comunes (contrato/interfaz). No acredita validación independiente ni de Odoo.|[Síntesis](INV-01.01.10.05/Sintesis_cientifica_fase10.md), [Limitaciones](INV-01.01.10.05/Registro_limitaciones.md)|
|K180|3 · Selección arquitectónica (10.05)|Decisión de ingeniería (no demostrada superior): arquitectura híbrida con almacén relacional canónico append-only (PostgreSQL), relaciones n-arias con roles en tabla genérica, proyección de multigrafo reconstruible (nunca fuente de verdad) y ocho estados de respuesta explícitos.|[ADR-0001](INV-01.01.10.05/ADR_0001_Arquitectura.md)|
|K181|3 · Selección arquitectónica (10.05)|Especificación formal definitiva de Core v0.1: identidad (inst, tipo, clave) siempre cualificada, observaciones inmutables, respaldo de Belnap, alcance/cobertura/revisión, estados epistémicos de relación independientes, derivaciones invalidables, 8 componentes con contrato y aceptación.|[Especificación](INV-01.01.10.05/Especificacion_formal_definitiva.md), [Contratos](INV-01.01.10.05/Contratos_de_componentes.md)|
|K182|3 · Selección arquitectónica (10.05)|Stack inicial propuesto: PostgreSQL + Python + proyección en memoria + JSON canónico; Rust y motores adicionales solo ante necesidad medida; escalado (H4, H5) y rendimiento temporal sin garantías.|[Arquitectura física](INV-01.01.10.05/Arquitectura_fisica.md), [Plan](INV-01.01.10.05/Plan_incremental.md)|
|K183|3 · Incremento 1 del Core (OGC-001)|Esquema, identidad e ingesta determinista implementados en repositorio de producto local y privado; con datos públicos el conjunto persistido y el inventario reconstruido solo desde PostgreSQL coinciden con las referencias, también tras reiniciar la instancia; jsonb no conserva 1/1.0 (valor exacto = texto canónico). API de 8 estados, Belnap y proyecciones siguen sin implementar; obligaciones del titular pendientes.|[Decisión de cierre](INV-01.01.10.06/Decision_cierre_Incremento1.md)|
