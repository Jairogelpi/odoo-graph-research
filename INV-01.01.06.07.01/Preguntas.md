# Preguntas abiertas · INV-01.01.06.07.01

|ID|Pregunta|Para contrastar|
|---|---|---|
|Q23|¿Qué significa realmente el retorno exitoso de una escritura sobre un campo `related` sin `inverse` cuyo estado resultante no se observó (persistida, asignada a caché, sin efecto, sustituida después)? Registrada desde E-REL-1; no se extrae conclusión.|Estudio de `write` + experimento posterior (06.07.05/07)|
|Q24|¿Cómo se resuelve `comodel_name` en campos `related` y en extensiones, y qué ocurre si el destino no existe en el registro?|06.07.02 + registro real|
|Q25|¿Qué efecto práctico tiene que un `One2many` registre `(self, invf)` solo para `Many2one`/`Many2oneReference` y `(invf, self)` siempre?|06.07.03/05|
|Q26|¿Pueden dos campos compartir la terna (`relation`, `column1`, `column2`) y qué ve entonces el grafo? (casos permitidos en :1347-1362)|06.07.04|
|Q27|¿Cómo conviven `_inherits`/`delegate` con la identidad del campo y de la relación?|fase de herencia relacional|
|Q28|¿Cómo representar los destinos por valor (`Reference`, `Many2oneReference`) sin asumir una arista fija?|06.07.08|
|Q29|¿Qué errores produce una extensión que intenta cambiar el tipo o el comodelo de una relación?|`_check_model_extension`, estático + experimento|
|Q30|¿Cuántas relaciones declaradas difieren de las efectivas (ondelete por defecto, nombre de tabla, dominio adicional) en esta instalación?|consulta al registro (experimento posterior)|
