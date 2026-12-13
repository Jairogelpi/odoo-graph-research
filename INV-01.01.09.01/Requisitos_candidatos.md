# Requisitos candidatos (09.01)
|ID|Requisito candidato|Fuente|
|---|---|---|
|REQ-OBS-01|Toda observación conserva sujeto, propiedad, valor, fuente, método, contexto, alcance, revisión, momento, evidencia original, limitaciones y condiciones de comparabilidad.|[Contrato](Contrato_observacion.md)|
|REQ-OBS-02|Separar captura original, normalización, interpretación y reconciliación; la captura nunca se altera.|Contrato §1|
|REQ-OBS-03|Distinguir «observado», «observado ausente», «no observado» y «no observable»; la ausencia de observación no es inexistencia.|Matriz de observabilidad|
|REQ-OBS-04|Conservar observaciones contradictorias de fuentes distintas; la reconciliación las clasifica sin eliminarlas.|08.02|
|REQ-OBS-05|Excluir identificadores efímeros (OID, direcciones de memoria, orden) de las huellas semánticas, conservándolos en la captura.|F12, X14|
|REQ-OBS-06|Marcar el origen de los artefactos del laboratorio y permitir recuentos con y sin ellos.|[Artefactos](Artefactos_laboratorio.md)|
|REQ-OBS-07|Declarar el alcance de cada observación (instalación y revisión); una observación local no se presenta como general.|08.02 K134 (propuesto)|
|REQ-OBS-08|Los observadores estructurales operan en solo lectura efectiva, con comprobación de permisos y sin valores de negocio ni credenciales.|08.02|
|REQ-OBS-09|Informe de cobertura por propiedad y modalidad, con estados explícitos.|Cobertura_evolucion|
