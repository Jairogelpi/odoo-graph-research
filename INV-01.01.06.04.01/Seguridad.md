# Seguridad y ejecución

Se revisó el procedimiento de INV-01.01.05.01/laboratorio.py (SHA-256 6829a947dd8660172acfc6dea56a39d0be163b71f8b4460fc8afb80f27e470f6). Se adaptó para dos bases simultáneas. Registro cronológico en [Ejecucion.log](Ejecucion.log), 12 de diciembre de 2026, 01:53:44–01:54:31 UTC. Las líneas CONTROL se fecharon al recoger la salida del cliente.

## Riesgos y controles

1. Abrir Registry puede activar señalización, inicialización, operaciones transaccionales y ganchos de módulos (R:172–180,190–209,235–253,1097–1122, odoo/modules/module.py:536–548 y odoo/modules/loading.py:588–598). El proceso experimental abrió únicamente inv604a e inv604b.
2. laboratorio.py:27–56 usa las imágenes locales registradas en el log. El único origen fue inv00_lab en odoo20_db. pg_dump con transacciones de lectura por defecto transfirió el contenido por tubería a pg_restore. La lectura puede consumir recursos y tomar bloqueos compartidos. No se escribió en el original ni se copió el filestore. Sin archivo de volcado ni datos de producción.
3. PostgreSQL 17.12 temporal en tmpfs, red none, escucha en 127.0.0.1, sin puertos publicados, autovacuum desactivado y max_worker_processes a cero. La inicialización local usa trust. Antes del cliente, las reglas TCP permiten solo lector en las dos bases por loopback. B se creó desde A como plantilla. Se comprobaron el listado de módulos, la huella de referencia y cero estados pendientes (laboratorio.py:47–75).
4. El cliente comparte únicamente la red aislada del servidor temporal. Verificó que solo existía lo. Usuario 100:101 sin capacidades, raíz y montajes de código de solo lectura, espacio temporal en memoria, sin configuración ni volúmenes de datos originales. Python aislado con -I -B. HTTP, workers y cron desactivados, sin instalación ni actualización (laboratorio.py:76–89, inspeccion.py:6–30).
5. El rol lector carece de superusuario y de permisos de creación de bases o roles. Se le concedió lectura de tablas y secuencias públicas. Dos conexiones de control verificaron transaction_read_only=on e is_superuser=off. Es un valor por defecto de sesión. No se inspeccionó cada transacción interna de Odoo.

## Efectos registrados

Se crearon dos bases, un rol y permisos en el servidor desechable. Se cargaron módulos, registros y cachés en memoria. Un hilo Python activo en cada medición. La captura no invocó funciones de cálculo ni métodos empresariales, ni indujo invalidaciones. Las rutinas internas de arranque no se auditaron llamada por llamada.

|Base|Inserciones / actualizaciones / eliminaciones antes|Después|
|---|---|---|
|inv604a|174730 / 3839 / 37|174730 / 3839 / 37|
|inv604b|0 / 0 / 0|0 / 0 / 0|

La línea inicial de A incluye la restauración. Los contadores agregados de pg_stat_database y el listado de módulos permanecieron iguales. Estos controles no excluyen intentos rechazados, cambios transitorios o efectos ajenos a esas métricas. Salida 0. Se eliminaron ambos contenedores temporales y sus volúmenes anónimos en la limpieza (laboratorio.py:90–105, log:15–18). La consulta posterior por identificador no encontró contenedores.

## Reproducción en el mismo laboratorio

Copiar laboratorio.py, inspeccion.py y Predicciones.json sin alterar sus bytes a una carpeta vacía separada. Requiere Python 3 con aserciones habilitadas, Docker local, odoo20_app y odoo20_db del laboratorio, las mismas imágenes, rutas y recursos para ambas copias. Verificar previamente las huellas del inventario y los identificadores de imagen del log. Ejecutar allí `python -B laboratorio.py` una sola vez. El controlador suministra inspeccion.py por entrada estándar al cliente aislado. No ejecutarlo directamente. Ante diferencias de inventario se debe revisar el entorno antes de repetir. Los identificadores temporales y las horas variarán.
