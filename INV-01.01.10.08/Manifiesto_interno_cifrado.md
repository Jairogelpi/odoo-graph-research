# Manifiesto interno cifrado · diseño (NO generado)

Decisión del titular: inventario y hashes de material no publicado en un archivo **cifrado y almacenado fuera del repositorio científico**. Su generación efectiva queda aplazada hasta autorizar el procedimiento de recuperación cifrada y la gestión de claves; hasta entonces no se accede a material confidencial adicional.

## Formato (propuesto)
Texto UTF-8, una línea por archivo: `<sha256>  <ruta relativa a su raíz privada>`, más cabecera `version=1`, `generado=<fecha UTC>`, `raiz=<identificador lógico, no ruta personal>`. Orden por ruta; fin de línea LF. Sin contenido de los archivos.
## Generación
Script del titular ejecutado en su equipo con acceso autorizado: recorre las raíces privadas declaradas (producto, pilotos, fuentes no publicadas, material confidencial), escribe el manifiesto en memoria o disco temporal protegido y lo cifra de inmediato; borra el temporal.
## Cifrado y almacenamiento
Cifrado autenticado con una herramienta estándar del titular (p. ej. `age` o `gpg`; la elección es del titular). Almacenamiento: dos copias en soportes distintos fuera del repositorio y fuera de cualquier carpeta sincronizada públicamente. Nunca en Git, nunca en el repositorio de producto público.
## Verificación
Con acceso autorizado: descifrar, comparar hashes con los archivos actuales y emitir OK/FALLO por archivo y por conjunto; el resultado se registra como «reproducibilidad interna», sin publicar rutas ni hashes.
## Gestión de claves
Clave o identidad de cifrado generada y custodiada por el titular; sin la clave en el repositorio, en variables de entorno compartidas ni en el historial de conversación. Copia de la clave en un soporte distinto del cifrado; procedimiento de rotación y de recuperación ante pérdida a definir junto con `INV-01.01.10.06/Procedimiento_copia_recuperacion.md`.
## Estado
Pendiente de autorización del titular (copia cifrada). No se afirma que exista ni que se haya comprobado.
