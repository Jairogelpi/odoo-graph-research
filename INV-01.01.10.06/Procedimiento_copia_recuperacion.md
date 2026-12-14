# Procedimiento verificable de copia de recuperación cifrada (PROPUESTA; no ejecutada)

Alcance: material confidencial (carpetas `Confidencial/`, `Fuentes/`, `Pilotos/`, `rebind/`, `.claude/`) y el material privado del Bloque B. **Este documento no contiene nombres de archivo, contenidos ni claves.** Lo ejecuta el titular: yo no accedo al material.

1. **Inventario cifrado.** Generar un manifiesto (ruta relativa + SHA-256 por archivo) **dentro** del paquete a cifrar; el manifiesto en claro no se guarda ni se publica (los hashes y nombres pueden ser sensibles).
2. **Empaquetado y cifrado.** Un único archivo (p. ej. `tar`/`7z`) cifrado con cifrado autenticado (AES-256 con cifrado de cabeceras en 7-Zip, o `age`/GPG). La clave o frase: generada aleatoriamente, **guardada en un gestor de secretos o soporte físico distinto del de los datos**, nunca en este repositorio, en el disco con los datos, en `.env` ni en el historial de la sesión.
3. **Dos copias, dos soportes, dos ubicaciones** (p. ej. disco externo + almacenamiento remoto cifrado de confianza del titular). Ninguna copia en claro fuera del equipo.
4. **Registro público mínimo** (sí se puede versionar): fecha, herramienta y versión, algoritmo, **SHA-256 del archivo cifrado**, número de archivos y tamaño total — sin nombres.
5. **Verificación de restauración (la que cuenta).** En un directorio temporal nuevo: descifrar → recalcular SHA-256 de cada archivo y compararlo con el manifiesto interno → comparar recuento y tamaño total → borrar el directorio temporal. Resultado esperado: 0 diferencias. Registrar fecha y resultado (OK/FALLO) sin nombres.
6. **Prueba de recuperación de clave**: demostrar que alguien autorizado puede obtener la clave sin el equipo original (simulacro anual).
7. **Periodicidad**: tras cada cambio relevante del material y verificación de restauración al menos trimestral; rotar clave si se sospecha exposición.
8. **Criterio para cambiar el verificador** `copia cifrada de recuperación` de NO_COMPROBADO a OK: puntos 2–5 ejecutados y registrados por el titular.
9. **Exclusiones y riesgos**: el archivo cifrado nunca se publica en el repositorio (añadir su extensión a `.gitignore`); la copia protege contra pérdida, no contra acceso de quien tenga la clave.
