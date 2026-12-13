# Interfaz pública congelada
## Entradas
**Capturas** (una por acto de captura): `dict(id, fuente, orden, archivo, sha256, herramienta, contexto, ventana, revision, instalacion, estatus, cobertura)` con `estatus ∈ {observacion, hipotesis}` y `cobertura = {tipo: 'completa'|'parcial'}`.
**Observaciones** (tuplas): `('E', sujeto, cap, localizador)` · `('P', sujeto, propiedad, valor_json, cap, localizador)` · `('N', sujeto, propiedad, valor_json, cap, localizador)` (negación explícita) · `('R', tipo_relacion, ((rol, sujeto), …), atributos_json, cap, localizador)`. Los sujetos son `tipo:clave`; los valores y atributos, JSON canónico (`sort_keys`, sin espacios).
**Identidad:** `(instalación, tipo, clave)`; la instalación sale de la captura. U+001F está prohibido en sujetos e instalaciones. **Los participantes de `R` se ordenan de forma estable por rol** (se conservan repetidos y su orden relativo dentro de un rol).
## Construcción y ámbito
`r = A1()` (o `A2()`, `A4()`); `r.construir(capturas, observaciones)`; `r.agregar(capturas, observaciones)` añade más. `r.ambito = '<instalación>'` fija el ámbito; sin él, con **varias** instalaciones, las consultas lanzan `Abstencion` (con `.abstencion = {estado, motivo}`).
## Primitivas (idénticas en las tres candidatas)
`existe(su)` · `sujetos(tipo, inst=None)` · `props(su)` · `negs(su)` · `buscar(tipo, prop, valor_json, inst=None)` · `rels(su, tipo=None, rol=None)` · `vecinos(su, tipo, rol_de, rol_a)` → `[(sujeto, atributos_json, soportes)]` · `alcanzables(su, tipo, rol_de, rol_a, pred=None)` (≥ 1 paso, sin el origen) · `instancias(tipo, inst=None)` · `tipos_rel()` · `serializar()` / `Clase.deserializar(bytes)` · `observaciones()` (reconstrucción) · `estructuras()`.
Los resultados contienen identificadores completos (`tipo:clave` + U+001F + instalación); `base.ext(id)` devuelve `tipo:clave`.
## Consultas generales (`codigo/consultas.py`)
`valores`, `valor1`, `seleccion`, `procedencia`, `integridad`, `declaracion`, `no_observable`, `constituyentes`, `correspondencias`, `cobertura`, `alcance`, `anti_join`, `reconciliar_restricciones`, `sin_relacion`, `diff`, `diff_repr`, `diff_detallado`, `clasificar_cambio`, `impacto`, `estado_operacion`, `secuencias_propias`, `tablas_de_modelo`, `columnas_sin_campo`. **Semántica:** el respaldo (`T`, `F`, `B`) es soporte registrado, no verdad; `I` = valores positivos incompatibles; las hipótesis no cuentan; lo no observado devuelve una **abstención** `{estado, motivo}`, nunca un nulo; sin revisión indicada y con varias revisiones, `no comparable`.
## Resultados distinguibles
Respuesta (valor) · abstención explícita (`dict` con `estado` ∈ {no observado, no observable, ausencia observada, no comparable, hipótesis}) o `Abstencion` lanzada · `NoSoportado` (operación no implementada) · `EsquemaIncompatible` (A1: firma de roles distinta para un tipo) · otra excepción = error de ejecución.
## Límites declarados
Sin motor de permisos, automatizaciones ni ejecución; la ventana temporal no interviene en la comparabilidad (solo revisión e instalación); A1 exige una firma de roles única por tipo de relación.
