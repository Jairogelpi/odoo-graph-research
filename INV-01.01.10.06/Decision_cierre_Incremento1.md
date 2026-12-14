# Decisión de cierre · Odoo Graph Core v0.1, Incremento 1 (OGC-001)

**Estado:** cerrado y verificado por el titular de la autorización (fase fundacional y arquitectura aprobadas sobre el commit `114e9e0807261f2784505e97806ceab6f65e7a7f`).

El Incremento 1 (esquema, identidad e ingesta determinista) se implementó en un **repositorio de producto separado, privado y local** (`odoo-graph-core`, commit de cierre `186af37`), que **no se publica** y no tiene licencia concedida. Este repositorio científico solo registra la decisión; el código no forma parte de él.

Resultado con datos públicos (07.01 y 08.02; sin el conjunto reservado): 4 capturas, 634 647 observaciones, 47 876 entidades, 59 198 relaciones, 119 114 participantes; 0 duplicados y 0 rechazos; conjunto canónico persistido = entrada (`9ea07322…59a6`); inventario reconstruido solo desde PostgreSQL = referencia B10 (`98aebaeb…056b`); reingesta idempotente; permutación de capturas y observaciones sin cambio de hashes; igual tras reiniciar la instancia; 39 pruebas y aceptación repetidas en un clon limpio.

Hallazgos que afectan a la especificación 10.05: `jsonb` no conserva la distinción `1`/`1.0` (el valor exacto debe ser texto canónico); el DDL propuesto necesitaba claves naturales con instalación en todas las FK, versionado coherente y restricciones diferidas; el separador U+001F deja de ser necesario con identidad estructurada.

**No evaluado / pendiente:** API de ocho estados, soporte Belnap, proyecciones y reconciliación (Incremento 2, no iniciado); concurrencia y cargas mayores; inmutabilidad frente a superusuario/propietario. **Obligaciones pendientes del titular, no cumplidas:** decisión de licencia y derechos, copia de recuperación cifrada, comprobación efectiva del aislamiento del material confidencial.
