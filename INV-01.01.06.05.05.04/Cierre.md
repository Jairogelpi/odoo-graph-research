# INV-01.01.06.05.05.04 · Cierre documental

12 de diciembre de 2026 · Estado: **cerrada documentalmente** si los comprobantes de §3 se mantienen. Nada se ha enviado ni publicado. Q-S15 sigue abierta y confidencial.

## 1. Estado de elementos (propuesta del responsable, aplicada)

|Elemento|Estado|
|---|---|
|EXP-5502|Cerrado dentro de su alcance, con las limitaciones de [Revision_general.md](Revision_general.md)|
|Revisión científica|Aceptada|
|INV-01.01.06.05.05.04|Cerrada documentalmente (§3), salvo la copia cifrada (§4)|
|Q-S15|Abierta y confidencial|
|Comunicación a Odoo|Borrador dirigido a `security@odoo.com`, pendiente de revisión y envío humano|
|INV-01.01.06.06.01|Estática completada ([Informe](../INV-01.01.06.06.01/Informe.md))|
|Q16–Q22|Abiertas|
|Q15, Q-S10 (parcial), Q-S13, Q-S14, Q-S16|Abiertas|

Requisitos candidatos de seguridad REQ-SEC-01..07 en [PRODUCT.md](../PRODUCT.md) y [COVERAGE_MATRIX.md](../COVERAGE_MATRIX.md).

## 2. Reorganización (criterios 1–8 de la autorización)

1. **Inventario previo:** manifiesto de 49 ficheros antes de cambiar nada ([Inventario](Inventario.md)).
2. **Originales íntegros:** movidos sin edición; la verificación posterior compara cada uno con su huella previa.
3. **ACL:** `Confidencial/` con herencia desactivada; solo el propietario (`User`), SYSTEM y Administradores. **Defecto encontrado y corregido:** un fichero movido (`Revision.md`) conservaba entradas explícitas `Usuarios: Modify` y `CodexSandboxUsers: RX`; se reinició la ACL de todos los ficheros del árbol (52) y se comprobó que no queda ninguna entrada ajena.
4. **Acceso efectivo y recuperación:** el propietario lee y ejecuta los verificadores tras el cambio. SYSTEM y Administradores se conservan como identidades de recuperación (decisión revocable por el responsable). La **copia de recuperación cifrada no está creada**: requiere una frase de paso o clave que debe introducir el propietario; el script `crear_copia_cifrada.sh` está preparado y no se ha ejecutado (§4).
5. **Capturas fuera de la documentación general**, con reproducibilidad: `Confidencial/Capturas_05.03/` y `EXP-5502_integro/`.
6. **Versiones depuradas separadas:** Informe, Matriz, Inventario, `Protocolo_depurado.md`, `Bloques_general.sha256`, `Revision_general.md`.
7. **Verificadores separados, sin reducir cobertura:** el general no necesita acceso a lo sensible; el confidencial cubre las 37 comprobaciones previas y añade otras (manifiesto previo, reproducción idéntica de `Resultados.csv`, `Hipotesis.json` y `Matriz.md` sobre copias). Cobertura que pasa de un verificador al otro: comprobaciones de brazos citados (confidencial).
8. **Exclusión de publicaciones:** `.gitignore` y `.dockerignore` excluyen `Confidencial/`; el manifiesto publicable (`Manifiesto_general.sha256`) no lista nada confidencial; el verificador general busca términos sensibles. Se eliminó además una copia de las capturas en el directorio temporal del agente revisor (idéntica a los originales). No existe repositorio git ni paquete de distribución en este directorio.

## 3. Comprobantes (ejecutados al cerrar)

|Verificación|Resultado|
|---|---|
|`verificar_general.py`|ver §5|
|`Confidencial/herramientas/verificar_confidencial.py --docker odoo20_app`|ver §5|
|ACL recursiva de `Confidencial/`|solo `User`, SYSTEM, Administradores|

## 4. Pendiente de acción del propietario

Crear la copia de recuperación cifrada: `! sh INV-01.01.06.05.05.04/Confidencial/crear_copia_cifrada.sh <carpeta fuera del escritorio>` (introducir una frase de paso; no se guarda). Comprobar con `gpg -d <fichero> | tar -tf -`. Hasta entonces la recuperación depende de la ACL y de las copias del propio sistema.

## 5. Resultado de verificación

Ver el bloque «Evidencia del cierre» añadido al final de este documento tras la ejecución.

## 5 bis. Obligaciones pendientes registradas (aceptadas por el responsable)

1. **Copia cifrada de recuperación**: la realiza el propietario (§4).
2. **Comprobación efectiva del aislamiento con una identidad no autorizada**, bajo control del propietario. Hasta entonces **el aislamiento no se declara plenamente validado**: hay evidencia de ACL (sin entradas ajenas) pero no una prueba de denegación con otra identidad.
3. **Comprobación de brazos citados** incorporada al verificador confidencial (hecho el 12-12-2026; paso 5 de `verificar_confidencial.py`).

## 6. Restricciones respetadas

No se modificó Odoo, no se ejecutaron nuevas pruebas de seguridad, no se contactó a terceros y no se envió el informe al proveedor.

## Evidencia del cierre (12-12-2026)

|Comprobación|Resultado|
|---|---|
|`verificar_general.py`|456 comprobaciones correctas, 0 fallos (manifiesto, enlaces, términos sensibles, identificadores, exclusión, ACL)|
|`verificar_confidencial.py --docker odoo20_app`|55 comprobaciones correctas, 0 fallos (originales íntegros frente al manifiesto previo, congelado, 282 observaciones, 15 fuentes en repositorio y contenedor, reproducción idéntica de `Resultados.csv`, `Hipotesis.json` y `Matriz.md`)|
|ACL recursiva (52 elementos)|solo `User`, SYSTEM y Administradores; herencia desactivada; ninguna entrada `Usuarios`/`CodexSandboxUsers`|
|Copia cifrada de recuperación|**pendiente** (§4)|
