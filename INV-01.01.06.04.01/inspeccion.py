"""Solo para laboratorio.py. Sin llamadas de negocio ni evaluación de funciones de campo."""
import sys, os, inspect, json, pathlib, hashlib, ast, threading
from collections.abc import Mapping
import psycopg2
def log(*a): print('CONTROL',*a,file=sys.stderr,flush=True)
bases=('inv604a','inv604b')
assert os.getuid()==100 and set(os.listdir('/sys/class/net'))=={'lo'}
sessions={}
for db in bases:
    with psycopg2.connect(host='127.0.0.1',dbname=db,user='lector') as conn:
        with conn.cursor() as cr:
            cr.execute("select current_database(),current_user,current_setting('transaction_read_only'),current_setting('is_superuser')")
            sessions[db]=cr.fetchone()
            assert sessions[db]==(db,'lector','on','off')
            log('Sesión',sessions[db])
            cr.execute("select name,latest_version from ir_module_module where state='installed' order by name")
            modules=dict(cr.fetchall())
    conn.close()
sys.path.insert(0,'/opt/odoo')
import odoo.init
from odoo import release
from odoo.tools import config
from odoo.orm.registry import Registry
from odoo.orm.models import MetaModel
from odoo.orm.fields import Field
from odoo.orm.model_classes import SHARED_FIELD_CACHE as cache
config.parse_config(['--db_host=127.0.0.1','--db_user=lector','-d',','.join(bases),'--no-http','--max-cron-threads=0','--workers=0','--data-dir=/tmp/lab','--addons-path=/opt/odoo/odoo/addons,/mnt/extra-addons'],setup_logging=False)
assert not any(config[k] for k in ('http_enable','max_cron_threads','workers','init','update'))
assert release.version=='20.0+e-20261202'
log('Inicio',release.version,sys.version.split()[0],'sin HTTP, workers, cron, instalación o actualización')
props={'name':'string required readonly copy index default','expected_date':'string help compute store readonly','show_sol_numbers':'related related_field string help readonly store'}
keys='model_name name type _module _modules _args__ _base_fields__ _shareable _setup_done'
def label(c): return c.__module__+'.'+c.__qualname__
def value(x):
    if isinstance(x,Field):return x.model_name+'.'+x.name
    if isinstance(x,Mapping):return {k:value(v) for k,v in x.items()}
    if isinstance(x,(tuple,list)):return [value(y) for y in x]
    if inspect.isfunction(x):
        return {'funcion':label(x),'archivo':x.__code__.co_filename,'linea':x.__code__.co_firstlineno,'firma':str(inspect.signature(x,eval_str=False))}
    if x is None or isinstance(x,(str,bool,int,float)):return x
    return {'tipo':label(type(x))}
def data(f,names):
    return {k:value(getattr(f,k)) for k in names.split()}
def origins(f,names):
    return {k:('local' if k in vars(f) else next((label(c) for c in type(f).__mro__ if k in vars(c)),'indeterminado')) for k in names.split()}
def gather(c,n):
    return [(owner,f) for owner in reversed(c._model_classes__) if isinstance(owner,MetaModel)
            for f in owner._field_definitions if f.name==n]
sources={}
def declaration(c,owner,f):
    p=pathlib.Path(inspect.getsourcefile(owner))
    raw=p.read_bytes()
    sources[str(p)]=hashlib.sha256(raw).hexdigest()
    start=inspect.getsourcelines(owner)[1]
    matches=[s for node in ast.parse(raw).body if isinstance(node,ast.ClassDef) and node.name==owner.__name__ and node.lineno>=start
             for s in node.body if isinstance(s,ast.Assign) and any(isinstance(t,ast.Name) and t.id==f.name for t in s.targets)]
    return {'clase':label(owner),'mro':c.__mro__.index(owner),'modulo':owner._module,'archivo':str(p),'linea_clase':start,
        'lineas':[[s.lineno,s.end_lineno] for s in matches],'tipo_python':label(type(f)),'en_dict':vars(owner).get(f.name) is f,
        'atributos':data(f,keys),'origen_atributo':origins(f,keys)}
def snapshot(r):
    c=r['sale.order']
    result={}
    for n,p in props.items():
        pairs=gather(c,n)
        defs=tuple(f for _,f in pairs)
        f=c._fields[n]
        hit=cache.get(('sale.order',defs))
        item={'declaraciones':[declaration(c,x,y) for x,y in pairs],
              'efectivo':data(f,keys),'tipo_python':label(type(f)),'propiedades':data(f,p),'origen_atributo':origins(f,keys+' '+p),
              'en_fields':n in c._fields,'en_fields_interno':n in c._fields__,'mismo_en_mapas':c._fields__[n] is f,
              'descriptor_estatico_identico':inspect.getattr_static(c,n) is f,'local_en_modelo':n in vars(c),
              'local_identico':vars(c)[n] is f if n in vars(c) else None,
              'es_declaracion':[f is y for y in defs],
              'bases_son_declaraciones':[[b is y for y in defs] for b in f._base_fields__],
              'clave_en_cache':hit is not None,'cache_es_efectivo':hit is f,
              'ajustes_registro_actuales':[f'sale.order.{n}' in r._database_translated_fields,f'sale.order.{n}' in r._database_company_dependent_fields]}
        if n=='name': item['misma_funcion_default']=[f.default is y._args__.get('default') for y in defs]
        if n=='show_sol_numbers':
            target=r['res.company']._fields[n]
            item['destino_identico']=f.related_field is target
            item['destino']=data(target,'name model_name string help type _module _modules')
            item['declaraciones_destino']=[declaration(r['res.company'],x,y) for x,y in gather(r['res.company'],n)]
        result[n]=item
    return {'base':r.db_name,'ready':r.ready,'loaded':r.loaded,'modelo_preparado':c._setup_done__,'inicializados':len(r._init_modules),'campos':result}
log('Caché antes de A',len(cache))
a=Registry(bases[0])
assert a.ready and a.loaded and a.db_name==bases[0]
first=snapshot(a)
log('A lista, caché',len(cache),'hilos',threading.active_count())
b=Registry(bases[1])
assert b.ready and b.loaded and b.db_name==bases[1] and a is not b
second=snapshot(b)
again=snapshot(a)
log('B lista, caché',len(cache),'hilos',threading.active_count())
ca,cb=a['sale.order'],b['sale.order']
compare={}
for n in props:
    da,db=gather(ca,n),gather(cb,n)
    fa,fb=ca._fields[n],cb._fields[n]
    row={'mismo_campo':fa is fb,'mismo_tipo':type(fa) is type(fb),'mismo_numero':len(da)==len(db),
         'mismas_clases_declarantes':[x is y for (x,_),(y,_) in zip(da,db)],
         'mismas_declaraciones':[x is y for (_,x),(_,y) in zip(da,db)],
         'propiedades_iguales':{p:again['campos'][n]['propiedades'][p]==second['campos'][n]['propiedades'][p] for p in props[n].split()}}
    if n=='name':row['misma_funcion']=fa.default is fb.default
    if n=='show_sol_numbers':row['mismo_objeto_destino']=fa.related_field is fb.related_field
    compare[n]=row
print(json.dumps({'version':release.version,'python':sys.version.split()[0],'sesiones':sessions,'instalados':modules,
    'A_antes_de_B':first,'B':second,'A_despues_de_B':again,'sin_variacion_capturada_A':first==again,
    'mismo_registro':a is b,'misma_clase':ca is cb,'mismo_mapa':ca._fields__ is cb._fields__,
    'identidad':compare,'sha256_fuentes':sources}))
