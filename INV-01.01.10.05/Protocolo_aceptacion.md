# Protocolo de aceptación de Core v0.1
Las pruebas se derivan de la investigación y **reutilizan** los casos públicos y las regresiones: benchmark rev.2 (B01–B23), D01–D10 y E01–E04, diferencial, pruebas negativas del evaluador, fidelidad y reconciliación de 20 mutaciones. El conjunto previamente reservado **ya no es ciego** para el agente de diseño y **no cuenta** como validación independiente.
## Criterios por dimensión
|Dimensión|Criterio de aceptación|Prueba|Umbral|
|---|---|---|---|
|**Exactitud**|Respuestas idénticas a los oráculos públicos (B01–B06b, B08, B09, B12, B14, B18) y a la referencia independiente|Benchmark + diferencial (≥ 60 semillas, ≥ 3 instalaciones)|0 discrepancias|
|**Fidelidad**|Reconstrucción con hash igual al del inventario de entrada; tipos y precisión conservados|B19, B23, pruebas de tipos JSON|hash idéntico|
|**Trazabilidad**|Toda respuesta con soportes; toda derivación con regla, versión y premisas; verificación de integridad separada|B14, I-COR-1, R-EVI-1|100 % de respuestas con soportes|
|**Determinismo**|Misma huella permutando observaciones y capturas de varias instalaciones|B20, diferencial con permutaciones|huellas idénticas|
|**Aislamiento**|Sin mezcla de instalaciones/revisiones; abstención explícita|E03, E04 + nuevos con ≥ 3 instalaciones|0 mezclas|
|**Reproducibilidad**|Reproducción desde un clon limpio con manifiesto SHA-256|Script único de aceptación, sin parches posteriores|idéntica|
|**Rendimiento**|Medido y **registrado** (no garantizado) en equipo controlado: construcción, consulta, memoria, serialización; todas las repeticiones|Protocolo de medición con equipo sin suspensión y con energía fija|sin umbral de producción hasta tener medición controlada|
|**Extensibilidad**|Incorporar un tipo nuevo (p. ej. «vista») sin modificar definiciones existentes ni romper pruebas|B16|0 pruebas previas rotas, 0 definiciones modificadas|
|**Estados epistémicos**|Cada uno de los ocho estados producido y distinguido en pruebas dirigidas|Batería de estados|8/8|
## Reglas
Un fallo en una dimensión bloquea el cierre de la entrega; los fallos de rendimiento solo se registran. Las pruebas no se modifican para pasar. Toda corrección posterior a la congelación del incremento obliga a repetirlo.
## Validación independiente futura (no bloquea especificar ni implementar v0.1)
Sobre **nuevas instalaciones** o casos no usados en el desarrollo, preparados y custodiados por un tercero que no haya visto el código ni los oráculos; adaptadores del evaluador sin lógica de las semánticas evaluadas; clasificación previa de capacidades; informe de resultados por capacidad.
