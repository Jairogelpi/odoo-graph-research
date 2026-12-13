"""Solo por stdin de laboratorio.py, dentro de la red aislada."""
import sys, os, json, time, hashlib, re, threading
import psycopg2
db='inv65301'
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
model='sale.order.line'
out=dict(version=release.version,python=sys.version.split()[0],sesiones=sessions,casos={})
with reg.cursor() as cur:
    env=environment(cur)
    partner=env['res.partner'].create({'name':'INV65301 Cliente sintético'})
    product=env['product.product'].create({'name':'INV65301 Servicio sintético','type':'service','list_price':100.0,'taxes_id':[(5,0,0)]})
    order=env['sale.order'].create({'partner_id':partner.id})
    line=env[model].create(dict(order_id=order.id,product_id=product.id,product_uom_qty=2,price_unit=100,discount=0,tax_ids=[(5,0,0)]))
    cur.flush()
    rid=line.id
    sf=line._fields['price_subtotal']
    group=reg.field_computed[sf]
    assert order.state=='draft' and not line.tax_ids and line.price_subtotal==200 and line.price_total==200
    assert {f.name for f in group}=={'price_tax','price_total','price_subtotal'}
    names=['discount','price_unit','product_uom_qty']+[f.name for f in group]
    fields={n:line._fields[n] for n in names}
    out['preparacion']=dict(id=rid,pedido=order.id,cliente=partner.id,producto=product.id,moneda=line.currency_id.name,
        redondeo=line.currency_id.rounding,impuestos=line.tax_ids.ids,modo=line.document_tax_mode,estado=order.state,
        uid=env.uid,su=env.su,grupo=[f.name for f in group],configuracion={n:dict(tipo=f.type,compute=str(f.compute),store=f.store,
        readonly=f.readonly,precompute=f.precompute,compute_sudo=f.compute_sudo,columna=f.column_type,contexto=reg.field_depends_context[f],
        modulos=f._modules) for n,f in fields.items()})
    assert all(not reg.field_depends_context[f] for f in group)
    assert sf.store and sf.compute=='_compute_amount'
log('Preparación terminada, cursor cerrado',rid)
query="""SELECT pg_backend_pid(),current_setting('transaction_isolation'),current_setting('transaction_read_only'),
pg_current_snapshot()::text,pg_current_xact_id_if_assigned()::text,l.id,l.product_uom_qty,l.price_unit,l.discount,l.price_subtotal,l.price_tax,l.price_total,o.state,l.xmin::text
FROM sale_order_line l JOIN sale_order o ON o.id=l.order_id WHERE l.id=%s"""
cols='pid aislamiento solo_lectura snapshot xid id cantidad precio descuento subtotal impuesto total estado xmin'.split()
def read_sql(c):
    c.execute(query,(rid,))
    return dict(zip(cols,c.fetchone(),strict=True))
def observe():
    con=connect('lector')
    try:
        con.set_session(isolation_level='READ COMMITTED',readonly=True)
        with con.cursor() as c:
            r=read_sql(c)
            assert r['solo_lectura']=='on' and r['aislamiento']=='read committed'
            return r
    finally:
        con.close()
initial=out['inicial']=observe()
assert [initial[k] for k in cols[6:13]]==[2,100,0,200,0,200,'draft']
log('Inicial confirmado por lector',initial['subtotal'],initial['estado'])
def sample():
    t=cr.transaction
    return dict(valores={n:t.field_data.get(f,{}).get(rid,'ausente') for n,f in fields.items()},
        pendientes={n:list(t.tocompute.get(f,())) for n,f in fields.items() if t.tocompute.get(f)},
        sucios={n:list(t.field_dirty.get(f,())) for n,f in fields.items() if t.field_dirty.get(f)})
def event(kind,**data):
    events.append(dict(n=len(events)+1,fase=phase,tipo=kind,ns=time.monotonic_ns()-start,**data))
def snap(label):
    event('muestra',punto=label,**sample())
def profile(frame,what,arg):
    code=frame.f_code
    name=code.co_name
    if name not in watched: return
    if what not in ('call','return','c_return','c_exception'): return
    path=code.co_filename
    if path.endswith('/sql_db.py'):
        if what.startswith('c_'):
            fn=getattr(arg,'__name__','')
            if fn in ('commit','rollback') and name==fn:
                event('conexion.'+fn,evento=what,**sample())
            return
        if name=='execute' and what=='return':
            obj=frame.f_locals['self']._obj
            raw=(obj.query or b'').decode(errors='replace')
            sql=' '.join(raw.split())
            tag=sql.split(' ',1)[0].upper()
            info=dict(verbo=tag,estado=obj.statusmessage,filas=obj.rowcount)
            if tag in ('UPDATE','INSERT','DELETE','SAVEPOINT','ROLLBACK','RELEASE','WITH'):
                if re.match(r'^UPDATE "?sale_order_line"?\s',sql,re.I):
                    info['sql']=sql
                else:
                    info['plantilla']=str(frame.f_locals.get('query',''))[:180]
                info['estado_orm']=sample()
            else:
                info['linea']='sale_order_line' in sql
            event('sql',**info)
        elif name in ('commit','rollback','flush'):
            event('cursor.'+name,evento=what,**sample())
        return
    if what not in ('call','return'): return
    if name=='run' and path.endswith('/tools/misc.py') and frame.f_locals.get('self') is cr.postcommit:
        event('postcommit.run',evento=what)
    if name=='_compute_amount' or (name in ('_flush','_write_multi') and path.endswith('/orm/models.py')):
        rec=frame.f_locals.get('self')
        if rec is not None and rec._name==model:
            event(name,evento=what,archivo=path,linea=code.co_firstlineno,ids=list(rec._ids),**sample())
    if name in ('write','_update_cache') and path.endswith('/orm/fields.py'):
        f=frame.f_locals.get('self')
        if f in tracked:
            event('Field.'+name,evento=what,campo=f.name,**sample())
watched={'_compute_amount','_flush','_write_multi','write','_update_cache','execute','commit','rollback','flush','run'}
tracked=set(fields.values())
for case in 'ABCDEF':
    phase='control'
    start=time.monotonic_ns()
    events=[]
    out['casos'][case]=events
    before=observe()
    assert before['xmin']==initial['xmin'] and before['subtotal']==200
    event('lector',fila=before)
    cr=reg.cursor()
    try:
        env=environment(cr)
        line=env[model].browse(rid)
        for n in names: line[n]
        baseline=read_sql(cr)
        assert baseline['subtotal']==200 and baseline['descuento']==0 and baseline['pid']!=before['pid']
        event('escritor',fila=baseline)
        snap('precarga')
        assert not sample()['pendientes'] and not sample()['sucios']
        sys.setprofile(profile)
        def change(d):
            global phase
            phase='write_'+str(d)
            line.write({'discount':float(d)})
            snap('tras write')
        def read():
            global phase
            phase='leer'
            result=line.price_subtotal
            event('retorno',valor=result)
            snap('tras lectura')
        if case!='A': change(10)
        read()
        if case=='C':
            change(0)
            read()
        if case in 'DEF':
            phase='flush'
            line.flush_recordset(['price_subtotal'])
            snap('tras flush')
            phase='contraste'
            event('escritor',fila=read_sql(cr))
            event('lector',fila=observe())
        phase='commit' if case=='F' else 'rollback'
        event('inicio_cierre',callbacks=bool(cr.postcommit))
        if case=='F': cr.commit()
        else: cr.rollback()
        snap('tras cierre transaccional')
        sys.setprofile(None)
        phase='posterior'
        event('lector',fila=observe())
        log('Caso',case,'eventos',len(events),'subtotal externo final',events[-1]['fila']['subtotal'])
    finally:
        sys.setprofile(None)
        cr.close()
print(json.dumps(out,default=str,ensure_ascii=False))

