# Registro de cambios del benchmark (rev.1 → rev.2)
Rev.1 se conserva en [INV-00.04](../INV-00.04/Benchmark_representacion.md). Las observaciones proceden de la revisión externa; **todas se atienden**.
|Caso|Problema señalado|Cambio en rev.2|
|---|---|---|
|B01|esperado enumeraba cuatro entidades y exigía cinco; faltaban clase Python y fuente|6 entidades observadas enumeradas por nombre + 2 `no observado` (clase Python, fichero y línea); el esperado se calcula de las capturas|
|B03|no fijaba el conjunto exacto|conjunto exacto: 2 tablas, 3 campos, con columnas|
|B06|confundía Many2one sin FK con pseudorrelaciones|separado en B06a (48) y B06b (32 `reference`/`many2one_reference`), disjuntos|
|B07|sin entrada ni resultados exactos|entrada sintética con reglas explícitas y 3 cierres exactos; pasa a **futura**|
|B08|un metadato persistido puede estar obsoleto|el esperado **no** afirma existencia actual: «reflejo persistido sin respaldo físico»; se conservan ambas observaciones|
|B10|faltaban dos revisiones completas con cambios conocidos|revisión A real + revisión B = A con 6 ediciones registradas; el diff esperado se calcula|
|B16|no medía qué requiere incorporar un tipo|medidas objetivas (definiciones modificadas, pruebas rotas, líneas, conceptos)|
|B17|dos capturas no prueban modificación concurrente|tres casos (misma instantánea / con evento / sin evento); el caso c es «indeterminado»|
|nuevos|pérdida de información, determinismo, memoria, complejidad de consultas, serialización|B19 conservación, B20 determinismo, B21 consultas, B22 memoria, B23 serialización|
|todos|resultados esperados escritos a mano|calculados por `benchmark_esperados.py` desde las capturas; hash de congelación en `Benchmark_rev2.sha256`|
|alcance|no distinguía obligatorias de futuras|columna Alcance V / M / F|
Renumeración: B09 (estado desconocido) y B12/B14/B18 conservan su número; B13, B15 se mantienen; rev.1 B02 conserva su número con esperado ampliado (5 `ir.actions.*` sin secuencia).
