# Especificación de la interfaz pública de Core v0.1
Interfaz de **lectura** y de **ingesta**; sin ejecución ni autorización. Todas las lecturas reciben un **alcance** `(inst, rev?, contexto?)`; sin alcance y con ambigüedad devuelven `NO_COMPARABLE` (R-ALC-1).
## Envoltorio de respuesta
`Respuesta { estado, valor?, soportes[], motivo?, alcance }` con `estado` exactamente uno de:
|Estado|Significado|Cuándo|
|---|---|---|
|`VALOR_OBSERVADO`|Hay valor(es) con soporte positivo y sin conflicto|respaldo T (o B reportado aparte)|
|`AUSENCIA_OBSERVADA`|No existe, con cobertura completa del tipo en el alcance|R-AUS-1|
|`DESCONOCIDO`|No hay evidencia ni cobertura que permita decidir (incluye «no observable» con `motivo`)|cobertura parcial/ninguna; fuente no extraída|
|`NO_COMPARABLE`|Alcances o revisiones no comparables, o alcance ambiguo|R-REV-1, R-ALC-1|
|`HIPOTESIS`|Solo existe soporte de naturaleza hipótesis|I-HIP-1|
|`EVIDENCIA_CONTRADICTORIA`|Misma afirmación con soporte a favor y en contra (respaldo B)|D11|
|`VALORES_INCOMPATIBLES`|Propiedad univaluada con ≥ 2 valores positivos distintos|D12|
|`NO_SOPORTADO`|Operación fuera del contrato|R-NS-1|
El estado **nunca** se expresa con `null`, lista vacía o excepción. Los `soportes` listan `(captura, localizador, fuente, naturaleza)`.
## Operaciones de consulta
|Operación|Pregunta que responde|
|---|---|
|`existe(id, alcance)`|¿existe la entidad?|
|`identidad(tipo, clave, alcance)`, `constituyentes(id)`|identidad y entidades que la constituyen (modelo, campo, tabla, columna, restricción…)|
|`propiedad(id, prop, alcance)`, `valores(id, prop, alcance)`|valor(es) y respaldo|
|`buscar(tipo, prop, valor, alcance)`, `seleccion(tipo, condiciones, alcance)`|entidades por propiedad|
|`relaciones(id, tipo?, rol?, alcance)`, `instancias(tipo, alcance)`, `vecinos(id, tipo, rol_de, rol_a)`|relaciones y vecinos con atributos y soportes|
|`alcanzables(id, tipo, rol_de, rol_a, filtro?)`|navegación (cierre ≥ 1 paso, excluye el origen)|
|`correspondencias(id, regla?)`|correspondencias con regla, versión y premisas|
|`procedencia(afirmación)`, `integridad(evidencia)`|quién afirma qué; verificación de huella (operación aparte)|
|`cobertura(tipo, alcance)`, `alcance(rev?, inst?)`|cobertura y resolución de alcance|
|`diff(altA, altB)`, `diff_detallado(altA, altB)`|discrepancias entre revisiones o fuentes con justificación|
|`exportar(alcance)`, `huella(alcance)`, `reconstruir(alcance)`|reconstrucción y verificación|
## Operaciones de ingesta
`ingerir(captura, observaciones) → recibo`, `registrar_hipotesis_continuidad(...)`, `retirar_derivacion(der_id, motivo)`. Idempotentes por `(captura, hash)`.
## Contrato de errores
Errores de **uso** (excepción/código HTTP 4xx equivalente): consulta inválida, clave inválida. Resultados **epistémicos** (no son errores): los ocho estados. Fallos de **infraestructura**: error distinto, nunca disfrazado de `DESCONOCIDO`.
## Compatibilidad con los prototipos
`no observado → DESCONOCIDO`; `no observable → DESCONOCIDO` con motivo; `ausencia observada → AUSENCIA_OBSERVADA`; `no comparable → NO_COMPARABLE`; `hipótesis → HIPOTESIS`; `B → EVIDENCIA_CONTRADICTORIA`; `I → VALORES_INCOMPATIBLES`; `NoSoportado → NO_SOPORTADO`.
## Excluido de v0.1
Ejecución de operaciones, autorización, composición de vistas, lenguaje natural, conteo y longitud de recorridos, puntos fijos generales (extensiones).
