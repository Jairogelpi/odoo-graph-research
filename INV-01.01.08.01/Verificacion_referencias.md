# Verificación de referencias de línea · 08.01

Generado por `verificar_referencias.py`.

|Documento|Referencia|Función contenedora|Primera línea|Última línea|
|---|---|---|---|---|
|Informe.md:9|`orm_models.py:2506-2560`|BaseModel|`def _auto_init(self) -> None:`|` `|
|Informe.md:9|`tools_sql.py:267-290`|-|`def create_model_table(cr: Cursor, tablename: str, comment: str | None`|` `|
|Informe.md:9|`orm_models.py:406`|BaseModel|`_auto: bool = False`|`_auto: bool = False`|
|Informe.md:10|`orm_fields.py:1234-1297`|Field|`def update_db(self, model: BaseModel, columns: dict[str, dict[str, typ`|`sql.convert_column(model.env.cr, model._table, self.name, self.stored_`|
|Informe.md:10|`orm_fields.py:889-891`|Field|`def column_type(self) -> tuple[str, str] | None:`|`return ('jsonb', 'jsonb') if self.company_dependent or self.translate `|
|Informe.md:11|`orm_fields.py:1255-1279`|update_db|`if self.required and not has_notnull:`|`sql.drop_not_null(model.env.cr, model._table, self.name)`|
|Informe.md:11|`orm_registry.py:880-906`|Registry|`def check_null_constraints(self, cr: Cursor) -> None:`|`self.not_null_fields.add(field)`|
|Informe.md:12|`orm_fields_relational.py:293-318`|Many2one|`def update_db(self, model, columns):`|` `|
|Informe.md:12|`orm_registry.py:1003-1050`|add_foreign_key|`self, table1: str, column1: str, table2: str, column2: str,`|`conname = sql.get_foreign_keys(cr, table1, column1, table2, column2, o`|
|Informe.md:13|`orm_fields_relational.py:1373-1430`|Many2many|`def update_db(self, model, columns):`|` `|
|Informe.md:14|`orm_registry.py:790-822`|Registry|`def post_constraint(self, cr: BaseCursor, func: Callable[[BaseCursor],`|` `|
|Informe.md:14|`tools_sql.py:463-474`|-|`def constraint_definition(cr: str, tablename: str, constraintname: str`|` `|
|Informe.md:14|`tools_sql.py:578-589`|-|`def index_definition(cr: Cursor, indexname: str) -> tuple[str, str | N`|` `|
|Informe.md:14|`tools_sql.py:624-643`|-|`def add_index(cr: Cursor, indexname: str, tablename: str, definition: `|` `|
|Informe.md:15|`addons_base_models_ir_model.py:2164-2300`|IrModelConstraint|`def _reflect_constraint(self, model, conname, type, definition, module`|`cr.execute(query, (table, self.env.uid, self.env.uid, module, model._n`|
|Informe.md:15|`addons_base_models_ir_model.py:1651-1700`|-|`class IrModelInherit(models.Model):`|`""",`|
|Modelo_logico_fisico.md:9|`orm_registry.py:823-878`|Registry|`def init_models(self, cr: Cursor, model_names: Iterable[str], context:`|`del self._is_install`|
|Modelo_logico_fisico.md:18|`orm_registry.py:1015-1050`|Registry|`def check_foreign_keys(self, cr: Cursor) -> None:`|`conname = sql.get_foreign_keys(cr, table1, column1, table2, column2, o`|
|Modelo_logico_fisico.md:26|`orm_models.py:2506-2560`|BaseModel|`def _auto_init(self) -> None:`|` `|
|Modelo_logico_fisico.md:26|`tools_sql.py:267-290`|-|`def create_model_table(cr: Cursor, tablename: str, comment: str | None`|` `|
|Modelo_logico_fisico.md:27|`orm_models.py:406`|BaseModel|`_auto: bool = False`|`_auto: bool = False`|
|Modelo_logico_fisico.md:27|`orm_models.py:2506`|BaseModel|`def _auto_init(self) -> None:`|`def _auto_init(self) -> None:`|
|Modelo_logico_fisico.md:28|`orm_models.py:2587`|BaseModel|`def init(self) -> None:`|`def init(self) -> None:`|
|Modelo_logico_fisico.md:28|`orm_model_classes.py:588-606`|_add_manual_models|`# adapt _auto and _log_access if necessary`|`attrs['_log_access'] = set(models.LOG_ACCESS_COLUMNS) <= columns`|
|Modelo_logico_fisico.md:29|`orm_fields_relational.py:293-318`|Many2one|`def update_db(self, model, columns):`|` `|
|Modelo_logico_fisico.md:30|`orm_fields.py:1234-1297`|Field|`def update_db(self, model: BaseModel, columns: dict[str, dict[str, typ`|`sql.convert_column(model.env.cr, model._table, self.name, self.stored_`|
|Modelo_logico_fisico.md:31|`orm_fields.py:889-891`|Field|`def column_type(self) -> tuple[str, str] | None:`|`return ('jsonb', 'jsonb') if self.company_dependent or self.translate `|
|Modelo_logico_fisico.md:32|`orm_fields_relational.py:963-973`|One2many|`def update_db(self, model, columns):`|` `|
|Modelo_logico_fisico.md:33|`orm_model_classes.py:512-537`|-|`def _add_inherited_fields(model_cls: type[BaseModel]):`|`copy=field.copy,`|
|Modelo_logico_fisico.md:34|`orm_fields_relational.py:240`|Many2one|`_column_type = ('int4', 'int4')`|`_column_type = ('int4', 'int4')`|
|Modelo_logico_fisico.md:35|`orm_fields_relational.py:1373-1430`|Many2many|`def update_db(self, model, columns):`|` `|
|Modelo_logico_fisico.md:36|`orm_fields.py:1255-1279`|update_db|`if self.required and not has_notnull:`|`sql.drop_not_null(model.env.cr, model._table, self.name)`|
|Modelo_logico_fisico.md:36|`orm_registry.py:880-906`|Registry|`def check_null_constraints(self, cr: Cursor) -> None:`|`self.not_null_fields.add(field)`|
|Modelo_logico_fisico.md:37|`orm_table_objects.py:27-241`|-|`class TableObject:`|`self.message = message`|
|Modelo_logico_fisico.md:37|`orm_registry.py:790-822`|Registry|`def post_constraint(self, cr: BaseCursor, func: Callable[[BaseCursor],`|` `|
|Modelo_logico_fisico.md:38|`orm_registry.py:908-1000`|Registry|`def check_indexes(self, cr: Cursor, model_names: Iterable[str]) -> Non`|`_schema.info("Keep unexpected index %s on table %s", indexname, tablen`|
|Modelo_logico_fisico.md:38|`tools_sql.py:788-790`|-|`def make_index_name(table_name: str, column_name: str) -> str:`|`return make_identifier(f"{table_name}__{column_name}_index")`|
|Modelo_logico_fisico.md:41|`orm_registry.py:790-822`|Registry|`def post_constraint(self, cr: BaseCursor, func: Callable[[BaseCursor],`|` `|
|Matriz_correspondencias.md:7|`tools_sql.py:267-290`|-|`def create_model_table(cr: Cursor, tablename: str, comment: str | None`|` `|
|Matriz_correspondencias.md:7|`orm_models.py:2543`|_auto_init|`sql.create_model_table(cr, self._table, self._description, [`|`sql.create_model_table(cr, self._table, self._description, [`|
|Matriz_correspondencias.md:8|`orm_fields.py:1230-1232`|Field|`def column_order(self) -> int:`|`return 0 if self.column_type is None else sql.SQL_ORDER_BY_TYPE[self.c`|
|Matriz_correspondencias.md:8|`tools_sql.py:254-265`|-|`SQL_ORDER_BY_TYPE = defaultdict(lambda: 16, {`|` `|
|Matriz_correspondencias.md:9|`orm_fields_numeric.py:20`|Integer|`_column_type = ('int4', 'int4')`|`_column_type = ('int4', 'int4')`|
|Matriz_correspondencias.md:9|`orm_fields_numeric.py:129-137`|Float|`def _column_type(self):`|` `|
|Matriz_correspondencias.md:9|`orm_fields_numeric.py:201`|Monetary|`_column_type = ('numeric', 'numeric')`|`_column_type = ('numeric', 'numeric')`|
|Matriz_correspondencias.md:9|`orm_fields_misc.py:24`|Boolean|`_column_type = ('bool', 'bool')`|`_column_type = ('bool', 'bool')`|
|Matriz_correspondencias.md:9|`orm_fields_misc.py:64`|Json|`_column_type = ('jsonb', 'jsonb')`|`_column_type = ('jsonb', 'jsonb')`|
|Matriz_correspondencias.md:9|`orm_fields_temporal.py:130`|Date|`_column_type = ('date', 'date')`|`_column_type = ('date', 'date')`|
|Matriz_correspondencias.md:9|`orm_fields_temporal.py:209`|Datetime|`_column_type = ('timestamp', 'timestamp')`|`_column_type = ('timestamp', 'timestamp')`|
|Matriz_correspondencias.md:9|`orm_fields_textual.py:537-540`|Char|`def _column_type(self):`|`return ('varchar', f'varchar({size})' if size and size > 0 else 'varch`|
|Matriz_correspondencias.md:9|`orm_fields_textual.py:586`|Text|`_column_type = ('text', 'text')`|`_column_type = ('text', 'text')`|
|Matriz_correspondencias.md:9|`orm_fields_textual.py:607`|Html|`_column_type = ('text', 'text')`|`_column_type = ('text', 'text')`|
|Matriz_correspondencias.md:9|`orm_fields_reference.py:21`|Reference|`_column_type = ('varchar', 'varchar')`|`_column_type = ('varchar', 'varchar')`|
|Matriz_correspondencias.md:9|`orm_fields_relational.py:240`|Many2one|`_column_type = ('int4', 'int4')`|`_column_type = ('int4', 'int4')`|
|Matriz_correspondencias.md:10|`orm_fields.py:889-891`|Field|`def column_type(self) -> tuple[str, str] | None:`|`return ('jsonb', 'jsonb') if self.company_dependent or self.translate `|
|Matriz_correspondencias.md:11|`orm_fields.py:1255-1279`|update_db|`if self.required and not has_notnull:`|`sql.drop_not_null(model.env.cr, model._table, self.name)`|
|Matriz_correspondencias.md:12|`orm_fields_relational.py:293-318`|Many2one|`def update_db(self, model, columns):`|` `|
|Matriz_correspondencias.md:13|`orm_registry.py:1003-1050`|add_foreign_key|`self, table1: str, column1: str, table2: str, column2: str,`|`conname = sql.get_foreign_keys(cr, table1, column1, table2, column2, o`|
|Matriz_correspondencias.md:14|`orm_fields_relational.py:1373-1430`|Many2many|`def update_db(self, model, columns):`|` `|
|Matriz_correspondencias.md:15|`orm_models.py:2506`|BaseModel|`def _auto_init(self) -> None:`|`def _auto_init(self) -> None:`|
|Matriz_correspondencias.md:15|`orm_models.py:406`|BaseModel|`_auto: bool = False`|`_auto: bool = False`|
|Matriz_correspondencias.md:16|`orm_fields_relational.py:1347-1360`|_setup_relation|`fields = model.pool.many2many_relations[self.relation, self.column1, s`|`continue`|
|Matriz_correspondencias.md:18|`orm_model_classes.py:512-537`|-|`def _add_inherited_fields(model_cls: type[BaseModel]):`|`copy=field.copy,`|
|Matriz_correspondencias.md:19|`orm_models.py:2587`|BaseModel|`def init(self) -> None:`|`def init(self) -> None:`|
|Matriz_correspondencias.md:20|`orm_table_objects.py:27-241`|-|`class TableObject:`|`self.message = message`|
|Matriz_correspondencias.md:20|`tools_sql.py:463-474`|-|`def constraint_definition(cr: str, tablename: str, constraintname: str`|` `|
|Matriz_correspondencias.md:20|`tools_sql.py:578-589`|-|`def index_definition(cr: Cursor, indexname: str) -> tuple[str, str | N`|` `|
|Matriz_correspondencias.md:20|`tools_sql.py:624-643`|-|`def add_index(cr: Cursor, indexname: str, tablename: str, definition: `|` `|
|Matriz_correspondencias.md:21|`orm_registry.py:908-1000`|Registry|`def check_indexes(self, cr: Cursor, model_names: Iterable[str]) -> Non`|`_schema.info("Keep unexpected index %s on table %s", indexname, tablen`|
|Matriz_correspondencias.md:21|`tools_sql.py:788-790`|-|`def make_index_name(table_name: str, column_name: str) -> str:`|`return make_identifier(f"{table_name}__{column_name}_index")`|
|Matriz_correspondencias.md:22|`tools_sql.py:776-790`|-|`def make_identifier(identifier: str) -> str:`|`return make_identifier(f"{table_name}__{column_name}_index")`|
|Matriz_correspondencias.md:23|`addons_base_models_ir_model.py:2164-2235`|IrModelConstraint|`def _reflect_constraint(self, model, conname, type, definition, module`|` `|
|Matriz_correspondencias.md:23|`addons_base_models_ir_model.py:2282-2300`|IrModelRelation|`def _reflect_relation(self, model, table, module):`|`cr.execute(query, (table, self.env.uid, self.env.uid, module, model._n`|
|Matriz_correspondencias.md:23|`addons_base_models_ir_model.py:1651-1700`|-|`class IrModelInherit(models.Model):`|`""",`|
|Matriz_correspondencias.md:24|`addons_base_models_ir_sequence.py:12-18`|-|`def _create_sequence(cr, seq_name: str, number_increment: int, number_`|` `|
|Matriz_correspondencias.md:24|`addons_base_models_ir_sequence.py:52-53`|-|`def _select_nextval(cr, seq_name):`|`cr.execute("SELECT nextval(%s)", [seq_name])`|
|Matriz_correspondencias.md:24|`tools_sql.py:267-290`|-|`def create_model_table(cr: Cursor, tablename: str, comment: str | None`|` `|
|Matriz_correspondencias.md:25|`tools_sql.py:214-247`|-|`class TableKind(enum.Enum):`|`#     "work" with something like an index or sequence`|
|Matriz_correspondencias.md:25|`orm_model_classes.py:588-606`|_add_manual_models|`# adapt _auto and _log_access if necessary`|`attrs['_log_access'] = set(models.LOG_ACCESS_COLUMNS) <= columns`|
|Matriz_correspondencias.md:26|`orm_models.py:2462-2490`|BaseModel|`def _check_removed_columns(self, log=False):`|`@deprecated("Since 20.0, field initialization is defined in Field.init`|
