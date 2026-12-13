"""Solo por stdin de laboratorio.py, dentro de la red aislada."""
import sys, os, json, time, hashlib, re, threading
import psycopg2
db='inv5302'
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
cols={L:'discount product_uom_qty price_unit price_subtotal price_tax price_total purchase_price margin price_reduce_taxexcl price_reduce_taxinc'.split(),
      O:'amount_total amount_tax amount_untaxed amount_unpaid margin margin_percent'.split()}
def emit(x): print(json.dumps(x,default=str,ensure_ascii=False,separators=(',',':')),flush=True)
def fieldkey(f):return f.model_name+'.'+f.name
def query(c,pair):
    names=['l.'+n for n in cols[L]]+['o.'+n for n in cols[O]]
    c.execute("""SELECT pg_backend_pid(),current_setting('transaction_isolation'),current_setting('transaction_read_only'),
     pg_current_snapshot()::text,pg_current_xact_id_if_assigned()::text,l.id,l.order_id,o.state,l.xmin::text,o.xmin::text,"""+
     ','.join(names)+' FROM sale_order_line l JOIN sale_order o ON o.id=l.order_id WHERE l.id IN %s ORDER BY l.id',(tuple(pair),))
    rows=c.fetchall()
    assert len(rows)==len(pair)
    return dict(pid=rows[0][0],iso=rows[0][1],ro=rows[0][2],snapshot=rows[0][3],xid=rows[0][4],
       filas={r[5]:dict(pedido=r[6],estado=r[7],xmin=r[8:10],linea=dict(zip(cols[L],map(float,r[10:20]),strict=True)),
           cabecera=dict(zip(cols[O],map(float,r[20:]),strict=True))) for r in rows})
def external(pair):
    c=connect('lector')
    try:
        c.set_session(isolation_level='READ COMMITTED',readonly=True)
        with c.cursor() as cur:
            r=query(cur,pair)
            assert r['iso']=='read committed' and r['ro']=='on'
            return r
    finally:c.close()
setup=dict(version=release.version,python=sys.version.split()[0],sesiones=sessions,modelos={},pedidos={})
ids={}
with reg.cursor() as cr:
    env=environment(cr)
    cr.execute("select name,latest_version from ir_module_module where state='installed' order by name")
    setup['modulos']=dict(cr.fetchall())
    for m in cols:
        rec=env[m]
        spec={}
        for n in cols[m]:
            f=rec._fields[n]
            assert f.store and f.column_type and not reg.field_depends_context[f],(m,n)
            spec[n]=dict(compute=f.compute,store=f.store,sudo=f.compute_sudo,modulos=f._modules,dep=reg.field_depends[f])
        setup['modelos'][m]=dict(mro=[t.__module__+'.'+t.__qualname__ for t in type(rec).__mro__],campos=spec)
    tax=env['account.tax'].create(dict(name='INV5302 IVA sintético',type_tax_use='sale',amount_type='percent',amount=10,price_include_override='tax_excluded'))
    for tag in ('normal','testigo','coste','impuesto'):
        partner=env['res.partner'].create({'name':'INV5302 '+tag})
        product=env['product.product'].create(dict(name='INV5302 '+tag,type='service',list_price=100,standard_price=20 if tag=='coste' else 0,taxes_id=[(5,0,0)]))
        order=env[O].create({'partner_id':partner.id})
        line=env[L].create(dict(order_id=order.id,product_id=product.id,product_uom_qty=2,price_unit=100,discount=0,tax_ids=[(6,0,[tax.id] if tag=='impuesto' else [])]))
        cr.flush()
        ids[tag]=line.id
        setup['pedidos'][tag]=dict(id=line.id,pedido=order.id,moneda=line.currency_id.name,impuestos=line.tax_ids.ids,modo=line.document_tax_mode,
           empresa=line.company_id.id,precision=line.currency_id.rounding,pagos=bool(order.transaction_ids),facturas=bool(line.invoice_lines))
        assert not order.transaction_ids and not line.invoice_lines and line.currency_id.name=='USD'
        assert line.tax_ids.ids==([tax.id] if tag=='impuesto' else [])
setup['inicial']=external(ids.values())
for tag,i in ids.items():
    r=setup['inicial']['filas'][i]
    l,h=r['linea'],r['cabecera']
    total=220 if tag=='impuesto' else 200
    assert r['estado']=='draft' and l['price_subtotal']==200 and h['amount_untaxed']==200 and h['amount_unpaid']==h['amount_total']==l['price_total']==total,(tag,r)
    assert l['purchase_price']==(20 if tag=='coste' else 0) and l['margin']==200-2*l['purchase_price'],(tag,r)
    assert l['price_reduce_taxinc']==total/2 and l['price_reduce_taxexcl']==100
log('Plantilla verificada',ids)
close_all()
assert threading.active_count()==1
def admin(q):
    c=psycopg2.connect(dbname='postgres',host='127.0.0.1',user='copias')
    try:
        c.autocommit=True
        with c.cursor() as a:a.execute(q)
    finally:c.close()
ops=['GB','RSGB','WRSB','WRSC','WRSGB','WRSGC','WSGB','WRGB','WGB','ZRSGB','TWRSGB','TRSGB','WRSMGB','WRSGB','WRSGB','XWRSGB']
blocks=[]
rng=random.Random(5302)
for b in (1,2,3):
    arms=[(str(i),m) for i in list(range(16))+['13b','14b'] for m in ('min','det')]+[(i,m) for i in ('03s','04s') for m in ('min','det')]
    rng.shuffle(arms)
    blocks.extend([(b,a,m) for a,m in (arms[::-1] if b==2 else arms)])
setup['orden']=blocks
emit(setup)
def trial(b,a,mode):
    variant='coste' if a.startswith('13') else 'impuesto' if a.startswith('14') else 'normal'
    target,other=ids[variant],ids['testigo']
    pair=[target,other]
    wanted={L:pair,O:[setup['pedidos'][k]['pedido'] for k in (variant,'testigo')]}
    seq='RSGB' if a.endswith('b') else ops[int(a.rstrip('s'))]
    cr=reg.cursor()
    env=environment(cr)
    main=env[L].browse(target)
    result=dict(bloque=b,brazo=a,modo=mode,operaciones=seq,variante=variant,objetivo=target,testigo=other,uid=env.uid,su=env.su,contexto=dict(env.context),pid_python=os.getpid(),eventos=[],estados=[],lecturas=[])
    fields=[env[m]._fields[n] for m in cols for n in cols[m]]
    t=cr.transaction
    events=result['eventos']
    phase='control'
    start=time.monotonic_ns()
    def state():
        def pairs(d):return {fieldkey(f):list(v) if f.model_name in wanted else len(v) for f,v in d.items() if v}
        vals={fieldkey(f):{i:t.field_data.get(f,{}).get(i,'-') for i in wanted[f.model_name]} for f in fields}
        st={'tc':pairs(t.tocompute),'dirty':pairs(t.field_dirty),'cache':vals}
        if not result['estados'] or st!=result['estados'][-1]:result['estados'].append(st)
        return len(result['estados'])-1
    def mark(kind,**extra):
        events.append(dict(n=len(events),op=phase,tipo=kind,ns=time.monotonic_ns()-start,s=state(),**extra))
    def stack(fr):
        path=[]
        while fr is not None and fr.f_code.co_name!='trial':
            co=fr.f_code
            if '/odoo/' in co.co_filename:
                path.append(co.co_filename.removeprefix('/opt/odoo/')+':'+str(fr.f_lineno)+' '+co.co_name)
            fr=fr.f_back
        return path[::-1]
    watch={'modified','_modified','_recompute_field','_recompute_all','flush_all','flush','flush_model','flush_recordset','_flush','_write_multi','write','_update_cache','compute_value','_compute_field_value','_read_group','execute_query','execute','commit','rollback','run','add_to_compute','remove_to_compute','savepoint','_compute_amount','_compute_margin','_compute_amounts','_compute_amount_unpaid','_compute_price_reduce_taxexcl','_compute_price_reduce_taxinc','_compute_purchase_price','_compute_amount_paid'}
    def profile(fr,ev,arg):
        name=fr.f_code.co_name
        if name not in watch:return
        file=fr.f_code.co_filename
        if '/odoo/' not in file:return
        if ev.startswith('c_'):
            if ev in ('c_return','c_exception') and name in ('commit','rollback') and getattr(arg,'__name__','')==name:
                mark('conexion.'+name,evento=ev)
            return
        if ev not in ('call','return'):return
        local=fr.f_locals
        ob=local.get('self')
        extra={}
        if file.endswith('/sql_db.py'):
            if name=='execute':
                if ev=='call':return
                q=ob._obj
                raw=(q.query or b'').decode(errors='replace')
                if re.match(r'^\s*(UPDATE|INSERT|DELETE)',raw,re.I) and not re.match(r'^\s*UPDATE\s+"sale_order(_line)?"',raw,re.I):
                    raw='omitido fuera de ventas'
                mark('SQL',sql=raw,plantilla=str(local.get('query')) if raw.startswith('omitido')==False else None,
                    parametros=local.get('params') if not raw.startswith('omitido') else None,filas=q.rowcount,estado=q.statusmessage,pila=stack(fr))
                return
        elif name=='run':
            if ob is not cr.precommit and ob is not cr.postcommit:return
            extra['cola']='precommit' if ob is cr.precommit else 'postcommit'
        elif file.endswith('/orm/environments.py'):
            if name=='execute_query':
                if ev!='call':return
                extra['to_flush']=[fieldkey(f) for f in local['query']._sql_tuple[2]]
            elif name in ('add_to_compute','remove_to_compute'):
                if local['field'].model_name not in wanted:return
                extra.update(campo=fieldkey(local['field']),ids=list(local['records']._ids))
        elif file.endswith('/orm/fields.py'):
            if name not in ('write','compute_value','_update_cache') or ob.model_name not in wanted:return
            extra.update(campo=fieldkey(ob),ids=list(local['records']._ids))
            if name in ('write','_update_cache') and ob in fields:
                v=local.get('value',local.get('cache_value'))
                extra['asignado']=v if isinstance(v,(float,int,bool)) else None
        elif getattr(ob,'_name',None) in wanted:
            extra.update(modelo=ob._name,ids=list(ob._ids),uid=ob.env.uid,su=ob.env.su)
            if name=='write':extra['claves']=list(local.get('vals',{}))
            if name=='_write_multi':extra['columnas']=[list(v) for v in local['vals_list']]
            if name in ('flush_model','flush_recordset','modified'):extra['claves']=list(local.get('fnames') or ())
            if name in ('_compute_field_value','_recompute_field'):extra['campo']=fieldkey(local['field'])
            if name=='_read_group':extra['agregados']=local.get('aggregates')
        else:return
        extra.update(archivo=file.removeprefix('/opt/odoo/'),linea=fr.f_code.co_firstlineno)
        if ev=='call':extra['pila']=stack(fr)
        mark(name,evento=ev,**extra)
    def logsql(c):
        c.execute("SET log_statement='mod'")
    def check(label):
        result['lecturas'].append(dict(punto=label,interior=query(cr,pair),exterior=external(pair)))
    try:
        logsql(cr)
        mark('antes_precarga')
        for n in ('discount','price_unit','product_uom_qty','price_subtotal','price_tax','price_total'):main[n]
        check('base')
        base=result['lecturas'][0]
        for side in ('interior','exterior'):
            assert base[side]['filas']=={i:setup['inicial']['filas'][i] for i in pair}
        assert base['interior']['iso']=='repeatable read' and base['interior']['pid']!=base['exterior']['pid']
        mark('precarga')
        assert not any(t.tocompute.values()) and not any(t.field_dirty.values())
        begin=time.monotonic_ns()
        if mode=='det':sys.setprofile(profile)
        for phase in seq:
            mark('antes')
            if phase=='X':
                with reg.cursor() as c2:
                    logsql(c2)
                    result['segundo_pid']=query(c2,pair)['pid']
                    environment(c2)[L].browse(other).write({'discount':5.0})
                    c2.flush()
                    result['segundo']=query(c2,pair)
                result['barrera']=external(pair)
            elif phase=='T':env[L].browse(other).write({'discount':5.0})
            elif phase in ('W','Z'):main.write({'discount':10.0 if phase=='W' else 0.0})
            elif phase=='R':result['retorno']=main.price_subtotal
            elif phase=='S':main.flush_recordset(['price_subtotal'])
            elif phase=='M':env[L].flush_model(['margin'])
            elif phase=='G':cr.flush()
            elif phase=='C':cr.commit()
            elif phase=='B':cr.rollback()
            mark('despues')
            if phase in 'SMG' and not a.endswith('s'):
                phase='control_'+phase
                check(phase)
        result['duracion_ns']=time.monotonic_ns()-begin
        phase='externo'
        result['final']=external(pair)
    finally:
        sys.setprofile(None)
        cr.close()
    emit(result)
admin("ALTER DATABASE inv5302 RENAME TO fuente5302")
for j,(b,a,m) in enumerate(blocks):
    admin("CREATE DATABASE inv5302 WITH TEMPLATE fuente5302 STRATEGY FILE_COPY")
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
    if j+1<len(blocks):admin("DROP DATABASE inv5302")
log('Serie completa',len(blocks))

