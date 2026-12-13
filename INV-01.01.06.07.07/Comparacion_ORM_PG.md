# Comparación registro ORM – PostgreSQL (A1)

Observación; la instalación es la copia desechable del laboratorio.

## Many2one nativos

|Campo|`ondelete` (ORM)|`required`|FK real (`confdeltype`, destino)|`NOT NULL` real|
|---|---|---|---|---|
|sale.order.line.order_id|cascade|True|[["c","sale_order"]]|True|
|res.partner.parent_id|set null|False|[["n","res_partner"]]|False|
|res.partner.category.parent_id|cascade|False|[["c","res_partner_category"]]|False|
|sale.order.line.product_id|restrict|False|[["r","product_product"]]|False|
|sale.order.partner_id|restrict|True|[["r","res_partner"]]|True|

## Many2many nativos

|Campo|Tabla|Columnas (ORM)|FK col1 / col2|PK real|Índice real|
|---|---|---|---|---|---|
|res.partner.category_id|res_partner_res_partner_category_rel|partner_id, category_id|[["c","res_partner"]] / [["c","res_partner_category"]]|[["category_id","partner_id"]]|[["partner_id","category_id"]]|
|res.partner.category.partner_ids|res_partner_res_partner_category_rel|category_id, partner_id|[["c","res_partner_category"]] / [["c","res_partner"]]|[["category_id","partner_id"]]|[["partner_id","category_id"]]|
|sale.order.line.invoice_lines|sale_order_line_invoice_rel|order_line_id, invoice_line_id|[["c","sale_order_line"]] / [["c","account_move_line"]]|[["invoice_line_id","order_line_id"]]|[["order_line_id","invoice_line_id"]]|
|account.move.line.sale_line_ids|sale_order_line_invoice_rel|invoice_line_id, order_line_id|[["c","account_move_line"]] / [["c","sale_order_line"]]|[["invoice_line_id","order_line_id"]]|[["order_line_id","invoice_line_id"]]|
|product.template.optional_product_ids|product_optional_rel|src_id, dest_id|[["c","product_template"]] / [["c","product_template"]]|[["src_id","dest_id"]]|[["dest_id","src_id"]]|

## Barrido global (caracterización de la instalación)

- Many2one almacenados con FK esperada: 2294; con FK coincidente: 2286; sin FK: 8; con acción distinta: 0; `required` sin `NOT NULL`: 0.
- Sin FK (primeros ejemplos): [["sin_fk","account.report.line","action_id"],["sin_fk","account.return.check.template","action_id"],["sin_fk","ir.actions.todo","action_id"],["sin_fk","ir.embedded.actions","action_id"],["sin_fk","ir.filters","action_id"],["sin_f.
- Ternas de Many2many registradas: 610; ternas compartidas por varios campos: 1; relaciones sin clave primaria detectada: ["ir_attachment_spreadsheet_mixin_rel","ir_attachment_spreadsheet_mixin_rel"].
