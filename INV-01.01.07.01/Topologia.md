# Topología observada (generado por analizar.py)

```json
{
 "T1": {
  "aislados": 1,
  "autoaristas": 64,
  "campos_relacionales": 3958,
  "componentes_debiles": 3,
  "mayor_componente": 511,
  "modelos_concretos": 514,
  "pares_distintos": 2658,
  "por_mecanismo": {
   "many2many/almacenado": 358,
   "many2many/no almacenado": 253,
   "many2one/almacenado": 2334,
   "many2one/no almacenado": 486,
   "one2many/almacenado": 461,
   "one2many/no almacenado": 66
  },
  "scc_mayor": 275,
  "scc_no_triviales": 23,
  "scc_total": 215,
  "top_entrada": [
   [
    "res.users",
    505
   ],
   [
    "res.company",
    154
   ],
   [
    "res.partner",
    112
   ],
   [
    "res.currency",
    73
   ],
   [
    "mail.message",
    68
   ],
   [
    "mail.followers",
    56
   ],
   [
    "product.product",
    47
   ],
   [
    "mail.activity.type",
    43
   ],
   [
    "calendar.event",
    41
   ],
   [
    "account.account",
    41
   ]
  ],
  "top_salida": [
   [
    "account.move",
    39
   ],
   [
    "res.partner",
    37
   ],
   [
    "sale.order",
    35
   ],
   [
    "stock.move",
    35
   ],
   [
    "mrp.production",
    34
   ],
   [
    "account.move.line",
    33
   ],
   [
    "res.users",
    31
   ],
   [
    "mrp.workorder",
    29
   ],
   [
    "product.template",
    29
   ],
   [
    "res.company",
    26
   ]
  ],
  "transitorios": 158
 },
 "T2": {
  "PG": {
   "ejemplos_fk_no_explicadas": [
    [
     "account_bank_statement_line",
     "company_id",
     "res_company"
    ],
    [
     "account_bank_statement_line",
     "journal_id",
     "account_journal"
    ],
    [
     "auth_totp_device",
     "user_id",
     "res_users"
    ],
    [
     "res_users_apikeys",
     "user_id",
     "res_users"
    ]
   ],
   "fk_no_explicadas": {
    "campo_company_dependent_o_heredado_o_no_registrado": 4,
    "tabla_relacional": 602
   },
   "m2m_sin_fk": [
    "ir_attachment_spreadsheet_mixin_rel"
   ],
   "m2m_sin_tabla": [
    "ir_attachment_spreadsheet_mixin_rel"
   ],
   "m2o_registro": 2294,
   "sin_fk": [
    [
     "account.report.line",
     "action_id"
    ],
    [
     "account.return.check.template",
     "action_id"
    ],
    [
     "ir.actions.todo",
     "action_id"
    ],
    [
     "ir.embedded.actions",
     "action_id"
    ],
    [
     "ir.filters",
     "action_id"
    ],
    [
     "res.users",
     "action_id"
    ],
    [
     "studio.approval.entry",
     "action_id"
    ],
    [
     "studio.approval.rule",
     "action_id"
    ]
   ],
   "ternas_m2m": 358
  },
  "comunes": 4198,
  "divergencias": {},
  "ejemplos": {},
  "ejemplos_solo_persistido": [
   [
    "account.bank.statement.line",
    "adjusting_entries_move_ids"
   ],
   [
    "account.bank.statement.line",
    "adjusting_entry_origin_move_ids"
   ],
   [
    "account.bank.statement.line",
    "asset_ids"
   ],
   [
    "account.bank.statement.line",
    "asset_variant_id"
   ],
   [
    "account.bank.statement.line",
    "audit_trail_message_ids"
   ],
   [
    "account.bank.statement.line",
    "authorized_transaction_ids"
   ],
   [
    "account.bank.statement.line",
    "auto_post_origin_id"
   ],
   [
    "account.bank.statement.line",
    "bank_partner_id"
   ]
  ],
  "ejemplos_solo_registro": [],
  "persistidos": 4440,
  "registro": 4198,
  "solo_persistido": 242,
  "solo_registro": 0
 },
 "T3": {
  "campos_con_modulo_distinto_del_destino": 909,
  "campos_evaluados": 3957,
  "consistentes": 3957,
  "dependencias_directas": 3577,
  "ejemplos_inconsistentes": [],
  "inconsistentes": 0,
  "instalados": 176,
  "modelos_con_varios_propietarios": 224,
  "modulos": 1637,
  "sin_atribucion": 1
 },
 "T4": {
  "campos_delegate": 12,
  "campos_heredados_relacionales": 242,
  "campos_inherits_ondelete": {
   "cascade": 7,
   "restrict": 5
  },
  "campos_inherits_required": {
   "true": 12
  },
  "delegate_no_en_inherits": [],
  "inherits_sin_delegate": [],
  "modelos_con_inherits": 12,
  "pares_persistidos": 556,
  "pares_registro": 12,
  "pares_solo_persistidos": [
   [
    "account.account",
    "bus.listener.mixin"
   ],
   [
    "account.account",
    "mail.activity.mixin"
   ],
   [
    "account.account",
    "mail.thread"
   ],
   [
    "account.account",
    "mail.track.mixin"
   ],
   [
    "account.aged.partner.balance.report.handler",
    "account.report.custom.handler"
   ],
   [
    "account.aged.payable.report.handler",
    "account.aged.partner.balance.report.handler"
   ],
   [
    "account.aged.payable.report.handler",
    "account.report.custom.handler"
   ],
   [
    "account.aged.receivable.report.handler",
    "account.aged.partner.balance.report.handler"
   ],
   [
    "account.aged.receivable.report.handler",
    "account.report.custom.handler"
   ],
   [
    "account.analytic.account",
    "bus.listener.mixin"
   ]
  ],
  "pares_solo_registro": []
 },
 "T5": {
  "almacenados": 24,
  "m2o_company_dependent": 40,
  "m2o_sin_fk": [
   [
    "account.report.line",
    "action_id"
   ],
   [
    "account.return.check.template",
    "action_id"
   ],
   [
    "ir.actions.todo",
    "action_id"
   ],
   [
    "ir.embedded.actions",
    "action_id"
   ],
   [
    "ir.filters",
    "action_id"
   ],
   [
    "res.users",
    "action_id"
   ],
   [
    "studio.approval.entry",
    "action_id"
   ],
   [
    "studio.approval.rule",
    "action_id"
   ]
  ],
  "many2one_reference": 17,
  "many2one_reference_con_model_field": [
   "model",
   "res_model",
   "trg_field_ref_model_name"
  ],
  "no_almacenados": {
   "many2many/calculado": 244,
   "many2many/related": 65,
   "many2one/calculado": 239,
   "many2one/otro": 12,
   "many2one/related": 392,
   "one2many/calculado": 56,
   "one2many/related": 67
  },
  "reference": 15
 },
 "cascada": {
  "aristas_pg": 308,
  "aristas_registro": 309,
  "cierre": {
   "ir.model": 44,
   "product.product": 15,
   "product.template": 19,
   "res.company": 14,
   "res.currency": 1,
   "res.partner": 19,
   "res.users": 19
  },
  "mas_restrict": [
   [
    "res.company",
    44
   ],
   [
    "res.partner",
    18
   ],
   [
    "stock.location",
    17
   ],
   [
    "uom.uom",
    13
   ],
   [
    "res.users",
    12
   ]
  ],
  "mayores_cierres": [
   [
    44,
    "ir.model"
   ],
   [
    19,
    "res.users"
   ],
   [
    19,
    "res.partner"
   ],
   [
    19,
    "product.template"
   ],
   [
    15,
    "product.product"
   ],
   [
    14,
    "res.company"
   ],
   [
    10,
    "mail.message"
   ],
   [
    8,
    "ir.model.fields"
   ]
  ],
  "restrict_pg": 226,
  "scc_no_triviales": 1,
  "scc_tamanos": [
   2
  ],
  "set_null_pg": 1751
 },
 "comprobaciones": {
  "P1": "respaldada",
  "P2": "respaldada",
  "P3": "refutada",
  "P4": "refutada",
  "P5": "refutada",
  "P6": "respaldada",
  "P7": "refutada",
  "P8": "respaldada",
  "P9": "respaldada"
 }
}
```
