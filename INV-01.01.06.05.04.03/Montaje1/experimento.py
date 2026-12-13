"""Solo por stdin de laboratorio.py, dentro de la red aislada."""
import sys, os, json, time, hashlib, re, threading
import psycopg2
db='inv5403'
assert __debug__ and os.getuid()==100 and set(os.listdir('/sys/class/net'))=={'lo'}
def log(*a): print('CONTROL',*a,file=sys.stderr,flush=True)
def connect(user):
    return psycopg2.connect(dbname=db,host='127.0.0.1',user=user)
sessions=[]
for user in ('ensayo','lector'):
    con=connect(user)
    with con.cursor() as c:
        c.execute("SELECT current_database(),current_user,current_setting('is_superuser'),current_setting('transaction_read_only')")
        s=c.fetchone()
        assert s==(db,user,'off','on' if user=='lector' else 'off')
        sessions.append(s)
    con.close()
log('Sesiones',sessions)
sys.path.insert(0,'/opt/odoo')
import odoo.init
from odoo import release
from odoo.tools import config
from odoo.orm.registry import Registry
from odoo.orm.environments import Environment
config.parse_config(['--db_host=127.0.0.1','--db_user=ensayo','-d',db,'--no-http','--max-cron-threads=0','--workers=0','--data-dir=/tmp/lab','--addons-path=/opt/odoo/odoo/addons,/mnt/extra-addons'],setup_logging=False)
assert not any(config[k] for k in ('http_enable','max_cron_threads','workers','init','update'))
assert release.version=='20.0+e-20261202'
reg=Registry(db)
assert reg.ready and reg.db_name==db
log('Registro listo',release.version,sys.version.split()[0],threading.active_count())
def environment(cr):
    return Environment(cr,1,dict(tracking_disable=True,mail_create_nosubscribe=True,mail_notify_force_send=False))
import random,traceback
from odoo.sql_db import close_all
from pathlib import Path
L='sale.order.line'
O='sale.order'
import inspect,copy
from decimal import Decimal
A,P,T='prepayment_amount','prepayment_percent','amount_total'
names=(A,P,T)
ctx=dict(tracking_disable=True,mail_create_nosubscribe=True,mail_notify_force_send=False)
def emit(x): print(json.dumps(x,default=str,ensure_ascii=False,separators=(',',':')),flush=True)
def query(c,ids):
    c.execute("""SELECT pg_backend_pid(),current_setting('transaction_isolation'),current_setting('transaction_read_only'),pg_current_xact_id_if_assigned()::text""")
    pid,iso,ro,xid=c.fetchone()
    c.execute("SELECT id,prepayment_percent,amount_total,state,xmin::text FROM sale_order WHERE id IN %s ORDER BY id",(tuple(ids),))
    return dict(pid=pid,iso=iso,ro=ro,xid=xid,rows={str(i):[str(p),str(t),s,x] for i,p,t,s,x in c.fetchall()})
def ext(ids):
    conn=connect('lector')
    try:
        conn.set_session(isolation_level='READ COMMITTED',readonly=True)
        with conn.cursor() as c:return query(c,ids)
    finally:conn.close()
def source(f):
    fn=inspect.unwrap(f)
    code=fn.__code__
    path=Path(code.co_filename)
    return [fn.__module__,fn.__qualname__,str(path),code.co_firstlineno,hashlib.sha256(path.read_bytes()).hexdigest()]
setup=dict(version=release.version,python=sys.version,ctx=ctx,sessions=sessions)
with reg.cursor() as c:
    env=environment(c)
    c.execute("select name,latest_version from ir_module_module where state='installed' order by name")
    setup['modulos']=dict(c.fetchall())
    so=env[O]
    setup['mro']=[t.__module__+'.'+t.__qualname__ for t in type(so).__mro__]
    setup['campos']={}
    for n in names:
        f=so._fields[n]
        setup['campos'][n]=dict(compute=f.compute,inverse=f.inverse,store=f.store,readonly=f.readonly,precompute=f.precompute,sudo=f.compute_sudo,
            modules=list(f._modules),group=[v.name for v in reg.field_computed[f]],order=so._fields_update_order__[f],depends=reg.field_depends[f])
    setup['metodos']={n:source(getattr(so,n)) for n in ['write','create','_compute_prepayment_amount','_inverse_prepayment_amount','_compute_amounts','_compute_prepayment_percent','_onchange_prepayment_amount','_validate_fields']}
    checks=[(source(f),list(f._constrains)) for f in so._constraint_methods]
    setup['checks']=checks
    c.execute("select conname,pg_get_constraintdef(oid) from pg_constraint where conrelid='sale_order'::regclass and contype='c'")
    setup['sql_checks']=c.fetchall()
    c.execute("select tgname from pg_trigger where tgrelid='sale_order'::regclass and not tgisinternal")
    setup['triggers']=c.fetchall()
    c.execute("select column_name from information_schema.columns where table_name='sale_order' and column_name in %s",(names,))
    setup['columnas']=[r[0] for r in c.fetchall()]
    assert set(setup['columnas'])=={P,T}
    env.company.write({'portal_confirmation_pay':True,P:0.1})
    groups=[env.ref(x).id for x in ('base.group_user','sales_team.group_sale_salesman')]
    u=env['res.users'].with_context(no_reset_password=True).create(dict(name='EXP5403 User',login='exp5403@example.invalid',group_ids=[(6,0,groups)],company_id=env.company.id,company_ids=[(6,0,[env.company.id])]))
    uid=u.id
    assert not u.has_group('base.group_system')
    setup['usuario']=[uid,groups,u.all_group_ids.ids,env.company.id]
    def make(tag):
        partner=env['res.partner'].create(dict(name='EXP5403 '+tag,user_id=uid))
        prod=env['product.product'].create(dict(name='EXP5403 '+tag,type='service',list_price=100,standard_price=0,taxes_id=[(5,0,0)]))
        return dict(partner_id=partner.id,user_id=uid,order_line=[(0,0,dict(product_id=prod.id,product_uom_qty=2,price_unit=100,discount=0,tax_ids=[(6,0,[])]))])
    base=make('objetivo')
    iid={}
    for tag in ['normal','cero','testigo']:
        vals=copy.deepcopy(base) if tag=='normal' else make(tag)
        if tag=='cero':vals['order_line'][0][2]['price_unit']=0
        order=so.create(vals)
        c.flush()
        assert order[P]==.1 and order[T]==(0 if tag=='cero' else 200) and order[A]==(0 if tag=='cero' else 20)
        assert not order.transaction_ids and not order.order_line.invoice_lines and not order.order_line.tax_ids
        assert order.currency_id.name=='USD' and order.currency_id.rounding==.01
        order.with_user(uid).check_access('write')
        iid[tag]=[order.id,order.order_line.id]
    setup.update(ids=iid,moneda=['USD',.01],base=base)
    log('Plantilla',iid,'uid',uid)
setup['inicial']=ext([v[0] for v in iid.values()])
close_all()
assert threading.active_count()==1
def admin(q):
    c=psycopg2.connect(dbname='postgres',host='127.0.0.1',user='copias')
    try:
        c.autocommit=True
        with c.cursor() as a:a.execute(q)
    finally:c.close()
arms=['W%02d'%i for i in range(18) if i!=12]+['C00','C01','C02','C04','C05','S01','S02','S03','U01','U02','U06','U14','U17','UC01']
blocks=[]
random.Random(5402).shuffle(arms)
for b in (1,2,3):
    if b==2:arms.reverse()
    if b==3:random.Random(5403).shuffle(arms)
    for k,a in enumerate(arms):
        for m in (['min','det'] if (k+b)%2 else ['det','min']):blocks.append([b,a,m])
assert len(blocks)==186
setup['orden']=blocks
emit(setup)
log('Preparación registrada')
def trial(b,a,m):
    ordinary=a.startswith('U')
    op={'UC01':'C01','S01':'W02','S02':'C01','S03':'W10'}.get(a,a.replace('U','W'))
    new=op.startswith('C')
    user=uid if ordinary else 1
    cr=reg.cursor()
    e=Environment(cr,user,dict(ctx))
    model=e[O]
    oid,lid=iid['cero' if op in ('W09','W10','W16') else 'normal']
    witness=iid['testigo'][0]
    ids=[witness] if new else [oid,witness]
    target=model.browse(oid)
    req={'W00':{},'W01':{P:.25},'W02':{A:50},'W03':{A:50},'W04':{A:20},'W05':{A:20},'W06':{P:.1,A:50},'W07':{A:50,P:.1},'W08':{A:50.004},'W09':{},'W10':{A:50},'W11':{A:250},'W13':{'price_unit':150},'W14':{A:50},'W15':{P:.1,A:50},'W16':{A:50},'W17':{P:1.25}}.get(op)
    if new:
        req=[copy.deepcopy(base)]
        if op=='C05':req.append(copy.deepcopy(base))
        if op=='C02':req[0][P]=.1
        if op!='C00':req[-1][A]=50
    result=dict(clave=[b,a,m],op=op,uid=user,su=e.su,context=dict(e.context),peticion=copy.deepcopy(req),eventos=[],estados=[],lecturas=[])
    assert e.su==(not ordinary)
    ev=result['eventos']
    phase='precarga'
    fields=[model._fields[n] for n in names]
    t=cr.transaction
    def pairs(d):
        return {f.model_name+'.'+f.name:list(v) if f.model_name in (O,L) else len(v) for f,v in d.items() if v}
    def mark(kind,**extra):
        st=dict(tc=pairs(t.tocompute),dirty=pairs(t.field_dirty),protegidos={f.name:list(e._protected.get(f,())) for f in model._fields.values() if e._protected.get(f)},cache={f.name:{str(i):v for i,v in t.field_data.get(f,{}).items() if isinstance(i,int)} for f in fields})
        if not result['estados'] or st!=result['estados'][-1]:result['estados'].append(st)
        ev.append(dict(n=len(ev),fase=phase,tipo=kind,s=len(result['estados'])-1,ns=time.monotonic_ns(),**extra))
    def stack(fr):
        r=[]
        while fr and fr.f_code.co_name!='trial':
            if '/odoo/' in fr.f_code.co_filename:r.append(fr.f_code.co_filename.split('/opt/odoo/')[-1]+':'+str(fr.f_lineno)+' '+fr.f_code.co_name)
            fr=fr.f_back
        return r[::-1]
    checknames={f.__name__ for f in model._constraint_methods}
    watch=checknames|set('write create _prepare_create_values _create _validate_fields _compute_amounts _compute_prepayment_amount _compute_prepayment_percent _inverse_prepayment_amount _onchange_prepayment_amount determine_inverse __set__ __get__ _update_cache _filter_not_equal modified _flush flush_model flush_all flush commit rollback execute'.split())
    def clean(v):
        if not isinstance(v,dict):return None
        return dict(keys=list(v),val={k:v[k] for k in names if k in v},precomputed=[f.name for f in v.get('__precomputed__',[])])
    def profile(fr,event,arg):
        name=fr.f_code.co_name
        if name not in watch:return
        path=fr.f_code.co_filename
        if '/odoo/' not in path:return
        if event.startswith('c_'):
            if event in ('c_exception','c_return') and name in ('rollback','commit') and getattr(arg,'__name__','')==name:mark('conexion.'+name,evento=event)
            return
        if event not in ('call','return'):return
        v=fr.f_locals
        ob=v.get('self')
        extra={}
        if path.endswith('/sql_db.py'):
            if name=='execute':
                if event!='return':return
                q=ob._obj
                raw=(q.query or b'').decode(errors='replace')
                if re.match(r'^\s*(UPDATE|INSERT INTO|DELETE FROM)\s+"sale_order(_line)?"\s',raw,re.I):
                    mark('SQL',sql=raw,filas=q.rowcount,estado=q.statusmessage,pila=stack(fr))
                return
        elif name=='flush_all' and path.endswith('/orm/environments.py'):pass
        elif path.endswith('/orm/fields.py'):
            if not any(ob is f for f in fields):return
            rec=v.get('records',v.get('record'))
            extra.update(campo=ob.name,ids=list(rec._ids) if rec is not None else [])
            if name=='__get__':
                if event!='return' or not isinstance(arg,(int,float,type(None))):return
                extra['leido']=arg
            elif name=='_filter_not_equal' and event=='return':extra['cambian']=list(arg._ids) if arg is not None else []
            elif event=='call':extra['valor']=v.get('value',v.get('cache_value'))
        elif getattr(ob,'_name',None)==O:
            extra.update(ids=list(ob._ids),uid=ob.env.uid,su=ob.env.su)
            if name=='write':extra['vals']=clean(v.get('vals'))
            if name in ('create','_prepare_create_values'):
                z=arg if event=='return' and name=='_prepare_create_values' else v.get('vals_list')
                if isinstance(z,list):extra['valores']=[clean(x) for x in z]
            if name=='_create' and event=='call':
                extra['datos']=[dict(stored=clean(d['stored']),inverse=clean(d['inversed']),protected=[f.name for f in d['protected']]) for d in v['data_list']]
            if name=='_validate_fields' and event=='return':
                for k in ['field_names','excluded_names']:
                    if isinstance(v.get(k),(set,list,tuple,dict)):extra[k]=list(v[k])
            if name in checknames:extra['restriccion']=True
            if name=='modified':extra['campos']=list(v['fnames'])
        else:return
        if event=='call' or name=='__get__':extra['pila']=stack(fr)
        mark(name,evento=event,archivo=path.split('/opt/odoo/')[-1],linea=fr.f_code.co_firstlineno,**extra)
    def sample():
        result['lecturas'].append(dict(fase=phase,interior=query(cr,ids),exterior=ext(ids)))
    cr.execute("SET log_statement='mod'")
    if m=='det':sys.setprofile(profile)
    try:
        if not new:
            target[T],target[P]
            if op!='W05':target[A]
        sample()
        first=result['lecturas'][0]
        assert first['interior']['rows']==first['exterior']['rows']=={str(i):setup['inicial']['rows'][str(i)] for i in ids}
        assert not any(t.tocompute.values()) and not any(t.field_dirty.values())
        mark('base')
        phase='operacion'
        mark('inicio')
        try:
            if new:
                target=model.create(req)
                ids[:]=target.ids+[witness]
                result['creados']=target.ids
            elif op=='W03':target.prepayment_amount=50
            elif op=='W13':result['retorno']=e[L].browse(lid).write(req)
            elif req:result['retorno']=target.write(req)
            result['ok']=True
            mark('retorno')
            if not a.startswith('S'):
                phase='lectura'
                result['leido']=[o[A] for o in target]
                mark('tras_lectura')
                sample()
            phase='flush'
            cr.flush()
            mark('sincronizado')
            if not a.startswith('S'):sample()
        except Exception as err:
            result['error']=type(err).__name__
            result['traza']=[(f.filename,f.lineno,f.name) for f in traceback.extract_tb(err.__traceback__)]
            mark('excepcion',clase=type(err).__name__)
        phase='cierre'
        confirm=op in ('W14','W15','W16','C04') and 'error' not in result
        if confirm:
            assert all(Decimal(0)<=Decimal(row[0])<=1 for row in result['lecturas'][-1]['interior']['rows'].values())
            cr.commit()
        else:cr.rollback()
        result['cierre']='C' if confirm else 'B'
        mark('cerrado')
        phase='externo'
        result['final']=ext(ids)
        other=reg.cursor()
        try:
            other.execute('SET TRANSACTION READ ONLY')
            result['sesion']=query(other,ids)
            assert result['sesion']['pid']!=first['interior']['pid'] and result['sesion']['ro']=='on'
            fresh=Environment(other,user,dict(ctx))
            assert fresh.transaction is not t
            result['ausente']=not any(i in fresh.transaction.field_data.get(fields[0],{}) for i in ids)
            result['reconstruido']={str(i):fresh[O].browse(i)[A] for i in ids if str(i) in result['final']['rows']}
        finally:other.close()
    finally:
        sys.setprofile(None)
        cr.close()
    emit(result)
admin("ALTER DATABASE inv5403 RENAME TO fuente5403")
for j,(b,a,m) in enumerate(blocks):
    admin("CREATE DATABASE inv5403 WITH TEMPLATE fuente5403 STRATEGY FILE_COPY")
    pid=os.fork()
    if pid==0:
        try:trial(b,a,m)
        except BaseException:
            traceback.print_exc()
            os._exit(1)
        os._exit(0)
    _,status=os.waitpid(pid,0)
    if status:raise RuntimeError(('brazo fallido',b,a,m))
    if j%10==0:log('Réplicas completadas',j+1)
    if j+1<len(blocks):admin("DROP DATABASE inv5403")
log('Serie completa',len(blocks))

