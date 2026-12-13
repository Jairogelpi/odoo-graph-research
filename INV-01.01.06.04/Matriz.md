# Matriz de comprobaciones futuras · INV-01.01.06.04

**Diseño pendiente. Ninguna prueba de esta matriz se ha ejecutado.** Las predicciones se derivan de las referencias del [informe](Informe.md). Un resultado distinto obligaría a revisar primero las condiciones de la rama y el momento de observación.

## Condiciones para que las comparaciones sean interpretables

- Registrar versión, huellas, proceso, base, módulos participantes, clase efectiva, MRO y declaraciones ordenadas por campo. Solo serían comparables por identidad dos registros distintos y simultáneos dentro del mismo intérprete. Verificar que no se ha recuperado dos veces el mismo registro.
- Usar únicamente copias desechables aisladas si en una fase futura se autoriza abrir registros. No inducir cambios en la referencia para forzar estos supuestos. Si falta un módulo, clasificar el caso como no disponible.
- Separar la existencia de una clave en el diccionario propio de la lectura que devuelve un atributo heredado. Comparar objetos mediante identidad y conservar resultados booleanos junto a etiquetas de clase, modelo y campo. Evitar direcciones de memoria como identificadores.
- Registrar instantáneas de cada fase. Mantener una referencia fuerte al valor de caché altera la prueba de liberación. Separar esa prueba de las comparaciones de identidad.

## Puntos de observación

| ID | Momento y comparación propuesta | Predicción condicional | Qué impediría concluir o exigiría revisión |
|---|---|---|---|
| V01 | Antes de C:435, contrastar MRO filtrado inverso, listas locales y L por nombre | Cada aportación ordinaria se corresponde con su objeto de declaración | Objetos añadidos por C:401–434, aportaciones adicionales o distinto orden |
| V02 | A, antes y después de C:437. Comparar declaración, `_fields__`, vista y atributo resuelto | Identidad con la declaración y ausencia de asignación local por esa rama | Más de una entrada, modelo distinto o atributo que oculta al descriptor |
| V03 | B, antes de C:440 y tras C:444. Comparar clave, objeto recuperado o nuevo y las dos declaraciones | En fallo nace un tercer objeto. En acierto coincide con el valor recuperado | La mera presencia posterior en caché no distingue acierto de fallo |
| V04 | C, tras F:421–427 y al salir de C:447. Comparar definición y receptor | Ambos no compartibles, con objetos distintos. El receptor conserva la tupla que apunta a la definición | Cambios del tipo final o de la condición related |
| V05 | Dos registros diferentes en el mismo proceso, vivos a la vez. Comparar A, B y C | A puede compartir la declaración. B puede compartir el receptor si la clave coincide. C debería tener receptores distintos en dos construcciones completas | Procesos distintos, claves diferentes, reutilización del mismo registro o falta de solapamiento temporal |
| V06 | Antes y después de F:429–434. Revisar claves propias y valores resueltos de `_args__` y `_base_fields__` | En B nuevo no relacionado se eliminan ambas entradas locales. En C relacionado se retiene la segunda. A evita esta rama | Observar solo `None` o `()` al final no prueba cuándo se descartó una clave |
| V07 | Tras F:455–463, F:531 y F:588. Contrastar argumentos, módulos, etiqueta y ayuda | En B, con el orden elegido, sale aporta la etiqueta y sale_stock la ayuda. En C la etiqueta puede proceder del destino | Un último módulo no demuestra el autor de cada propiedad. Anotar cambios de reglas y procedencia indirecta |
| V08 | Entre C:461–464, C:548–550 y F:588–590. Registrar marcas del modelo, campo y registro | Puede coexistir modelo marcado y campo pendiente. La configuración de un destino puede adelantarse por F:659–660 | Una fotografía final no demuestra el orden de transición |
| V09 | En preparación incremental, distinguir R:524–536 de R:544–556. Comparar identidad antes y después | Si el propietario sigue preparado y hay bases, C puede conservar identidad mientras reconstruye sus atributos | Si se invalidó el modelo completo, corresponde observar la reconstrucción ordinaria |
| V10 | Comparar el destino de C con `related_field` y la entrada inversa de `field_setup_dependents` tras F:668–671 | El destino resuelto es el campo de empresa y conoce a su dependiente | Cadena ausente o incompatible, otra definición de destino o fase prematura |
| V11 | En una prueba separada, observar la clave débil de B una vez desaparecidas las referencias fuertes y tras la recolección | La caché por sí sola no mantiene vivo al receptor | Una referencia de la sesión, del registro o de la propia medición puede mantenerlo vivo |

Para cada fila se conservarían condiciones, referencias de fuente, valores previos y posteriores, resultado y limitaciones. La ausencia de una transición observable se marcaría como no comprobada.

