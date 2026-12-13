# Catálogo de discrepancias (08.02)

15 discrepancias no explicadas por las predicciones. `explicacion_post_piloto` se conoce por el piloto previo y **no** cambia el veredicto.

|Comprobación|Elemento|Detalle|Explicación post-piloto|
|---|---|---|---|
|F1|ir.actions.act_url|PK True secuencia False|X15 subtabla de ir_actions: PK id sin secuencia propia|
|F1|ir.actions.act_window|PK True secuencia False|X15 subtabla de ir_actions: PK id sin secuencia propia|
|F1|ir.actions.client|PK True secuencia False|X15 subtabla de ir_actions: PK id sin secuencia propia|
|F1|ir.actions.report|PK True secuencia False|X15 subtabla de ir_actions: PK id sin secuencia propia|
|F1|ir.actions.server|PK True secuencia False|X15 subtabla de ir_actions: PK id sin secuencia propia|
|F1_abstractos|hr.employee.skill.history.report|abstracto con relación física v|X17 modelo abstracto con vista homónima|
|F1_abstractos|hr.employee.skill.report|abstracto con relación física v|X17 modelo abstracto con vista homónima|
|F1_abstractos|stock.avco.report|abstracto con relación física v|X17 modelo abstracto con vista homónima|
|F6|discuss_channel_member|PK ['id'] índices [['guest_id'], ['last_interest_dt'], ['partner_id'], ['seen_message_id'], ['unpin_dt'], ['channel_id', 'id'], ['channel_id', 'guest_id'], ['channel_id', 'partner_id'], ['channel_id', 'partner_id', 'seen_message_id']]|X16 Many2many cuya tabla relacional es la tabla de un modelo|
|F6|discuss_channel_member|PK ['id'] índices [['guest_id'], ['last_interest_dt'], ['partner_id'], ['seen_message_id'], ['unpin_dt'], ['channel_id', 'id'], ['channel_id', 'guest_id'], ['channel_id', 'partner_id'], ['channel_id', 'partner_id', 'seen_message_id']]|X16 Many2many cuya tabla relacional es la tabla de un modelo|
|F6|mail_notification|PK ['id'] índices [['is_read'], ['mail_mail_id'], ['mail_message_id'], ['notification_status'], ['notification_type'], ['res_partner_id'], ['sms_id_int'], ['author_id', 'notification_status'], ['res_partner_id', 'is_read', 'notification_status', 'mail_message_id'], ['mail_message_id', 'res_partner_id']]|X16 Many2many cuya tabla relacional es la tabla de un modelo|
|F8_inesperados|payment_data__errored_index|índice con patrón de campo no esperado|X18 (hipótesis) índice con patrón de campo creado fuera de index=/table objects|
|F8_inesperados|product_product__qty_available_index|índice con patrón de campo no esperado|X18 (hipótesis) índice con patrón de campo creado fuera de index=/table objects|
|F9_constraint|inv00.effect.attempt:inv00_effect_attempt_capability_id_fkey|ausente en catálogo (tipo f)|—|
|F9_constraint|inv00.effect.attempt:inv00_effect_attempt_company_id_fkey|ausente en catálogo (tipo f)|—|

## Hechos observados sin predicción previa
|Hecho|Cifra|
|---|---|
|FK de campos sin FK (X04)|48: 8 con comodelo `ir_actions` y 40 `company_dependent`; 0 sin explicación|
|Columnas físicas sin campo almacenado en la extracción del registro (X12)|7 (`auth_passkey_key.public_key`, `ir_module_module.web`, `oauth_authorization_code.code_hash`, `oauth_authorization_code.code_index`, `product_product.qty_available`, `res_users.password`, `res_users.totp_secret`)|
|Tablas sin modelo ni Many2many (F11)|12: 5 `odoograph_*` (instrumentación del propio laboratorio) y 7 `orm_signaling_*`|
|Vistas (X13)|10 vistas `v`; 0 vistas materializadas|
|Secuencias|510 de `id` de modelo, 28 `ir_sequence_*`, 7 `orm_signaling_*_id_seq`|
