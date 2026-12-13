# Verificación de referencias de línea · 06.07.05

Generado por `verificar_referencias.py`. Cada fila: documento:línea, referencia, archivo, texto de la primera y última línea citadas. La coincidencia con la afirmación se revisó manualmente.

|Documento|Referencia|Archivo|Función contenedora|Primera línea|Última línea|
|---|---|---|---|---|---|
|INV-01.01.06.07.05/Informe.md:10|`models:1385-1399`|orm_models.py|default_get|`for cmd in value:`|`self.env[field.comodel_name].browse(cmd[1]).check_access('unlink')`|
|INV-01.01.06.07.05/Informe.md:10|`models:1317`|orm_models.py|BaseModel|`def default_get(self, fields: Sequence[str]) -> ValuesType:`|`def default_get(self, fields: Sequence[str]) -> ValuesType:`|
|INV-01.01.06.07.05/Informe.md:15|`commands:11`|orm_commands.py|-|`class Command(enum.IntEnum):`|`class Command(enum.IntEnum):`|
|INV-01.01.06.07.05/Informe.md:15|`commands:43-126`|orm_commands.py|Command|`@classmethod`|`return (cls.SET, 0, ids)`|
|INV-01.01.06.07.05/Informe.md:16|`commands:59`|orm_commands.py|create|`return (cls.CREATE, 0, values)`|`return (cls.CREATE, 0, values)`|
|INV-01.01.06.07.05/Informe.md:17|`:810-832`|orm_fields_relational.py|_RelationalMulti|`def _parse_write_commands(self, records_commands_list: list[tuple[Base`|`return records, records_commands_list`|
|INV-01.01.06.07.05/Informe.md:17|`:831`|orm_fields_relational.py|_parse_write_commands|`assert all(records._ids) or not any(records._ids), f"{records_commands`|`assert all(records._ids) or not any(records._ids), f"{records_commands`|
|INV-01.01.06.07.05/Informe.md:18|`:1090-1119`|orm_fields_relational.py|write_batch|`if command[0] == Command.CREATE:`|`lines[inverse] = recs[-1]`|
|INV-01.01.06.07.05/Informe.md:18|`:1131-1150`|orm_fields_relational.py|write_batch|`for recs, commands in records_commands_list:`|`inverse_field._update_cache(lines, last.id)`|
|INV-01.01.06.07.05/Informe.md:18|`:1536-1576`|orm_fields_relational.py|write_batch|`for command in commands:`|`relation_set(recs._ids, line_ids)`|
|INV-01.01.06.07.05/Informe.md:18|`:1183-1184`|orm_fields_relational.py|write_batch|`else:`|`assert False, command`|
|INV-01.01.06.07.05/Informe.md:19|`:625-690`|orm_fields_relational.py|_RelationalMulti|`def convert_to_cache(self, value, records, validate=True):`|`raise ValueError("Wrong value for %s: %s" % (self, value))`|
|INV-01.01.06.07.05/Informe.md:20|`:1043-1049`|orm_fields_relational.py|write_batch|`browse = comodel.browse`|`records[self.name]`|
|INV-01.01.06.07.05/Informe.md:20|`:1541`|orm_fields_relational.py|write_batch|`line_id = comodel.new(command[2], ref=command[1]).id`|`line_id = comodel.new(command[2], ref=command[1]).id`|
|INV-01.01.06.07.05/Informe.md:20|`:1550`|orm_fields_relational.py|write_batch|`line_id = NewId(line_id)`|`line_id = NewId(line_id)`|
|INV-01.01.06.07.05/Informe.md:20|`:1558`|orm_fields_relational.py|write_batch|`line_id = NewId(line_id)`|`line_id = NewId(line_id)`|
|INV-01.01.06.07.05/Informe.md:20|`:1563`|orm_fields_relational.py|write_batch|`line_id = NewId(line_id)`|`line_id = NewId(line_id)`|
|INV-01.01.06.07.05/Informe.md:20|`:1568`|orm_fields_relational.py|write_batch|`line_id = NewId(line_id)`|`line_id = NewId(line_id)`|
|INV-01.01.06.07.05/Informe.md:20|`:1575`|orm_fields_relational.py|write_batch|`line_ids = OrderedSet(line_id and NewId(line_id) for line_id in line_i`|`line_ids = OrderedSet(line_id and NewId(line_id) for line_id in line_i`|
|INV-01.01.06.07.05/Informe.md:24|`:1051-1122`|orm_fields_relational.py|write_batch|`if self.store and is_real:`|` `|
|INV-01.01.06.07.05/Informe.md:24|`:1460-1633`|orm_fields_relational.py|Many2many|`def write_batch(self, records_commands_list, create=False):`|`))`|
|INV-01.01.06.07.05/Informe.md:27|`:1091`|orm_fields_relational.py|write_batch|`to_create.extend(dict(command[2], **{inverse: record.id}) for record i`|`to_create.extend(dict(command[2], **{inverse: record.id}) for record i`|
|INV-01.01.06.07.05/Informe.md:27|`:1074`|orm_fields_relational.py|flush|`lines = comodel.create(to_create)`|`lines = comodel.create(to_create)`|
|INV-01.01.06.07.05/Informe.md:27|`:1075-1076`|orm_fields_relational.py|flush|`if len(lines.filtered_domain(comodel_domain)) < len(lines):`|`raise ValueError(f"Cannot link inaccessible records in {self} ({comode`|
|INV-01.01.06.07.05/Informe.md:27|`:1092`|orm_fields_relational.py|write_batch|`allow_full_delete = False`|`allow_full_delete = False`|
|INV-01.01.06.07.05/Informe.md:28|`:1538-1539`|orm_fields_relational.py|write_batch|`if is_real:`|`to_create.append((recs._ids, command[2]))`|
|INV-01.01.06.07.05/Informe.md:28|`:1578-1582`|orm_fields_relational.py|write_batch|`if to_create:`|`relation_add(ids, line.id)`|
|INV-01.01.06.07.05/Informe.md:28|`:1572`|orm_fields_relational.py|write_batch|`to_create = [(OrderedSet(ids) - OrderedSet(recs._ids), vals) for (ids,`|`to_create = [(OrderedSet(ids) - OrderedSet(recs._ids), vals) for (ids,`|
|INV-01.01.06.07.05/Informe.md:29|`:1135`|orm_fields_relational.py|write_batch|`line = comodel.new(command[2], ref=command[1])`|`line = comodel.new(command[2], ref=command[1])`|
|INV-01.01.06.07.05/Informe.md:29|`:1541`|orm_fields_relational.py|write_batch|`line_id = comodel.new(command[2], ref=command[1]).id`|`line_id = comodel.new(command[2], ref=command[1]).id`|
|INV-01.01.06.07.05/Informe.md:30|`models:4117`|orm_models.py|create|`self.check_access('create')`|`self.check_access('create')`|
|INV-01.01.06.07.05/Informe.md:30|`:1592-1599`|orm_fields_relational.py|write_batch|`lines = comodel.browse(added_ids)`|`raise ValueError(f"Cannot link inaccessible records in {self} ({comode`|
|INV-01.01.06.07.05/Informe.md:33|`:1093-1095`|orm_fields_relational.py|write_batch|`elif command[0] == Command.UPDATE:`|`browse((command[1],)).with_prefetch(prefetch_ids).write(command[2])`|
|INV-01.01.06.07.05/Informe.md:33|`:1543-1547`|orm_fields_relational.py|write_batch|`elif command[0] == Command.UPDATE:`|`comodel.browse((line_id,)).with_prefetch(prefetch_ids).write(command[2`|
|INV-01.01.06.07.05/Informe.md:34|`:1137-1138`|orm_fields_relational.py|write_batch|`elif command[0] == Command.UPDATE:`|`browse((command[1],)).update(command[2])`|
|INV-01.01.06.07.05/Informe.md:34|`:1548-1551`|orm_fields_relational.py|write_batch|`else:`|`comodel.browse((line_id,)).update(command[2])`|
|INV-01.01.06.07.05/Informe.md:34|`:1175-1180`|orm_fields_relational.py|write_batch|`elif command[0] == Command.UPDATE:`|`lines.update(command[2])`|
|INV-01.01.06.07.05/Informe.md:35|`models:3849-3852`|orm_models.py|write|`self.check_access('write')`|`self.check_field_access(self._fields[field_name], 'write')`|
|INV-01.01.06.07.05/Informe.md:38|`:1096-1097`|orm_fields_relational.py|write_batch|`elif command[0] == Command.DELETE:`|`to_delete.append(command[1])`|
|INV-01.01.06.07.05/Informe.md:38|`:1068-1071`|orm_fields_relational.py|flush|`if to_delete:`|`to_delete.clear()`|
|INV-01.01.06.07.05/Informe.md:38|`:1552-1555`|orm_fields_relational.py|write_batch|`elif command[0] == Command.DELETE:`|`to_delete.append(line_id)`|
|INV-01.01.06.07.05/Informe.md:38|`:1584-1587`|orm_fields_relational.py|write_batch|`if to_delete:`|`relation_delete(to_delete)`|
|INV-01.01.06.07.05/Informe.md:38|`:1525-1531`|orm_fields_relational.py|write_batch|`def relation_delete(ys):`|`ys1.difference_update(ys)`|
|INV-01.01.06.07.05/Informe.md:39|`:1139-1140`|orm_fields_relational.py|write_batch|`elif command[0] in (Command.DELETE, Command.UNLINK):`|`browse((command[1],))[inverse] = False`|
|INV-01.01.06.07.05/Informe.md:39|`:1181-1182`|orm_fields_relational.py|write_batch|`elif command[0] in (Command.DELETE, Command.UNLINK):`|`unlink(browse((command[1],)))`|
|INV-01.01.06.07.05/Informe.md:39|`:1556-1559`|orm_fields_relational.py|write_batch|`else:`|`relation_delete((line_id,))`|
|INV-01.01.06.07.05/Informe.md:40|`commands:76-78`|orm_commands.py|delete|`In case of a :class:`~odoo.fields.Many2many` relation, removing the`|`other records.`|
|INV-01.01.06.07.05/Informe.md:41|`models:3667`|orm_models.py|unlink|`self.check_access('unlink')`|`self.check_access('unlink')`|
|INV-01.01.06.07.05/Informe.md:44|`:1059-1063`|orm_fields_relational.py|write_batch|`def unlink(lines):`|`lines[inverse] = False`|
|INV-01.01.06.07.05/Informe.md:44|`:1560-1564`|orm_fields_relational.py|write_batch|`elif command[0] == Command.UNLINK:`|`relation_remove(recs._ids, line_id)`|
|INV-01.01.06.07.05/Informe.md:44|`:1510-1514`|orm_fields_relational.py|write_batch|`def relation_remove(xs, y):`|`new_relation[x].discard(y)`|
|INV-01.01.06.07.05/Informe.md:45|`:1139-1140`|orm_fields_relational.py|write_batch|`elif command[0] in (Command.DELETE, Command.UNLINK):`|`browse((command[1],))[inverse] = False`|
|INV-01.01.06.07.05/Informe.md:45|`:1181-1182`|orm_fields_relational.py|write_batch|`elif command[0] in (Command.DELETE, Command.UNLINK):`|`unlink(browse((command[1],)))`|
|INV-01.01.06.07.05/Informe.md:49|`:1100-1102`|orm_fields_relational.py|write_batch|`elif command[0] == Command.LINK:`|`allow_full_delete = False`|
|INV-01.01.06.07.05/Informe.md:49|`:1081-1082`|orm_fields_relational.py|flush|`# linking missing lines should fail`|`lines.mapped(inverse)`|
|INV-01.01.06.07.05/Informe.md:49|`:1083-1084`|orm_fields_relational.py|flush|`if len(lines.filtered_domain(comodel_domain)) < len(lines):`|`raise ValueError(f"Cannot link inaccessible records in {self} ({comode`|
|INV-01.01.06.07.05/Informe.md:49|`:1085`|orm_fields_relational.py|flush|`lines[inverse] = record`|`lines[inverse] = record`|
|INV-01.01.06.07.05/Informe.md:49|`:1565-1569`|orm_fields_relational.py|write_batch|`elif command[0] == Command.LINK:`|`relation_add(recs._ids, line_id)`|
|INV-01.01.06.07.05/Informe.md:49|`:1592-1599`|orm_fields_relational.py|write_batch|`lines = comodel.browse(added_ids)`|`raise ValueError(f"Cannot link inaccessible records in {self} ({comode`|
|INV-01.01.06.07.05/Informe.md:49|`:1618`|orm_fields_relational.py|write_batch|`"INSERT INTO %s (%s, %s) SELECT * FROM UNNEST(%s, %s) ON CONFLICT DO N`|`"INSERT INTO %s (%s, %s) SELECT * FROM UNNEST(%s, %s) ON CONFLICT DO N`|
|INV-01.01.06.07.05/Informe.md:50|`:1141-1142`|orm_fields_relational.py|write_batch|`elif command[0] == Command.LINK:`|`browse((command[1],))[inverse] = recs[-1]`|
|INV-01.01.06.07.05/Informe.md:50|`:1170-1171`|orm_fields_relational.py|write_batch|`elif command[0] == Command.LINK:`|`link(recs[-1], browse((command[1],)))`|
|INV-01.01.06.07.05/Informe.md:53|`:1103-1104`|orm_fields_relational.py|write_batch|`elif command[0] in (Command.CLEAR, Command.SET):`|`line_ids = command[2] if command[0] == Command.SET else []`|
|INV-01.01.06.07.05/Informe.md:53|`:1114-1118`|orm_fields_relational.py|write_batch|`flush()`|`unlink(comodel.search(domain))`|
|INV-01.01.06.07.05/Informe.md:53|`:1105-1113`|orm_fields_relational.py|write_batch|`if not allow_full_delete:`|`continue`|
|INV-01.01.06.07.05/Informe.md:54|`:1516-1523`|orm_fields_relational.py|write_batch|`def relation_set(xs, ys):`|`new_relation[x] = OrderedSet(ys)`|
|INV-01.01.06.07.05/Informe.md:54|`:1570-1576`|orm_fields_relational.py|write_batch|`elif command[0] in (Command.CLEAR, Command.SET):`|`relation_set(recs._ids, line_ids)`|
|INV-01.01.06.07.05/Informe.md:54|`:1487-1496`|orm_fields_relational.py|write_batch|`relation_records = records.sudo() if self.store else records`|`new_relation = {x: OrderedSet(ys) for x, ys in old_relation.items()}`|
|INV-01.01.06.07.05/Informe.md:54|`:1607-1608`|orm_fields_relational.py|write_batch|`if old_inactive_relation is not None:`|`new_ids += tuple(old_inactive_relation[record.id])`|
|INV-01.01.06.07.05/Informe.md:55|`:1143-1144`|orm_fields_relational.py|write_batch|`elif command[0] == Command.CLEAR:`|`self._update_cache(recs, ())`|
|INV-01.01.06.07.05/Informe.md:58|`:1114-1119`|orm_fields_relational.py|write_batch|`flush()`|`lines[inverse] = recs[-1]`|
|INV-01.01.06.07.05/Informe.md:58|`:1107-1112`|orm_fields_relational.py|write_batch|`if line_ids:`|`allow_full_delete = False`|
|INV-01.01.06.07.05/Informe.md:59|`:1516-1523`|orm_fields_relational.py|write_batch|`def relation_set(xs, ys):`|`new_relation[x] = OrderedSet(ys)`|
|INV-01.01.06.07.05/Informe.md:60|`:1145-1150`|orm_fields_relational.py|write_batch|`elif command[0] == Command.SET:`|`inverse_field._update_cache(lines, last.id)`|
|INV-01.01.06.07.05/Informe.md:60|`:1163-1167`|orm_fields_relational.py|write_batch|`if command[0] == Command.SET:`|`self._update_cache(recs[-1], lines._ids)`|
|INV-01.01.06.07.05/Informe.md:64|`:1065-1086`|orm_fields_relational.py|write_batch|`def flush():`|`to_link.clear()`|
|INV-01.01.06.07.05/Informe.md:64|`:1114`|orm_fields_relational.py|write_batch|`flush()`|`flush()`|
|INV-01.01.06.07.05/Informe.md:64|`:1081-1082`|orm_fields_relational.py|flush|`# linking missing lines should fail`|`lines.mapped(inverse)`|
|INV-01.01.06.07.05/Informe.md:65|`:1578-1587`|orm_fields_relational.py|write_batch|`if to_create:`|`relation_delete(to_delete)`|
|INV-01.01.06.07.05/Informe.md:66|`:1105-1113`|orm_fields_relational.py|write_batch|`if not allow_full_delete:`|`continue`|
|INV-01.01.06.07.05/Informe.md:67|`:1101`|orm_fields_relational.py|write_batch|`to_link[recs[-1]].add(command[1])`|`to_link[recs[-1]].add(command[1])`|
|INV-01.01.06.07.05/Informe.md:67|`:1119`|orm_fields_relational.py|write_batch|`lines[inverse] = recs[-1]`|`lines[inverse] = recs[-1]`|
|INV-01.01.06.07.05/Informe.md:68|`:1056`|orm_fields_relational.py|write_batch|`allow_full_delete = not create`|`allow_full_delete = not create`|
|INV-01.01.06.07.05/Informe.md:68|`models:4434-4442`|orm_models.py|_create|`if other_fields:`|`])`|
|INV-01.01.06.07.05/Informe.md:68|`:589`|orm_fields_relational.py|_RelationalMulti|`write_sequence = 20`|`write_sequence = 20`|
|INV-01.01.06.07.05/Informe.md:68|`models:3869-3872`|orm_models.py|write|`field_values = sorted(`|`)                                           # [(field, value)]`|
|INV-01.01.06.07.05/Informe.md:68|`models:3876-3900`|orm_models.py|write|`for field, value in field_values:`|`protected.update(self.pool.field_computed.get(field, [field]))`|
|INV-01.01.06.07.05/Informe.md:69|`:1618`|orm_fields_relational.py|write_batch|`"INSERT INTO %s (%s, %s) SELECT * FROM UNNEST(%s, %s) ON CONFLICT DO N`|`"INSERT INTO %s (%s, %s) SELECT * FROM UNNEST(%s, %s) ON CONFLICT DO N`|
|INV-01.01.06.07.05/Informe.md:78|`:1075-1085`|orm_fields_relational.py|flush|`if len(lines.filtered_domain(comodel_domain)) < len(lines):`|`lines[inverse] = record`|
|INV-01.01.06.07.05/Informe.md:78|`:1598-1599`|orm_fields_relational.py|write_batch|`if is_real and len(lines.filtered_domain(comodel_domain := self.get_co`|`raise ValueError(f"Cannot link inaccessible records in {self} ({comode`|
|INV-01.01.06.07.05/Informe.md:78|`:1117`|orm_fields_relational.py|write_batch|`domain = self.get_comodel_domain(model) & Domain(inverse, 'in', recs.i`|`domain = self.get_comodel_domain(model) & Domain(inverse, 'in', recs.i`|
|INV-01.01.06.07.05/Informe.md:79|`:1039`|orm_fields_relational.py|write_batch|`comodel = model.env[self.comodel_name].with_context(**self.context)`|`comodel = model.env[self.comodel_name].with_context(**self.context)`|
|INV-01.01.06.07.05/Informe.md:79|`:1489-1495`|orm_fields_relational.py|write_batch|`if records.env.context.get('active_test', True):`|`old_inactive_relation = None`|
|INV-01.01.06.07.05/Informe.md:80|`:1592-1599`|orm_fields_relational.py|write_batch|`lines = comodel.browse(added_ids)`|`raise ValueError(f"Cannot link inaccessible records in {self} ({comode`|
|INV-01.01.06.07.05/Informe.md:80|`:1497-1531`|orm_fields_relational.py|write_batch|`inaccessible_coids = (`|`ys1.difference_update(ys)`|
|INV-01.01.06.07.05/Informe.md:80|`:834-839`|orm_fields_relational.py|_RelationalMulti|`def _check_sudo_commands(self, comodel):`|`return comodel`|
|INV-01.01.06.07.05/Informe.md:80|`models:499`|orm_models.py|BaseModel|`_allow_sudo_commands: bool = True`|`_allow_sudo_commands: bool = True`|
|INV-01.01.06.07.05/Informe.md:81|`:1059-1063`|orm_fields_relational.py|write_batch|`def unlink(lines):`|`lines[inverse] = False`|
|INV-01.01.06.07.05/Informe.md:81|`:1427`|orm_fields_relational.py|update_db_foreign_keys|`self.relation, self.column2, comodel._table, 'id', self.ondelete,`|`self.relation, self.column2, comodel._table, 'id', self.ondelete,`|
|INV-01.01.06.07.05/Informe.md:83|`:1641-1707`|orm_fields_relational.py|write_batch|`if sibling_fields := [`|`model.env[model_name].browse(ids).modified(field_names)`|
|INV-01.01.06.07.05/Informe.md:84|`models:3989-3990`|orm_models.py|write|`if self._check_company_auto:`|`self._check_company(list(vals))`|
|INV-01.01.06.07.05/Matriz_comandos.md:7|`:1090-1092`|orm_fields_relational.py|write_batch|`if command[0] == Command.CREATE:`|`allow_full_delete = False`|
|INV-01.01.06.07.05/Matriz_comandos.md:7|`:1538-1539`|orm_fields_relational.py|write_batch|`if is_real:`|`to_create.append((recs._ids, command[2]))`|
|INV-01.01.06.07.05/Matriz_comandos.md:7|`:1578-1582`|orm_fields_relational.py|write_batch|`if to_create:`|`relation_add(ids, line.id)`|
|INV-01.01.06.07.05/Matriz_comandos.md:8|`:1093-1095`|orm_fields_relational.py|write_batch|`elif command[0] == Command.UPDATE:`|`browse((command[1],)).with_prefetch(prefetch_ids).write(command[2])`|
|INV-01.01.06.07.05/Matriz_comandos.md:8|`:1543-1547`|orm_fields_relational.py|write_batch|`elif command[0] == Command.UPDATE:`|`comodel.browse((line_id,)).with_prefetch(prefetch_ids).write(command[2`|
|INV-01.01.06.07.05/Matriz_comandos.md:9|`:1096-1097`|orm_fields_relational.py|write_batch|`elif command[0] == Command.DELETE:`|`to_delete.append(command[1])`|
|INV-01.01.06.07.05/Matriz_comandos.md:9|`:1068-1071`|orm_fields_relational.py|flush|`if to_delete:`|`to_delete.clear()`|
|INV-01.01.06.07.05/Matriz_comandos.md:9|`:1552-1555`|orm_fields_relational.py|write_batch|`elif command[0] == Command.DELETE:`|`to_delete.append(line_id)`|
|INV-01.01.06.07.05/Matriz_comandos.md:9|`:1584-1587`|orm_fields_relational.py|write_batch|`if to_delete:`|`relation_delete(to_delete)`|
|INV-01.01.06.07.05/Matriz_comandos.md:10|`:1059-1063`|orm_fields_relational.py|write_batch|`def unlink(lines):`|`lines[inverse] = False`|
|INV-01.01.06.07.05/Matriz_comandos.md:10|`:1560-1564`|orm_fields_relational.py|write_batch|`elif command[0] == Command.UNLINK:`|`relation_remove(recs._ids, line_id)`|
|INV-01.01.06.07.05/Matriz_comandos.md:10|`:1510-1514`|orm_fields_relational.py|write_batch|`def relation_remove(xs, y):`|`new_relation[x].discard(y)`|
|INV-01.01.06.07.05/Matriz_comandos.md:11|`:1100-1102`|orm_fields_relational.py|write_batch|`elif command[0] == Command.LINK:`|`allow_full_delete = False`|
|INV-01.01.06.07.05/Matriz_comandos.md:11|`:1078-1085`|orm_fields_relational.py|flush|`if to_link:`|`lines[inverse] = record`|
|INV-01.01.06.07.05/Matriz_comandos.md:11|`:1565-1569`|orm_fields_relational.py|write_batch|`elif command[0] == Command.LINK:`|`relation_add(recs._ids, line_id)`|
|INV-01.01.06.07.05/Matriz_comandos.md:12|`:1103-1118`|orm_fields_relational.py|write_batch|`elif command[0] in (Command.CLEAR, Command.SET):`|`unlink(comodel.search(domain))`|
|INV-01.01.06.07.05/Matriz_comandos.md:12|`:1516-1523`|orm_fields_relational.py|write_batch|`def relation_set(xs, ys):`|`new_relation[x] = OrderedSet(ys)`|
|INV-01.01.06.07.05/Matriz_comandos.md:13|`:1114-1119`|orm_fields_relational.py|write_batch|`flush()`|`lines[inverse] = recs[-1]`|
|INV-01.01.06.07.05/Matriz_comandos.md:13|`:1516-1523`|orm_fields_relational.py|write_batch|`def relation_set(xs, ys):`|`new_relation[x] = OrderedSet(ys)`|
|INV-01.01.06.07.05/Matriz_comandos.md:15|`:1123-1150`|orm_fields_relational.py|write_batch|`elif self.store:  # stored and new`|`inverse_field._update_cache(lines, last.id)`|
|INV-01.01.06.07.05/Matriz_comandos.md:15|`:1152-1184`|orm_fields_relational.py|write_batch|`else:  # not stored`|`assert False, command`|
|INV-01.01.06.07.05/Matriz_comandos.md:15|`:1541-1576`|orm_fields_relational.py|write_batch|`line_id = comodel.new(command[2], ref=command[1]).id`|`relation_set(recs._ids, line_ids)`|
|INV-01.01.06.07.05/Matriz_comandos.md:15|`:1183-1184`|orm_fields_relational.py|write_batch|`else:`|`assert False, command`|
|INV-01.01.06.07.05/Matriz_condiciones.md:5|`:1059-1063`|orm_fields_relational.py|write_batch|`def unlink(lines):`|`lines[inverse] = False`|
|INV-01.01.06.07.05/Matriz_condiciones.md:6|`:1059-1063`|orm_fields_relational.py|write_batch|`def unlink(lines):`|`lines[inverse] = False`|
|INV-01.01.06.07.05/Matriz_condiciones.md:8|`:1105-1113`|orm_fields_relational.py|write_batch|`if not allow_full_delete:`|`continue`|
|INV-01.01.06.07.05/Matriz_condiciones.md:9|`:1101`|orm_fields_relational.py|write_batch|`to_link[recs[-1]].add(command[1])`|`to_link[recs[-1]].add(command[1])`|
|INV-01.01.06.07.05/Matriz_condiciones.md:9|`:1119`|orm_fields_relational.py|write_batch|`lines[inverse] = recs[-1]`|`lines[inverse] = recs[-1]`|
|INV-01.01.06.07.05/Matriz_condiciones.md:10|`:1565-1576`|orm_fields_relational.py|write_batch|`elif command[0] == Command.LINK:`|`relation_set(recs._ids, line_ids)`|
|INV-01.01.06.07.05/Matriz_condiciones.md:11|`:1075-1076`|orm_fields_relational.py|flush|`if len(lines.filtered_domain(comodel_domain)) < len(lines):`|`raise ValueError(f"Cannot link inaccessible records in {self} ({comode`|
|INV-01.01.06.07.05/Matriz_condiciones.md:11|`:1083-1084`|orm_fields_relational.py|flush|`if len(lines.filtered_domain(comodel_domain)) < len(lines):`|`raise ValueError(f"Cannot link inaccessible records in {self} ({comode`|
|INV-01.01.06.07.05/Matriz_condiciones.md:12|`:1117`|orm_fields_relational.py|write_batch|`domain = self.get_comodel_domain(model) & Domain(inverse, 'in', recs.i`|`domain = self.get_comodel_domain(model) & Domain(inverse, 'in', recs.i`|
|INV-01.01.06.07.05/Matriz_condiciones.md:13|`:1598-1599`|orm_fields_relational.py|write_batch|`if is_real and len(lines.filtered_domain(comodel_domain := self.get_co`|`raise ValueError(f"Cannot link inaccessible records in {self} ({comode`|
|INV-01.01.06.07.05/Matriz_condiciones.md:14|`:1497-1523`|orm_fields_relational.py|write_batch|`inaccessible_coids = (`|`new_relation[x] = OrderedSet(ys)`|
|INV-01.01.06.07.05/Matriz_condiciones.md:15|`:1487-1496`|orm_fields_relational.py|write_batch|`relation_records = records.sudo() if self.store else records`|`new_relation = {x: OrderedSet(ys) for x, ys in old_relation.items()}`|
|INV-01.01.06.07.05/Matriz_condiciones.md:15|`:1607-1608`|orm_fields_relational.py|write_batch|`if old_inactive_relation is not None:`|`new_ids += tuple(old_inactive_relation[record.id])`|
|INV-01.01.06.07.05/Matriz_condiciones.md:16|`:1123-1150`|orm_fields_relational.py|write_batch|`elif self.store:  # stored and new`|`inverse_field._update_cache(lines, last.id)`|
|INV-01.01.06.07.05/Matriz_condiciones.md:16|`:1541-1576`|orm_fields_relational.py|write_batch|`line_id = comodel.new(command[2], ref=command[1]).id`|`relation_set(recs._ids, line_ids)`|
|INV-01.01.06.07.05/Matriz_condiciones.md:17|`models:4434-4442`|orm_models.py|_create|`if other_fields:`|`])`|
|INV-01.01.06.07.05/Matriz_condiciones.md:17|`:589`|orm_fields_relational.py|_RelationalMulti|`write_sequence = 20`|`write_sequence = 20`|
|INV-01.01.06.07.05/Matriz_condiciones.md:18|`:834-839`|orm_fields_relational.py|_RelationalMulti|`def _check_sudo_commands(self, comodel):`|`return comodel`|
|INV-01.01.06.07.05/Matriz_condiciones.md:19|`:1593-1597`|orm_fields_relational.py|write_batch|`if not model.env.su:`|`raise AccessError(model.env._("Failed to write field %s", self) + "\n"`|
|INV-01.01.06.07.05/Matriz_condiciones.md:20|`:1093-1095`|orm_fields_relational.py|write_batch|`elif command[0] == Command.UPDATE:`|`browse((command[1],)).with_prefetch(prefetch_ids).write(command[2])`|
|INV-01.01.06.07.05/Matriz_condiciones.md:20|`:1543-1547`|orm_fields_relational.py|write_batch|`elif command[0] == Command.UPDATE:`|`comodel.browse((line_id,)).with_prefetch(prefetch_ids).write(command[2`|
|INV-01.01.06.07.05/Matriz_condiciones.md:21|`:1065-1086`|orm_fields_relational.py|write_batch|`def flush():`|`to_link.clear()`|
|KNOWLEDGE_REGISTER.md:274|`commands:11`|orm_commands.py|-|`class Command(enum.IntEnum):`|`class Command(enum.IntEnum):`|
|KNOWLEDGE_REGISTER.md:274|`fields_relational.py:810-832`|orm_fields_relational.py|_RelationalMulti|`def _parse_write_commands(self, records_commands_list: list[tuple[Base`|`return records, records_commands_list`|
|KNOWLEDGE_REGISTER.md:275|`fields_relational.py:1059-1086`|orm_fields_relational.py|write_batch|`def unlink(lines):`|`to_link.clear()`|
|KNOWLEDGE_REGISTER.md:276|`fields_relational.py:1056`|orm_fields_relational.py|write_batch|`allow_full_delete = not create`|`allow_full_delete = not create`|
|KNOWLEDGE_REGISTER.md:277|`fields_relational.py:1497-1587`|orm_fields_relational.py|write_batch|`inaccessible_coids = (`|`relation_delete(to_delete)`|
|KNOWLEDGE_REGISTER.md:278|`fields_relational.py:1093-1095`|orm_fields_relational.py|write_batch|`elif command[0] == Command.UPDATE:`|`browse((command[1],)).with_prefetch(prefetch_ids).write(command[2])`|
|KNOWLEDGE_REGISTER.md:279|`models:1385-1399`|orm_models.py|default_get|`for cmd in value:`|`self.env[field.comodel_name].browse(cmd[1]).check_access('unlink')`|
|KNOWLEDGE_REGISTER.md:279|`models:1317`|orm_models.py|BaseModel|`def default_get(self, fields: Sequence[str]) -> ValuesType:`|`def default_get(self, fields: Sequence[str]) -> ValuesType:`|
|KNOWLEDGE_REGISTER.md:279|`models:1385-1399`|orm_models.py|default_get|`for cmd in value:`|`self.env[field.comodel_name].browse(cmd[1]).check_access('unlink')`|

Referencias no resueltas: 0
