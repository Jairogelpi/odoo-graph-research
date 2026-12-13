"""Solo dentro de laboratorio.py. Inspección fija de sale.order."""
import sys, os, inspect, json, hashlib, pathlib, ast, threading
import psycopg2
def control(*args): print('CONTROL',*args,file=sys.stderr,flush=True)
assert set(os.listdir('/sys/class/net'))=={'lo'}
assert os.getuid()==100
db='inv0501'
with psycopg2.connect(host='127.0.0.1',dbname=db,user='lector') as conn:
    with conn.cursor() as cr:
        cr.execute("select current_database(),current_user,current_setting('transaction_read_only'),current_setting('is_superuser')")
        identity=cr.fetchone()
        assert identity==(db,'lector','on','off')
        control('Conexión comprobada',identity)
        cr.execute("select name,state,latest_version from ir_module_module where state='installed' or name in ('sale','sale_crm','sale_project') order by name")
        modules={n:{'estado':s,'version_bd':v} for n,s,v in cr}
conn.close()
sys.path.insert(0,'/opt/odoo')
import odoo.init
from odoo import release
from odoo.tools import config
from odoo.orm.registry import Registry
from odoo.orm.models import MetaModel
from odoo.orm.model_classes import is_model_definition, is_model_class
config.parse_config(['--db_host=127.0.0.1','--db_user=lector','-d',db,'--no-http','--max-cron-threads=0','--workers=0','--data-dir=/tmp/lab','--addons-path=/opt/odoo/odoo/addons,/mnt/extra-addons'],setup_logging=False)
assert not config['http_enable'] and not config['max_cron_threads'] and not config['workers']
assert not config['init'] and not config['update']
assert release.version.startswith('20.0+e')
control('Antes de Registry',release.version,sys.version.split()[0], 'cron HTTP workers desactivados')
r=Registry(db)
control('Registro',r.db_name,r.ready,r.loaded,'hilos',threading.active_count())
assert r.db_name==db and r.ready and r.loaded
cls=r['sale.order']
mro=cls.__mro__
def key(c):
    if is_model_class(c):return 'registro:'+c._name
    return c.__module__+'.'+c.__qualname__
assert len({key(c) for c in mro})==len(mro)
def seq(classes):return [key(c) for c in classes]
def same(a,b):return len(a)==len(b) and all(x is y for x,y in zip(a,b))
def sha(path):return hashlib.sha256(pathlib.Path(path).read_bytes()).hexdigest()
files={}
def source(obj):
    try:
        path=inspect.getsourcefile(obj)
        lines,line=inspect.getsourcelines(obj)
        if path not in files:files[path]=sha(path)
        return {'archivo':path,'inicio':line,'fin':line+len(lines)-1}
    except (OSError,TypeError):return None
classes=[]
methods=[]
for i,c in enumerate(mro):
    definition=is_model_definition(c)
    reg=is_model_class(c)
    d=vars(c)
    mod=getattr(c,'_module',None) if definition else None
    row={'pos':i,'clave':key(c),'python':c.__module__,'nombre':c.__name__,'tipo':'registro' if reg else 'declaracion' if definition else 'Python',
         'tecnico':getattr(c,'_name',None),'modulo_declaracion':mod,'directa':any(c is b for b in cls.__bases__),
         'pool_es_registro':getattr(c,'pool',None) is r,'en_model_classes':any(c is b for b in cls._model_classes__),
         'define_action_confirm':'action_confirm' in d}
    if definition:
        row.update(fuente=source(c),en_coleccion=any(c is x for x in MetaModel._module_to_models__.get(mod,[])),padres=list(c._inherit))
    if reg:row.update(original=c._original_module,misma_entrada=r[c._name] is c)
    classes.append(row)
    if 'action_confirm' in d:
        raw=d['action_confirm']
        f=inspect.unwrap(raw)
        loc=source(f)
        dec=[]
        if loc:
            tree=ast.parse(pathlib.Path(loc['archivo']).read_bytes())
            for node in ast.walk(tree):
                if isinstance(node,(ast.FunctionDef,ast.AsyncFunctionDef)) and node.lineno==f.__code__.co_firstlineno or (isinstance(node,(ast.FunctionDef,ast.AsyncFunctionDef)) and node.name=='action_confirm' and loc['inicio']<=node.lineno<=loc['fin']):
                    dec=[ast.unparse(z) for z in node.decorator_list]
                    loc['def']=node.lineno
                    break
        methods.append({'pos':i,'primera':not methods,'clase':key(c),'modulo_odoo':mod,'modulo_python':c.__module__,'funcion':f.__qualname__,'firma':str(inspect.signature(f)),'firma_expuesta':str(inspect.signature(raw,follow_wrapped=False)),'fuente':loc,'decoradores':dec,'wrapped':hasattr(raw,'__wrapped__'),'unwrap_identico':raw is f,'codigo_expuesto':[raw.__code__.co_filename,raw.__code__.co_firstlineno]})
filtered=tuple(c for c in mro if getattr(c,'pool',None) is None)
collected=[x for group in MetaModel._module_to_models__.values() for x in group if x._name=='sale.order']
out={'base':db,'odoo':release.version,'python':sys.version.split()[0],'sesion':identity,'modulos':modules,
     'registro':{'ready':r.ready,'loaded':r.loaded,'modelos':len(r.models),'modulos_inicializados':sorted(r._init_modules)},
     'clase':{'clave':key(cls),'nombre_python':cls.__name__,'modulo_python':cls.__module__,'_name':cls._name,'_original_module':cls._original_module,'_inherit_module':dict(cls._inherit_module),'_setup_done__':cls._setup_done__,'_base_classes__':seq(cls._base_classes__),'__bases__':seq(cls.__bases__),'__mro__':seq(mro),'_model_classes__':seq(cls._model_classes__)},
     'identidad':{'entrada_models':cls is r.models['sale.order'],'pool':cls.pool is r,'primera_mro':mro[0] is cls,'bases_por_elemento':same(cls._base_classes__,cls.__bases__),'tupla_bases_mismo_objeto':cls.__bases__ is cls._base_classes__,'filtro_mro_por_elemento':same(filtered,cls._model_classes__),'primera_funcion_estatica':inspect.getattr_static(cls,'action_confirm') is next(vars(c)['action_confirm'] for c in mro if 'action_confirm' in vars(c)),'distinta_de_original':all(c is not cls for c in collected if c._module=='sale')},
     'declaraciones_sale_order_mro':seq(c for c in mro if is_model_definition(c) and c._name=='sale.order'),
     'coleccion_sale_order_sin_orden_global':sorted(seq(collected)),'mro_detalle':classes,'action_confirm':methods,'sha256':files}
control('Bases',len(cls.__bases__),'MRO',len(mro),'implementaciones',len(methods))
print(json.dumps(out))

