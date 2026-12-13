# Contraste de las seis hipótesis

[Informe](Informe.md) · [Predicciones originales](Predicciones.json) · [Observaciones](Observaciones.json)

Los códigos como B.9 designan casos.B, evento con n=9. Los hallazgos solo se refieren a esta muestra. Las seis hipótesis se fijaron antes del ensayo mediante el objeto de cada escenario y sus condiciones de refutación. No se editaron las predicciones.

|Hipótesis|Clasificación|Contraste observado|Límite|
|---|---|---|---|
|H1 · Un valor disponible puede leerse sin recalcular|Confirmado en la muestra|A.3–5 mantiene 200 y las colas vacías en la proyección. No hay llamada al método ni SQL del cursor durante leer.|Precarga excluida. La ausencia de eventos se refiere al hilo y funciones vigilados.|
|H2 · El cálculo puede dejar actualizaciones pendientes|Confirmado en la muestra|B.9 solo tiene discount sucio. B.10–23 ejecuta el método sobre [136]. B.25 suma price_subtotal y price_total sucios a 180. price_tax permanece en cero.|El descuento se cambió antes de leer. El cálculo no originó esa entrada.|
|H3 · Recuperar el importe original puede conservar la marca|Confirmado en la muestra|C.25,30,31–44. Se pasó de 200 a 180 y de nuevo a 200. Al final permanecen marcados descuento, subtotal y total. No se capturó UPDATE ni entrada a _flush de la línea entre ambas lecturas.|Las muestras no certifican una presencia continua entre dos puntos. No se sincronizó C para forzar una escritura.|
|H4 · El flush puede actualizar sin confirmar|Confirmado en la muestra|D.26–34. UPDATE 1, escritor 180 con xmin 16593 y lector 200 con xmin 16592. El rollback de limpieza fue posterior.|La prueba combina SQL, fila, versiones y observador. Una cola vacía por sí sola no habría bastado.|
|H5 · El rollback puede revertir lo sincronizado|Confirmado en la muestra|E.28,33–34,37,40–41. Tras el UPDATE y el retorno del rollback, el lector nuevo ve descuento 0 y subtotal 200 con xmin 16592.|El ensayo verifica la línea dentro de la base temporal, sin afirmar reversión de sistemas externos.|
|H6 · El commit puede hacer visible el cambio|Confirmado en la muestra|F.28,33–34,51–55. Tras el retorno de commit de conexión, otro proceso servidor lee 180 y descuento 10 con xmin 16595, coincidente con el XID del escritor.|No se produjo un fallo posterior a la confirmación. Se verificó visibilidad antes de destruir la copia.|

## Resultados negativos y alcance de la predicción

No hubo actualización del impuesto ni escritura SQL de la línea en A–C durante la ventana registrada. El ensayo no produjo excepciones ni escenarios inconclusos. F mostró dos UPDATE adicionales durante la sincronización de cierre que no se enumeraron en las predicciones. No contradicen la predicción de visibilidad del subtotal. El caso F no permite validar qué ocurriría con un callback que fallase. No se corrigió el archivo previo.
