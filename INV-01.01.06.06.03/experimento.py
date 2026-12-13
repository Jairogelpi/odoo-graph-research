"""E-REL-1. Solo por stdin de laboratorio.py, dentro de la red aislada. No modifica archivos de Odoo."""
import sys, os, json, time, random, copy
db = 'inv6603'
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
config.parse_config(['--db_host=127.0.0.1', '--db_user=ensayo', '-d', db, '--no-http', '--max-cron-threads=0', '--workers=0',
                     '--data-dir=/tmp/lab', '--addons-path=/opt/odoo/odoo/addons,/mnt/extra-addons'], setup_logging=False)
assert release.version == '20.0+e-20261202'
reg = Registry(db)
assert reg.ready
import odoo.orm.fields as ofields
import odoo.sql_db as sqldb
SO, LN, CO = 'sale.order', 'sale.order.line', 'res.company'
CTX0 = dict(tracking_disable=True, mail_create_nosubscribe=True, mail_notify_force_send=False)
F_SO = reg[SO]._fields['show_sol_numbers']; F_LN = reg[LN]._fields['salesman_id']

# ---- instrumentación (solo modo det): sustituye el atributo de instancia y lo restaura ----
EV = []
class instrument:
    def __init__(s, on): s.on = on; s.saved = []
    def __enter__(s):
        EV.clear()
        if not s.on: return s
        for f in (F_SO, F_LN):
            oc = f.compute
            def comp(records, _f=f, _o=oc):
                EV.append(dict(t='compute', campo=_f.name, n=len(records), ids=list(records._ids)[:6])); return _o(records)
            s.saved.append((f, 'compute', oc)); f.compute = comp
            if f.search:
                osr = f.search
                def srch(records, op, v, _f=f, _o=osr):
                    r = _o(records, op, v)
                    EV.append(dict(t='search', campo=_f.name, op=op, valor=repr(v)[:60], resultado=repr(r)[:200])); return r
                s.saved.append((f, 'search', osr)); f.search = srch
        cx = sqldb.Cursor.execute
        def ex(self, query, params=None, log_exceptions=True):
            q = ' '.join((query if isinstance(query, str) else repr(query)).split())
            if q[:6].upper() in ('SELECT', 'UPDATE', 'INSERT') and ('sale_order' in q or 'res_company' in q): EV.append(dict(t='sql', q=q[:200]))
            return cx(self, query, params, log_exceptions)
        s.saved.append((sqldb.Cursor, 'execute', cx)); sqldb.Cursor.execute = ex
        return s
    def __exit__(s, *a):
        for o, n, v in reversed(s.saved): setattr(o, n, v)

def mkenv(cr, uid, comps): return Environment(cr, uid, dict(CTX0, allowed_company_ids=comps))
def cold(f, uid=1, comps=None):
    c = reg.cursor()
    try: return f(mkenv(c, uid, comps or CIDS), c)
    finally: c.rollback(); c.close()
def sqlq(cr, q, a=()):
    cr.execute(q, a); return cr.fetchall()

# ---- universo sintético (confirmado en la copia desechable) ----
setup = dict(version=release.version, piloto=PILOT)
with reg.cursor() as c:
    env = Environment(c, 1, dict(CTX0))
    c1 = env.ref('base.main_company')
    c2 = env[CO].create(dict(name='EXP6603 c2', currency_id=c1.currency_id.id))
    c3 = env[CO].create(dict(name='EXP6603 c3', currency_id=c1.currency_id.id))
    CIDS = [c1.id, c2.id, c3.id]
    env = mkenv(c, 1, CIDS)
    env['res.users'].browse(1).write(dict(company_ids=[(4, c2.id), (4, c3.id)]))
    gs = [env.ref(x).id for x in ('base.group_user', 'sales_team.group_sale_salesman')]
    mku = lambda n: env['res.users'].with_context(no_reset_password=True).create(dict(name=n, login=n.replace(' ', '') + '@example.invalid', group_ids=[(6, 0, gs)], company_id=c1.id, company_ids=[(6, 0, [c1.id])]))
    uA, uB = mku('EXP6603 A'), mku('EXP6603 ord')   # B es el usuario ordinario (caracterización U1 solo sobre sus propios registros)
    U = dict(A=uA.id, B=uB.id, N=False)
    partner = env['res.partner'].create(dict(name='EXP6603 partner'))
    serv = env['product.product'].create(dict(name='EXP6603 serv', type='service', list_price=10, standard_price=0, taxes_id=[(5, 0, 0)]))
    OR, LNS, ORDS = {}, {}, [(1, 'A'), (1, 'B'), (1, 'N'), (2, 'A'), (2, 'B'), (2, 'N'), (3, 'A'), (3, 'B'), (3, 'N'), (1, 'B2')]
    for ci, ow in ORDS:
        cid = CIDS[ci - 1]
        o = env[SO].create(dict(partner_id=partner.id, company_id=cid, user_id=U[ow[0]] if ow != 'B2' else uB.id,
                                order_line=[(0, 0, dict(product_id=serv.id, product_uom_qty=1, price_unit=10, tax_ids=[(6, 0, [])])) for _ in range(2)]))
        OR[(ci, ow)] = o.id; LNS[o.id] = o.order_line.ids
    env.flush_all()
    c1.write(dict(show_sol_numbers=True)); c2.write(dict(show_sol_numbers=False)); c3.write(dict(show_sol_numbers=False)); env.flush_all()
    c.execute('UPDATE res_company SET show_sol_numbers=NULL WHERE id=%s', (c3.id,))
    BASE_CO = {c1.id: True, c2.id: False, c3.id: None}
    BASE_ORD_CO = {OR[k]: CIDS[k[0] - 1] for k in ORDS}
    BASE_ORD_US = {OR[(ci, ow)]: (uB.id if ow == 'B2' else U[ow[0]]) for ci, ow in ORDS}
    BASE_LN_ORD = {l: o for o, ls in LNS.items() for l in ls}
    UORD = uB.id
    c.commit()
ALLO = sorted(OR.values()); ALLL = sorted(BASE_LN_ORD)
log('universo', CIDS, len(ALLO), len(ALLL))

def reset():
    """Restablece el estado canónico por SQL (confirmado); cada prueba empieza de él."""
    with reg.cursor() as c:
        for k, v in BASE_CO.items(): c.execute('UPDATE res_company SET show_sol_numbers=%s WHERE id=%s', (v, k))
        for o in ALLO: c.execute('UPDATE sale_order SET company_id=%s, user_id=%s WHERE id=%s', (BASE_ORD_CO[o], BASE_ORD_US[o] or None, o))
        for l, o in BASE_LN_ORD.items(): c.execute('UPDATE sale_order_line SET order_id=%s, company_id=%s, salesman_id=%s WHERE id=%s', (o, BASE_ORD_CO[o], BASE_ORD_US[o] or None, l))
        c.execute('DELETE FROM sale_order_line WHERE id <> ALL(%s) AND order_id = ANY(%s)', (ALLL, ALLO))
        c.commit()
    return dict(co=dict(BASE_CO), oc=dict(BASE_ORD_CO), ou=dict(BASE_ORD_US), lo=dict(BASE_LN_ORD))

# ---- oráculo: semántica fijada de antemano (Protocolo §3) ----
def so_val(ST, o): return bool(ST['co'][ST['oc'][o]])          # NULL cuenta como falso
def ln_val(ST, l): return ST['ou'][ST['lo'][l]] or False        # sin comercial -> falso
def exp_so(ST, ids): return {o: so_val(ST, o) for o in ids}
def exp_ln(ST, ids): return {l: ln_val(ST, l) for l in ids}
def cond_ok(op, v, x):
    return {'=': lambda: x == v, '!=': lambda: x != v, 'in': lambda: x in v, 'not in': lambda: x not in v}[op]()
def sql_so(cr, ids): return {o: bool(v) for o, v in sqlq(cr, 'SELECT o.id, COALESCE(c.show_sol_numbers,false) FROM sale_order o JOIN res_company c ON c.id=o.company_id WHERE o.id=ANY(%s)', (ids,))}
def sql_ln(cr, ids): return {l: (u or False) for l, u in sqlq(cr, 'SELECT l.id, o.user_id FROM sale_order_line l JOIN sale_order o ON o.id=l.order_id WHERE l.id=ANY(%s)', (ids,))}
def sql_col(cr, ids): return {l: (u or False) for l, u in sqlq(cr, 'SELECT id, salesman_id FROM sale_order_line WHERE id=ANY(%s)', (ids,))}

def rd_so(env, ids): return {r.id: bool(r.show_sol_numbers) for r in env[SO].browse(ids)}
def rd_ln(env, ids): return {r.id: (r.salesman_id.id or False) for r in env[LN].browse(ids)}
def sr(env, model, ids, dom): return sorted(env[model].search([('id', 'in', ids)] + dom).ids)
def fd(env, model, ids, dom): return sorted(env[model].browse(ids).filtered_domain(dom).ids)
def pend(env): return {f.name + '@' + f.model_name: len(v) for f, v in env.transaction.tocompute.items() if f.name in ('salesman_id', 'show_sol_numbers')}
def incache(env, f, ids):
    try: c = f._get_cache(env); return sorted(i for i in ids if i in c)
    except Exception as e: return 'n/d ' + type(e).__name__

class Steps:
    def __init__(s): s.l = []
    def __call__(s, n, got, exp=None, info=None):
        s.l.append(dict(n=n, got=got, exp=exp, ok=(got == exp) if exp is not None else None, i=info))
def kk(d): return sorted(d.items()) if isinstance(d, dict) else d

# ---- brazos ----
def A_META(S, ST=None):
    for tag, mdl, fn in (('so', SO, 'show_sol_numbers'), ('ln', LN, 'salesman_id')):
        f = reg[mdl]._fields[fn]; env = mkenv(reg.cursor(), 1, CIDS)
        S('interno_' + tag, dict(related=f.related, compute=getattr(f.compute, '__name__', f.compute), inverse=getattr(f.inverse, '__name__', f.inverse),
                                  search=getattr(f.search, '__name__', f.search), compute_sql=getattr(f.compute_sql, '__name__', f.compute_sql),
                                  store=f.store, readonly=f.readonly, compute_sudo=f.compute_sudo, precompute=f.precompute, copy=f.copy,
                                  depends=list(reg.field_depends[f]), depends_context=list(reg.field_depends_context[f]), string=f.string, help=f.help,
                                  groups=f.groups, type=f.type, comodel=getattr(f, 'comodel_name', None), related_field='%s.%s' % (f.related_field.model_name, f.related_field.name)))
        fg = env[mdl].fields_get([fn])[fn]
        S('fields_get_' + tag, {k: fg.get(k) for k in ('type', 'store', 'readonly', 'related', 'searchable', 'sortable', 'string', 'help', 'depends', 'relation', 'compute', 'inverse', 'compute_sudo', 'precompute')})
        chain, m = [], mdl
        for nm in f.related.split('.'):
            g = reg[m]._fields[nm]; chain.append([m, nm, g.type, getattr(g, 'comodel_name', None), g.store, g.required]); m = getattr(g, 'comodel_name', None)
        S('cadena_' + tag, chain)
        tgt = f.related_field
        S('dependientes_' + tag, sorted('%s.%s' % (d.model_name, d.name) for d in reg.get_dependent_fields(tgt)))
        tree = reg.get_field_trigger_tree(tgt)
        S('arbol_' + tag, dict(raiz=sorted('%s.%s' % (d.model_name, d.name) for d in tree.root), ramas=sorted('%s.%s' % (k.model_name, k.name) for k in tree)))
        mid = reg[mdl]._fields[f.related.split('.')[0]]
        S('dependientes_intermedio_' + tag, sorted('%s.%s' % (d.model_name, d.name) for d in reg.get_dependent_fields(mid)))
        S('sql_ir_model_fields_' + tag, sqlq(env.cr, "SELECT ttype, related, store, readonly, compute FROM ir_model_fields WHERE model=%s AND name=%s", (mdl, fn)))
        env.cr.rollback(); env.cr.close()

def conds_so(): return [('=', True), ('=', False), ('!=', True), ('!=', False), ('in', [True]), ('in', [False]), ('not in', [True]), ('not in', [False]), ('in', [True, False])]
def conds_ln(): return [('=', U['A']), ('!=', U['A']), ('=', False), ('!=', False), ('in', [U['A'], U['B']]), ('not in', [U['A'], U['B']])]
def A_S1(S, ST):
    for op, v in conds_so():
        e = sorted(o for o in ALLO if cond_ok(op, v, so_val(ST, o))); dom = [('show_sol_numbers', op, v)]; k = f'{op} {v}'
        S('oraculo_sql_' + k, sorted(o for o, x in cold(lambda e_, c: sql_so(c, ALLO)).items() if cond_ok(op, v, x)), e)
        S('R1_search_' + k, cold(lambda e_, c: sr(e_, SO, ALLO, dom)), e)
        S('R2c_filtered_domain_' + k, cold(lambda e_, c: fd(e_, SO, ALLO, dom)), e)
        S('R3c_lectura_' + k, cold(lambda e_, c: sorted(o for o, x in rd_so(e_, ALLO).items() if cond_ok(op, v, x))), e)
        def hot(e_, c):
            rd_so(e_, ALLO); return fd(e_, SO, ALLO, dom), sorted(o for o, x in rd_so(e_, ALLO).items() if cond_ok(op, v, x))
        h = cold(hot); S('R2h_filtered_domain_' + k, h[0], e); S('R3h_lectura_' + k, h[1], e)
def A_S2(S, ST):
    for op, v in conds_ln():
        e = sorted(l for l in ALLL if cond_ok(op, v, ln_val(ST, l))); dom = [('salesman_id', op, v)]; k = f'{op} {v}'
        S('oraculo_sql_' + k, sorted(l for l, x in cold(lambda e_, c: sql_ln(c, ALLL)).items() if cond_ok(op, v, x)), e)
        S('oraculo_columna_' + k, sorted(l for l, x in cold(lambda e_, c: sql_col(c, ALLL)).items() if cond_ok(op, v, x)), e)
        S('R1_search_' + k, cold(lambda e_, c: sr(e_, LN, ALLL, dom)), e)
        S('R2c_filtered_domain_' + k, cold(lambda e_, c: fd(e_, LN, ALLL, dom)), e)
        S('R3c_lectura_' + k, cold(lambda e_, c: sorted(l for l, x in rd_ln(e_, ALLL).items() if cond_ok(op, v, x))), e)

def indep(S, name, f, e_old, e_new):
    S(name + '_sin_commit', cold(f), e_old)
def A_P1(S, ST):  # no almacenado: cambio del valor del destino (c2: falso -> verdadero)
    c = reg.cursor(); env = mkenv(c, 1, CIDS)
    try:
        ST0 = copy.deepcopy(ST); rd = lambda: rd_so(env, ALLO)
        S('lectura_inicial', kk(rd()), kk(exp_so(ST, ALLO))); S('cache_antes', incache(env, F_SO, ALLO))
        env[CO].browse(CIDS[1]).write(dict(show_sol_numbers=True)); ST['co'][CIDS[1]] = True
        S('pendiente_tras_write', pend(env)); S('cache_tras_write', incache(env, F_SO, ALLO))
        S('lectura_caliente_tras_write', kk(rd()), kk(exp_so(ST, ALLO)))
        S('sql_antes_flush', kk(sql_so(c, ALLO)), kk(exp_so(ST0, ALLO)))
        S('R1_search_misma_sesion', sr(env, SO, ALLO, [('show_sol_numbers', '=', True)]), sorted(o for o in ALLO if so_val(ST, o)))
        S('sql_tras_search', kk(sql_so(c, ALLO)), None, 'estado de la base tras la búsqueda (flush por búsqueda?)')
        S('R2h_filtered_domain', fd(env, SO, ALLO, [('show_sol_numbers', '=', True)]), sorted(o for o in ALLO if so_val(ST, o)))
        env.flush_all(); S('sql_tras_flush', kk(sql_so(c, ALLO)), kk(exp_so(ST, ALLO)))
        S('sesion_indep_sin_commit', kk(cold(lambda e_, cc: rd_so(e_, ALLO))), kk(exp_so(ST0, ALLO)))
        c.commit(); S('sesion_indep_tras_commit', kk(cold(lambda e_, cc: rd_so(e_, ALLO))), kk(exp_so(ST, ALLO)))
        S('lectura_caliente_tras_commit', kk(rd()), kk(exp_so(ST, ALLO)))
    finally: c.rollback(); c.close()
def A_P2(S, ST):  # no almacenado: rollback
    c = reg.cursor(); env = mkenv(c, 1, CIDS)
    try:
        ST0 = copy.deepcopy(ST); rd_so(env, ALLO)
        env[CO].browse(CIDS[1]).write(dict(show_sol_numbers=True)); ST['co'][CIDS[1]] = True
        S('lectura_tras_write', kk(rd_so(env, ALLO)), kk(exp_so(ST, ALLO))); env.flush_all()
        S('sql_tras_flush', kk(sql_so(c, ALLO)), kk(exp_so(ST, ALLO)))
        c.rollback()
        S('sql_tras_rollback', kk(sql_so(c, ALLO)), kk(exp_so(ST0, ALLO)))
        S('lectura_misma_sesion_tras_rollback', kk(rd_so(env, ALLO)), kk(exp_so(ST0, ALLO)))
    finally: c.rollback(); c.close()
def A_P3(S, ST):  # no almacenado: relación intermedia, antiguo y nuevo destino, testigos
    c = reg.cursor(); env = mkenv(c, 1, CIDS)
    try:
        x = OR[(2, 'A')]; W = [o for o in ALLO if o != x]; rd = lambda ids: kk(rd_so(env, ids))
        S('inicial', rd(ALLO), kk(exp_so(ST, ALLO))); S('cache_testigos_antes', incache(env, F_SO, W))
        env[SO].browse(x).write(dict(company_id=CIDS[0])); ST['oc'][x] = CIDS[0]
        S('tras_mover_c2_a_c1', rd([x]), kk(exp_so(ST, [x]))); S('testigos_sin_cambio', rd(W), kk(exp_so(ST, W))); S('cache_testigos_tras_mover', incache(env, F_SO, W))
        env.cr.execute('UPDATE res_company SET show_sol_numbers=TRUE WHERE id=%s', (CIDS[2],)); ST['co'][CIDS[2]] = True; env.invalidate_all()  # c3 pasa a verdadero (preparación del brazo)
        env.flush_all(); env[SO].browse(x).write(dict(company_id=CIDS[2])); ST['oc'][x] = CIDS[2]
        S('tras_mover_c1_a_c3_mismo_valor', rd([x]), kk(exp_so(ST, [x])))
        env[CO].browse(CIDS[0]).write(dict(show_sol_numbers=False)); ST['co'][CIDS[0]] = False
        S('tras_cambiar_antiguo_destino_c1', rd([x]), kk(exp_so(ST, [x]))); S('testigos_tras_antiguo', rd(W), kk(exp_so(ST, W)))
        env[CO].browse(CIDS[2]).write(dict(show_sol_numbers=False)); ST['co'][CIDS[2]] = False
        S('tras_cambiar_nuevo_destino_c3', rd([x]), kk(exp_so(ST, [x]))); S('testigos_tras_nuevo', rd(W), kk(exp_so(ST, W)))
        env.flush_all(); S('sql_final', kk(sql_so(c, ALLO)), kk(exp_so(ST, ALLO)))
    finally: c.rollback(); c.close()
def A_P4(S, ST):  # no almacenado: destino NULL (c3)
    c = reg.cursor(); env = mkenv(c, 1, CIDS)
    try:
        o3 = [OR[(3, w)] for w in 'ABN']
        S('sql_columna_c3', sqlq(c, 'SELECT show_sol_numbers FROM res_company WHERE id=%s', (CIDS[2],)))
        S('lectura_destino_null', kk(rd_so(env, o3)), kk(exp_so(ST, o3)))
        S('R1_search_igual_falso', sr(env, SO, o3, [('show_sol_numbers', '=', False)]), sorted(o3))
        S('R1_search_distinto_verdadero', sr(env, SO, o3, [('show_sol_numbers', '!=', True)]), sorted(o3))
        S('R1_search_igual_verdadero', sr(env, SO, o3, [('show_sol_numbers', '=', True)]), [])
        env[CO].browse(CIDS[2]).write(dict(show_sol_numbers=True)); ST['co'][CIDS[2]] = True
        S('lectura_tras_verdadero', kk(rd_so(env, o3)), kk(exp_so(ST, o3)))
        env[CO].browse(CIDS[2]).write(dict(show_sol_numbers=False)); ST['co'][CIDS[2]] = False; env.flush_all()
        S('sql_columna_tras_falso', sqlq(c, 'SELECT show_sol_numbers FROM res_company WHERE id=%s', (CIDS[2],)))
    finally: c.rollback(); c.close()

def A_A1(S, ST):  # almacenado: cambio del origen (order.user_id A->B del pedido (1,A))
    c = reg.cursor(); env = mkenv(c, 1, CIDS)
    try:
        ST0 = copy.deepcopy(ST); o = OR[(1, 'A')]; L = LNS[o]; W = [l for l in ALLL if l not in L]
        S('inicial_ORM', kk(rd_ln(env, ALLL)), kk(exp_ln(ST, ALLL))); S('inicial_columna', kk(sql_col(c, ALLL)), kk(exp_ln(ST, ALLL)))
        env[SO].browse(o).write(dict(user_id=U['B'])); ST['ou'][o] = U['B']
        S('pendiente_tras_write', pend(env)); S('cache_lineas_tras_write', incache(env, F_LN, ALLL))
        S('columna_antes_flush', kk(sql_col(c, ALLL)), kk(exp_ln(ST0, ALLL)))
        S('lectura_tras_write', kk(rd_ln(env, ALLL)), kk(exp_ln(ST, ALLL))); S('pendiente_tras_lectura', pend(env))
        S('columna_tras_lectura_sin_flush', kk(sql_col(c, ALLL)), None, 'la columna aún no escrita (dirty en caché)')
        env.flush_all(); S('columna_tras_flush', kk(sql_col(c, ALLL)), kk(exp_ln(ST, ALLL)))
        S('oraculo_procedencia_sql', kk(sql_ln(c, ALLL)), kk(exp_ln(ST, ALLL)))
        S('sesion_indep_sin_commit', kk(cold(lambda e_, cc: rd_ln(e_, ALLL))), kk(exp_ln(ST0, ALLL)))
        c.commit(); S('sesion_indep_tras_commit', kk(cold(lambda e_, cc: rd_ln(e_, ALLL))), kk(exp_ln(ST, ALLL)))
        S('testigos', kk(rd_ln(env, W)), kk(exp_ln(ST, W)))
    finally: c.rollback(); c.close()
def A_A2(S, ST):  # almacenado: rollback
    c = reg.cursor(); env = mkenv(c, 1, CIDS)
    try:
        ST0 = copy.deepcopy(ST); o = OR[(1, 'A')]; rd_ln(env, ALLL)
        env[SO].browse(o).write(dict(user_id=U['B'])); ST['ou'][o] = U['B']; rd_ln(env, ALLL); env.flush_all()
        S('columna_tras_flush', kk(sql_col(c, ALLL)), kk(exp_ln(ST, ALLL))); c.rollback()
        S('columna_tras_rollback', kk(sql_col(c, ALLL)), kk(exp_ln(ST0, ALLL)))
        S('lectura_misma_sesion_tras_rollback', kk(rd_ln(env, ALLL)), kk(exp_ln(ST0, ALLL)))
    finally: c.rollback(); c.close()
def A_A3(S, ST):  # almacenado: relación intermedia (mover una línea), antiguo y nuevo destino, testigos
    c = reg.cursor(); env = mkenv(c, 1, CIDS)
    try:
        oA, oB, oB2 = OR[(1, 'A')], OR[(1, 'B')], OR[(1, 'B2')]; l = LNS[oA][0]; W = [x for x in ALLL if x != l]
        S('inicial', kk(rd_ln(env, ALLL)), kk(exp_ln(ST, ALLL)))
        env[LN].browse(l).write(dict(order_id=oB)); ST['lo'][l] = oB
        S('tras_mover_A_a_B', kk(rd_ln(env, [l])), kk(exp_ln(ST, [l]))); S('testigos_1', kk(rd_ln(env, W)), kk(exp_ln(ST, W)))
        env[LN].browse(l).write(dict(order_id=oB2)); ST['lo'][l] = oB2
        S('tras_mover_B_a_B2_mismo_valor', kk(rd_ln(env, [l])), kk(exp_ln(ST, [l])))
        env[SO].browse(oB).write(dict(user_id=U['A'])); ST['ou'][oB] = U['A']
        S('tras_cambiar_antiguo_destino', kk(rd_ln(env, [l])), kk(exp_ln(ST, [l]))); S('testigos_2', kk(rd_ln(env, W)), kk(exp_ln(ST, W)))
        env[SO].browse(oB2).write(dict(user_id=U['A'])); ST['ou'][oB2] = U['A']
        S('tras_cambiar_nuevo_destino', kk(rd_ln(env, [l])), kk(exp_ln(ST, [l]))); S('pendiente', pend(env))
        env.flush_all(); S('columna_final', kk(sql_col(c, ALLL)), kk(exp_ln(ST, ALLL))); S('oraculo_procedencia_sql', kk(sql_ln(c, ALLL)), kk(exp_ln(ST, ALLL)))
        S('salesman_compañia_linea', sqlq(c, 'SELECT company_id FROM sale_order_line WHERE id=%s', (l,)), [(CIDS[0],)])
    finally: c.rollback(); c.close()
def A_A4(S, ST):  # almacenado: vacío y creación (precompute readonly)
    c = reg.cursor(); env = mkenv(c, 1, CIDS)
    try:
        oN = OR[(1, 'N')]; L = LNS[oN]
        S('linea_sin_comercial', kk(rd_ln(env, L)), kk(exp_ln(ST, L)))
        env[SO].browse(oN).write(dict(user_id=U['A'])); ST['ou'][oN] = U['A']
        S('tras_asignar', kk(rd_ln(env, L)), kk(exp_ln(ST, L)))
        env[SO].browse(oN).write(dict(user_id=False)); ST['ou'][oN] = False
        S('tras_vaciar', kk(rd_ln(env, L)), kk(exp_ln(ST, L)))
        oA = OR[(1, 'A')]
        n1 = env[LN].create(dict(order_id=oA, product_id=serv_id(env), product_uom_qty=1, price_unit=1, tax_ids=[(6, 0, [])], salesman_id=U['B']))
        S('creacion_con_salesman_distinto_valor', n1.salesman_id.id, ST['ou'][oA], 'valor aportado: B; el de la orden: A')
        n2 = env[LN].create(dict(order_id=oA, product_id=serv_id(env), product_uom_qty=1, price_unit=1, tax_ids=[(6, 0, [])]))
        S('creacion_sin_salesman', n2.salesman_id.id, ST['ou'][oA]); env.flush_all()
        S('columna_nuevas', sorted(r[0] for r in sqlq(c, 'SELECT salesman_id FROM sale_order_line WHERE id=ANY(%s)', ([n1.id, n2.id],))), [ST['ou'][oA], ST['ou'][oA]])
    finally: c.rollback(); c.close()
def serv_id(env): return env['product.product'].search([('name', '=', 'EXP6603 serv')], limit=1).id
def A_A5(S, ST):  # almacenado: escritura SQL fuera del ORM (ampliación registrada, H7)
    c = reg.cursor(); env = mkenv(c, 1, CIDS)
    try:
        o = OR[(1, 'A')]; L = LNS[o]; ST0 = copy.deepcopy(ST)
        rd_ln(env, L); c.execute('UPDATE sale_order SET user_id=%s WHERE id=%s', (U['B'], o)); ST['ou'][o] = U['B']
        S('lectura_caliente_tras_sql', kk(rd_ln(env, L)), kk(exp_ln(ST0, L)), 'predicción: la copia no se propaga fuera del ORM (valor viejo)')
        env.invalidate_all(); S('lectura_tras_invalidar_todo', kk(rd_ln(env, L)), kk(exp_ln(ST0, L)))
        S('oraculo_procedencia_sql', kk(sql_ln(c, L)), kk(exp_ln(ST, L))); S('columna', kk(sql_col(c, L)), kk(exp_ln(ST0, L)))
        S('R1_search_igual_B', sr(env, LN, L, [('salesman_id', '=', U['B'])]), [])
    finally: c.rollback(); c.close()
def A_U1(S, ST):  # HR5: caracterización, sin predicción; solo lecturas individuales y una escritura revertida
    o = OR[(1, 'B')]; ln = LNS[o][0]   # pedido propio del usuario ordinario (compañía c1)
    def probe(name, f):
        c = reg.cursor()
        try:
            e = Environment(c, UORD, dict(CTX0, allowed_company_ids=[CIDS[0]]))
            try: r = repr(f(e))[:80]
            except Exception as ex: r = type(ex).__name__
            S(name, r)
        finally: c.rollback(); c.close()
    probe('grupos_efectivos', lambda e: sorted(e['res.groups'].sudo().browse(list(e.user._get_group_ids())).mapped('full_name')))
    probe('pedido_propio_show_sol_numbers', lambda e: e[SO].browse(o).show_sol_numbers)
    probe('compania_via_pedido_show_sol_numbers', lambda e: e[SO].browse(o).company_id.show_sol_numbers)
    probe('compania_directa_show_sol_numbers', lambda e: e[CO].browse(CIDS[0]).show_sol_numbers)
    probe('control_compania_no_permitida_lectura_directa', lambda e: e[CO].browse(CIDS[1]).show_sol_numbers)
    probe('linea_propia_salesman_id', lambda e: e[LN].browse(ln).salesman_id.id)
    probe('escritura_destino', lambda e: e[CO].browse(CIDS[0]).write(dict(show_sol_numbers=False)))
    probe('escritura_proyeccion', lambda e: e[SO].browse(o).write(dict(show_sol_numbers=False)))
    probe('fields_get_so', lambda e: e[SO].fields_get(['show_sol_numbers'])['show_sol_numbers'].get('readonly'))

ARMS = {'M0': (A_META, False), 'S1': (A_S1, True), 'S2': (A_S2, True), 'P1': (A_P1, True), 'P2': (A_P2, True), 'P3': (A_P3, True), 'P4': (A_P4, True),
        'A1': (A_A1, True), 'A2': (A_A2, True), 'A3': (A_A3, True), 'A4': (A_A4, True), 'A5': (A_A5, True), 'U1': (A_U1, True)}
def trial(b, aid, m):
    ST = reset(); S = Steps(); fn, wants = ARMS[aid]
    t0 = time.perf_counter()
    with instrument(m == 'det' and aid != 'M0'):
        fn(S, ST)
        ev = list(EV)
    return dict(clave=[b, aid, m], steps=S.l, ev=ev if m == 'det' else None, ms=round((time.perf_counter() - t0) * 1000, 1))

ids_ = sorted(ARMS)
order = []
for b in range(1, (1 if PILOT else 3) + 1):
    a_ = list(ids_); random.Random(6600 + b).shuffle(a_)
    for k, aid in enumerate(a_):
        for m in (['min', 'det'] if (k + b) % 2 else ['det', 'min']): order.append([b, aid, m])
setup['orden'] = order; setup['ids'] = dict(cias=CIDS, pedidos={f'{a}{b}': v for (a, b), v in OR.items()}, lineas=LNS, usuarios=U, ord=UORD)
setup['campos'] = dict(so=F_SO.related, ln=F_LN.related)
emit(setup); log('Preparación registrada', len(order))
for b, aid, m in order: emit(trial(b, aid, m))
log('Fin')
