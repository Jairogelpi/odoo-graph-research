# Preguntas abiertas (06.07.06)

Q23–Q63 siguen abiertas.

|ID|Pregunta|Etiqueta|
|---|---|---|
|Q64|¿`set null` por FK dispara recálculo de los dependientes de la columna afectada en filas distintas de `self`?|[P]|
|Q65|¿La cascada física omite realmente los `@api.ondelete` y `unlink` del hijo (p. ej. línea de pedido confirmada)?|[P]|
|Q66|¿Coincide la acción física de cada FK (`pg_constraint.confdeltype`) con la esperada por el ORM, y cuándo se corrige?|[P]|
|Q67|¿Quedan dependientes de registros eliminados por cascada sin marcar para recalcular?|[P]|
|Q68|¿Qué campos relacionales están declarados con `check_company` y cuáles no se cubren al operar por SQL o cascada?|[P]|
|Q69|¿Se ejecutan los `@constrains` del modelo destino cuando una escritura x2many cambia el campo inverso de sus registros?|[P]|
|Q70|¿Qué le ocurre a las referencias `Reference`/`Many2oneReference` entrantes al borrar el destino?|[P]|
