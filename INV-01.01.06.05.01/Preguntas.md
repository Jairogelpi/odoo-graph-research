# Preguntas abiertas

[Volver al informe](Informe.md)

Estas preguntas delimitan la siguiente investigación. No se realizaron pruebas de ejecución.

1. ¿Qué situaciones conducen a Field.compute_value y qué conjunto de registros llega a cada llamada? F:2084–2102.
2. ¿Cómo se determina la agrupación de campos de `records.pool.field_computed[self]` y qué ocurre si la función omite una asignación para alguna línea? F:2089–2102 y L:1080–1089.
3. En una instalación concreta, ¿qué implementación resuelve getattr para _compute_amount y cuáles de las contribuciones a sus auxiliares reciben realmente el control? F:79–85 y X:52–57.
4. ¿Qué evidencia permitiría separar la entrada en un método, la rama recorrida y el importe finalmente asignado sin alterar el comportamiento observado? L:1055–1071 y 1082–1089.
5. ¿Cuándo se conserva la solicitud de precompute de price_subtotal y cuándo se calcula por otra vía? F:224–227,494–500,958–962.

La persistencia, las inversas, la caché y el mecanismo completo de propagación de cambios se reservan para sus fases específicas.
