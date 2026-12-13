# EXP-5403 · Registro previo de la validación local

12 de diciembre de 2026. Se conserva el [protocolo previo de EXP-5402](Base.md) con sus ocho hipótesis, criterios adversos, condiciones y límites, salvo las precisiones siguientes. Los identificadores de brazos se mantienen. No se usan los resultados de EXP-5302 como evidencia de anticipos.

## Alcance fijado antes de las pruebas

- W00–W16 salvo W12, C00–C05 salvo C03 y S01–03. Solo se contrasta aritméticamente el dominio de W12 y C03, sin ejecutar esas entradas en Odoo. HIP-05 y 06 se juzgarán por subafirmación.
- W17 escribe solo P = 1,25 como control negativo de la validación ordinaria, con reversión. W11 mantiene la edición aislada de importe de la base. No se confirma ningún valor fuera de dominio.
- U01, U02, U06, U14 y U17 repiten los correspondientes W con un usuario interno sintético de ventas sin sudo, autorizado para su propio pedido. UC01 repite C01 con ese usuario. Mismo comercial en ambas modalidades y misma compañía. Se comprueba acceso inicial y se conserva todo rechazo.
- 24 condiciones heredadas, una negativa adicional y seis de usuario ordinario. Total de 31 × 3 bloques × 2 modos = 186 pruebas. Misma semilla y reversión del orden del segundo bloque que en Base.md. Los registros de preparación y las consultas auxiliares se contabilizan aparte. Las correcciones de montaje se registran sin combinar intentos.
- HIP-09. En cada pareja de usuario se esperan los mismos valores de negocio, rechazo de W17/U17 y desenlace. Diferencias de acceso, valor o cierre refutan la equivalencia del par. Distinguirlos de diferencias esperadas de auditoría o de SQL de permisos.
- HIP-10. El oráculo decimal sobre P y T tras el cierre debe encontrar P dentro de [0,1] y producto redondeado a céntimos igual al importe reconstruido en lectura nueva para cada fila existente. Comparar por separado con la petición monetaria convertida en operaciones confirmadas. La igualdad con la petición se espera solo con T distinto de cero en los casos normales. Cualquier contraejemplo se registra por fila. Una fila revertida de creación debe faltar.
- K25 se contrasta sobre referencia por nombre, K26 sobre agrupación, caché y protección de los campos concretos. No se infiere sustitución de métodos ni comportamiento de una inversa compartida a partir de este caso. K27–30 se evalúan con las condiciones anteriores.

## Registro y decisiones

Se captura la preparación en una primera línea antes de bifurcar los procesos de ensayo. Se guardan en orden las líneas originales, con huellas por réplica y bloque. Sin sello temporal externo. Se conserva el registro de servidor limitado a escrituras de pedidos y líneas sintéticas. La preparación adapta la compañía únicamente en la copia efímera. Se anonimiza el contexto fuera de los parámetros controlados y se excluyen contenidos ajenos.

El perfil detallado se limita a estas operaciones. Se registran accesos reales a A, P y T, intervenciones del modelo y del descriptor, argumentos, conversiones, pilas y muestras pasivas. Las lecturas añadidas se marcan. Se verifica la reconstrucción en otra transacción ORM de solo lectura y en otro backend antes de cerrar el cursor original. En modo mínimo se mantienen las fronteras, el servidor y las comprobaciones externas. No se exige igualdad de tiempos ni de consultas de permisos. Cuando falte evidencia de una llamada se considerará inconclusa, incluso si el valor coincide. La diferencia entre falta de caché y valor cero se conserva.
