"""INV-01.01.07.01. Extracción de solo lectura de la topología. Solo por stdin de laboratorio.py, en la red aislada, sobre una copia desechable.
No escribe en la base ni en Odoo. Emite un único JSON por stdout."""
import sys, os, json
db = 'inv0701'
assert __debug__ and os.getuid() == 100 and set(os.listdir('/sys/class/net')) == {'lo'}
sys.path.insert(0, '/opt/odoo')
import odoo.init
from odoo import release
from odoo.tools import config
from odoo.orm.registry import Registry
import psycopg2
config.parse_config(['--db_host=127.0.0.1', '--db_user=ensayo', '-d', db, '--no-http', '--max-cron-threads=0', '--workers=0',
                     '--data-dir=/tmp/lab', '--addons-path=/opt/odoo/odoo/addons,/mnt/extra-addons'], setup_logging=False)
assert release.version == '20.0+e-20261202'
reg = Registry(db); assert reg.ready
cn = psycopg2.connect(host='127.0.0.1', dbname=db, user='lector'); cn.autocommit = True; cr = cn.cursor()
def q(s): cr.execute(s); return cr.fetchall()
REL = ('many2one', 'one2many', 'many2many', 'reference', 'many2one_reference')
out = dict(version=release.version, models=[], fields=[])
for name in sorted(reg.models):
    c = reg[name]
    out['models'].append(dict(name=name, table=getattr(c, '_table', None), auto=bool(getattr(c, '_auto', False)), abstract=bool(getattr(c, '_abstract', False)),
                              transient=bool(getattr(c, '_transient', False)), inherits=dict(getattr(c, '_inherits', {}) or {}), module=getattr(c, '_module', None)))
    for f in c._fields.values():
        if f.type not in REL: continue
        out['fields'].append(dict(model=name, name=f.name, type=f.type, comodel=getattr(f, 'comodel_name', None), store=bool(f.store), required=bool(f.required),
            ondelete=getattr(f, 'ondelete', None), delegate=bool(getattr(f, 'delegate', False)), inverse_name=getattr(f, 'inverse_name', None),
            relation=getattr(f, 'relation', None), column1=getattr(f, 'column1', None), column2=getattr(f, 'column2', None),
            company_dependent=bool(f.company_dependent), related=bool(f.related), compute=bool(f.compute), inherited=bool(f.inherited),
            model_field=getattr(f, 'model_field', None), modules=list(f._modules)))
out['ir_model_fields'] = q("""SELECT model,name,ttype,relation,relation_table,column1,column2,on_delete,store,modules,state,required FROM ir_model_fields
    WHERE ttype IN ('many2one','one2many','many2many','reference','many2one_reference') ORDER BY model,name""")
out['ir_model'] = q("SELECT model,state,transient FROM ir_model ORDER BY model")
out['ir_model_owner'] = q("SELECT m.model,d.module FROM ir_model_data d JOIN ir_model m ON d.res_id=m.id WHERE d.model='ir.model' ORDER BY m.model,d.module")
out['ir_model_inherit'] = q("""SELECT m.model,p.model,f.name FROM ir_model_inherit i JOIN ir_model m ON m.id=i.model_id JOIN ir_model p ON p.id=i.parent_id
    LEFT JOIN ir_model_fields f ON f.id=i.parent_field_id ORDER BY 1,2,3""")
out['modules'] = q("SELECT name,state FROM ir_module_module ORDER BY name")
out['deps'] = q("SELECT m.name,d.name FROM ir_module_module_dependency d JOIN ir_module_module m ON m.id=d.module_id ORDER BY 1,2")
out['fks'] = q("""SELECT c.relname,a.attname,r.relname,k.confdeltype FROM pg_constraint k JOIN pg_class c ON c.oid=k.conrelid JOIN pg_class r ON r.oid=k.confrelid
    JOIN pg_attribute a ON a.attrelid=c.oid AND a.attnum=k.conkey[1] WHERE k.contype='f' AND array_length(k.conkey,1)=1 AND c.relnamespace='public'::regnamespace ORDER BY 1,2,3""")
out['tables'] = [r[0] for r in q("SELECT relname FROM pg_class WHERE relkind='r' AND relnamespace='public'::regnamespace ORDER BY 1")]
print(json.dumps(out, default=str, ensure_ascii=False, sort_keys=True, separators=(',', ':')), flush=True)
