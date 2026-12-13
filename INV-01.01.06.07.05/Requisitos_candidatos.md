# Requisitos candidatos (06.07.05) — no vinculantes

|ID|Requisito candidato|Base|
|---|---|---|
|REQ-REL-15|Toda edición visual de una relación x2many se compila a una lista de comandos con tipo de campo, `ondelete` efectivo y estado del origen explícitos.|§3, §7|
|REQ-REL-16|El sistema distingue y etiqueta efectos: desvincular, eliminar registro, mover, sustituir.|§3.4–3.7|
|REQ-REL-17|Marcar como potencialmente irreversibles `DELETE` y los `UNLINK`/`SET`/`CLEAR` de One2many con inverso `cascade`.|Matriz_condiciones|
|REQ-REL-18|El orden de los comandos es significativo: generar listas canónicas o abstenerse; no asumir equivalencia por conjunto final.|§4|
|REQ-REL-19|Verificar precondiciones (vínculo para `UPDATE`, visibilidad para `SET`/`CLEAR`, dominio para `LINK`) y abstenerse con varios orígenes en One2many.|§4, §5|
|REQ-REL-20|**Amplía REQ-REL-13 (no lo duplica ni lo sustituye):** el análisis de impacto debe incorporar las dependencias físicas registradas por REQ-REL-13 (p. ej. SQL directo sobre `sale_order_line_invoice_rel`) y declarar que un análisis estático no garantiza encontrarlas todas, en especial si el SQL se construye dinámicamente.|06.07.04, revisión del usuario|
