# Verificación de referencias de línea · 06.07.01–06.07.03

Generado por `verificar_referencias.py`. Cada fila: documento:línea, referencia, archivo, texto de la primera y última línea citadas. La coincidencia con la afirmación se revisó manualmente.

|Documento|Referencia|Archivo|Función contenedora|Primera línea|Última línea|
|---|---|---|---|---|---|
|INV-01.01.06.07.01/Informe.md:11|`fields_relational.py:32-36`|orm_fields_relational.py|-|`class _Relational(Field[BaseModel]):`|`domain: DomainType = []         # domain for searching values`|
|INV-01.01.06.07.01/Informe.md:11|`registry.py:603-609`|orm_registry.py|Registry|`def field_inverses(self) -> Collector[Field, Field]:`|`return result`|
|INV-01.01.06.07.01/Informe.md:12|`:326-349`|orm_fields_relational.py|Many2one|`def convert_to_cache(self, value, records, validate=True):`|`return id_`|
|INV-01.01.06.07.01/Informe.md:12|`:591-593`|orm_fields_relational.py|_RelationalMulti|`# Important: the cache contains the ids of all the records in the rela`|`# convert_to_record(), depending on the context.`|
|INV-01.01.06.07.01/Informe.md:12|`:625-690`|orm_fields_relational.py|_RelationalMulti|`def convert_to_cache(self, value, records, validate=True):`|`raise ValueError("Wrong value for %s: %s" % (self, value))`|
|INV-01.01.06.07.01/Informe.md:12|`:351-355`|orm_fields_relational.py|Many2one|`def convert_to_record(self, value, record):`|`return record.pool[self.comodel_name](record.env, ids, prefetch_ids)`|
|INV-01.01.06.07.01/Informe.md:13|`:240`|orm_fields_relational.py|Many2one|`_column_type = ('int4', 'int4')`|`_column_type = ('int4', 'int4')`|
|INV-01.01.06.07.01/Informe.md:13|`:303-318`|orm_fields_relational.py|Many2one|`def update_db_foreign_key(self, model, column):`|` `|
|INV-01.01.06.07.01/Informe.md:13|`fields.py:272`|orm_fields.py|Field|`_column_type: tuple[str, str] | None = None`|`_column_type: tuple[str, str] | None = None`|
|INV-01.01.06.07.01/Informe.md:13|`:1001-1028`|orm_fields_relational.py|One2many|`def read(self, records):`|`# store result in cache`|
|INV-01.01.06.07.01/Informe.md:13|`:1286-1288`|orm_fields_relational.py|Many2many|`column1: str | None = None          # column of table referring to mod`|`ondelete: OnDelete | None = 'cascade'  # optional ondelete for the col`|
|INV-01.01.06.07.01/Informe.md:13|`:1373-1430`|orm_fields_relational.py|Many2many|`def update_db(self, model, columns):`|` `|
|INV-01.01.06.07.01/Informe.md:14|`fields_reference.py:13`|orm_fields_reference.py|-|`class Reference(Selection):`|`class Reference(Selection):`|
|INV-01.01.06.07.01/Informe.md:14|`:946-959`|orm_fields_relational.py|One2many|`def setup_inverses(self, registry, inverses):`|`inverses.add(invf, self)`|
|INV-01.01.06.07.01/Informe.md:14|`:974-981`|orm_fields_relational.py|One2many|`def _additional_domain(self, env) -> Domain:`|` `|
|INV-01.01.06.07.01/Informe.md:20|`:1347-1362`|orm_fields_relational.py|_setup_relation|`fields = model.pool.many2many_relations[self.relation, self.column1, s`|`raise TypeError(msg % (self, field))`|
|INV-01.01.06.07.01/Informe.md:21|`sale_order.py:360-366`|addons_sale_models_sale_order.py|SaleOrder|`invoice_ids = fields.Many2many(`|`)`|
|INV-01.01.06.07.01/Informe.md:22|`:83-86`|orm_fields_relational.py|_Relational|`def setup_nonrelated(self, model):`|`f"Field {self} with unknown comodel_name {self.comodel_name or '???'!r`|
|INV-01.01.06.07.01/Informe.md:22|`:118`|orm_fields_relational.py|_Relational|`_related_comodel_name = property(attrgetter('comodel_name'))`|`_related_comodel_name = property(attrgetter('comodel_name'))`|
|INV-01.01.06.07.01/Informe.md:23|`:946-959`|orm_fields_relational.py|One2many|`def setup_inverses(self, registry, inverses):`|`inverses.add(invf, self)`|
|INV-01.01.06.07.01/Informe.md:23|`:1365-1370`|orm_fields_relational.py|Many2many|`def setup_inverses(self, registry, inverses):`|`inverses.add(self, field)`|
|INV-01.01.06.07.01/Informe.md:24|`:262-290`|orm_fields_relational.py|Many2one|`def setup_nonrelated(self, model):`|`f"supported for this type of field as comodel."`|
|INV-01.01.06.07.01/Informe.md:24|`:1309-1343`|orm_fields_relational.py|setup_nonrelated|` `|`self.relation = self.column1 = self.column2 = None`|
|INV-01.01.06.07.01/Informe.md:24|`:248-260`|orm_fields_relational.py|Many2one|`def _setup_attrs__(self, model_class, name):`|`)`|
|INV-01.01.06.07.01/Informe.md:24|`:974-981`|orm_fields_relational.py|One2many|`def _additional_domain(self, env) -> Domain:`|` `|
|INV-01.01.06.07.01/Informe.md:25|`:323-324`|orm_fields_relational.py|Many2one|`def convert_to_column(self, value, record, values=None, validate=True)`|`return value or None`|
|INV-01.01.06.07.01/Informe.md:25|`:280-285`|orm_fields_relational.py|setup_nonrelated|`if self.ondelete == 'set null' and self.required:`|`)`|
|INV-01.01.06.07.01/Informe.md:41|`:1060`|orm_fields_relational.py|unlink|`if getattr(comodel._fields[inverse], 'ondelete', False) == 'cascade':`|`if getattr(comodel._fields[inverse], 'ondelete', False) == 'cascade':`|
|INV-01.01.06.07.01/Informe.md:41|`:1060-1063`|orm_fields_relational.py|unlink|`if getattr(comodel._fields[inverse], 'ondelete', False) == 'cascade':`|`lines[inverse] = False`|
|INV-01.01.06.07.01/Jerarquia.md:6|`orm_fields.py:90`|orm_fields.py|-|`class Field[T]:`|`class Field[T]:`|
|INV-01.01.06.07.01/Jerarquia.md:6|`orm_fields.py:263`|orm_fields.py|Field|`relational: bool = False            # whether the field is a relationa`|`relational: bool = False            # whether the field is a relationa`|
|INV-01.01.06.07.01/Jerarquia.md:6|`orm_fields.py:272`|orm_fields.py|Field|`_column_type: tuple[str, str] | None = None`|`_column_type: tuple[str, str] | None = None`|
|INV-01.01.06.07.01/Jerarquia.md:7|`fields_relational.py:32`|orm_fields_relational.py|-|`class _Relational(Field[BaseModel]):`|`class _Relational(Field[BaseModel]):`|
|INV-01.01.06.07.01/Jerarquia.md:7|`:34`|orm_fields_relational.py|_Relational|`relational: typing.Literal[True] = True`|`relational: typing.Literal[True] = True`|
|INV-01.01.06.07.01/Jerarquia.md:7|`:35`|orm_fields_relational.py|_Relational|`comodel_name: str = ''`|`comodel_name: str = ''`|
|INV-01.01.06.07.01/Jerarquia.md:8|`:208`|orm_fields_relational.py|-|`class Many2one(_Relational):`|`class Many2one(_Relational):`|
|INV-01.01.06.07.01/Jerarquia.md:8|`:240`|orm_fields_relational.py|Many2one|`_column_type = ('int4', 'int4')`|`_column_type = ('int4', 'int4')`|
|INV-01.01.06.07.01/Jerarquia.md:9|`:586`|orm_fields_relational.py|-|`class _RelationalMulti(_Relational):`|`class _RelationalMulti(_Relational):`|
|INV-01.01.06.07.01/Jerarquia.md:9|`:589`|orm_fields_relational.py|_RelationalMulti|`write_sequence = 20`|`write_sequence = 20`|
|INV-01.01.06.07.01/Jerarquia.md:10|`:898`|orm_fields_relational.py|-|`class One2many(_RelationalMulti):`|`class One2many(_RelationalMulti):`|
|INV-01.01.06.07.01/Jerarquia.md:10|`:923`|orm_fields_relational.py|One2many|`inverse_name: str | None = None     # name of the inverse field`|`inverse_name: str | None = None     # name of the inverse field`|
|INV-01.01.06.07.01/Jerarquia.md:11|`:1241`|orm_fields_relational.py|-|`class Many2many(_RelationalMulti):`|`class Many2many(_RelationalMulti):`|
|INV-01.01.06.07.01/Jerarquia.md:11|`:1286-1288`|orm_fields_relational.py|Many2many|`column1: str | None = None          # column of table referring to mod`|`ondelete: OnDelete | None = 'cascade'  # optional ondelete for the col`|
|INV-01.01.06.07.01/Jerarquia.md:12|`fields_reference.py:58`|orm_fields_reference.py|-|`class Many2oneReference(Integer):`|`class Many2oneReference(Integer):`|
|INV-01.01.06.07.01/Jerarquia.md:13|`fields_reference.py:13`|orm_fields_reference.py|-|`class Reference(Selection):`|`class Reference(Selection):`|
|INV-01.01.06.07.01/Jerarquia.md:20|`fields.py:263`|orm_fields.py|Field|`relational: bool = False            # whether the field is a relationa`|`relational: bool = False            # whether the field is a relationa`|
|INV-01.01.06.07.01/Jerarquia.md:21|`:32-205`|orm_fields_relational.py|-|`class _Relational(Field[BaseModel]):`|`return lambda rec: any(id_ in ids for val in getter(rec) for id_ in va`|
|INV-01.01.06.07.01/Jerarquia.md:21|`:83-89`|orm_fields_relational.py|_Relational|`def setup_nonrelated(self, model):`|`""" Populate ` `inverses` ` with ` `self` ` and its inverse fields. """`|
|INV-01.01.06.07.01/Jerarquia.md:22|`:208-420`|orm_fields_relational.py|-|`class Many2one(_Relational):`|`# update the cache of one2many fields of new corecord`|
|INV-01.01.06.07.01/Jerarquia.md:23|`:586-680`|orm_fields_relational.py|-|`class _RelationalMulti(_Relational):`|`ids.clear()`|
|INV-01.01.06.07.01/Jerarquia.md:24|`:898-1000`|orm_fields_relational.py|-|`class One2many(_RelationalMulti):`|` `|
|INV-01.01.06.07.01/Jerarquia.md:25|`:1241-1430`|orm_fields_relational.py|-|`class Many2many(_RelationalMulti):`|` `|
|INV-01.01.06.07.01/Jerarquia.md:26|`fields_reference.py:58-80`|orm_fields_reference.py|-|`class Many2oneReference(Integer):`|`assert self.model_field in model._fields, \`|
|INV-01.01.06.07.01/Jerarquia.md:27|`fields_reference.py:13-30`|orm_fields_reference.py|-|`class Reference(Selection):`|`return "%s,%s" % (value._name, value.id) if value else None`|
|INV-01.01.06.07.01/Jerarquia.md:31|`registry.py:603-609`|orm_registry.py|Registry|`def field_inverses(self) -> Collector[Field, Field]:`|`return result`|
|INV-01.01.06.07.01/Jerarquia.md:31|`:946-959`|orm_fields_relational.py|One2many|`def setup_inverses(self, registry, inverses):`|`inverses.add(invf, self)`|
|INV-01.01.06.07.01/Jerarquia.md:32|`orm_fields_properties.py:55`|orm_fields_properties.py|Properties|`_column_type = ('jsonb', 'jsonb')`|`_column_type = ('jsonb', 'jsonb')`|
|INV-01.01.06.07.01/Jerarquia.md:32|`fields.py:889-891`|orm_fields.py|Field|`def column_type(self) -> tuple[str, str] | None:`|`return ('jsonb', 'jsonb') if self.company_dependent or self.translate `|
|INV-01.01.06.07.01/Tabla.md:5|`:208`|orm_fields_relational.py|-|`class Many2one(_Relational):`|`class Many2one(_Relational):`|
|INV-01.01.06.07.01/Tabla.md:5|`:898`|orm_fields_relational.py|-|`class One2many(_RelationalMulti):`|`class One2many(_RelationalMulti):`|
|INV-01.01.06.07.01/Tabla.md:5|`:1241`|orm_fields_relational.py|-|`class Many2many(_RelationalMulti):`|`class Many2many(_RelationalMulti):`|
|INV-01.01.06.07.01/Tabla.md:5|`fields_reference.py:13`|orm_fields_reference.py|-|`class Reference(Selection):`|`class Reference(Selection):`|
|INV-01.01.06.07.01/Tabla.md:5|`fields_reference.py:58`|orm_fields_reference.py|-|`class Many2oneReference(Integer):`|`class Many2oneReference(Integer):`|
|INV-01.01.06.07.01/Tabla.md:8|`:240`|orm_fields_relational.py|Many2one|`_column_type = ('int4', 'int4')`|`_column_type = ('int4', 'int4')`|
|INV-01.01.06.07.01/Tabla.md:8|`:303-318`|orm_fields_relational.py|Many2one|`def update_db_foreign_key(self, model, column):`|` `|
|INV-01.01.06.07.01/Tabla.md:8|`:1286-1288`|orm_fields_relational.py|Many2many|`column1: str | None = None          # column of table referring to mod`|`ondelete: OnDelete | None = 'cascade'  # optional ondelete for the col`|
|INV-01.01.06.07.01/Tabla.md:8|`:1373-1430`|orm_fields_relational.py|Many2many|`def update_db(self, model, columns):`|` `|
|INV-01.01.06.07.01/Tabla.md:10|`:326-349`|orm_fields_relational.py|Many2one|`def convert_to_cache(self, value, records, validate=True):`|`return id_`|
|INV-01.01.06.07.01/Tabla.md:11|`:918`|orm_fields_relational.py|One2many|`The attributes ` `comodel_name` ` and ` `inverse_name` ` are mandatory exc`|`The attributes ` `comodel_name` ` and ` `inverse_name` ` are mandatory exc`|
|INV-01.01.06.07.01/Tabla.md:11|`:1365-1370`|orm_fields_relational.py|Many2many|`def setup_inverses(self, registry, inverses):`|`inverses.add(self, field)`|
|INV-01.01.06.07.01/Tabla.md:11|`:974-981`|orm_fields_relational.py|One2many|`def _additional_domain(self, env) -> Domain:`|` `|
|INV-01.01.06.07.01/Tabla.md:12|`:262-290`|orm_fields_relational.py|Many2one|`def setup_nonrelated(self, model):`|`f"supported for this type of field as comodel."`|
|INV-01.01.06.07.01/Tabla.md:12|`:1060-1063`|orm_fields_relational.py|unlink|`if getattr(comodel._fields[inverse], 'ondelete', False) == 'cascade':`|`lines[inverse] = False`|
|INV-01.01.06.07.01/Tabla.md:12|`:1288`|orm_fields_relational.py|Many2many|`ondelete: OnDelete | None = 'cascade'  # optional ondelete for the col`|`ondelete: OnDelete | None = 'cascade'  # optional ondelete for the col`|
|INV-01.01.06.07.01/Tabla.md:18|`sale_order_line.py:42-49`|addons_sale_models_sale_order_line.py|SaleOrderLine|`order_id = fields.Many2one(`|`)`|
|INV-01.01.06.07.01/Tabla.md:19|`sale_order.py:76`|addons_sale_models_sale_order.py|SaleOrder|`partner_id = fields.Many2one(`|`partner_id = fields.Many2one(`|
|INV-01.01.06.07.01/Tabla.md:20|`res_partner.py:303`|addons_base_models_res_partner.py|ResPartner|`parent_id: ResPartner = fields.Many2one('res.partner', string='Related`|`parent_id: ResPartner = fields.Many2one('res.partner', string='Related`|
|INV-01.01.06.07.01/Tabla.md:21|`product_product.py:19`|addons_product_models_product_product.py|ProductProduct|`_inherits = {'product.template': 'product_tmpl_id'}`|`_inherits = {'product.template': 'product_tmpl_id'}`|
|INV-01.01.06.07.01/Tabla.md:21|`product_product.py:61-63`|addons_product_models_product_product.py|ProductProduct|`product_tmpl_id = fields.Many2one(`|`bypass_search_access=True, index=True, ondelete="cascade", required=Tr`|
|INV-01.01.06.07.01/Tabla.md:22|`sale_order.py:339-345`|addons_sale_models_sale_order.py|SaleOrder|`order_line = fields.One2many(`|`)`|
|INV-01.01.06.07.01/Tabla.md:23|`res_partner.py:306`|addons_base_models_res_partner.py|ResPartner|`child_ids: ResPartner = fields.One2many('res.partner', 'parent_id', st`|`child_ids: ResPartner = fields.One2many('res.partner', 'parent_id', st`|
|INV-01.01.06.07.01/Tabla.md:24|`sale_order_line.py:124`|addons_sale_models_sale_order_line.py|SaleOrderLine|`product_custom_attribute_value_ids = fields.One2many(`|`product_custom_attribute_value_ids = fields.One2many(`|
|INV-01.01.06.07.01/Tabla.md:25|`sale_order_line.py:330-334`|addons_sale_models_sale_order_line.py|SaleOrderLine|`invoice_lines = fields.Many2many(`|`column2="invoice_line_id",`|
|INV-01.01.06.07.01/Tabla.md:26|`res_partner.py:343`|addons_base_models_res_partner.py|ResPartner|`category_id: ResPartnerCategory = fields.Many2many('res.partner.catego`|`category_id: ResPartnerCategory = fields.Many2many('res.partner.catego`|
|INV-01.01.06.07.01/Tabla.md:27|`sale_order.py:360-366`|addons_sale_models_sale_order.py|SaleOrder|`invoice_ids = fields.Many2many(`|`)`|
|INV-01.01.06.07.01/Tabla.md:28|`base/ir_attachment.py:614`|addons_base_models_ir_attachment.py|IrAttachment|`res_id = fields.Many2oneReference('Resource ID', model_field='res_mode`|`res_id = fields.Many2oneReference('Resource ID', model_field='res_mode`|
|INV-01.01.06.07.01/Tabla.md:28|`mail/mail_message.py:199`|addons_mail_models_mail_message.py|MailMessage|`res_id = fields.Many2oneReference('Related Document ID', model_field='`|`res_id = fields.Many2oneReference('Related Document ID', model_field='`|
|INV-01.01.06.07.01/Tabla.md:32|`ir_actions.py:670`|addons_base_models_ir_actions.py|IrActionsServer|`resource_ref = fields.Reference(`|`resource_ref = fields.Reference(`|
|INV-01.01.06.07.01/Tabla.md:32|`ir_ui_menu.py:35`|addons_base_models_ir_ui_menu.py|IrUiMenu|`action = fields.Reference(selection=[('ir.actions.report', 'ir.actions`|`action = fields.Reference(selection=[('ir.actions.report', 'ir.actions`|
|INV-01.01.06.07.01/Tabla.md:32|`res_users.py:176`|addons_base_models_res_users.py|ResUsers|`_inherits = {'res.partner': 'partner_id'}`|`_inherits = {'res.partner': 'partner_id'}`|
|INV-01.01.06.07.02/Informe.md:7|`:209-211`|orm_fields_relational.py|Many2one|`""" The value of such a field is a recordset of size 0 (no`|` `|
|INV-01.01.06.07.02/Informe.md:7|`:240`|orm_fields_relational.py|Many2one|`_column_type = ('int4', 'int4')`|`_column_type = ('int4', 'int4')`|
|INV-01.01.06.07.02/Informe.md:7|`:303-318`|orm_fields_relational.py|Many2one|`def update_db_foreign_key(self, model, column):`|` `|
|INV-01.01.06.07.02/Informe.md:7|`:248-260`|orm_fields_relational.py|Many2one|`def _setup_attrs__(self, model_class, name):`|`)`|
|INV-01.01.06.07.02/Informe.md:13|`:212-214`|orm_fields_relational.py|Many2one|`:param str comodel_name: name of the target model`|` `|
|INV-01.01.06.07.02/Informe.md:13|`:83-86`|orm_fields_relational.py|_Relational|`def setup_nonrelated(self, model):`|`f"Field {self} with unknown comodel_name {self.comodel_name or '???'!r`|
|INV-01.01.06.07.02/Informe.md:14|`:262-291`|orm_fields_relational.py|Many2one|`def setup_nonrelated(self, model):`|`)`|
|INV-01.01.06.07.02/Informe.md:14|`:262-291`|orm_fields_relational.py|Many2one|`def setup_nonrelated(self, model):`|`)`|
|INV-01.01.06.07.02/Informe.md:14|`:262-291`|orm_fields_relational.py|Many2one|`def setup_nonrelated(self, model):`|`)`|
|INV-01.01.06.07.02/Informe.md:15|`:248-260`|orm_fields_relational.py|Many2one|`def _setup_attrs__(self, model_class, name):`|`)`|
|INV-01.01.06.07.02/Informe.md:15|`:252-253`|orm_fields_relational.py|_setup_attrs__|`self.delegate = True`|`# self.delegate implies self.bypass_search_access`|
|INV-01.01.06.07.02/Informe.md:16|`:404-408`|orm_fields_relational.py|write|`if self.bypass_search_access and not records.env.su:`|`raise AccessError(records.env._("Failed to write field %s", self) + "\`|
|INV-01.01.06.07.02/Informe.md:16|`:492`|orm_fields_relational.py|condition_to_sql|`bypass_access = operator in ('any!', 'not any!') or self.bypass_search`|`bypass_access = operator in ('any!', 'not any!') or self.bypass_search`|
|INV-01.01.06.07.02/Informe.md:17|`fields:290`|orm_fields.py|Field|`index: str | None = None            # how the field is indexed in data`|`index: str | None = None            # how the field is indexed in data`|
|INV-01.01.06.07.02/Informe.md:17|`fields:510`|orm_fields.py|_get_attrs|`attrs['index'] = attrs.get('index', 'btree_not_null')`|`attrs['index'] = attrs.get('index', 'btree_not_null')`|
|INV-01.01.06.07.02/Informe.md:18|`reg:880-906`|orm_registry.py|Registry|`def check_null_constraints(self, cr: Cursor) -> None:`|`self.not_null_fields.add(field)`|
|INV-01.01.06.07.02/Informe.md:18|`:491`|orm_fields_relational.py|condition_to_sql|`can_be_null = self not in model.env.registry.not_null_fields`|`can_be_null = self not in model.env.registry.not_null_fields`|
|INV-01.01.06.07.02/Informe.md:18|`:556-574`|orm_fields_relational.py|join|`can_be_null = self not in model.env.registry.not_null_fields`|`# table or already connected via JOIN. See TestMany2oneJoin.`|
|INV-01.01.06.07.02/Informe.md:19|`fields:889-891`|orm_fields.py|Field|`def column_type(self) -> tuple[str, str] | None:`|`return ('jsonb', 'jsonb') if self.company_dependent or self.translate `|
|INV-01.01.06.07.02/Informe.md:19|`:304-305`|orm_fields_relational.py|update_db_foreign_key|`if self.company_dependent:`|`return`|
|INV-01.01.06.07.02/Informe.md:19|`:463-475`|orm_fields_relational.py|Many2one|`def to_sql(self, table: TableSQL) -> SQL:`|`return sql_field`|
|INV-01.01.06.07.02/Informe.md:20|`models:3351`|orm_models.py|BaseModel|`def _check_company(self, fnames=None):`|`def _check_company(self, fnames=None):`|
|INV-01.01.06.07.02/Informe.md:20|`models:3990`|orm_models.py|write|`self._check_company(list(vals))`|`self._check_company(list(vals))`|
|INV-01.01.06.07.02/Informe.md:20|`models:4233`|orm_models.py|create|`records._check_company()`|`records._check_company()`|
|INV-01.01.06.07.02/Informe.md:24|`:293-298`|orm_fields_relational.py|Many2one|`def update_db(self, model, columns):`|` `|
|INV-01.01.06.07.02/Informe.md:24|`:299-301`|orm_fields_relational.py|Many2one|`def update_db_column(self, model, column):`|`model.pool.post_init(self.update_db_foreign_key, model, column)`|
|INV-01.01.06.07.02/Informe.md:24|`:303-318`|orm_fields_relational.py|Many2one|`def update_db_foreign_key(self, model, column):`|` `|
|INV-01.01.06.07.02/Informe.md:24|`reg:1002`|orm_registry.py|Registry|`def add_foreign_key(`|`def add_foreign_key(`|
|INV-01.01.06.07.02/Informe.md:24|`reg:1015-1052`|orm_registry.py|Registry|`def check_foreign_keys(self, cr: Cursor) -> None:`|` `|
|INV-01.01.06.07.02/Informe.md:24|`:304-314`|orm_fields_relational.py|update_db_foreign_key|`if self.company_dependent:`|`model.pool.add_foreign_key(`|
|INV-01.01.06.07.02/Informe.md:31|`:326-349`|orm_fields_relational.py|Many2one|`def convert_to_cache(self, value, records, validate=True):`|`return id_`|
|INV-01.01.06.07.02/Informe.md:32|`:323-324`|orm_fields_relational.py|Many2one|`def convert_to_column(self, value, record, values=None, validate=True)`|`return value or None`|
|INV-01.01.06.07.02/Informe.md:33|`:351-355`|orm_fields_relational.py|Many2one|`def convert_to_record(self, value, record):`|`return record.pool[self.comodel_name](record.env, ids, prefetch_ids)`|
|INV-01.01.06.07.02/Informe.md:34|`:363-375`|orm_fields_relational.py|Many2one|`def convert_to_read(self, value, record, use_display_name=True):`|`return value.id`|
|INV-01.01.06.07.02/Informe.md:35|`:377-389`|orm_fields_relational.py|Many2one|`def convert_to_write(self, value, record):`|`raise ValueError("Wrong value for %s: %r" % (self, value))`|
|INV-01.01.06.07.02/Informe.md:36|`:326-349`|orm_fields_relational.py|Many2one|`def convert_to_cache(self, value, records, validate=True):`|`return id_`|
|INV-01.01.06.07.02/Informe.md:38|`:364-374`|orm_fields_relational.py|convert_to_read|`if use_display_name and value:`|`else:`|
|INV-01.01.06.07.02/Informe.md:39|`:326-349`|orm_fields_relational.py|Many2one|`def convert_to_cache(self, value, records, validate=True):`|`return id_`|
|INV-01.01.06.07.02/Informe.md:43|`:397-421`|orm_fields_relational.py|Many2one|`def write(self, records, value):`|`self._update_inverses(records, cache_value)`|
|INV-01.01.06.07.02/Informe.md:43|`:423-444`|orm_fields_relational.py|Many2one|`def _remove_inverses(self, records: BaseModel, value):`|`invf._update_cache(corecord, ids1)`|
|INV-01.01.06.07.02/Informe.md:43|`:446-461`|orm_fields_relational.py|Many2one|`def _update_inverses(self, records: BaseModel, value):`|`invf._update_cache(corecord, ids1)`|
|INV-01.01.06.07.02/Informe.md:44|`:1001-1028`|orm_fields_relational.py|One2many|`def read(self, records):`|`# store result in cache`|
|INV-01.01.06.07.02/Informe.md:49|`:483-548`|orm_fields_relational.py|Many2one|`def condition_to_sql(self, table: TableSQL, field_expr: str, operator:`|`return sql`|
|INV-01.01.06.07.02/Informe.md:49|`:491`|orm_fields_relational.py|condition_to_sql|`can_be_null = self not in model.env.registry.not_null_fields`|`can_be_null = self not in model.env.registry.not_null_fields`|
|INV-01.01.06.07.02/Informe.md:49|`:550-585`|orm_fields_relational.py|Many2one|`def join(self, table: TableSQL, kind='LEFT JOIN') -> TableSQL:`|` `|
|INV-01.01.06.07.02/Informe.md:49|`:477-481`|orm_fields_relational.py|Many2one|`def property_to_sql(self, field_sql: FieldSQL, property_name: str) -> `|`return cotable[property_name]`|
|INV-01.01.06.07.02/Informe.md:55|`models:3658`|orm_models.py|BaseModel|`def unlink(self) -> typing.Literal[True]:`|`def unlink(self) -> typing.Literal[True]:`|
|INV-01.01.06.07.02/Informe.md:55|`models:3684-3699`|orm_models.py|unlink|`for field in self._fields.values():`|`self.modified(self._fields, before=True)`|
|INV-01.01.06.07.02/Informe.md:55|`models:3731-3787`|orm_models.py|unlink|`if (many2one_fields := self.env.registry.many2one_company_dependents[s`|`# records as value`|
|INV-01.01.06.07.02/Informe.md:55|`models:3729-3739`|orm_models.py|unlink|`# don't allow fallback value in ir.default for many2one company depend`|`raise UserError(_('Unable to delete %(record)s because it is used as t`|
|INV-01.01.06.07.02/Matriz.md:7|`:83-86`|orm_fields_relational.py|_Relational|`def setup_nonrelated(self, model):`|`f"Field {self} with unknown comodel_name {self.comodel_name or '???'!r`|
|INV-01.01.06.07.02/Matriz.md:8|`:262-291`|orm_fields_relational.py|Many2one|`def setup_nonrelated(self, model):`|`)`|
|INV-01.01.06.07.02/Matriz.md:8|`reg:1015-1052`|orm_registry.py|Registry|`def check_foreign_keys(self, cr: Cursor) -> None:`|` `|
|INV-01.01.06.07.02/Matriz.md:9|`reg:880-906`|orm_registry.py|Registry|`def check_null_constraints(self, cr: Cursor) -> None:`|`self.not_null_fields.add(field)`|
|INV-01.01.06.07.02/Matriz.md:9|`:491`|orm_fields_relational.py|condition_to_sql|`can_be_null = self not in model.env.registry.not_null_fields`|`can_be_null = self not in model.env.registry.not_null_fields`|
|INV-01.01.06.07.02/Matriz.md:9|`:556`|orm_fields_relational.py|join|`can_be_null = self not in model.env.registry.not_null_fields`|`can_be_null = self not in model.env.registry.not_null_fields`|
|INV-01.01.06.07.02/Matriz.md:10|`:248-260`|orm_fields_relational.py|Many2one|`def _setup_attrs__(self, model_class, name):`|`)`|
|INV-01.01.06.07.02/Matriz.md:11|`:404-408`|orm_fields_relational.py|write|`if self.bypass_search_access and not records.env.su:`|`raise AccessError(records.env._("Failed to write field %s", self) + "\`|
|INV-01.01.06.07.02/Matriz.md:11|`:492`|orm_fields_relational.py|condition_to_sql|`bypass_access = operator in ('any!', 'not any!') or self.bypass_search`|`bypass_access = operator in ('any!', 'not any!') or self.bypass_search`|
|INV-01.01.06.07.02/Matriz.md:12|`fields:290`|orm_fields.py|Field|`index: str | None = None            # how the field is indexed in data`|`index: str | None = None            # how the field is indexed in data`|
|INV-01.01.06.07.02/Matriz.md:13|`fields:889-891`|orm_fields.py|Field|`def column_type(self) -> tuple[str, str] | None:`|`return ('jsonb', 'jsonb') if self.company_dependent or self.translate `|
|INV-01.01.06.07.02/Matriz.md:13|`:304-305`|orm_fields_relational.py|update_db_foreign_key|`if self.company_dependent:`|`return`|
|INV-01.01.06.07.02/Matriz.md:14|`models:3351`|orm_models.py|BaseModel|`def _check_company(self, fnames=None):`|`def _check_company(self, fnames=None):`|
|INV-01.01.06.07.02/Matriz.md:15|`:303-318`|orm_fields_relational.py|Many2one|`def update_db_foreign_key(self, model, column):`|` `|
|INV-01.01.06.07.02/Matriz.md:16|`:326-349`|orm_fields_relational.py|Many2one|`def convert_to_cache(self, value, records, validate=True):`|`return id_`|
|INV-01.01.06.07.02/Matriz.md:17|`:397-461`|orm_fields_relational.py|Many2one|`def write(self, records, value):`|`invf._update_cache(corecord, ids1)`|
|INV-01.01.06.07.02/Matriz.md:18|`:363-375`|orm_fields_relational.py|Many2one|`def convert_to_read(self, value, record, use_display_name=True):`|`return value.id`|
|INV-01.01.06.07.02/Matriz.md:19|`:483-548`|orm_fields_relational.py|Many2one|`def condition_to_sql(self, table: TableSQL, field_expr: str, operator:`|`return sql`|
|INV-01.01.06.07.02/Matriz.md:20|`:550-585`|orm_fields_relational.py|Many2one|`def join(self, table: TableSQL, kind='LEFT JOIN') -> TableSQL:`|` `|
|INV-01.01.06.07.02/Matriz.md:21|`models:3658-3792`|orm_models.py|BaseModel|`def unlink(self) -> typing.Literal[True]:`|`self.env.invalidate_all(flush=False)`|
|INV-01.01.06.07.03/Informe.md:13|`:923`|orm_fields_relational.py|One2many|`inverse_name: str | None = None     # name of the inverse field`|`inverse_name: str | None = None     # name of the inverse field`|
|INV-01.01.06.07.03/Informe.md:13|`:918-919`|orm_fields_relational.py|One2many|`The attributes ` `comodel_name` ` and ` `inverse_name` ` are mandatory exc`|`the case of related fields or field extensions.`|
|INV-01.01.06.07.03/Informe.md:14|`:1001-1028`|orm_fields_relational.py|One2many|`def read(self, records):`|`# store result in cache`|
|INV-01.01.06.07.03/Informe.md:15|`:935-944`|orm_fields_relational.py|One2many|`def setup_nonrelated(self, model):`|`raise ValueError(f"{self.inverse_name!r} declared in {self!r} does not`|
|INV-01.01.06.07.03/Informe.md:15|`:963-972`|orm_fields_relational.py|One2many|`def update_db(self, model, columns):`|`assert not self.init_storage, "One2many.init_storage not supported"`|
|INV-01.01.06.07.03/Informe.md:15|`:974-984`|orm_fields_relational.py|One2many|`def _additional_domain(self, env) -> Domain:`|` `|
|INV-01.01.06.07.03/Informe.md:20|`:924`|orm_fields_relational.py|One2many|`copy: bool = False                  # o2m are not copied by default`|`copy: bool = False                  # o2m are not copied by default`|
|INV-01.01.06.07.03/Informe.md:21|`:938-944`|orm_fields_relational.py|setup_nonrelated|`# link self to its inverse field and vice-versa`|`raise ValueError(f"{self.inverse_name!r} declared in {self!r} does not`|
|INV-01.01.06.07.03/Informe.md:21|`:951-957`|orm_fields_relational.py|setup_inverses|`# non-existent inverse field in the registry to avoid crashing`|`# integer inverses (res_model/res_id pairs) are not supported`|
|INV-01.01.06.07.03/Informe.md:21|`:1021-1024`|orm_fields_relational.py|read|`# group lines by inverse field (without prefetching other fields)`|`for line in lines:`|
|INV-01.01.06.07.03/Informe.md:22|`:951-957`|orm_fields_relational.py|setup_inverses|`# non-existent inverse field in the registry to avoid crashing`|`# integer inverses (res_model/res_id pairs) are not supported`|
|INV-01.01.06.07.03/Informe.md:22|`:947-950`|orm_fields_relational.py|setup_inverses|`if self.inverse_name:`|`# ignore manual fields (e.g. from Studio) that may reference a`|
|INV-01.01.06.07.03/Informe.md:23|`:974-981`|orm_fields_relational.py|One2many|`def _additional_domain(self, env) -> Domain:`|` `|
|INV-01.01.06.07.03/Informe.md:24|`:91-103`|orm_fields_relational.py|_Relational|`def get_comodel_domain(self, model: BaseModel) -> Domain:`|`@property`|
|INV-01.01.06.07.03/Informe.md:24|`:783-791`|orm_fields_relational.py|_RelationalMulti|`def get_depends(self, model):`|`return depends, depends_context`|
|INV-01.01.06.07.03/Informe.md:25|`sale_order_line.py:124-130`|addons_sale_models_sale_order_line.py|SaleOrderLine|`product_custom_attribute_value_ids = fields.One2many(`|`readonly=False,`|
|INV-01.01.06.07.03/Informe.md:25|`product_product.py:117-124`|addons_product_models_product_product.py|ProductProduct|`pricelist_rule_ids = fields.One2many(`|`)`|
|INV-01.01.06.07.03/Informe.md:25|`:620-623`|orm_fields_relational.py|_RelationalMulti|`def _compute_related(self, records):`|`return super()._compute_related(records.sudo())`|
|INV-01.01.06.07.03/Informe.md:30|`:1001-1028`|orm_fields_relational.py|One2many|`def read(self, records):`|`# store result in cache`|
|INV-01.01.06.07.03/Informe.md:37|`:692-725`|orm_fields_relational.py|_RelationalMulti|`def convert_to_record(self, value, record: BaseModel):`|`return corecords`|
|INV-01.01.06.07.03/Informe.md:42|`:1001-1028`|orm_fields_relational.py|One2many|`def read(self, records):`|`# store result in cache`|
|INV-01.01.06.07.03/Informe.md:43|`:692-725`|orm_fields_relational.py|_RelationalMulti|`def convert_to_record(self, value, record: BaseModel):`|`return corecords`|
|INV-01.01.06.07.03/Informe.md:46|`:992-999`|orm_fields_relational.py|One2many|`def __get__(self, records, owner=None):`|`return super().__get__(records, owner)`|
|INV-01.01.06.07.03/Informe.md:50|`:591-593`|orm_fields_relational.py|_RelationalMulti|`# Important: the cache contains the ids of all the records in the rela`|`# convert_to_record(), depending on the context.`|
|INV-01.01.06.07.03/Informe.md:50|`:625-690`|orm_fields_relational.py|_RelationalMulti|`def convert_to_cache(self, value, records, validate=True):`|`raise ValueError("Wrong value for %s: %s" % (self, value))`|
|INV-01.01.06.07.03/Informe.md:50|`:1051-1122`|orm_fields_relational.py|write_batch|`if self.store and is_real:`|` `|
|INV-01.01.06.07.03/Informe.md:50|`:1123-1151`|orm_fields_relational.py|write_batch|`elif self.store:  # stored and new`|` `|
|INV-01.01.06.07.03/Informe.md:50|`:1152-1185`|orm_fields_relational.py|write_batch|`else:  # not stored`|` `|
|INV-01.01.06.07.03/Informe.md:54|`:423-461`|orm_fields_relational.py|Many2one|`def _remove_inverses(self, records: BaseModel, value):`|`invf._update_cache(corecord, ids1)`|
|INV-01.01.06.07.03/Informe.md:55|`:1059-1063`|orm_fields_relational.py|write_batch|`def unlink(lines):`|`lines[inverse] = False`|
|INV-01.01.06.07.03/Informe.md:56|`models:1385-1399`|orm_models.py|default_get|`for cmd in value:`|`self.env[field.comodel_name].browse(cmd[1]).check_access('unlink')`|
|INV-01.01.06.07.03/Informe.md:56|`:834-839`|orm_fields_relational.py|_RelationalMulti|`def _check_sudo_commands(self, comodel):`|`return comodel`|
|INV-01.01.06.07.03/Informe.md:57|`reg:714-722`|orm_registry.py|concat|`if seq1 and seq2:`|`return concat(seq1[:-1], seq2[1:])`|
|INV-01.01.06.07.03/Informe.md:58|`:1073-1085`|orm_fields_relational.py|flush|`# create() will add the new lines to the cache of records`|`lines[inverse] = record`|
|INV-01.01.06.07.03/Informe.md:94|`:404-408`|orm_fields_relational.py|write|`if self.bypass_search_access and not records.env.su:`|`raise AccessError(records.env._("Failed to write field %s", self) + "\`|
|INV-01.01.06.07.03/Informe.md:94|`:692-725`|orm_fields_relational.py|_RelationalMulti|`def convert_to_record(self, value, record: BaseModel):`|`return corecords`|
|INV-01.01.06.07.03/Informe.md:94|`:492`|orm_fields_relational.py|condition_to_sql|`bypass_access = operator in ('any!', 'not any!') or self.bypass_search`|`bypass_access = operator in ('any!', 'not any!') or self.bypass_search`|
|INV-01.01.06.07.03/Informe.md:94|`:855-859`|orm_fields_relational.py|condition_to_sql|` `|`bypass_access = self.bypass_search_access or operator in ('any!', 'not`|
|INV-01.01.06.07.03/Informe.md:94|`models:1385-1399`|orm_models.py|default_get|`for cmd in value:`|`self.env[field.comodel_name].browse(cmd[1]).check_access('unlink')`|
|INV-01.01.06.07.03/Informe.md:94|`models:1385-1399`|orm_models.py|default_get|`for cmd in value:`|`self.env[field.comodel_name].browse(cmd[1]).check_access('unlink')`|
|INV-01.01.06.07.03/Informe.md:94|`:834-839`|orm_fields_relational.py|_RelationalMulti|`def _check_sudo_commands(self, comodel):`|`return comodel`|
|INV-01.01.06.07.03/Informe.md:95|`:935-944`|orm_fields_relational.py|One2many|`def setup_nonrelated(self, model):`|`raise ValueError(f"{self.inverse_name!r} declared in {self!r} does not`|
|INV-01.01.06.07.03/Informe.md:95|`:963-972`|orm_fields_relational.py|One2many|`def update_db(self, model, columns):`|`assert not self.init_storage, "One2many.init_storage not supported"`|
|INV-01.01.06.07.03/Informe.md:96|`:1073-1085`|orm_fields_relational.py|flush|`# create() will add the new lines to the cache of records`|`lines[inverse] = record`|
|INV-01.01.06.07.03/Informe.md:96|`:1103-1113`|orm_fields_relational.py|write_batch|`elif command[0] in (Command.CLEAR, Command.SET):`|`continue`|
|INV-01.01.06.07.03/Informe.md:96|`:1114-1119`|orm_fields_relational.py|write_batch|`flush()`|`lines[inverse] = recs[-1]`|
|INV-01.01.06.07.03/Informe.md:96|`:1117-1118`|orm_fields_relational.py|write_batch|`domain = self.get_comodel_domain(model) & Domain(inverse, 'in', recs.i`|`unlink(comodel.search(domain))`|
|INV-01.01.06.07.03/Informe.md:97|`:1059-1063`|orm_fields_relational.py|write_batch|`def unlink(lines):`|`lines[inverse] = False`|
|INV-01.01.06.07.03/Informe.md:98|`reg:714-722`|orm_registry.py|concat|`if seq1 and seq2:`|`return concat(seq1[:-1], seq2[1:])`|
|INV-01.01.06.07.03/Informe.md:98|`reg:700-722`|orm_registry.py|get_field_trigger_tree|` `|`return concat(seq1[:-1], seq2[1:])`|
|INV-01.01.06.07.03/Matriz.md:7|`:91-103`|orm_fields_relational.py|_Relational|`def get_comodel_domain(self, model: BaseModel) -> Domain:`|`@property`|
|INV-01.01.06.07.03/Matriz.md:7|`:1001-1028`|orm_fields_relational.py|One2many|`def read(self, records):`|`# store result in cache`|
|INV-01.01.06.07.03/Matriz.md:7|`:1073-1085`|orm_fields_relational.py|flush|`# create() will add the new lines to the cache of records`|`lines[inverse] = record`|
|INV-01.01.06.07.03/Matriz.md:8|`:99-101`|orm_fields_relational.py|get_comodel_domain|`# domain=str is used only for the client-side`|`return Domain(domain)`|
|INV-01.01.06.07.03/Matriz.md:9|`:1001-1006`|orm_fields_relational.py|One2many|`def read(self, records):`|`inverse = self.inverse_name`|
|INV-01.01.06.07.03/Matriz.md:9|`:720-725`|orm_fields_relational.py|convert_to_record|`if (`|`return corecords`|
|INV-01.01.06.07.03/Matriz.md:10|`:591-593`|orm_fields_relational.py|_RelationalMulti|`# Important: the cache contains the ids of all the records in the rela`|`# convert_to_record(), depending on the context.`|
|INV-01.01.06.07.03/Matriz.md:10|`:720-725`|orm_fields_relational.py|convert_to_record|`if (`|`return corecords`|
|INV-01.01.06.07.03/Matriz.md:11|`:692-720`|orm_fields_relational.py|_RelationalMulti|`def convert_to_record(self, value, record: BaseModel):`|`if (`|
|INV-01.01.06.07.03/Matriz.md:12|`:1014-1019`|orm_fields_relational.py|read|`field_names.add(comodel._active_name)`|`lines = comodel.sudo().search_fetch(domain, field_names)`|
|INV-01.01.06.07.03/Matriz.md:12|`:692-725`|orm_fields_relational.py|_RelationalMulti|`def convert_to_record(self, value, record: BaseModel):`|`return corecords`|
|INV-01.01.06.07.03/Matriz.md:13|`:974-984`|orm_fields_relational.py|One2many|`def _additional_domain(self, env) -> Domain:`|` `|
|INV-01.01.06.07.03/Matriz.md:14|`:992-999`|orm_fields_relational.py|One2many|`def __get__(self, records, owner=None):`|`return super().__get__(records, owner)`|
|INV-01.01.06.07.03/Matriz.md:15|`product_product.py:117-124`|addons_product_models_product_product.py|ProductProduct|`pricelist_rule_ids = fields.One2many(`|`)`|
|INV-01.01.06.07.03/Matriz.md:16|`sale_order_line.py:124-130`|addons_sale_models_sale_order_line.py|SaleOrderLine|`product_custom_attribute_value_ids = fields.One2many(`|`readonly=False,`|
|INV-01.01.06.07.03/Matriz.md:16|`:1051-1122`|orm_fields_relational.py|write_batch|`if self.store and is_real:`|` `|
|INV-01.01.06.07.03/Matriz.md:17|`:625-690`|orm_fields_relational.py|_RelationalMulti|`def convert_to_cache(self, value, records, validate=True):`|`raise ValueError("Wrong value for %s: %s" % (self, value))`|
|INV-01.01.06.07.03/Matriz.md:17|`:1123-1151`|orm_fields_relational.py|write_batch|`elif self.store:  # stored and new`|` `|
|INV-01.01.06.07.03/Matriz.md:18|`:423-461`|orm_fields_relational.py|Many2one|`def _remove_inverses(self, records: BaseModel, value):`|`invf._update_cache(corecord, ids1)`|
|INV-01.01.06.07.03/Matriz.md:19|`models:1385-1399`|orm_models.py|default_get|`for cmd in value:`|`self.env[field.comodel_name].browse(cmd[1]).check_access('unlink')`|
|INV-01.01.06.07.03/Matriz.md:20|`:1059-1063`|orm_fields_relational.py|write_batch|`def unlink(lines):`|`lines[inverse] = False`|
|INV-01.01.06.07.03/Correcciones.md:7|`:1001-1028`|orm_fields_relational.py|One2many|`def read(self, records):`|`# store result in cache`|
|INV-01.01.06.07.03/Correcciones.md:7|`:1213-1226`|orm_fields_relational.py|_condition_to_sql_relational|`if not (inverse_field.store or inverse_field.compute_sql):`|`SQL_OPERATORS['in' if exists else 'not in'],`|
|INV-01.01.06.07.03/Correcciones.md:8|`:1051-1122`|orm_fields_relational.py|write_batch|`if self.store and is_real:`|` `|
|INV-01.01.06.07.03/Correcciones.md:9|`:326-349`|orm_fields_relational.py|Many2one|`def convert_to_cache(self, value, records, validate=True):`|`return id_`|
|INV-01.01.06.07.03/Correcciones.md:10|`fields_reference.py:13`|orm_fields_reference.py|-|`class Reference(Selection):`|`class Reference(Selection):`|
|INV-01.01.06.07.03/Correcciones.md:11|`:446-461`|orm_fields_relational.py|Many2one|`def _update_inverses(self, records: BaseModel, value):`|`invf._update_cache(corecord, ids1)`|
|INV-01.01.06.07.03/Correcciones.md:11|`:1001-1028`|orm_fields_relational.py|One2many|`def read(self, records):`|`# store result in cache`|
|INV-01.01.06.07.03/Correcciones.md:13|`:1059-1063`|orm_fields_relational.py|write_batch|`def unlink(lines):`|`lines[inverse] = False`|
|INV-01.01.06.07.03/Correcciones.md:21|`:325-352`|orm_fields_relational.py|convert_to_column|` `|`# use registry to avoid creating a recordset for the model`|
|INV-01.01.06.07.03/Correcciones.md:21|`:326-349`|orm_fields_relational.py|Many2one|`def convert_to_cache(self, value, records, validate=True):`|`return id_`|
|INV-01.01.06.07.03/Correcciones.md:21|`:592-680`|orm_fields_relational.py|_RelationalMulti|`# including inactive records.  Inactive records are filtered out by`|`ids.clear()`|
|INV-01.01.06.07.03/Correcciones.md:21|`:591-593`|orm_fields_relational.py|_RelationalMulti|`# Important: the cache contains the ids of all the records in the rela`|`# convert_to_record(), depending on the context.`|
|INV-01.01.06.07.03/Correcciones.md:21|`:625-690`|orm_fields_relational.py|_RelationalMulti|`def convert_to_cache(self, value, records, validate=True):`|`raise ValueError("Wrong value for %s: %s" % (self, value))`|
|INV-01.01.06.07.03/Correcciones.md:21|`:357-361`|orm_fields_relational.py|Many2one|`def convert_to_record_multi(self, values, records):`|`return records.pool[self.comodel_name](records.env, ids, prefetch_ids)`|
|INV-01.01.06.07.03/Correcciones.md:21|`:351-355`|orm_fields_relational.py|Many2one|`def convert_to_record(self, value, record):`|`return record.pool[self.comodel_name](record.env, ids, prefetch_ids)`|
|INV-01.01.06.07.03/Correcciones.md:21|`:1380`|orm_fields_relational.py|update_db|`model, self.relation, self._module)`|`model, self.relation, self._module)`|
|INV-01.01.06.07.03/Correcciones.md:21|`:1373-1430`|orm_fields_relational.py|Many2many|`def update_db(self, model, columns):`|` `|
|INV-01.01.06.07.03/Correcciones.md:21|`:973-980`|orm_fields_relational.py|update_db|` `|`return Domain.TRUE`|
|INV-01.01.06.07.03/Correcciones.md:21|`:974-981`|orm_fields_relational.py|One2many|`def _additional_domain(self, env) -> Domain:`|` `|
|INV-01.01.06.07.03/Correcciones.md:21|`:322-323`|orm_fields_relational.py|_update_inverse|` `|`def convert_to_column(self, value, record, values=None, validate=True)`|
|INV-01.01.06.07.03/Correcciones.md:21|`:323-324`|orm_fields_relational.py|Many2one|`def convert_to_column(self, value, record, values=None, validate=True)`|`return value or None`|
|INV-01.01.06.07.03/Correcciones.md:21|`:113-118`|orm_fields_relational.py|_related_domain|`return lambda recs: validated(self.domain(recs.env[self.model_name])) `|`_related_comodel_name = property(attrgetter('comodel_name'))`|
|INV-01.01.06.07.03/Correcciones.md:21|`:118`|orm_fields_relational.py|_Relational|`_related_comodel_name = property(attrgetter('comodel_name'))`|`_related_comodel_name = property(attrgetter('comodel_name'))`|
|INV-01.01.06.07.03/Correcciones.md:21|`:330-334`|orm_fields_relational.py|convert_to_cache|`elif isinstance(value, BaseModel):`|`elif isinstance(value, tuple):`|
|INV-01.01.06.07.03/Correcciones.md:21|`sale_order_line.py:330-334`|addons_sale_models_sale_order_line.py|SaleOrderLine|`invoice_lines = fields.Many2many(`|`column2="invoice_line_id",`|
|INV-01.01.06.07.03/Correcciones.md:21|`:306-307`|orm_fields_relational.py|update_db_foreign_key|`comodel = model.env[self.comodel_name]`|`# foreign keys do not work on views, and users can define custom model`|
|INV-01.01.06.07.03/Correcciones.md:21|`:304-305`|orm_fields_relational.py|update_db_foreign_key|`if self.company_dependent:`|`return`|
|INV-01.01.06.07.03/Correcciones.md:21|`reg:1015-1055`|orm_registry.py|Registry|`def check_foreign_keys(self, cr: Cursor) -> None:`|`Verify that all tables are present and try to initialize those that ar`|
|INV-01.01.06.07.03/Correcciones.md:21|`reg:1015-1052`|orm_registry.py|Registry|`def check_foreign_keys(self, cr: Cursor) -> None:`|` `|
|INV-01.01.06.07.03/Correcciones.md:21|`models:3733-3741`|orm_models.py|unlink|`field_ids = tuple(IrModelFields._get_ids(field.model_name).get(field.n`|`# on delete set null/restrict for jsonb company dependent many2one`|
|INV-01.01.06.07.03/Correcciones.md:21|`models:3729-3739`|orm_models.py|unlink|`# don't allow fallback value in ir.default for many2one company depend`|`raise UserError(_('Unable to delete %(record)s because it is used as t`|
|INV-01.01.06.07.03/Correcciones.md:21|`:588-593`|orm_fields_relational.py|_RelationalMulti|`# X2many fields must be written last, because they flush other fields `|`# convert_to_record(), depending on the context.`|
|INV-01.01.06.07.03/Correcciones.md:21|`:591-593`|orm_fields_relational.py|_RelationalMulti|`# Important: the cache contains the ids of all the records in the rela`|`# convert_to_record(), depending on the context.`|
|INV-01.01.06.07.03/Correcciones.md:21|`models:1385-1400`|orm_models.py|default_get|`for cmd in value:`|`value = field.convert_to_cache(value, self)`|
|INV-01.01.06.07.03/Correcciones.md:21|`models:1385-1399`|orm_models.py|default_get|`for cmd in value:`|`self.env[field.comodel_name].browse(cmd[1]).check_access('unlink')`|
|INV-01.01.06.07.03/Correcciones.md:21|`:1075-1085`|orm_fields_relational.py|flush|`if len(lines.filtered_domain(comodel_domain)) < len(lines):`|`lines[inverse] = record`|
|INV-01.01.06.07.03/Correcciones.md:21|`:1073-1085`|orm_fields_relational.py|flush|`# create() will add the new lines to the cache of records`|`lines[inverse] = record`|
|INV-01.01.06.07.03/Correcciones.md:21|`:1014-1020`|orm_fields_relational.py|read|`field_names.add(comodel._active_name)`|` `|
|INV-01.01.06.07.03/Correcciones.md:21|`:1014-1019`|orm_fields_relational.py|read|`field_names.add(comodel._active_name)`|`lines = comodel.sudo().search_fetch(domain, field_names)`|
|INV-01.01.06.07.03/Correcciones.md:21|`:1208-1230`|orm_fields_relational.py|One2many|`def _condition_to_sql_relational(self, table: TableSQL, exists: bool, `|`subselect = coquery.subselect(`|
|INV-01.01.06.07.03/Correcciones.md:21|`:1213-1226`|orm_fields_relational.py|_condition_to_sql_relational|`if not (inverse_field.store or inverse_field.compute_sql):`|`SQL_OPERATORS['in' if exists else 'not in'],`|
|INV-01.01.06.07.03/Correcciones.md:23|`models:1385-1399`|orm_models.py|default_get|`for cmd in value:`|`self.env[field.comodel_name].browse(cmd[1]).check_access('unlink')`|
|INV-01.01.06.07.03/Correcciones.md:23|`models:1317`|orm_models.py|BaseModel|`def default_get(self, fields: Sequence[str]) -> ValuesType:`|`def default_get(self, fields: Sequence[str]) -> ValuesType:`|
|KNOWLEDGE_REGISTER.md:216|`fields_relational.py:32-36`|orm_fields_relational.py|-|`class _Relational(Field[BaseModel]):`|`domain: DomainType = []         # domain for searching values`|
|KNOWLEDGE_REGISTER.md:216|`registry.py:603-609`|orm_registry.py|Registry|`def field_inverses(self) -> Collector[Field, Field]:`|`return result`|
|KNOWLEDGE_REGISTER.md:217|`:240`|orm_fields_relational.py|Many2one|`_column_type = ('int4', 'int4')`|`_column_type = ('int4', 'int4')`|
|KNOWLEDGE_REGISTER.md:217|`:303-318`|orm_fields_relational.py|Many2one|`def update_db_foreign_key(self, model, column):`|` `|
|KNOWLEDGE_REGISTER.md:217|`:1286-1343`|orm_fields_relational.py|Many2many|`column1: str | None = None          # column of table referring to mod`|`self.relation = self.column1 = self.column2 = None`|
|KNOWLEDGE_REGISTER.md:218|`fields_reference.py:13`|orm_fields_reference.py|-|`class Reference(Selection):`|`class Reference(Selection):`|
|KNOWLEDGE_REGISTER.md:218|`fields_relational.py:946-980`|orm_fields_relational.py|One2many|`def setup_inverses(self, registry, inverses):`|`return Domain.TRUE`|
|KNOWLEDGE_REGISTER.md:219|`:262-291`|orm_fields_relational.py|Many2one|`def setup_nonrelated(self, model):`|`)`|
|KNOWLEDGE_REGISTER.md:219|`:326-349`|orm_fields_relational.py|Many2one|`def convert_to_cache(self, value, records, validate=True):`|`return id_`|
|KNOWLEDGE_REGISTER.md:219|`:351-355`|orm_fields_relational.py|Many2one|`def convert_to_record(self, value, record):`|`return record.pool[self.comodel_name](record.env, ids, prefetch_ids)`|
|KNOWLEDGE_REGISTER.md:220|`:946-959`|orm_fields_relational.py|One2many|`def setup_inverses(self, registry, inverses):`|`inverses.add(invf, self)`|
|KNOWLEDGE_REGISTER.md:220|`:1365-1370`|orm_fields_relational.py|Many2many|`def setup_inverses(self, registry, inverses):`|`inverses.add(self, field)`|
|KNOWLEDGE_REGISTER.md:230|`fields_relational.py:262-318`|orm_fields_relational.py|Many2one|`def setup_nonrelated(self, model):`|` `|
|KNOWLEDGE_REGISTER.md:230|`registry.py:1015-1052`|orm_registry.py|Registry|`def check_foreign_keys(self, cr: Cursor) -> None:`|` `|
|KNOWLEDGE_REGISTER.md:231|`registry.py:880-906`|orm_registry.py|Registry|`def check_null_constraints(self, cr: Cursor) -> None:`|`self.not_null_fields.add(field)`|
|KNOWLEDGE_REGISTER.md:231|`fields_relational.py:491`|orm_fields_relational.py|condition_to_sql|`can_be_null = self not in model.env.registry.not_null_fields`|`can_be_null = self not in model.env.registry.not_null_fields`|
|KNOWLEDGE_REGISTER.md:232|`:323-389`|orm_fields_relational.py|Many2one|`def convert_to_column(self, value, record, values=None, validate=True)`|`raise ValueError("Wrong value for %s: %r" % (self, value))`|
|KNOWLEDGE_REGISTER.md:233|`:397-461`|orm_fields_relational.py|Many2one|`def write(self, records, value):`|`invf._update_cache(corecord, ids1)`|
|KNOWLEDGE_REGISTER.md:234|`models.py:3658-3792`|orm_models.py|BaseModel|`def unlink(self) -> typing.Literal[True]:`|`self.env.invalidate_all(flush=False)`|
|KNOWLEDGE_REGISTER.md:244|`fields_relational.py:1001-1028`|orm_fields_relational.py|One2many|`def read(self, records):`|`# store result in cache`|
|KNOWLEDGE_REGISTER.md:245|`:692-725`|orm_fields_relational.py|_RelationalMulti|`def convert_to_record(self, value, record: BaseModel):`|`return corecords`|
|KNOWLEDGE_REGISTER.md:245|`:1001-1028`|orm_fields_relational.py|One2many|`def read(self, records):`|`# store result in cache`|
|KNOWLEDGE_REGISTER.md:246|`:935-957`|orm_fields_relational.py|One2many|`def setup_nonrelated(self, model):`|`# integer inverses (res_model/res_id pairs) are not supported`|
|KNOWLEDGE_REGISTER.md:246|`:1021-1024`|orm_fields_relational.py|read|`# group lines by inverse field (without prefetching other fields)`|`for line in lines:`|
|KNOWLEDGE_REGISTER.md:247|`:1073-1085`|orm_fields_relational.py|flush|`# create() will add the new lines to the cache of records`|`lines[inverse] = record`|
|KNOWLEDGE_REGISTER.md:248|`:1059-1063`|orm_fields_relational.py|write_batch|`def unlink(lines):`|`lines[inverse] = False`|
|KNOWLEDGE_REGISTER.md:249|`registry.py:714-722`|orm_registry.py|concat|`if seq1 and seq2:`|`return concat(seq1[:-1], seq2[1:])`|
|KNOWLEDGE_REGISTER.md:259|`fields_relational.py:1310-1363`|orm_fields_relational.py|Many2many|`def _setup_relation(self, model: BaseModel):`|`fields.add((self.model_name, self.name))`|
|KNOWLEDGE_REGISTER.md:260|`fields_relational.py:1345-1371`|orm_fields_relational.py|_setup_relation|`if self.relation:`|`inverses.add(field, self)`|
|KNOWLEDGE_REGISTER.md:261|`fields_relational.py:1373-1429`|orm_fields_relational.py|Many2many|`def update_db(self, model, columns):`|`)`|
|KNOWLEDGE_REGISTER.md:262|`fields_relational.py:1431-1458`|orm_fields_relational.py|Many2many|`def read(self, records):`|`self._insert_cache(records, values)`|

Referencias no resueltas: 0
