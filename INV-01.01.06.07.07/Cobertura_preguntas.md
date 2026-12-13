# Cobertura de preguntas abiertas (06.07.07)

Resultado = lo observado en los casos concretos del protocolo. **Ninguna pregunta general se cierra**: todas permanecen abiertas, con el estado indicado.

|Pregunta|Estado tras la serie|Evidencia|
|---|---|---|
|Q30, Q31, Q32|parcialmente respondida (esta instalación): 0 divergencias de acción de FK y 0 `required` sin `NOT NULL`; 8 Many2one sin FK (`action_id`)|H01a, H01b|
|Q33|parcial: `restrict` produce `ForeignKeyViolation` en el ORM sin traducción|H14 (E4)|
|Q35, Q39, Q56|parcial: la colección omite archivados persistidos (casos `child_ids`, `category_id`); sin conteo global|H02|
|Q37, Q62|parcial: `_check_company` actúa tras `write` y falla antes de confirmar; no se localizó/evaluó en cascada|H18|
|Q45|parcial: el dominio impide vincular un archivado en One2many (`ValueError`); no en Many2many|H03|
|Q47, Q48|parcial: cinco tablas reales; PK por tabla según el campo creador; una terna compartida por varios campos en toda la instalación|H01c, H01d|
|Q51|parcial: `SET` conserva archivados con `active_test` activo; la parte de permisos no se evaluó|H03|
|Q59|parcial: `[LINK x, UNLINK x]`, `[DELETE x, UPDATE x]` en casos concretos|H05|
|Q64|parcial: tras `set null` el dependiente `commercial_partner_id` se recalculó (un caso)|H16|
|Q65|parcial: en `sale.order`→línea la cascada no ejecutó `@api.ondelete` del hijo (limitado a los mecanismos observados)|H12|
|Q66|parcial: las FK reales coinciden con las esperadas; no se probó cuándo se corrigen|H01b|
|Q68|parcial: `_check_company` observado en `sale.order.line`; sin barrido de campos|H18|
|Q23, Q24, Q27–Q29, Q36, Q38, Q40–Q44, Q46, Q49, Q50, Q52–Q55, Q57, Q58, Q60, Q61, Q63, Q67, Q69, Q70|**no evaluada**|Protocolo §7|
|Q-S15|**no investigada** (confidencial)|—|
