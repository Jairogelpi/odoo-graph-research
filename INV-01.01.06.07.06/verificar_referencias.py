"""Lista cada referencia de línea de los documentos 06.07.x con el texto real de la línea citada (inicio y fin del rango).
Uso: python verificar_referencias.py > Verificacion_referencias.md   (la revisión de que el texto coincide con la afirmación es humana)."""
import re, sys
from pathlib import Path
R = Path(__file__).resolve().parent.parent
F = R / 'INV-01.01.06.07.06' / 'Fuentes'
FILES = {'commands': 'orm_commands.py', '': 'orm_fields_relational.py', 'reg': 'orm_registry.py', 'fields': 'orm_fields.py', 'models': 'orm_models.py',
 'fields_relational.py': 'orm_fields_relational.py', 'fields_reference.py': 'orm_fields_reference.py', 'registry.py': 'orm_registry.py', 'models.py': 'orm_models.py', 'fields.py': 'orm_fields.py',
 'sale_order.py': 'addons_sale_models_sale_order.py', 'sale_order_line.py': 'addons_sale_models_sale_order_line.py', 'res_partner.py': 'addons_base_models_res_partner.py',
 'product_product.py': 'addons_product_models_product_product.py', 'base/ir_attachment.py': 'addons_base_models_ir_attachment.py', 'mail/mail_message.py': 'addons_mail_models_mail_message.py',
 'ir_actions.py': 'addons_base_models_ir_actions.py', 'ir_ui_menu.py': 'addons_base_models_ir_ui_menu.py', 'res_users.py': 'addons_base_models_res_users.py',
 'orm_fields_properties.py': 'orm_fields_properties.py', 'ir_model': 'addons_base_models_ir_model.py', 'sale/product_template.py': 'addons_sale_models_product_template.py', 'product_template.py': 'addons_sale_models_product_template.py', 'account_move_line.py': 'addons_sale_models_account_move_line.py', 'sale_subscription/sale_order.py': 'addons_sale_subscription_models_sale_order.py', 'sale_renting_intrastat/account_intrastat_report.py': 'addons_sale_renting_intrastat_models_account_intrastat_report.py', 'account_intrastat_report.py': 'addons_sale_renting_intrastat_models_account_intrastat_report.py', 'orm_fields.py': 'orm_fields.py', 'orm_fields_reference.py': 'orm_fields_reference.py', 'ir_attachment.py': 'addons_base_models_ir_attachment.py', 'mail_message.py': 'addons_mail_models_mail_message.py'}
pat = re.compile(r'(?<![\w/])((?:base/|mail/|sale/|sale_subscription/|sale_renting_intrastat/)?[a-z_]+\.py|reg|fields|models|commands|ir_model)?:(\d+)(?:-(\d+))?')
DOCS = ['INV-01.01.06.07.06/'+x for x in ('Informe.md','Matriz_integridad.md','Matriz_efectos.md','Requisitos_candidatos.md','Preguntas.md','Protocolo_propuesto.md','Inventario.md')]
cache = {}
def encl(ls, n):
    ind = lambda t: len(t) - len(t.lstrip())
    cur = ind(ls[n - 1]) if n <= len(ls) and ls[n - 1].strip() else 99
    for i in range(min(n, len(ls)) - 1, -1, -1):
        t = ls[i]
        m = re.match(r'\s*(?:async\s+)?(?:def|class)\s+(\w+)', t)
        if m and ind(t) < cur: return m.group(1)
        if t.strip() and not t.lstrip().startswith(('#', '@')): cur = min(cur, ind(t))
    return '-'
def lines(f):
    if f not in cache: cache[f] = (F / f).read_text(encoding='utf8').split('\n')
    return cache[f]
print('# Verificación de referencias de línea · 06.07.06\n\nGenerado por `verificar_referencias.py`. Cada fila: documento:línea, referencia, archivo, texto de la primera y última línea citadas. La coincidencia con la afirmación se revisó manualmente.\n')
print('|Documento|Referencia|Archivo|Función contenedora|Primera línea|Última línea|\n|---|---|---|---|---|---|')
bad = 0
for d in DOCS + ['KNOWLEDGE_REGISTER.md']:
    for n, line in enumerate((R / d).read_text(encoding='utf8').split('\n'), 1):
        if d == 'KNOWLEDGE_REGISTER.md' and not re.match(r'\|K(9[8-9]|\d{3})\|', line): continue
        for m in pat.finditer(line):
            key, a, b = m.group(1) or '', int(m.group(2)), int(m.group(3) or m.group(2))
            f = FILES.get(key)
            if not f: print(f'|{d}:{n}|{m.group(0)}|?|NO RESUELTA||'); bad += 1; continue
            ls = lines(f)
            ta = ls[a - 1].strip()[:70] if a <= len(ls) else 'FUERA'; tb = ls[b - 1].strip()[:70] if b <= len(ls) else 'FUERA'
            print(f'|{d}:{n}|`{m.group(0)}`|{f}|{encl(ls, a)}|`{ta}`|`{tb}`|'.replace('|`|', '|`').replace('``', '` `'))
print(f'\nReferencias no resueltas: {bad}')
