# Contraste de hipótesis

Ámbito limitado a tres campos, dos copias equivalentes y un proceso. Las líneas remiten a Observaciones.json. Las reglas estáticas se identifican en [Inventario.md](Inventario.md).

|Hipótesis|Clasificación|Fundamento y alcance|
|---|---|---|
|H1 · Reutilización directa de una declaración compartible del mismo modelo|Confirmada en la muestra|name es N1 en ambos registros. Una declaración, mismo propietario técnico, compartible y descriptor heredado. 203–332, 646–775 y C:435–437.|
|H2 · Composición de declaraciones compatibles|Confirmada en la muestra|expected_date difiere de ambas declaraciones Datetime y reúne atributos de las dos. 333–476, 776–919, C:439–444 y F:445–463. La construcción se deduce.|
|H3 · Pérdida de información de construcción|Confirmada en la muestra|El compuesto carece de claves locales de argumentos y bases. N2 y S2 conservan argumentos diferentes. 333–476 y F:428–434. El instante de eliminación queda sin observar.|
|H4 · Conservación de bases y destino del relacionado|Confirmada en la muestra|Identidad positiva de la única base con N3 y de related_field con el campo de res.company. 477–638, 920–1081, F:432–434,642–671.|
|H5 · Compartición entre registros|Confirmada en la muestra|name y expected_date compartidos por identidad, show_sol_numbers distinto pese a propiedades iguales. 1525–1590. Sin inferencia entre procesos ni prueba de acierto de caché.|
|H6 · Reconstrucción de determinadas procedencias|Confirmada en la muestra|Se reconstruyen aportaciones explícitas y derivaciones mediante argumentos, orden y reglas. Las 17 predicciones concuerdan. El reemplazo de help y la identidad de la función aportan evidencia adicional. La reconstrucción carece de una traza causal completa.|

La clasificación de H6 se refiere a la posibilidad de reconstruir determinadas propiedades. Una hipótesis más fuerte que exigiera demostrar cada escritura histórica quedaría sin comprobar. Véase [matriz de procedencia](Procedencia.md).
