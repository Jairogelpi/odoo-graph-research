# Verificación de referencias de línea · 06.07.04

Generado por `verificar_referencias.py`. Cada fila: documento:línea, referencia, archivo, texto de la primera y última línea citadas. La coincidencia con la afirmación se revisó manualmente.

|Documento|Referencia|Archivo|Función contenedora|Primera línea|Última línea|
|---|---|---|---|---|---|
|INV-01.01.06.07.04/Informe.md:15|`reg:329`|orm_registry.py|init|`self.many2many_relations: defaultdict[tuple[str, str, str], OrderedSet`|`self.many2many_relations: defaultdict[tuple[str, str, str], OrderedSet`|
|INV-01.01.06.07.04/Informe.md:15|`:1347`|orm_fields_relational.py|_setup_relation|`fields = model.pool.many2many_relations[self.relation, self.column1, s`|`fields = model.pool.many2many_relations[self.relation, self.column1, s`|
|INV-01.01.06.07.04/Informe.md:15|`:1363`|orm_fields_relational.py|_setup_relation|`fields.add((self.model_name, self.name))`|`fields.add((self.model_name, self.name))`|
|INV-01.01.06.07.04/Informe.md:15|`:1286-1287`|orm_fields_relational.py|Many2many|`column1: str | None = None          # column of table referring to mod`|`column2: str | None = None          # column of table referring to com`|
|INV-01.01.06.07.04/Informe.md:16|`:1384-1388`|orm_fields_relational.py|update_db|`""" CREATE TABLE %(rel)s (%(id1)s INTEGER NOT NULL,`|`CREATE INDEX ON %(rel)s (%(id2)s, %(id1)s); """,`|
|INV-01.01.06.07.04/Informe.md:18|`:1365-1371`|orm_fields_relational.py|Many2many|`def setup_inverses(self, registry, inverses):`|`inverses.add(field, self)`|
|INV-01.01.06.07.04/Informe.md:22|`:1284-1288`|orm_fields_relational.py|Many2many|`_explicit: bool = True              # whether schema is explicitly giv`|`ondelete: OnDelete | None = 'cascade'  # optional ondelete for the col`|
|INV-01.01.06.07.04/Informe.md:23|`:1302-1308`|orm_fields_relational.py|Many2many|`def setup_related(self, model):`|`self._setup_relation(model)`|
|INV-01.01.06.07.04/Informe.md:23|`:1315-1320`|orm_fields_relational.py|_setup_relation|`if self.ondelete not in ('cascade', 'restrict'):`|`)`|
|INV-01.01.06.07.04/Informe.md:24|`:1322-1339`|orm_fields_relational.py|_setup_relation|`if not (self.relation and self.column1 and self.column2):`|`self.column2 = '%s_id' % comodel._table`|
|INV-01.01.06.07.04/Informe.md:24|`:1327-1333`|orm_fields_relational.py|_setup_relation|`if not self.relation:`|`self.relation = '%s_%s_rel' % tuple(tables)`|
|INV-01.01.06.07.04/Informe.md:24|`:1336-1339`|orm_fields_relational.py|_setup_relation|`if not self.column1:`|`self.column2 = '%s_id' % comodel._table`|
|INV-01.01.06.07.04/Informe.md:24|`:1323-1324`|orm_fields_relational.py|_setup_relation|`if not self.relation:`|`self._explicit = False`|
|INV-01.01.06.07.04/Informe.md:24|`:1341`|orm_fields_relational.py|_setup_relation|`check_pg_name(self.relation)`|`check_pg_name(self.relation)`|
|INV-01.01.06.07.04/Informe.md:24|`:1342-1343`|orm_fields_relational.py|_setup_relation|`else:`|`self.relation = self.column1 = self.column2 = None`|
|INV-01.01.06.07.04/Informe.md:25|`:1345-1363`|orm_fields_relational.py|_setup_relation|`if self.relation:`|`fields.add((self.model_name, self.name))`|
|INV-01.01.06.07.04/Informe.md:27|`:1327-1333`|orm_fields_relational.py|_setup_relation|`if not self.relation:`|`self.relation = '%s_%s_rel' % tuple(tables)`|
|INV-01.01.06.07.04/Informe.md:27|`sale/product_template.py:55-60`|addons_sale_models_product_template.py|ProductTemplate|`optional_product_ids = fields.Many2many(`|`string="Optional Products",`|
|INV-01.01.06.07.04/Informe.md:28|`reg:519-522`|orm_registry.py|_setup_models__|`for fields in self.many2many_relations.values():`|`fields.discard(pair)`|
|INV-01.01.06.07.04/Informe.md:29|`:1365-1371`|orm_fields_relational.py|Many2many|`def setup_inverses(self, registry, inverses):`|`inverses.add(field, self)`|
|INV-01.01.06.07.04/Informe.md:31|`ir_model:644-646`|addons_base_models_ir_model.py|IrModelFields|`relation_table = fields.Char(help="Used for custom many2many fields to`|`column2 = fields.Char(string="Column 2", help="Column referring to the`|
|INV-01.01.06.07.04/Informe.md:31|`ir_model:929-937`|addons_base_models_ir_model.py|IrModelFields|`def _custom_many2many_names(self, model_name, comodel_name):`|`return (table, '%s_id' % rel1, '%s_id' % rel2)`|
|INV-01.01.06.07.04/Informe.md:31|`ir_model:951-968`|addons_base_models_ir_model.py|IrModelFields|`@api.onchange('relation_table')`|`}}`|
|INV-01.01.06.07.04/Informe.md:35|`:1373-1415`|orm_fields_relational.py|Many2many|`def update_db(self, model, columns):`|`model.pool.post_init(self.update_db_foreign_keys, model)`|
|INV-01.01.06.07.04/Informe.md:36|`:1378-1380`|orm_fields_relational.py|update_db|`if not self.manual:`|`model, self.relation, self._module)`|
|INV-01.01.06.07.04/Informe.md:37|`:1384-1388`|orm_fields_relational.py|update_db|`""" CREATE TABLE %(rel)s (%(id1)s INTEGER NOT NULL,`|`CREATE INDEX ON %(rel)s (%(id2)s, %(id1)s); """,`|
|INV-01.01.06.07.04/Informe.md:38|`:1395`|orm_fields_relational.py|update_db|`model.pool.post_init(self.update_db_foreign_keys, model)`|`model.pool.post_init(self.update_db_foreign_keys, model)`|
|INV-01.01.06.07.04/Informe.md:38|`:1415`|orm_fields_relational.py|update_db|`model.pool.post_init(self.update_db_foreign_keys, model)`|`model.pool.post_init(self.update_db_foreign_keys, model)`|
|INV-01.01.06.07.04/Informe.md:38|`:1404-1413`|orm_fields_relational.py|update_db|`if to_compute and self.compute:`|`model.env.add_to_compute(self, records)`|
|INV-01.01.06.07.04/Informe.md:40|`:1382-1393`|orm_fields_relational.py|update_db|`if not sql.table_exists(cr, self.relation):`|`))`|
|INV-01.01.06.07.04/Informe.md:42|`:1417-1429`|orm_fields_relational.py|Many2many|`def update_db_foreign_keys(self, model):`|`)`|
|INV-01.01.06.07.04/Informe.md:44|`reg:1015-1052`|orm_registry.py|Registry|`def check_foreign_keys(self, cr: Cursor) -> None:`|` `|
|INV-01.01.06.07.04/Informe.md:48|`:1431-1458`|orm_fields_relational.py|Many2many|`def read(self, records):`|`self._insert_cache(records, values)`|
|INV-01.01.06.07.04/Informe.md:59|`:625-690`|orm_fields_relational.py|_RelationalMulti|`def convert_to_cache(self, value, records, validate=True):`|`raise ValueError("Wrong value for %s: %s" % (self, value))`|
|INV-01.01.06.07.04/Informe.md:59|`:1538-1542`|orm_fields_relational.py|write_batch|`if is_real:`|`relation_add(recs._ids, line_id)`|
|INV-01.01.06.07.04/Informe.md:59|`:1562-1569`|orm_fields_relational.py|write_batch|`if not is_real and line_id:`|`relation_add(recs._ids, line_id)`|
|INV-01.01.06.07.04/Informe.md:59|`:1574-1575`|orm_fields_relational.py|write_batch|`if not is_real:`|`line_ids = OrderedSet(line_id and NewId(line_id) for line_id in line_i`|
|INV-01.01.06.07.04/Informe.md:59|`:1601-1609`|orm_fields_relational.py|write_batch|`if new_relation == old_relation:`|`self._update_cache(record, new_ids)`|
|INV-01.01.06.07.04/Informe.md:59|`:1342-1343`|orm_fields_relational.py|_setup_relation|`else:`|`self.relation = self.column1 = self.column2 = None`|
|INV-01.01.06.07.04/Informe.md:59|`:1615`|orm_fields_relational.py|write_batch|`if is_real and self.store:`|`if is_real and self.store:`|
|INV-01.01.06.07.04/Informe.md:63|`:1460-1707`|orm_fields_relational.py|Many2many|`def write_batch(self, records_commands_list, create=False):`|`model.env[model_name].browse(ids).modified(field_names)`|
|INV-01.01.06.07.04/Informe.md:63|`:793-806`|orm_fields_relational.py|_RelationalMulti|`def create(self, record_values: list[tuple[BaseModel, typing.Any]]) ->`|` `|
|INV-01.01.06.07.04/Informe.md:64|`:1487-1496`|orm_fields_relational.py|write_batch|`relation_records = records.sudo() if self.store else records`|`new_relation = {x: OrderedSet(ys) for x, ys in old_relation.items()}`|
|INV-01.01.06.07.04/Informe.md:65|`:1497-1501`|orm_fields_relational.py|write_batch|`inaccessible_coids = (`|`)`|
|INV-01.01.06.07.04/Informe.md:66|`:1505-1531`|orm_fields_relational.py|write_batch|`def relation_add(xs, y):`|`ys1.difference_update(ys)`|
|INV-01.01.06.07.04/Informe.md:67|`:1533-1587`|orm_fields_relational.py|write_batch|`for recs, commands in records_commands_list:`|`relation_delete(to_delete)`|
|INV-01.01.06.07.04/Informe.md:67|`:1584-1587`|orm_fields_relational.py|write_batch|`if to_delete:`|`relation_delete(to_delete)`|
|INV-01.01.06.07.04/Informe.md:67|`:1570-1576`|orm_fields_relational.py|write_batch|`elif command[0] in (Command.CLEAR, Command.SET):`|`relation_set(recs._ids, line_ids)`|
|INV-01.01.06.07.04/Informe.md:68|`:1592-1599`|orm_fields_relational.py|write_batch|`lines = comodel.browse(added_ids)`|`raise ValueError(f"Cannot link inaccessible records in {self} ({comode`|
|INV-01.01.06.07.04/Informe.md:69|`:1615-1633`|orm_fields_relational.py|write_batch|`if is_real and self.store:`|`))`|
|INV-01.01.06.07.04/Informe.md:70|`:1641-1671`|orm_fields_relational.py|write_batch|`if sibling_fields := [`|`field._update_cache(model.browse((id_,)), tuple(value))`|
|INV-01.01.06.07.04/Informe.md:71|`:1673-1702`|orm_fields_relational.py|write_batch|`if inverse_fields := registry.field_inverses[self]:`|`field._update_cache(comodel.browse((coid,)), tuple(value))`|
|INV-01.01.06.07.04/Informe.md:72|`:1704-1707`|orm_fields_relational.py|write_batch|`# trigger the recomputation of fields that depend on the inverse`|`model.env[model_name].browse(ids).modified(field_names)`|
|INV-01.01.06.07.04/Informe.md:74|`:1527`|orm_fields_relational.py|relation_delete|`# the pairs (x, y) have been cascade-deleted from relation`|`# the pairs (x, y) have been cascade-deleted from relation`|
|INV-01.01.06.07.04/Informe.md:79|`:849-850`|orm_fields_relational.py|condition_to_sql|`if not self.store:`|`raise ValueError(f"Cannot convert {self} to SQL because it is not stor`|
|INV-01.01.06.07.04/Informe.md:79|`:852-854`|orm_fields_relational.py|condition_to_sql|`assert operator in ('any', 'not any', 'any!', 'not any!'), \`|`exists = operator in ('any', 'any!')`|
|INV-01.01.06.07.04/Informe.md:79|`:1769-1794`|orm_fields_relational.py|Many2many|`def _condition_to_sql_relational(self, table: TableSQL, exists: bool, `|`)`|
|INV-01.01.06.07.04/Informe.md:79|`:1709-1767`|orm_fields_relational.py|Many2many|`def join(self, table: TableSQL, kind='LEFT JOIN', *, only_ids: bool = `|`return coalias`|
|INV-01.01.06.07.04/Informe.md:79|`:1713-1726`|orm_fields_relational.py|join|`if not self.store:`|`raise ValueError(f"Cannot join a non-stored many2many field: {self!r}"`|
|INV-01.01.06.07.04/Informe.md:79|`sale_order.py:812`|addons_sale_models_sale_order.py|SaleOrder|`def _search_invoice_ids(self, operator, value):`|`def _search_invoice_ids(self, operator, value):`|
|INV-01.01.06.07.04/Informe.md:85|`res_partner.py:343-344`|addons_base_models_res_partner.py|ResPartner|`category_id: ResPartnerCategory = fields.Many2many('res.partner.catego`|`column2='category_id', string='Tags', default=_default_category)`|
|INV-01.01.06.07.04/Informe.md:85|`:1327-1333`|orm_fields_relational.py|_setup_relation|`if not self.relation:`|`self.relation = '%s_%s_rel' % tuple(tables)`|
|INV-01.01.06.07.04/Informe.md:86|`sale_order_line.py:330-337`|addons_sale_models_sale_order_line.py|SaleOrderLine|`invoice_lines = fields.Many2many(`|`)`|
|INV-01.01.06.07.04/Informe.md:86|`account_move_line.py:12-20`|addons_sale_models_account_move_line.py|AccountMoveLine|`sale_line_ids = fields.Many2many(`|`)`|
|INV-01.01.06.07.04/Informe.md:86|`sale_order.py:842`|addons_sale_models_sale_order.py|_search_invoice_ids|`JOIN sale_order_line_invoice_rel soli_rel ON soli_rel.order_line_id = `|`JOIN sale_order_line_invoice_rel soli_rel ON soli_rel.order_line_id = `|
|INV-01.01.06.07.04/Informe.md:86|`sale_subscription/sale_order.py:461`|addons_sale_subscription_models_sale_order.py|_get_invoiced|`JOIN sale_order_line_invoice_rel solam ON sol.id = solam.order_line_id`|`JOIN sale_order_line_invoice_rel solam ON sol.id = solam.order_line_id`|
|INV-01.01.06.07.04/Informe.md:86|`sale_subscription/sale_order.py:2059`|addons_sale_subscription_models_sale_order.py|_get_unpaid_subscriptions|`JOIN sale_order_line_invoice_rel rel ON rel.order_line_id = sol.id`|`JOIN sale_order_line_invoice_rel rel ON rel.order_line_id = sol.id`|
|INV-01.01.06.07.04/Informe.md:86|`sale_renting_intrastat/account_intrastat_report.py:18`|addons_sale_renting_intrastat_models_account_intrastat_report.py|_get_intrastat_report_query|`FROM sale_order_line_invoice_rel solam`|`FROM sale_order_line_invoice_rel solam`|
|INV-01.01.06.07.04/Informe.md:86|`sale_renting_intrastat/account_intrastat_report.py:23`|addons_sale_renting_intrastat_models_account_intrastat_report.py|_get_intrastat_report_query|`FROM sale_order_line_invoice_rel solam`|`FROM sale_order_line_invoice_rel solam`|
|INV-01.01.06.07.04/Informe.md:87|`sale_order.py:360-366`|addons_sale_models_sale_order.py|SaleOrder|`invoice_ids = fields.Many2many(`|`)`|
|INV-01.01.06.07.04/Informe.md:88|`sale/product_template.py:55-60`|addons_sale_models_product_template.py|ProductTemplate|`optional_product_ids = fields.Many2many(`|`string="Optional Products",`|
|INV-01.01.06.07.04/Informe.md:89|`sale_order.py:454-456`|addons_sale_models_sale_order.py|SaleOrder|`duplicated_order_ids = fields.Many2many(`|`)`|
|INV-01.01.06.07.04/Informe.md:98|`:1350-1360`|orm_fields_relational.py|_setup_relation|`if (`|`continue`|
|INV-01.01.06.07.04/Informe.md:99|`:1365-1371`|orm_fields_relational.py|Many2many|`def setup_inverses(self, registry, inverses):`|`inverses.add(field, self)`|
|INV-01.01.06.07.04/Informe.md:100|`:1663-1671`|orm_fields_relational.py|write_batch|`domain = field.get_comodel_domain(model).optimize_dynamic(comodel)`|`field._update_cache(model.browse((id_,)), tuple(value))`|
|INV-01.01.06.07.04/Informe.md:100|`:1691-1702`|orm_fields_relational.py|write_batch|`domain = field.get_comodel_domain(comodel).optimize_dynamic(model)`|`field._update_cache(comodel.browse((coid,)), tuple(value))`|
|INV-01.01.06.07.04/Matriz.md:7|`:1342-1343`|orm_fields_relational.py|_setup_relation|`else:`|`self.relation = self.column1 = self.column2 = None`|
|INV-01.01.06.07.04/Matriz.md:7|`:849-850`|orm_fields_relational.py|condition_to_sql|`if not self.store:`|`raise ValueError(f"Cannot convert {self} to SQL because it is not stor`|
|INV-01.01.06.07.04/Matriz.md:8|`:1327-1333`|orm_fields_relational.py|_setup_relation|`if not self.relation:`|`self.relation = '%s_%s_rel' % tuple(tables)`|
|INV-01.01.06.07.04/Matriz.md:9|`:1336-1339`|orm_fields_relational.py|_setup_relation|`if not self.column1:`|`self.column2 = '%s_id' % comodel._table`|
|INV-01.01.06.07.04/Matriz.md:10|`:1315-1320`|orm_fields_relational.py|_setup_relation|`if self.ondelete not in ('cascade', 'restrict'):`|`)`|
|INV-01.01.06.07.04/Matriz.md:10|`:1425-1429`|orm_fields_relational.py|update_db_foreign_keys|`if comodel._is_an_ordinary_table():`|`)`|
|INV-01.01.06.07.04/Matriz.md:11|`:1421-1424`|orm_fields_relational.py|update_db_foreign_keys|`model.pool.add_foreign_key(`|`)`|
|INV-01.01.06.07.04/Matriz.md:12|`:1420`|orm_fields_relational.py|update_db_foreign_keys|`if model._is_an_ordinary_table():`|`if model._is_an_ordinary_table():`|
|INV-01.01.06.07.04/Matriz.md:12|`:1425`|orm_fields_relational.py|update_db_foreign_keys|`if comodel._is_an_ordinary_table():`|`if comodel._is_an_ordinary_table():`|
|INV-01.01.06.07.04/Matriz.md:13|`:1384-1388`|orm_fields_relational.py|update_db|`""" CREATE TABLE %(rel)s (%(id1)s INTEGER NOT NULL,`|`CREATE INDEX ON %(rel)s (%(id2)s, %(id1)s); """,`|
|INV-01.01.06.07.04/Matriz.md:14|`:1350-1360`|orm_fields_relational.py|_setup_relation|`if (`|`continue`|
|INV-01.01.06.07.04/Matriz.md:15|`:1365-1371`|orm_fields_relational.py|Many2many|`def setup_inverses(self, registry, inverses):`|`inverses.add(field, self)`|
|INV-01.01.06.07.04/Matriz.md:16|`:1361-1362`|orm_fields_relational.py|_setup_relation|`msg = "Many2many fields %s and %s use the same table and columns"`|`raise TypeError(msg % (self, field))`|
|INV-01.01.06.07.04/Matriz.md:17|`:1431-1458`|orm_fields_relational.py|Many2many|`def read(self, records):`|`self._insert_cache(records, values)`|
|INV-01.01.06.07.04/Matriz.md:18|`:692-725`|orm_fields_relational.py|_RelationalMulti|`def convert_to_record(self, value, record: BaseModel):`|`return corecords`|
|INV-01.01.06.07.04/Matriz.md:19|`:1497-1520`|orm_fields_relational.py|write_batch|`inaccessible_coids = (`|`new_relation[x] = OrderedSet(ys) | (new_relation[x] & inaccessible_coi`|
|INV-01.01.06.07.04/Matriz.md:19|`:1525-1531`|orm_fields_relational.py|write_batch|`def relation_delete(ys):`|`ys1.difference_update(ys)`|
|INV-01.01.06.07.04/Matriz.md:20|`:1487-1496`|orm_fields_relational.py|write_batch|`relation_records = records.sudo() if self.store else records`|`new_relation = {x: OrderedSet(ys) for x, ys in old_relation.items()}`|
|INV-01.01.06.07.04/Matriz.md:20|`:1607-1608`|orm_fields_relational.py|write_batch|`if old_inactive_relation is not None:`|`new_ids += tuple(old_inactive_relation[record.id])`|
|INV-01.01.06.07.04/Matriz.md:21|`:1592-1599`|orm_fields_relational.py|write_batch|`lines = comodel.browse(added_ids)`|`raise ValueError(f"Cannot link inaccessible records in {self} ({comode`|
|INV-01.01.06.07.04/Matriz.md:22|`:1584-1587`|orm_fields_relational.py|write_batch|`if to_delete:`|`relation_delete(to_delete)`|
|INV-01.01.06.07.04/Matriz.md:22|`:1527`|orm_fields_relational.py|relation_delete|`# the pairs (x, y) have been cascade-deleted from relation`|`# the pairs (x, y) have been cascade-deleted from relation`|
|INV-01.01.06.07.04/Matriz.md:23|`:1615-1633`|orm_fields_relational.py|write_batch|`if is_real and self.store:`|`))`|
|INV-01.01.06.07.04/Matriz.md:24|`:1641-1707`|orm_fields_relational.py|write_batch|`if sibling_fields := [`|`model.env[model_name].browse(ids).modified(field_names)`|
|INV-01.01.06.07.04/Matriz.md:25|`:1615`|orm_fields_relational.py|write_batch|`if is_real and self.store:`|`if is_real and self.store:`|
|INV-01.01.06.07.04/Matriz.md:26|`:1538-1542`|orm_fields_relational.py|write_batch|`if is_real:`|`relation_add(recs._ids, line_id)`|
|INV-01.01.06.07.04/Matriz.md:26|`:1574-1575`|orm_fields_relational.py|write_batch|`if not is_real:`|`line_ids = OrderedSet(line_id and NewId(line_id) for line_id in line_i`|
|INV-01.01.06.07.04/Matriz.md:27|`ir_model:929-968`|addons_base_models_ir_model.py|IrModelFields|`def _custom_many2many_names(self, model_name, comodel_name):`|`}}`|
|KNOWLEDGE_REGISTER.md:259|`fields_relational.py:1310-1363`|orm_fields_relational.py|Many2many|`def _setup_relation(self, model: BaseModel):`|`fields.add((self.model_name, self.name))`|
|KNOWLEDGE_REGISTER.md:260|`fields_relational.py:1345-1371`|orm_fields_relational.py|_setup_relation|`if self.relation:`|`inverses.add(field, self)`|
|KNOWLEDGE_REGISTER.md:261|`fields_relational.py:1373-1429`|orm_fields_relational.py|Many2many|`def update_db(self, model, columns):`|`)`|
|KNOWLEDGE_REGISTER.md:262|`fields_relational.py:1431-1458`|orm_fields_relational.py|Many2many|`def read(self, records):`|`self._insert_cache(records, values)`|
|KNOWLEDGE_REGISTER.md:263|`fields_relational.py:1460-1707`|orm_fields_relational.py|Many2many|`def write_batch(self, records_commands_list, create=False):`|`model.env[model_name].browse(ids).modified(field_names)`|
|KNOWLEDGE_REGISTER.md:264|`sale_order_line.py:330-337`|addons_sale_models_sale_order_line.py|SaleOrderLine|`invoice_lines = fields.Many2many(`|`)`|
|KNOWLEDGE_REGISTER.md:264|`account_move_line.py:12-20`|addons_sale_models_account_move_line.py|AccountMoveLine|`sale_line_ids = fields.Many2many(`|`)`|
|KNOWLEDGE_REGISTER.md:264|`sale_order.py:842`|addons_sale_models_sale_order.py|_search_invoice_ids|`JOIN sale_order_line_invoice_rel soli_rel ON soli_rel.order_line_id = `|`JOIN sale_order_line_invoice_rel soli_rel ON soli_rel.order_line_id = `|

Referencias no resueltas: 0
