# Verificación de referencias de línea · 06.07.06

Generado por `verificar_referencias.py`. Cada fila: documento:línea, referencia, archivo, texto de la primera y última línea citadas. La coincidencia con la afirmación se revisó manualmente.

|Documento|Referencia|Archivo|Función contenedora|Primera línea|Última línea|
|---|---|---|---|---|---|
|INV-01.01.06.07.06/Informe.md:15|`:269-279`|orm_fields_relational.py|setup_nonrelated|`if not self.ondelete:`|`self.ondelete = 'restrict' if self.required else 'set null'`|
|INV-01.01.06.07.06/Informe.md:15|`:280-285`|orm_fields_relational.py|setup_nonrelated|`if self.ondelete == 'set null' and self.required:`|`)`|
|INV-01.01.06.07.06/Informe.md:15|`:286-291`|orm_fields_relational.py|setup_nonrelated|`if self.ondelete == 'restrict' and self.comodel_name in IR_MODELS:`|`)`|
|INV-01.01.06.07.06/Informe.md:16|`:299-317`|orm_fields_relational.py|Many2one|`def update_db_column(self, model, column):`|`)`|
|INV-01.01.06.07.06/Informe.md:16|`:307-312`|orm_fields_relational.py|update_db_foreign_key|`# foreign keys do not work on views, and users can define custom model`|`return`|
|INV-01.01.06.07.06/Informe.md:17|`:1417-1429`|orm_fields_relational.py|Many2many|`def update_db_foreign_keys(self, model):`|`)`|
|INV-01.01.06.07.06/Informe.md:17|`:1384-1388`|orm_fields_relational.py|update_db|`""" CREATE TABLE %(rel)s (%(id1)s INTEGER NOT NULL,`|`CREATE INDEX ON %(rel)s (%(id2)s, %(id1)s); """,`|
|INV-01.01.06.07.06/Informe.md:17|`:1618`|orm_fields_relational.py|write_batch|`"INSERT INTO %s (%s, %s) SELECT * FROM UNNEST(%s, %s) ON CONFLICT DO N`|`"INSERT INTO %s (%s, %s) SELECT * FROM UNNEST(%s, %s) ON CONFLICT DO N`|
|INV-01.01.06.07.06/Informe.md:19|`models:3658-3803`|orm_models.py|BaseModel|`def unlink(self) -> typing.Literal[True]:`|`return True`|
|INV-01.01.06.07.06/Informe.md:20|`models:3741-3784`|orm_models.py|unlink|`# on delete set null/restrict for jsonb company dependent many2one`|`))`|
|INV-01.01.06.07.06/Informe.md:20|`models:3729-3739`|orm_models.py|unlink|`# don't allow fallback value in ir.default for many2one company depend`|`raise UserError(_('Unable to delete %(record)s because it is used as t`|
|INV-01.01.06.07.06/Informe.md:21|`reg:880-906`|orm_registry.py|Registry|`def check_null_constraints(self, cr: Cursor) -> None:`|`self.not_null_fields.add(field)`|
|INV-01.01.06.07.06/Informe.md:21|`reg:904`|orm_registry.py|check_null_constraints|`_schema.warning("Missing not-null constraint on %s", field)`|`_schema.warning("Missing not-null constraint on %s", field)`|
|INV-01.01.06.07.06/Informe.md:22|`reg:1042-1051`|orm_registry.py|check_foreign_keys|`spec = existing.get(key)`|`model.env['ir.model.constraint']._reflect_constraint(model, conname, '`|
|INV-01.01.06.07.06/Informe.md:22|`reg:867-868`|orm_registry.py|init_models|`self.check_indexes(cr, model_names)`|`self.check_foreign_keys(cr)`|
|INV-01.01.06.07.06/Informe.md:26|`models:1299-1314`|orm_models.py|BaseModel|`def _validate_fields(self, field_names: Iterable[str], excluded_names:`|`check(records)`|
|INV-01.01.06.07.06/Informe.md:26|`models:3955-3957`|orm_models.py|write|`# validate non-inversed fields first`|`real_recs._validate_fields(vals, inverse_fields)`|
|INV-01.01.06.07.06/Informe.md:26|`models:3986-3987`|orm_models.py|write|`# validate inversed fields`|`real_recs._validate_fields(inverse_fields)`|
|INV-01.01.06.07.06/Informe.md:26|`models:4448`|orm_models.py|_create|`records._validate_fields(name for data in data_list for name in data['`|`records._validate_fields(name for data in data_list for name in data['`|
|INV-01.01.06.07.06/Informe.md:27|`models:2599-2604`|orm_models.py|BaseModel|`def _add_sql_constraints(self):`|`obj.apply_to_database(self)`|
|INV-01.01.06.07.06/Informe.md:27|`models:2606-2622`|orm_models.py|BaseModel|`@api.model`|`return self._sql_error_to_message_generic(exc)`|
|INV-01.01.06.07.06/Informe.md:28|`models:493`|orm_models.py|BaseModel|`_check_company_auto: bool = False`|`_check_company_auto: bool = False`|
|INV-01.01.06.07.06/Informe.md:28|`models:3989-3990`|orm_models.py|write|`if self._check_company_auto:`|`self._check_company(list(vals))`|
|INV-01.01.06.07.06/Informe.md:28|`models:4232-4233`|orm_models.py|create|`if self._check_company_auto:`|`records._check_company()`|
|INV-01.01.06.07.06/Informe.md:28|`models:3339-3349`|orm_models.py|BaseModel|`def _check_company_domain(self, companies) -> Domain:`|`return Domain('company_id', 'in', to_record_ids(companies) + [False])`|
|INV-01.01.06.07.06/Informe.md:28|`models:3400`|orm_models.py|_check_company|`corecords = record.sudo()[name]`|`corecords = record.sudo()[name]`|
|INV-01.01.06.07.06/Informe.md:30|`:269-279`|orm_fields_relational.py|setup_nonrelated|`if not self.ondelete:`|`self.ondelete = 'restrict' if self.required else 'set null'`|
|INV-01.01.06.07.06/Informe.md:31|`models:3667`|orm_models.py|unlink|`self.check_access('unlink')`|`self.check_access('unlink')`|
|INV-01.01.06.07.06/Informe.md:34|`models:3658-3803`|orm_models.py|BaseModel|`def unlink(self) -> typing.Literal[True]:`|`return True`|
|INV-01.01.06.07.06/Informe.md:57|`sale_order.py:1490-1499`|addons_sale_models_sale_order.py|SaleOrder|`@api.ondelete(at_uninstall=False)`|`)`|
|INV-01.01.06.07.06/Informe.md:57|`sale_order_line.py:2008-2016`|addons_sale_models_sale_order_line.py|SaleOrderLine|`@api.ondelete(at_uninstall=False)`|`)`|
|INV-01.01.06.07.06/Informe.md:57|`sale_order_line.py:42-49`|addons_sale_models_sale_order_line.py|SaleOrderLine|`order_id = fields.Many2one(`|`)`|
|INV-01.01.06.07.06/Informe.md:57|`res_partner.py:1087-1096`|addons_base_models_res_partner.py|ResPartner|`@api.ondelete(at_uninstall=False)`|`action_error = users._action_show()`|
|INV-01.01.06.07.06/Informe.md:63|`models:6276-6358`|orm_models.py|BaseModel|`def modified(self, fnames: Collection[str], create: bool = False, befo`|`self.env.add_to_compute(field, records)`|
|INV-01.01.06.07.06/Informe.md:65|`:1365-1371`|orm_fields_relational.py|Many2many|`def setup_inverses(self, registry, inverses):`|`inverses.add(field, self)`|
|INV-01.01.06.07.06/Informe.md:66|`models:3887-3888`|orm_models.py|write|`if self.pool.is_modifying_relations(field):`|`fnames_modifying_relations.append(field.name)`|
|INV-01.01.06.07.06/Informe.md:66|`:1704-1707`|orm_fields_relational.py|write_batch|`# trigger the recomputation of fields that depend on the inverse`|`model.env[model_name].browse(ids).modified(field_names)`|
|INV-01.01.06.07.06/Informe.md:66|`:1641-1702`|orm_fields_relational.py|write_batch|`if sibling_fields := [`|`field._update_cache(comodel.browse((coid,)), tuple(value))`|
|INV-01.01.06.07.06/Informe.md:74|`sale_order_line.py:42-49`|addons_sale_models_sale_order_line.py|SaleOrderLine|`order_id = fields.Many2one(`|`)`|
|INV-01.01.06.07.06/Informe.md:75|`res_partner.py:303`|addons_base_models_res_partner.py|ResPartner|`parent_id: ResPartner = fields.Many2one('res.partner', string='Related`|`parent_id: ResPartner = fields.Many2one('res.partner', string='Related`|
|INV-01.01.06.07.06/Informe.md:75|`:269-279`|orm_fields_relational.py|setup_nonrelated|`if not self.ondelete:`|`self.ondelete = 'restrict' if self.required else 'set null'`|
|INV-01.01.06.07.06/Informe.md:75|`res_partner.py:306`|addons_base_models_res_partner.py|ResPartner|`child_ids: ResPartner = fields.One2many('res.partner', 'parent_id', st`|`child_ids: ResPartner = fields.One2many('res.partner', 'parent_id', st`|
|INV-01.01.06.07.06/Informe.md:78|`res_partner.py:242`|addons_base_models_res_partner.py|ResPartnerCategory|`parent_id: ResPartnerCategory = fields.Many2one('res.partner.category'`|`parent_id: ResPartnerCategory = fields.Many2one('res.partner.category'`|
|INV-01.01.06.07.06/Matriz_integridad.md:7|`:269-279`|orm_fields_relational.py|setup_nonrelated|`if not self.ondelete:`|`self.ondelete = 'restrict' if self.required else 'set null'`|
|INV-01.01.06.07.06/Matriz_integridad.md:8|`:280-285`|orm_fields_relational.py|setup_nonrelated|`if self.ondelete == 'set null' and self.required:`|`)`|
|INV-01.01.06.07.06/Matriz_integridad.md:9|`:286-291`|orm_fields_relational.py|setup_nonrelated|`if self.ondelete == 'restrict' and self.comodel_name in IR_MODELS:`|`)`|
|INV-01.01.06.07.06/Matriz_integridad.md:10|`:299-317`|orm_fields_relational.py|Many2one|`def update_db_column(self, model, column):`|`)`|
|INV-01.01.06.07.06/Matriz_integridad.md:11|`reg:1042-1051`|orm_registry.py|check_foreign_keys|`spec = existing.get(key)`|`model.env['ir.model.constraint']._reflect_constraint(model, conname, '`|
|INV-01.01.06.07.06/Matriz_integridad.md:12|`reg:880-906`|orm_registry.py|Registry|`def check_null_constraints(self, cr: Cursor) -> None:`|`self.not_null_fields.add(field)`|
|INV-01.01.06.07.06/Matriz_integridad.md:13|`:1417-1429`|orm_fields_relational.py|Many2many|`def update_db_foreign_keys(self, model):`|`)`|
|INV-01.01.06.07.06/Matriz_integridad.md:14|`:1384-1388`|orm_fields_relational.py|update_db|`""" CREATE TABLE %(rel)s (%(id1)s INTEGER NOT NULL,`|`CREATE INDEX ON %(rel)s (%(id2)s, %(id1)s); """,`|
|INV-01.01.06.07.06/Matriz_integridad.md:17|`models:3741-3784`|orm_models.py|unlink|`# on delete set null/restrict for jsonb company dependent many2one`|`))`|
|INV-01.01.06.07.06/Matriz_integridad.md:18|`models:3729-3739`|orm_models.py|unlink|`# don't allow fallback value in ir.default for many2one company depend`|`raise UserError(_('Unable to delete %(record)s because it is used as t`|
|INV-01.01.06.07.06/Matriz_integridad.md:19|`models:1299-1314`|orm_models.py|BaseModel|`def _validate_fields(self, field_names: Iterable[str], excluded_names:`|`check(records)`|
|INV-01.01.06.07.06/Matriz_integridad.md:20|`models:2599-2604`|orm_models.py|BaseModel|`def _add_sql_constraints(self):`|`obj.apply_to_database(self)`|
|INV-01.01.06.07.06/Matriz_integridad.md:21|`models:3339-3349`|orm_models.py|BaseModel|`def _check_company_domain(self, companies) -> Domain:`|`return Domain('company_id', 'in', to_record_ids(companies) + [False])`|
|INV-01.01.06.07.06/Matriz_efectos.md:7|`models:3658-3803`|orm_models.py|BaseModel|`def unlink(self) -> typing.Literal[True]:`|`return True`|
|INV-01.01.06.07.06/Matriz_efectos.md:12|`:1615-1633`|orm_fields_relational.py|write_batch|`if is_real and self.store:`|`))`|
|INV-01.01.06.07.06/Matriz_efectos.md:12|`:1704-1707`|orm_fields_relational.py|write_batch|`# trigger the recomputation of fields that depend on the inverse`|`model.env[model_name].browse(ids).modified(field_names)`|
|INV-01.01.06.07.06/Matriz_efectos.md:12|`:1641-1702`|orm_fields_relational.py|write_batch|`if sibling_fields := [`|`field._update_cache(comodel.browse((coid,)), tuple(value))`|
|INV-01.01.06.07.06/Matriz_efectos.md:12|`:1592-1599`|orm_fields_relational.py|write_batch|`lines = comodel.browse(added_ids)`|`raise ValueError(f"Cannot link inaccessible records in {self} ({comode`|
|INV-01.01.06.07.06/Matriz_efectos.md:13|`:1059-1063`|orm_fields_relational.py|write_batch|`def unlink(lines):`|`lines[inverse] = False`|
|INV-01.01.06.07.06/Matriz_efectos.md:14|`:1063`|orm_fields_relational.py|unlink|`lines[inverse] = False`|`lines[inverse] = False`|
|INV-01.01.06.07.06/Matriz_efectos.md:20|`models:3887-3888`|orm_models.py|write|`if self.pool.is_modifying_relations(field):`|`fnames_modifying_relations.append(field.name)`|
|INV-01.01.06.07.06/Matriz_efectos.md:21|`models:6408-6442`|orm_models.py|_modified_triggers|`for invf in inverses:`|`records |= cache_records.filtered(lambda r: not set(r[field.name]._ids`|
|INV-01.01.06.07.06/Matriz_efectos.md:22|`models:6396-6404`|orm_models.py|_modified_triggers|`if create and field.type in ('many2one', 'many2one_reference'):`|`continue`|
|INV-01.01.06.07.06/Matriz_efectos.md:23|`models:6350-6352`|orm_models.py|modified|`# Don't force the recomputation of compute fields which are`|`field._invalidate_cache(self.env, records._ids)`|
|INV-01.01.06.07.06/Matriz_efectos.md:24|`models:6380`|orm_models.py|_modified|`return self.sudo().with_context(active_test=False)._modified_triggers(`|`return self.sudo().with_context(active_test=False)._modified_triggers(`|
|INV-01.01.06.07.06/Inventario.md:3|`:493`|orm_fields_relational.py|condition_to_sql|`positive = operator in ('any', 'any!')`|`positive = operator in ('any', 'any!')`|
|INV-01.01.06.07.06/Inventario.md:3|`:880-906`|orm_fields_relational.py|condition_to_sql|`domain = field_domain.optimize_full(comodel)`|` ``comodel_name` ``|
|INV-01.01.06.07.06/Inventario.md:3|`:262-317`|orm_fields_relational.py|Many2one|`def setup_nonrelated(self, model):`|`)`|
|INV-01.01.06.07.06/Inventario.md:3|`sale_order.py:1490-1499`|addons_sale_models_sale_order.py|SaleOrder|`@api.ondelete(at_uninstall=False)`|`)`|
|INV-01.01.06.07.06/Inventario.md:3|`sale_order_line.py:42-49`|addons_sale_models_sale_order_line.py|SaleOrderLine|`order_id = fields.Many2one(`|`)`|
|INV-01.01.06.07.06/Inventario.md:3|`res_partner.py:242`|addons_base_models_res_partner.py|ResPartnerCategory|`parent_id: ResPartnerCategory = fields.Many2one('res.partner.category'`|`parent_id: ResPartnerCategory = fields.Many2one('res.partner.category'`|
|KNOWLEDGE_REGISTER.md:289|`fields_relational.py:269-285`|orm_fields_relational.py|setup_nonrelated|`if not self.ondelete:`|`)`|
|KNOWLEDGE_REGISTER.md:290|`reg:1042-1051`|orm_registry.py|check_foreign_keys|`spec = existing.get(key)`|`model.env['ir.model.constraint']._reflect_constraint(model, conname, '`|
|KNOWLEDGE_REGISTER.md:291|`models:3658-3803`|orm_models.py|BaseModel|`def unlink(self) -> typing.Literal[True]:`|`return True`|
|KNOWLEDGE_REGISTER.md:292|`models:3729-3784`|orm_models.py|unlink|`# don't allow fallback value in ir.default for many2one company depend`|`))`|
|KNOWLEDGE_REGISTER.md:293|`models:1299-1314`|orm_models.py|BaseModel|`def _validate_fields(self, field_names: Iterable[str], excluded_names:`|`check(records)`|
|KNOWLEDGE_REGISTER.md:294|`models:6276-6358`|orm_models.py|BaseModel|`def modified(self, fnames: Collection[str], create: bool = False, befo`|`self.env.add_to_compute(field, records)`|

Referencias no resueltas: 0
