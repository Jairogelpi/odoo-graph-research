# Cinco escenarios para sale.order.line.price_subtotal

[Informe](Informe.md) · [Claves de fuentes](Inventario.md)

**Reconstrucciones estáticas.** Se supone una línea accesible, un conjunto de un registro y la permanencia de las declaraciones de sale (L:240–248,1079–1089). Se deducen store=True, compute="_compute_amount", readonly=True y compute_sudo=True si no intervienen otras contribuciones (F:485–493). Precompute=True está declarado. No se conoce su valor final ni el contenido de una transacción. Ningún escenario es una traza.

## A · Valor disponible y sin recálculo

Si la cola del campo está vacía, se pasa a la consulta del valor. Si contiene solo otros IDs, recompute recibe la línea pero no la selecciona. Si la entrada existe y convert_to_record termina sin KeyError, se devuelve el importe, incluido 0.0. El método de venta no se invoca por esta rama (F:1835–1852,2041–2043,2062–2082, N:292–293).

**Caso de contraste.** En una línea existente almacenada sin entrada disponible y sin cálculo pendiente, se intenta _fetch_field. Si la recuperación no deja el ID en el mapa, el descriptor lanza MissingError. Un fallo de caché aislado no demuestra un recálculo (F:1872–1889).

## B · El valor necesita calcularse

- **Línea existente pendiente.** Aunque haya un importe anterior, el ID pertenece a transaction.tocompute para este campo. Si recursive es falso se forma un lote de pendientes encabezado por la línea, de hasta 1000 IDs. Si es verdadero, la vía recursiva procesa la línea individualmente. Tras compute_value se vuelve a leer el valor por la vía normal (F:1835–1852,2062–2082, U:113–123, K:13).
- **Línea nueva sin entrada tras la comprobación inicial.** El ID falso excluye la recuperación de una línea persistida. Incluso con origen, compute y readonly verdaderos excluyen copiar el importe de origen. Sin protección se usa compute_value sobre uno o sobre el conjunto de precarga sin entrada. Con protección se carga el nulo convertido, 0.0 para Monetary (F:1891–1918,1924, N:271–273,290–293).
- **Preparación de creación.** Si continúan activos precompute y readonly, M:4275–4289 elimina la clave incluso si venía indicada o se completó al añadir predeterminados. Si sigue ausente tras tratar el grupo, M:4303–4344 solicita su lectura sobre una línea nueva. Puede que la lectura de un hermano ya haya generado los tres valores.

## C · Varios campos asociados

Si siguen agrupados por la misma cadena en el mismo modelo, Registry.field_computed asocia cada uno con la lista común. Puede haber más contribuciones. Se retiran los pendientes almacenados de todo el grupo para el lote y se protege el conjunto de pares. Se pasa el campo iniciador a _compute_field_value una vez por intento. La implementación de sale recorre cada línea, prepara y redondea detalles, asigna subtotal sin impuestos y total con impuestos, y obtiene price_tax restando ambos. No se deduce una llamada por salida (R:611–649, F:2084–2107, M:4452–4458, L:1079–1089).

## D · Falta un resultado

Caso contrafactual. El cuerpo de sale contiene las tres asignaciones. Se supone que una implementación vuelve sin excepción y sin dejar cierta entrada.

|Situación|Tratamiento deducido|
|---|---|
|Línea nueva, ruta directa, falta price_subtotal|F:1939–1946 detecta el ID ausente. Por ser almacenado, no satisface readonly y no store. Se coloca False convertido, 0.0 en este tipo (N:271–273,290–293). Ese cero no acredita un subtotal empresarial calculado.|
|Línea real, recálculo por pendientes|F:2091–2098 retira anticipadamente pendientes. M:4455–4458 puede validar restricciones. Si vuelve normalmente, F:1839–1852,1872–1889 puede devolver una entrada anterior o recuperar el valor almacenado. No pasa por la comprobación de F:1939.|
|Falta solo un hermano|F:1745–1748,1939–1946 comprueba las entradas de self para el lote final, sin auditar todos los campos agrupados. Otros accesos o validaciones podrían descubrir el problema.|
|Contraste con calculado readonly no almacenado|En la vía directa, si falta algún ID del lote, F:1942–1943 lanza ValueError con el texto «Compute method failed to assign…». Esta condición no corresponde al subtotal declarado.|

La prueba examina presencia en caché, no el historial de asignaciones. Un valor previo o introducido al leer un campo protegido puede ocultar la omisión. El ValueError de esta verificación sucede después de volver de compute_value.

## E · Excepción

1. **Dentro de la protección.** Si el método o la validación lanza una Exception, el contexto retira su capa en finally. compute_value vuelve a añadir todos los campos almacenados del grupo para los registros del intento y relanza. Esto puede incluir pares que no estaban inicialmente pendientes. No se observa aquí una restauración de todos los valores previos (E:443–465,485–501, F:2100–2107).
2. **Recálculo almacenado.** apply_except_missing intercepta un primer MissingError, obtiene records.exists(), repite con existentes si los hay y retira pendientes del grupo para los ausentes si alcanza esa limpieza. En la vía no recursiva, AccessError alrededor de ese bloque conduce a compute_value(record) individual, incluso si el lote inicial era de uno. La vía recursiva no tiene ese último rescate. Los errores del intento final pueden propagarse (F:2045–2082).
3. **Cálculo directo.** Ante AccessError o MissingError con uno se relanza. Con varios, el primer fallo filtra existentes con acceso de lectura e invalida los excluidos. Si la línea pedida quedó fuera, relanza. Si no se redujo el tamaño, prueba solo la línea. Si el lote reducido vuelve a fallar con varios, pasa a la línea sola. Máximo tres intentos de cálculo en este bucle (F:1920–1937). La invalidación usa flush por defecto (M:6240–6252).
4. **Otros fallos.** Una excepción de negocio diferente que escape de la validación o del método se propaga sin esos reintentos específicos. Los errores del control de acceso inicial, la recuperación y la comprobación posterior de ausencias tienen sus propios puntos de salida. Ninguna de estas ramas prueba por sí sola el resultado transaccional final.
