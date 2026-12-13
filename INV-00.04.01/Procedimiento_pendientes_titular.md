# Procedimiento para las obligaciones del titular (no ejecutado por el agente)
Ninguno de estos pasos ha sido ejecutado. **El agente no solicita ni maneja la contraseña de cifrado.**
## 1. Copia cifrada de recuperación
Ejecutar bajo su control: `! sh INV-01.01.06.05.05.04/Confidencial/crear_copia_cifrada.sh <destino fuera del escritorio>` (la frase de paso la introduce solo usted). **Comprobar la restauración:** descifrar en una carpeta temporal y comparar los hashes con el manifiesto confidencial; registrar fecha y resultado (sin contenido). Estado: **no realizada**.
## 2. Aislamiento efectivo
Propuesta aceptada: un **archivo testigo inocuo** protegido con las mismas ACL (no se toca la evidencia confidencial): (a) crear el testigo en una carpeta hermana y aplicarle las ACL de `Confidencial/` (`icacls <origen> /save acl.txt` y `/restore`); (b) con una **identidad no autorizada bajo su control** (usuario local sin permisos) intentar leerlo; (c) registrar `denegado` o `permitido` con fecha y usuario de prueba; (d) borrar el testigo. Resultado esperado: acceso denegado. El verificador v2 lo mantiene como `NO_COMPROBADO` hasta que usted anote el resultado. Estado: **no realizado**.
## 3. Licencia
Decisión suya. Hasta entonces: todos los derechos reservados (README).
