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
