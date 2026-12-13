# Informe de seguridad y reproducción

[Informe](Informe.md) · [Registro de ejecución](Ejecucion.log) · [Inventario](Inventario.md)

## Aislamiento aplicado

Se revisaron los controladores de INV-01.01.05.01 e INV-01.01.06.04.01. Se reutilizó del segundo el aislamiento Docker y la copia lógica de laboratorio. En esta ocasión se necesitó una sola base desechable y dos roles con facultades distintas. El procedimiento anterior de dos registros de solo lectura no permitía observar confirmación y reversión.

1. **Origen.** laboratorio.py:27–56 comprueba el montaje de fuentes y la huella previa. El único volcado fue pg_dump de inv00_lab con default_transaction_read_only=on. Se envió por tubería a pg_restore en el contenedor temporal. No se dirigieron escrituras al original. Una lectura de este tipo consume recursos y puede tomar bloqueos compartidos. No se emplearon credenciales ni datos de producción, no se copió el filestore ni se guardó un archivo de volcado.
2. **Servidor temporal.** PostgreSQL 17.12 en contenedor inv65301-b51b2c40d674, datos en tmpfs, red none, escucha en 127.0.0.1, sin puertos publicados, autovacuum desactivado y max_worker_processes=0. Se usó trust local dentro del aislamiento. Antes de iniciar el cliente, el acceso TCP se restringió a la base inv65301 y los roles ensayo y lector en loopback. Las reglas se validaron sin errores.
3. **Privilegios.** ensayo recibió lectura y modificación de tablas y uso de secuencias en la copia. lector recibió SELECT con transacciones de solo lectura por defecto. Ninguno era superusuario PostgreSQL ni tenía permiso de crear bases o roles. Se comprobaron ambas sesiones. El usuario ORM fue uid 1 con su=True para aislar el comportamiento del cálculo de posibles diferencias de permisos. Esto limita la extrapolación a usuarios ordinarios.
4. **Cliente.** laboratorio.py:77–89 ejecuta la imagen local por ID, sin descarga. Comparte la red aislada del servidor temporal. Solo se observó lo. Usuario 100:101, capacidades retiradas, no-new-privileges, raíz y montajes de código de solo lectura, directorios temporales en memoria, sin configuración ni volúmenes de datos de referencia. Python -I -B recibió el guion por stdin. No se editó el código de Odoo.
5. **Actividad.** experimento.py:5–33 comprueba versiones, roles y opciones. Sin HTTP, cron, workers, instalación o actualización. Un hilo Python observado tras cargar el registro. Se desactivó seguimiento de mensajes en el contexto de la prueba. Se crearon cliente, servicio, pedido en borrador y línea sintéticos. Se utilizó la configuración de moneda del laboratorio. El negocio no pasó a pedido confirmado.
6. **Control y eliminación.** Cero estados pendientes de instalación, retirada o actualización. La huella del listado de nombre, estado y versión de módulos coincidió antes y después. Los contadores agregados incluyen restauración, preparación y actividad de transacciones revertidas. Se usaron solo como control auxiliar. El proceso salió con código 0. La limpieza de laboratorio.py:105–109 retiró cliente, servidor y volúmenes anónimos. La base residía en el tmpfs eliminado. Una consulta posterior de contenedores con prefijo inv65301 no encontró ninguno.

## Límites de observación

La red separada impide que el cliente contacte con servicios externos por esa interfaz. El experimento no constituye una auditoría de todos los intentos de comunicación ni de todos los módulos. La base desechable incluía la configuración de inv00_lab. El perfil temporal abarca el hilo de medición, no otros procesos. El log de control se recoge al finalizar el cliente y sus horas no son la hora individual de cada evento. Los tiempos ns son relativos a cada escenario.

## Reproducción controlada

En una carpeta nueva vacía copiar [laboratorio.py](laboratorio.py), [experimento.py](experimento.py) y [Predicciones.json](Predicciones.json) conservando los bytes originales. Se requiere el mismo laboratorio local aislable, Docker, Python 3 con aserciones habilitadas, imágenes y montajes identificados en el log, y los contenedores odoo20_app y odoo20_db. Comprobar el origen de laboratorio y las huellas antes de repetir. Ejecutar desde esa carpeta:

```powershell
python -B laboratorio.py
```

El controlador rechaza una captura previa, una huella de predicciones distinta o un inventario de módulos inesperado. No ejecutar experimento.py de forma independiente. Las conexiones, los identificadores, las horas, los XID y la duración de cada fase pueden variar. El controlador escribe el log en modo de adición. El cierre garantizado por finally cubre la salida normal y las excepciones de Python dentro de ese bloque, sin garantizar limpieza frente a una interrupción física del host.
