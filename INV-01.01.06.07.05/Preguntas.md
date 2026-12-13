# Preguntas abiertas (06.07.05)

Q47–Q56 y Q23–Q46 siguen abiertas.

|ID|Pregunta|Etiqueta|
|---|---|---|
|Q57|¿Qué función cumple `ref` (segundo elemento de CREATE) en `comodel.new(values, ref=…)` y cuándo se usa con valor distinto de 0?|[P]|
|Q58|¿Falla realmente `inverse=False` con inverso `required` sin cascada? ¿Con qué excepción y en qué momento?|[P] experimento 06.07.07|
|Q59|¿Cuál es el resultado real de `[DELETE x, UPDATE x]` y de `[LINK x, UNLINK x]` en O2M con y sin cascada?|[P] experimento|
|Q60|¿`DELETE` M2M con `ondelete='restrict'` en `column2` falla antes o después de quitar los pares?|[P]|
|Q61|¿Qué hace `comodel.create` y `unlink` en `account.move.line` al recibir `DELETE` desde `invoice_lines`?|[P]|
|Q62|¿Dónde se comprueba la compañía (`_check_company`) frente a comandos? No localizado en `write_batch`.|[P]|
|Q63|¿Cómo se comporta `UPDATE` sobre un id no vinculado en la interfaz web y en RPC?|[P]|
