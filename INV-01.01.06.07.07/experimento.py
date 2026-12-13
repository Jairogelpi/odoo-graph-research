"""INV-01.01.06.07.07. Solo por stdin de laboratorio.py, dentro de la red aislada, sobre una copia desechable con datos sintéticos.
No modifica archivos de Odoo. Identidad única: superusuario del laboratorio (no se prueban identidades no autorizadas)."""
import sys, os, json, re, functools
db = 'inv6607'
PILOT = os.environ.get('EXP_PILOT') == '1'
assert __debug__ and os.getuid() == 100 and set(os.listdir('/sys/class/net')) == {'lo'}
def log(*a): print('CONTROL', *a, file=sys.stderr, flush=True)
def emit(x): print(json.dumps(x, default=str, ensure_ascii=False, separators=(',', ':')), flush=True)
sys.path.insert(0, '/opt/odoo')
import odoo.init
from odoo import release
from odoo.tools import config
from odoo.orm.registry import Registry
from odoo.orm.environments import Environment
from odoo.orm.models import BaseModel
import odoo.sql_db as sqldb
import psycopg2
config.parse_config(['--db_host=127.0.0.1', '--db_user=ensayo', '-d', db, '--no-http', '--max-cron-threads=0', '--workers=0',
                     '--data-dir=/tmp/lab', '--addons-path=/opt/odoo/odoo/addons,/mnt/extra-addons'], setup_logging=False)
assert release.version == '20.0+e-20261202'
reg = Registry(db)
assert reg.ready
CTX0 = dict(tracking_disable=True, mail_create_nosubscribe=True, mail_notify_force_send=False)
SO, LN, PA, CA = 'sale.order', 'sale.order.line', 'res.partner', 'res.partner.category'
WATCH = {SO, LN, PA, CA, 'product.product'}
REL = reg[PA]._fields['category_id'].relation
TABLES = ('sale_order', 'sale_order_line', 'res_partner', 'res_partner_category', REL, 'product_product')

# ---------- instrumentación (solo observación 'det'); se restaura al salir ----------
EV, ON = [], [False]
def ev(**k):
    if ON[0] and len(EV) < 600: EV.append(k)
SAVED = []
def patch(obj, name, mk):
    o = getattr(obj, name); SAVED.append((obj, name, o)); setattr(obj, name, mk(o))
def install():
    def mk_unlink(o):
        def w(self, *a, **k):
            if self._name in WATCH: ev(t='unlink', m=self._name, ids=list(self._ids)[:5])
            return o(self, *a, **k)
        return w
    def mk_modified(o):
        def w(self, fnames, create=False, before=False):
            if self._name in WATCH:
                nm = list(fnames)[:3] if isinstance(fnames, (list, tuple, set, frozenset, dict)) else '?'
                ev(t='modified', m=self._name, before=bool(before), create=bool(create), campos=nm)
            return o(self, fnames, create, before)
        return w
    def mk_validate(o):
        def w(self, field_names, excluded_names=()):
            fn = list(field_names)
            if self._name in WATCH:
                row = None
                if self._name == PA and 'parent_id' in fn and any(self._ids):
                    self.env.cr.execute('SELECT id, parent_id FROM res_partner WHERE id = ANY(%s) ORDER BY id', (list(self._ids)[:5],))
                    row = self.env.cr.fetchall()
                ev(t='validate', m=self._name, campos=fn[:6], excluidos=list(excluded_names)[:4], bd_en_validacion=row)
            return o(self, fn, excluded_names)
        return w
    def mk_check_company(o):
        def w(self, fnames=None):
            if self._name in WATCH: ev(t='check_company', m=self._name, campos=(list(fnames)[:4] if fnames else None))
            return o(self, fnames)
        return w
    def mk_write(o):
        def w(self, vals):
            if self._name in WATCH: ev(t='write', m=self._name, ids=list(self._ids)[:5], claves=sorted(vals)[:6])
            return o(self, vals)
        return w
    def mk_create(o):
        def w(self, *a, **k):
            if self._name in WATCH: ev(t='create', m=self._name)
            return o(self, *a, **k)
        return w
    def mk_inv(o):
        def w(self, *a, **k):
            ev(t='invalidate_all'); return o(self, *a, **k)
        return w
    def mk_exec(o):
        def w(self, query, params=None, log_exceptions=True):
            q = ' '.join((query if isinstance(query, str) else repr(query)).split())
            if ON[0] and re.match(r"(?:SQL\()?['\"]?(DELETE|UPDATE|INSERT)", q, re.I) and any(t in q for t in TABLES):
                ev(t='sql', q=re.sub(r'\d{3,}', 'N', q)[:170])
            return o(self, query, params, log_exceptions)
        return w
    for n, m in (('unlink', mk_unlink), ('modified', mk_modified), ('_validate_fields', mk_validate), ('_check_company', mk_check_company),
                 ('write', mk_write), ('create', mk_create)): patch(BaseModel, n, m)
    patch(Environment, 'invalidate_all', mk_inv); patch(sqldb.Cursor, 'execute', mk_exec)
    env = Environment(reg.cursor(), 1, dict(CTX0))
    for mdl in (SO, LN, PA, CA):
        cls = reg[mdl]; meths = env[mdl]._ondelete_methods
        def wrap(f, mdl=mdl):
            @functools.wraps(f)
            def g(self):
                ev(t='ondelete', m=mdl, metodo=f.__name__, ids=list(self._ids)[:5]); return f(self)
            return g
        cls._ondelete_methods = [wrap(f) for f in meths]
    env.cr.close()
install()

# ---------- universo sintético (copia desechable) ----------
def mkenv(cr, comps=None): return Environment(cr, 1, dict(CTX0, allowed_company_ids=comps or CIDS))
with reg.cursor() as c:
    env = Environment(c, 1, dict(CTX0))
    c1 = env.ref('base.main_company')
    c2 = env['res.company'].create(dict(name='EXP6607 c2', currency_id=c1.currency_id.id))
    CIDS = [c1.id, c2.id]
    env = mkenv(c)
    env['res.users'].browse(1).write(dict(company_ids=[(4, c2.id)]))
    UNI = dict(c1=c1.id, c2=c2.id,
               serv=env['product.product'].create(dict(name='EXP6607 serv', type='service', list_price=10, standard_price=0, taxes_id=[(5, 0, 0)])).id,
               p_c2=env['product.product'].create(dict(name='EXP6607 prod c2', type='service', company_id=c2.id, list_price=10, standard_price=0, taxes_id=[(5, 0, 0)])).id,
               cust=env[PA].create(dict(name='EXP6607 cliente')).id)
    c.commit()
log('universo', UNI)

def lector():
    cn = psycopg2.connect(host='127.0.0.1', dbname=db, user='lector'); cn.autocommit = True; return cn
def q1(cr, sql, a=()):
    cr.execute(sql, a); return cr.fetchall()

# ---------- fixtures ----------
CNT = [0]
def tag(): CNT[0] += 1; return 'EXP6607-%d' % CNT[0]
def mkp(env, n, **kw): return env[PA].create(dict(name=n, **kw))
def mkcat(env, n, **kw): return env[CA].create(dict(name=n, **kw))
def mkorder(env, n, lines=2):
    o = env[SO].create(dict(partner_id=UNI['cust'], company_id=UNI['c1'], order_line=[
        (0, 0, dict(product_id=UNI['serv'], product_uom_qty=1, price_unit=10, tax_ids=[(6, 0, [])])) for _ in range(lines)]))
    return o

# ---------- oráculo SQL independiente (conexión 'lector' o el cursor de la operación) ----------
KM = {PA: 'p', CA: 'c', SO: 'o', LN: 'l', 'product.product': 'pr'}
def setk(F, kind, *names): F.setdefault('_k', {}).update({n: kind for n in names})
def rev(F, kind): return {F[n]: n for n, k in F.get('_k', {}).items() if k == kind and n in F}
def nm(R, i): return None if i is None else R.get(i, 'otro')
def state(cr, F, spec):
    Rp, Rc, Ro, Rl, Rpr = (rev(F, k) for k in ('p', 'c', 'o', 'l', 'pr')); out = {}
    for kind, names in spec:
        ids = [F[n] for n in names] if kind != 'cnt' else []
        if kind == 'part':
            got = {i: (p, a, n) for i, p, a, n in q1(cr, 'SELECT id, parent_id, active, name FROM res_partner WHERE id = ANY(%s)', (ids,))}
            out['part'] = {n: ('gone' if F[n] not in got else [nm(Rp, got[F[n]][0]), got[F[n]][1]]) for n in names}
            out['pname'] = {n: (got[F[n]][2].split('|')[-1] if F[n] in got else None) for n in names}
        elif kind == 'cat':
            got = {i: (p, a, n) for i, p, a, n in q1(cr, "SELECT id, parent_id, active, name->>'en_US' FROM res_partner_category WHERE id = ANY(%s)", (ids,))}
            out['cat'] = {n: ('gone' if F[n] not in got else [nm(Rc, got[F[n]][0]), got[F[n]][1]]) for n in names}
            out['cname'] = {n: (got[F[n]][2].split('|')[-1] if F[n] in got else None) for n in names}
        elif kind == 'pair':
            rows = q1(cr, 'SELECT partner_id, category_id FROM %s WHERE partner_id = ANY(%%s) ORDER BY 1,2' % REL, (ids,))
            out['pair'] = sorted([nm(Rp, p), nm(Rc, c)] for p, c in rows)
            out['ncat'] = q1(cr, "SELECT count(*) FROM res_partner_category WHERE name->>'en_US' LIKE %s", (F['tag'] + '%',))[0][0]
        elif kind == 'line':
            got = dict(q1(cr, 'SELECT id, order_id FROM sale_order_line WHERE id = ANY(%s)', (ids,)))
            out['line'] = {n: ('gone' if F[n] not in got else nm(Ro, got[F[n]])) for n in names}
        elif kind == 'order':
            got = {i: t for i, t in q1(cr, 'SELECT id, amount_total FROM sale_order WHERE id = ANY(%s)', (ids,))}
            out['order'] = {n: (float(got[F[n]]) if F[n] in got else 'gone') for n in names}
        elif kind == 'nlines':
            out['nlines'] = {n: q1(cr, 'SELECT count(*) FROM sale_order_line WHERE order_id=%s', (F[n],))[0][0] for n in names}
        elif kind == 'lprod':
            got = dict(q1(cr, 'SELECT id, product_id FROM sale_order_line WHERE id = ANY(%s)', (ids,)))
            out['lprod'] = {n: ('gone' if F[n] not in got else nm(Rpr, got[F[n]])) for n in names}
        elif kind == 'lseq':
            got = dict(q1(cr, 'SELECT id, sequence FROM sale_order_line WHERE id = ANY(%s)', (ids,)))
            out['lseq'] = {n: got.get(F[n]) for n in names}
        elif kind == 'nchild':
            out['nchild'] = {n: q1(cr, 'SELECT count(*) FROM res_partner WHERE parent_id=%s', (F[n],))[0][0] for n in names}
        elif kind == 'cnt':
            out['cnt'] = {n: q1(cr, 'SELECT count(*) FROM res_partner WHERE name LIKE %s', (F['tag'] + '|' + n + '%',))[0][0] for n in names}
        elif kind == 'prod':
            out['prod'] = {n: ('existe' if q1(cr, 'SELECT 1 FROM product_product WHERE id=%s', (F[n],)) else 'gone') for n in names}
        elif kind == 'comm':
            out['comm'] = {n: nm(Rp, (q1(cr, 'SELECT commercial_partner_id FROM res_partner WHERE id=%s', (F[n],)) or [[None]])[0][0]) for n in names}
        elif kind == 'pcolor':
            out['pcolor'] = {n: (q1(cr, 'SELECT color FROM res_partner WHERE id=%s', (F[n],)) or [[None]])[0][0] for n in names}
        elif kind == 'rawparent':
            out['rawparent'] = {n: nm(Rp, (q1(cr, 'SELECT parent_id FROM res_partner WHERE id=%s', (F[n],)) or [[None]])[0][0]) for n in names}
    return out
def witnesses(env, F):
    wp = mkp(env, '%s|wp' % F['tag']); wc = mkp(env, '%s|wc' % F['tag'], parent_id=wp.id)
    wk = env[CA].create(dict(name='WIT|%s' % F['tag'])); wc.write(dict(category_id=[(4, wk.id, 0)]))
    wo = mkorder(env, 'wo', 1)
    F.update(wp=wp.id, wc=wc.id, wk=wk.id, wo=wo.id, wl=wo.order_line.id)
    setk(F, 'p', 'wp', 'wc'); setk(F, 'c', 'wk'); setk(F, 'o', 'wo'); setk(F, 'l', 'wl')
def wstate(cr, F):
    return state(cr, F, [('part', ['wp', 'wc']), ('cat', ['wk']), ('order', ['wo']), ('line', ['wl'])]) | dict(
        pares=sorted(q1(cr, 'SELECT partner_id, category_id FROM %s WHERE partner_id=%%s' % REL, (F['wc'],))))
def sig(x): return json.dumps(x, sort_keys=True, default=str)

# ---------- ejecución de una celda ----------
def run_cell(cell, rep, obs, tx):
    cid, spec = cell['id'], cell['spec']
    with reg.cursor() as c:
        env = mkenv(c); F = dict(tag=tag()); cell['setup'](env, F); witnesses(env, F); env.flush_all(); c.commit()
    F = {k: (v if not hasattr(v, 'id') else v.id) for k, v in F.items()}
    lc = lector(); lcr = lc.cursor()
    before = state(lcr, F, spec); w0 = wstate(lcr, F)
    cr = reg.cursor(); env = mkenv(cr)
    EV.clear(); ON[0] = obs == 'det'
    rec = dict(celda=cid, rep=rep, obs=obs, tx=tx, antes=before, err=None, ret=None)
    try:
        rec['ret'] = cell['op'](env, F)
        rec['pend'] = sorted('%s@%s:%d' % (f.name, f.model_name, len(v)) for f, v in env.transaction.tocompute.items() if f.model_name in WATCH)
        env.flush_all()
        rec['misma_conexion'] = state(cr, F, spec)
        rec['otra_conexion_antes_commit'] = state(lcr, F, spec)
        (cr.commit if tx == 'commit' else cr.rollback)()
    except Exception as e:
        rec['err'] = dict(tipo=type(e).__name__, msg=str(e).split('\n')[0][:160])
        cr.rollback()
    ON[0] = False
    rec['despues'] = state(lcr, F, spec)
    rec['testigos'] = dict(antes=w0, despues=wstate(lcr, F))
    if cell.get('view') and rec['err'] is None and tx == 'commit':
        with reg.cursor() as c2:
            rec['vista_orm_fria'] = cell['view'](mkenv(c2), F, None); c2.rollback()
    if obs == 'det':
        def sy(x, m=None):
            if isinstance(x, dict): return {k: sy(v, x.get('m', m)) for k, v in x.items()}
            if isinstance(x, (list, tuple)): return [sy(v, m) for v in x]
            if isinstance(x, int) and not isinstance(x, bool) and m in KM: return rev(F, KM[m]).get(x, 'otro')
            return x
        rec['eventos'] = sy(list(EV))
        if cell.get('evchk'): rec['evchk'] = cell['evchk'](rec['eventos'])
    cr.close(); lc.close()
    return rec

CELLS = []
def cell(id, grupo, hip, setup, op, spec, view=None, rb=True, evchk=None):
    CELLS.append(dict(id=id, grupo=grupo, hip=hip, setup=setup, op=op, spec=spec, view=view, rb=rb, evchk=evchk))
