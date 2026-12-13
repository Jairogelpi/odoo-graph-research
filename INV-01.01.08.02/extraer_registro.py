"""INV-01.01.08.02 · Extracción del registro efectivo de Odoo (A): lo que el código espera. Solo por stdin de laboratorio.py. No consulta el catálogo físico."""
import sys, os, json, platform
db = 'inv0802'
assert __debug__ and os.getuid() == 100 and set(os.listdir('/sys/class/net')) == {'lo'}
sys.path.insert(0, '/opt/odoo')
import odoo.init
from odoo import release
from odoo.tools import config
from odoo.orm.registry import Registry
import odoo.tools.sql as osql
config.parse_config(['--db_host=127.0.0.1', '--db_user=ensayo', '-d', db, '--no-http', '--max-cron-threads=0', '--workers=0',
                     '--data-dir=/tmp/lab', '--addons-path=/opt/odoo/odoo/addons,/mnt/extra-addons'], setup_logging=False)
assert release.version == '20.0+e-20261202'
reg = Registry(db); assert reg.ready
out = dict(herramientas=dict(odoo=release.version, python=sys.version.split()[0], plataforma=platform.platform()), has_trigram=bool(getattr(reg, 'has_trigram', False)), has_unaccent=str(getattr(reg, 'has_unaccent', None)), modelos=[], campos=[])
for name in sorted(reg.models):
    c = reg[name]; objs = []
    for key, o in sorted(getattr(c, '_table_objects', {}).items()):
        try: d = o.get_definition(reg); err = None
        except Exception as e: d = None; err = type(e).__name__
        try: fn = o.full_name(c)
        except Exception as e: fn = None
        objs.append(dict(clave=key, nombre=getattr(o, 'name', None), clase=type(o).__name__, nombre_completo=fn, definicion=d, error=err, modulo=getattr(o, '_module', None)))
    out['modelos'].append(dict(nombre=name, tabla=getattr(c, '_table', None), auto=bool(getattr(c, '_auto', False)), abstracto=bool(getattr(c, '_abstract', False)),
        transitorio=bool(getattr(c, '_transient', False)), log_access=bool(getattr(c, '_log_access', False)), parent_store=bool(getattr(c, '_parent_store', False)), objetos_tabla=objs))
    for f in c._fields.values():
        ct = f.column_type
        if not ((f.store and ct) or f.type in ('many2many', 'one2many', 'many2one')): continue
        out['campos'].append(dict(modelo=name, nombre=f.name, tipo=f.type, almacenado=bool(f.store), tipo_columna=list(ct) if ct else None, requerido=bool(f.required),
            indice=f.index if f.index in (None, True, False) else str(f.index), traducible=bool(f.translate), company_dependent=bool(f.company_dependent), heredado=bool(f.inherited),
            manual=bool(f.manual), tamano=getattr(f, 'size', None) if f.type == 'char' else None, comodelo=getattr(f, 'comodel_name', None), ondelete=getattr(f, 'ondelete', None),
            relacion=getattr(f, 'relation', None), columna1=getattr(f, 'column1', None), columna2=getattr(f, 'column2', None), modulos=list(f._modules)))
print(json.dumps(out, default=str, ensure_ascii=False, sort_keys=True, separators=(',', ':')), flush=True)
