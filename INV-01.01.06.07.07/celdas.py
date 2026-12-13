# Celdas experimentales de INV-01.01.06.07.07 (se concatenan tras experimento.py por laboratorio.py).
# Las predicciones NO están aquí: están en predicciones.py (fijadas por lectura estática antes de ejecutar).
def NM(F, rs):
    R = rev(F, KM[rs._name]); return sorted(R.get(i, 'otro') for i in rs.ids)
def P(env, F, n, **kw):
    r = mkp(env, '%s|%s' % (F['tag'], n), **kw); F[n] = r.id; setk(F, 'p', n); return r
def K(env, F, n, **kw):
    r = mkcat(env, '%s|%s' % (F['tag'], n), **kw); F[n] = r.id; setk(F, 'c', n); return r
def ws(env, F, names): return env[PA].browse([F[n] for n in names])
def nop(env, F): pass

# ---------- Grupo 1 · correspondencia ORM-PostgreSQL (solo lectura) ----------
M2O = [('sale.order.line', 'order_id'), ('res.partner', 'parent_id'), ('res.partner.category', 'parent_id'), ('sale.order.line', 'product_id'), ('sale.order', 'partner_id')]
M2M = [('res.partner', 'category_id'), ('res.partner.category', 'partner_ids'), ('sale.order.line', 'invoice_lines'), ('account.move.line', 'sale_line_ids'), ('product.template', 'optional_product_ids')]
def a1(env, F):
    cr = env.cr; out = dict(campos={}, m2m={}, global_m2o={}, global_m2m={})
    FKS = {}
    for t, col, dt, ft in q1(cr, """SELECT t.relname, a.attname, c.confdeltype, ft.relname FROM pg_constraint c JOIN pg_class t ON t.oid=c.conrelid
        JOIN pg_class ft ON ft.oid=c.confrelid JOIN pg_attribute a ON a.attrelid=c.conrelid AND a.attnum=c.conkey[1]
        WHERE c.contype='f' AND t.relnamespace=current_schema::regnamespace AND array_length(c.conkey,1)=1"""):
        FKS.setdefault((t, col), []).append([dt, ft])
    NN = {(t, a) for t, a in q1(cr, "SELECT t.relname, a.attname FROM pg_attribute a JOIN pg_class t ON t.oid=a.attrelid WHERE a.attnotnull AND a.attnum>0 AND t.relnamespace=current_schema::regnamespace")}
    for m, fn in M2O:
        f = reg[m]._fields[fn]; t = reg[m]._table
        out['campos'][m + '.' + fn] = dict(ondelete=f.ondelete, required=bool(f.required), fk=FKS.get((t, fn)), notnull=(t, fn) in NN)
    def pk(t): return [r[0] for r in q1(cr, """SELECT array_agg(a.attname ORDER BY k.o) FROM pg_index i JOIN pg_class c ON c.oid=i.indrelid
        CROSS JOIN LATERAL unnest(i.indkey) WITH ORDINALITY k(n,o) JOIN pg_attribute a ON a.attrelid=c.oid AND a.attnum=k.n
        WHERE i.indisprimary AND c.relname=%s AND c.relnamespace=current_schema::regnamespace GROUP BY i.indexrelid""", (t,))]
    def idx(t): return sorted((r[0] for r in q1(cr, """SELECT array_agg(a.attname ORDER BY k.o) FROM pg_index i JOIN pg_class c ON c.oid=i.indrelid
        CROSS JOIN LATERAL unnest(i.indkey) WITH ORDINALITY k(n,o) JOIN pg_attribute a ON a.attrelid=c.oid AND a.attnum=k.n
        WHERE NOT i.indisprimary AND c.relname=%s AND c.relnamespace=current_schema::regnamespace GROUP BY i.indexrelid""", (t,))), key=str)
    for m, fn in M2M:
        f = reg[m]._fields[fn]
        out['m2m'][m + '.' + fn] = dict(relation=f.relation, column1=f.column1, column2=f.column2, ondelete=f.ondelete, store=f.store,
                                         fk1=FKS.get((f.relation, f.column1)), fk2=FKS.get((f.relation, f.column2)), pk=pk(f.relation), indices=idx(f.relation))
    # global: Many2one almacenados (FK) y Many2many (tablas)
    n = ok = nofk = div = req_div = 0; ej = []
    DT = {'restrict': 'r', 'no action': 'a', 'cascade': 'c', 'set null': 'n', 'set default': 'd'}
    for mname in sorted(reg.models):
        cls = reg[mname]
        if not getattr(cls, '_auto', False) or getattr(cls, '_abstract', False): continue
        for f in cls._fields.values():
            if f.type != 'many2one' or not f.store or f.company_dependent or f.inherited: continue
            n += 1; fk = FKS.get((cls._table, f.name)); exp = DT.get((f.ondelete or 'set null').lower())
            if not fk: nofk += 1; ej.append(['sin_fk', mname, f.name]); continue
            if fk[0][0] != exp: div += 1; ej.append(['divergente', mname, f.name, f.ondelete, fk[0][0]])
            else: ok += 1
            if bool(f.required) != ((cls._table, f.name) in NN): req_div += 1; ej.append(['required_vs_notnull', mname, f.name, bool(f.required)])
    out['global_m2o'] = dict(total=n, fk_coincide=ok, sin_fk=nofk, divergentes=div, required_vs_notnull=req_div, ejemplos=ej[:25])
    rels = {}
    for (rel, c1, c2), fields in reg.many2many_relations.items():
        if rel is None: continue
        rels[(rel, c1, c2)] = sorted('%s.%s' % x for x in fields)
    nsib = sum(1 for v in rels.values() if len(v) > 1)
    inv = sum(1 for v in rels.values() if len(v) > 1)
    nopk = [r for (r, a, b) in rels if len(pk(r)) == 0]
    norev = [r for (r, a, b) in rels if [b, a] not in [x for x in [list(map(str, [0]))]] and False]
    out['global_m2m'] = dict(ternas=len(rels), con_varios_campos=nsib, sin_pk=sorted(nopk)[:10], n_sin_pk=len(nopk))
    return out
cell('A1', 'G1', 'H01', nop, a1, [], rb=False)

# ---------- Grupo 2 · colecciones, dominios y archivado ----------
def s_d1(env, F):
    p = P(env, F, 'P'); P(env, F, 'c1', parent_id=p.id); P(env, F, 'c2', parent_id=p.id, active=False)
def o_d1(env, F):
    p = env[PA].browse(F['P'])
    return dict(child_ids=NM(F, p.child_ids), child_ids_ctx=NM(F, p.with_context(active_test=False).child_ids),
                search_def=NM(F, env[PA].search([('parent_id', '=', F['P'])])), search_all=NM(F, env[PA].with_context(active_test=False).search([('parent_id', '=', F['P'])])))
cell('D1', 'G2', 'H02', s_d1, o_d1, [('part', ['P', 'c1', 'c2'])], rb=False)
def s_d2(env, F):
    a = K(env, F, 'a'); b = K(env, F, 'b', active=False); x = P(env, F, 'X', category_id=[(6, 0, [a.id, b.id])])
def o_d2(env, F):
    x = env[PA].browse(F['X'])
    return dict(coleccion=NM(F, x.category_id), coleccion_ctx=NM(F, x.with_context(active_test=False).category_id), desde_b=NM(F, env[CA].with_context(active_test=False).browse(F['b']).partner_ids))
cell('D2', 'G2', 'H02', s_d2, o_d2, [('part', ['X']), ('pair', ['X'])], rb=False)
def s_d3a(env, F):
    q = P(env, F, 'Q'); P(env, F, 'P'); P(env, F, 'c2', parent_id=q.id, active=False)
cell('D3a', 'G2', 'H03', s_d3a, lambda env, F: env[PA].browse(F['P']).write(dict(child_ids=[(4, F['c2'], 0)])), [('part', ['P', 'Q', 'c2'])])
def s_d3b(env, F):
    P(env, F, 'X'); K(env, F, 'b', active=False)
cell('D3b', 'G2', 'H03', s_d3b, lambda env, F: env[PA].browse(F['X']).write(dict(category_id=[(4, F['b'], 0)])), [('part', ['X']), ('pair', ['X'])],
     view=lambda env, F, R: dict(coleccion=NM(F, env[PA].browse(F['X']).category_id), coleccion_ctx=NM(F, env[PA].browse(F['X']).with_context(active_test=False).category_id)))
def s_d4(env, F):
    p = P(env, F, 'P'); P(env, F, 'c1', parent_id=p.id); P(env, F, 'c2', parent_id=p.id, active=False); P(env, F, 'c3')
cell('D4a', 'G2', 'H03', s_d4, lambda env, F: env[PA].browse(F['P']).write(dict(child_ids=[(5, 0, 0)])), [('part', ['P', 'c1', 'c2', 'c3'])])
cell('D4b', 'G2', 'H03', s_d4, lambda env, F: env[PA].browse(F['P']).write(dict(child_ids=[(6, 0, [F['c3']])])), [('part', ['P', 'c1', 'c2', 'c3'])])
def s_d4m(env, F):
    a = K(env, F, 'a'); b = K(env, F, 'b', active=False); K(env, F, 'n'); P(env, F, 'X', category_id=[(6, 0, [a.id, b.id])])
cell('D4c', 'G2', 'H03', s_d4m, lambda env, F: env[PA].browse(F['X']).write(dict(category_id=[(6, 0, [F['n']])])), [('part', ['X']), ('pair', ['X'])])
cell('D4d', 'G2', 'H03', s_d4m, lambda env, F: env[PA].browse(F['X']).with_context(active_test=False).write(dict(category_id=[(6, 0, [F['n']])])), [('part', ['X']), ('pair', ['X'])])

# ---------- Grupos 3 y 4 · comandos y composición (One2many) ----------
def s_c1(env, F):
    p = P(env, F, 'P'); P(env, F, 'ch1', parent_id=p.id); P(env, F, 'ch2', parent_id=p.id)
def ev_c1(E):
    return dict(unlink_solo_ch2=[e['ids'] for e in E if e['t'] == 'unlink' and e['m'] == PA] == [['ch2']],
                escritura_ch1=any(e['t'] == 'write' and e['m'] == PA and e['ids'] == ['ch1'] and e['claves'] == ['parent_id'] for e in E))
cell('C1', 'G3', 'H04', s_c1, lambda env, F: env[PA].browse(F['P']).write(dict(child_ids=[(3, F['ch1'], 0), (2, F['ch2'], 0)])), [('part', ['P', 'ch1', 'ch2'])], evchk=ev_c1)
def s_c2(env, F):
    o = mkorder(env, 'O', 3); F['O'] = o.id; setk(F, 'o', 'O')
    for i, l in enumerate(o.order_line): F['l%d' % (i + 1)] = l.id; setk(F, 'l', 'l%d' % (i + 1))
def ev_c2(E):
    return dict(ondelete_linea_l1_l2=sorted(sum([e['ids'] for e in E if e['t'] == 'ondelete' and e['m'] == LN], [])) == ['l1', 'l2'],
                modified_antes_borrado=any(e['t'] == 'modified' and e['m'] == LN and e['before'] for e in E))
cell('C2', 'G3', 'H04', s_c2, lambda env, F: env[SO].browse(F['O']).write(dict(order_line=[(3, F['l1'], 0), (2, F['l2'], 0)])), [('line', ['l1', 'l2', 'l3']), ('order', ['O'])], evchk=ev_c2)
def s_c3(env, F):
    q = P(env, F, 'Q'); P(env, F, 'P'); P(env, F, 'x', parent_id=q.id)
cell('C3a', 'G4', 'H05', s_c3, lambda env, F: env[PA].browse(F['P']).write(dict(child_ids=[(4, F['x'], 0), (3, F['x'], 0)])), [('part', ['P', 'Q', 'x'])])
cell('C3b', 'G4', 'H05', s_c3, lambda env, F: env[PA].browse(F['P']).write(dict(child_ids=[(3, F['x'], 0), (4, F['x'], 0)])), [('part', ['P', 'Q', 'x'])])
def s_c4(env, F):
    o = mkorder(env, 'O', 1); q = mkorder(env, 'Q', 1); F['O'] = o.id; F['Q'] = q.id; F['m1'] = q.order_line.id; F['l1'] = o.order_line.id; setk(F, 'o', 'O', 'Q'); setk(F, 'l', 'm1', 'l1')
cell('C4', 'G4', 'H05', s_c4, lambda env, F: env[SO].browse(F['O']).write(dict(order_line=[(4, F['m1'], 0), (3, F['m1'], 0)])), [('line', ['l1', 'm1']), ('nlines', ['O', 'Q'])])
def s_c5(env, F):
    p = P(env, F, 'P'); P(env, F, 'x', parent_id=p.id)
cell('C5', 'G4', 'H05', s_c5, lambda env, F: env[PA].browse(F['P']).write(dict(child_ids=[(2, F['x'], 0), (1, F['x'], dict(name='NEW'))])), [('part', ['P', 'x'])])
def s_c6(env, F):
    p = P(env, F, 'P'); P(env, F, 'e1', parent_id=p.id); P(env, F, 'e2', parent_id=p.id)
sp6 = [('part', ['P', 'e1', 'e2']), ('nchild', ['P'])]
cell('C6a', 'G4', 'H06', s_c6, lambda env, F: env[PA].browse(F['P']).write(dict(child_ids=[(0, 0, dict(name=F['tag'] + '|nv')), (5, 0, 0)])), sp6)
cell('C6b', 'G4', 'H06', s_c6, lambda env, F: env[PA].browse(F['P']).write(dict(child_ids=[(5, 0, 0), (0, 0, dict(name=F['tag'] + '|nv'))])), sp6)
def s_c6c(env, F):
    p = P(env, F, 'P'); P(env, F, 'e1', parent_id=p.id); P(env, F, 'y'); P(env, F, 'z')
cell('C6c', 'G4', 'H06', s_c6c, lambda env, F: env[PA].browse(F['P']).write(dict(child_ids=[(4, F['y'], 0), (6, 0, [F['z']])])), [('part', ['P', 'e1', 'y', 'z'])])
def s_c7a(env, F):
    q = P(env, F, 'Q'); P(env, F, 'P'); P(env, F, 'x', parent_id=q.id)
cell('C7a', 'G4', 'H07', s_c7a, lambda env, F: env[PA].browse(F['P']).write(dict(child_ids=[(1, F['x'], dict(name='NEW'))])), [('part', ['P', 'Q', 'x'])])
def s_c7b(env, F):
    P(env, F, 'X'); K(env, F, 'k')
cell('C7b', 'G4', 'H07', s_c7b, lambda env, F: env[PA].browse(F['X']).write(dict(category_id=[(1, F['k'], dict(name='NEW'))])), [('part', ['X']), ('cat', ['k']), ('pair', ['X'])])
def s_c8(env, F):
    for n in ('P1', 'P2', 'P3'): P(env, F, n)
    P(env, F, 'e1', parent_id=F['P1']); P(env, F, 'e2', parent_id=F['P2']); P(env, F, 'x'); P(env, F, 'y')
sp8 = [('part', ['P1', 'P2', 'P3', 'e1', 'e2', 'x', 'y']), ('nchild', ['P1', 'P2', 'P3'])]
def ps3(env, F): return env[PA].browse([F['P1'], F['P2'], F['P3']])
cell('C8a', 'G3', 'H08', s_c8, lambda env, F: ps3(env, F).write(dict(child_ids=[(0, 0, dict(name=F['tag'] + '|nv'))])), sp8)
cell('C8b', 'G3', 'H08', s_c8, lambda env, F: ps3(env, F).write(dict(child_ids=[(4, F['x'], 0)])), sp8)
cell('C8c', 'G3', 'H08', s_c8, lambda env, F: ps3(env, F).write(dict(child_ids=[(6, 0, [F['x'], F['y']])])), sp8)
# ---------- Many2many con varios orígenes ----------
def s_c9(env, F):
    for n in ('c', 'd', 'e'): K(env, F, n)
    for n in ('X1', 'X2', 'X3'): P(env, F, n, category_id=[(6, 0, [F['c'], F['d']])])
    P(env, F, 'W', category_id=[(6, 0, [F['c']])])
sp9 = [('part', ['X1', 'X2', 'X3', 'W']), ('cat', ['c', 'd', 'e']), ('pair', ['X1', 'X2', 'X3', 'W'])]
def xs(env, F): return env[PA].browse([F['X1'], F['X2'], F['X3']])
def s_c9a(env, F):
    for n in ('X1', 'X2', 'X3'): P(env, F, n)
sp9a = [('part', ['X1', 'X2', 'X3']), ('pair', ['X1', 'X2', 'X3'])]
cell('C9a', 'G3', 'H09', s_c9a, lambda env, F: xs(env, F).write(dict(category_id=[(0, 0, dict(name=F['tag'] + '|new'))])), sp9a)
cell('C9b', 'G3', 'H09', s_c9, lambda env, F: xs(env, F).write(dict(category_id=[(4, F['e'], 0)])), sp9)
cell('C9c', 'G3', 'H09', s_c9, lambda env, F: xs(env, F).write(dict(category_id=[(6, 0, [F['e']])])), sp9)
cell('C9d', 'G3', 'H09', s_c9, lambda env, F: xs(env, F).write(dict(category_id=[(3, F['c'], 0)])), sp9)
cell('C9e', 'G3', 'H09', s_c9, lambda env, F: xs(env, F).write(dict(category_id=[(5, 0, 0)])), sp9)
def ev_c9f(E): return dict(unlink_solo_categoria=[e['m'] for e in E if e['t'] == 'unlink'] == [CA], sin_unlink_contactos=not any(e['t'] == 'unlink' and e['m'] == PA for e in E))
cell('C9f', 'G3', 'H09', s_c9, lambda env, F: xs(env, F).write(dict(category_id=[(2, F['c'], 0)])), sp9, evchk=ev_c9f)
# ---------- create frente a write, comando desconocido ----------
def s_c10(env, F): P(env, F, 'x')
def o_c10(env, F):
    r = env[PA].create(dict(name=F['tag'] + '|nc', child_ids=[(6, 0, [F['x']]), (0, 0, dict(name=F['tag'] + '|ncc'))]))
    F['N'] = r.id
cell('C10', 'G4', 'H06', s_c10, o_c10, [('part', ['x']), ('cnt', ['nc', 'ncc'])])
def s_c11(env, F):
    p = P(env, F, 'P'); P(env, F, 'e1', parent_id=p.id)
cell('C11', 'G4', 'H10', s_c11, lambda env, F: env[PA].browse(F['P']).write(dict(child_ids=[(9, 0, 0)])), [('part', ['P', 'e1']), ('nchild', ['P'])])

# ---------- Grupo 5 · identidad compartida (hermanos/inversos) ----------
def s_i(env, F): P(env, F, 'X'); K(env, F, 'k')
def o_i1(env, F):
    k = env[CA].browse(F['k']); x = env[PA].browse(F['X']); k.partner_ids
    x.write(dict(category_id=[(4, F['k'], 0)]))
    return dict(inverso_en_cache=NM(F, k.partner_ids))
cell('I1', 'G5', 'H11', s_i, o_i1, [('part', ['X']), ('pair', ['X'])], view=lambda env, F, R: dict(inverso_frio=NM(F, env[CA].browse(F['k']).partner_ids)))
def o_i2(env, F):
    k = env[CA].browse(F['k']); x = env[PA].browse(F['X']); x.category_id
    k.write(dict(partner_ids=[(4, F['X'], 0)]))
    return dict(directo_en_cache=NM(F, x.category_id))
cell('I2', 'G5', 'H11', s_i, o_i2, [('part', ['X']), ('pair', ['X'])], view=lambda env, F, R: dict(directo_frio=NM(F, env[PA].browse(F['X']).category_id)))

# ---------- Grupo 6 · eliminación y cascadas ----------
def s_e1(env, F):
    o = mkorder(env, 'O', 2); F['O'] = o.id; F['l1'], F['l2'] = o.order_line.ids; setk(F, 'o', 'O'); setk(F, 'l', 'l1', 'l2')
def o_e1(env, F):
    env[SO].browse(F['O']).unlink(); return dict(lineas_existentes=NM(F, env[LN].browse([F['l1'], F['l2']]).exists()))
def ev_e1(E):
    dele = [e['q'] for e in E if e['t'] == 'sql' and e['q'].lstrip("SQL('\"").upper().startswith('DELETE')]
    return dict(unlink_solo_pedido=sorted({e['m'] for e in E if e['t'] == 'unlink'}) == [SO],
                ondelete_solo_pedido=sorted({e['m'] for e in E if e['t'] == 'ondelete'}) == [SO],
                sin_delete_sql_lineas=not any('sale_order_line' in q for q in dele),
                sin_modified_previo_lineas=not any(e['t'] == 'modified' and e['m'] == LN and e['before'] for e in E))
cell('E1', 'G6', 'H12', s_e1, o_e1, [('order', ['O']), ('line', ['l1', 'l2'])], evchk=ev_e1)
def ev_e1b(E):
    return dict(ondelete_lineas=sorted(sum([e['ids'] for e in E if e['t'] == 'ondelete' and e['m'] == LN], [])) == ['l1', 'l2'],
                unlink_lineas=sorted({e['m'] for e in E if e['t'] == 'unlink'}) == [LN])
cell('E1b', 'G6', 'H12', s_e1, lambda env, F: env[LN].browse([F['l1'], F['l2']]).unlink(), [('order', ['O']), ('line', ['l1', 'l2'])], evchk=ev_e1b)
def s_e2(env, F):
    p = P(env, F, 'P'); P(env, F, 'c1', parent_id=p.id); P(env, F, 'c2', parent_id=p.id)
def ev_e2(E):
    return dict(unlink_solo_P=[e['ids'] for e in E if e['t'] == 'unlink' and e['m'] == PA] == [['P']],
                sin_escritura_hijos=not any(e['t'] == 'write' and e['m'] == PA for e in E),
                ondelete_solo_P=[e['ids'] for e in E if e['t'] == 'ondelete' and e['m'] == PA] == [['P']] * len([1 for e in E if e['t'] == 'ondelete' and e['m'] == PA]))
cell('E2', 'G6', 'H13', s_e2, lambda env, F: env[PA].browse(F['P']).unlink(), [('part', ['P', 'c1', 'c2'])], evchk=ev_e2)
def s_e3(env, F):
    c = K(env, F, 'c'); d = K(env, F, 'd'); P(env, F, 'X1', category_id=[(6, 0, [c.id, d.id])]); P(env, F, 'X2', category_id=[(6, 0, [c.id])])
def ev_e3(E): return dict(solo_categoria=sorted({e['m'] for e in E if e['t'] == 'unlink'}) == [CA], sin_escritura_contactos=not any(e['t'] == 'write' and e['m'] == PA for e in E))
sp3 = [('part', ['X1', 'X2']), ('cat', ['c', 'd']), ('pair', ['X1', 'X2'])]
cell('E3', 'G6', 'H12', s_e3, lambda env, F: env[CA].browse(F['c']).unlink(), sp3, evchk=ev_e3)
cell('E3b', 'G6', 'H12', s_e3, lambda env, F: env[PA].browse(F['X1']).unlink(), sp3)
def s_e4(env, F):
    pr = env['product.product'].create(dict(name=F['tag'] + '|prod', type='service', list_price=10, standard_price=0, taxes_id=[(5, 0, 0)])); F['pr'] = pr.id; setk(F, 'pr', 'pr')
    o = env[SO].create(dict(partner_id=UNI['cust'], company_id=UNI['c1'], order_line=[(0, 0, dict(product_id=pr.id, product_uom_qty=1, price_unit=10, tax_ids=[(6, 0, [])]))]))
    F['O'] = o.id; F['l1'] = o.order_line.id; setk(F, 'o', 'O'); setk(F, 'l', 'l1')
cell('E4', 'G6', 'H14', s_e4, lambda env, F: env['product.product'].browse(F['pr']).unlink(), [('prod', ['pr']), ('line', ['l1']), ('lprod', ['l1'])])
def s_e5(env, F):
    pc = K(env, F, 'pc'); cc = K(env, F, 'cc', parent_id=pc.id); gg = K(env, F, 'gg', parent_id=cc.id); P(env, F, 'X', category_id=[(6, 0, [gg.id])])
cell('E5', 'G6', 'H12', s_e5, lambda env, F: env[CA].browse(F['pc']).unlink(), [('cat', ['pc', 'cc', 'gg']), ('part', ['X']), ('pair', ['X'])])

# ---------- Grupo 7 · propagación y recálculo ----------
def s_p1(env, F):
    o = mkorder(env, 'O', 3); F['O'] = o.id; F['l1'], F['l2'], F['l3'] = o.order_line.ids; setk(F, 'o', 'O'); setk(F, 'l', 'l1', 'l2', 'l3')
def ev_p1(E):
    idx = lambda f: next((i for i, e in enumerate(E) if f(e)), None)
    a = idx(lambda e: e['t'] == 'ondelete' and e['m'] == LN)
    b = idx(lambda e: e['t'] == 'modified' and e['m'] == LN and e['before'])
    c = idx(lambda e: e['t'] == 'sql' and 'sale_order_line' in e['q'] and e['q'].lstrip("SQL('\"").upper().startswith('DELETE'))
    d = idx(lambda e: e['t'] == 'invalidate_all')
    return dict(ondelete_antes_modified=None not in (a, b) and a < b, modified_antes_delete=None not in (b, c) and b < c, delete_antes_invalidate=None not in (c, d) and c < d)
cell('P1', 'G7', 'H15', s_p1, lambda env, F: env[LN].browse(F['l1']).unlink(), [('order', ['O']), ('line', ['l1', 'l2', 'l3'])], evchk=ev_p1)
def s_p2(env, F):
    p = mkorder(env, 'P', 1); q = mkorder(env, 'Q', 2); F['P'] = p.id; F['Q'] = q.id; F['m1'] = q.order_line[0].id; F['m2'] = q.order_line[1].id; F['l1'] = p.order_line.id; setk(F, 'o', 'P', 'Q'); setk(F, 'l', 'm1', 'm2', 'l1')
cell('P2', 'G7', 'H15', s_p2, lambda env, F: env[SO].browse(F['P']).write(dict(order_line=[(4, F['m1'], 0)])), [('order', ['P', 'Q']), ('line', ['l1', 'm1', 'm2'])])
def s_p3(env, F):
    pc = P(env, F, 'Pc', is_company=True); P(env, F, 'c', parent_id=pc.id)
cell('P3', 'G7', 'H16', s_p3, lambda env, F: env[PA].browse(F['Pc']).unlink(), [('part', ['Pc', 'c']), ('comm', ['c']), ('rawparent', ['c'])],
     view=lambda env, F, R: dict(comercial_orm=NM(F, env[PA].browse(F['c']).commercial_partner_id)))

# ---------- Grupo 8 · validación Python, compañía y efectos parciales ----------
def s_co(env, F): a = P(env, F, 'A'); P(env, F, 'B', parent_id=a.id)
def ev_co1(E):
    v = [e for e in E if e['t'] == 'validate' and e['m'] == PA and 'parent_id' in e['campos']]
    return dict(se_valida_parent_id=bool(v), bd_aun_sin_cambio=bool(v) and all(r[1] is None for e in v for r in (e['bd_en_validacion'] or []) if r[0] == 'A'))
cell('Co1', 'G8', 'H17a', s_co, lambda env, F: env[PA].browse(F['A']).write(dict(parent_id=F['B'])), [('part', ['A', 'B'])], evchk=ev_co1)
def o_co2(env, F):
    env[PA].browse(F['A']).write(dict(name=F['tag'] + '|ren')); env.flush_all()
    env.cr.execute('UPDATE res_partner SET parent_id=%s WHERE id=%s', (F['B'], F['A']))
cell('Co2', 'G8', 'H17b', s_co, o_co2, [('part', ['A', 'B'])])
def ev_co3(E):
    v = [e for e in E if e['t'] == 'validate' and e['m'] == PA]
    return dict(se_valida=bool(v), sin_parent_id=not any('parent_id' in e['campos'] for e in v))
cell('Co3', 'G8', 'H17b', s_co, lambda env, F: env[PA].browse(F['A']).write(dict(color=7)), [('part', ['A', 'B']), ('pcolor', ['A'])], evchk=ev_co3)
def s_g(env, F):
    o = mkorder(env, 'O', 2); F['O'] = o.id; F['l1'], F['l2'] = o.order_line.ids; F['serv'] = UNI['serv']; F['p2'] = UNI['p_c2']; setk(F, 'o', 'O'); setk(F, 'l', 'l1', 'l2'); setk(F, 'pr', 'serv', 'p2')
def ev_g1(E): return dict(check_company_lineas=any(e['t'] == 'check_company' and e['m'] == LN and 'product_id' in (e['campos'] or []) for e in E))
cell('G1', 'G8', 'H18', s_g, lambda env, F: env[LN].browse(F['l1']).write(dict(product_id=F['p2'])), [('lprod', ['l1', 'l2']), ('lseq', ['l1', 'l2'])], evchk=ev_g1)
def o_g2(env, F):
    try: env[SO].browse(F['O']).write(dict(order_line=[(1, F['l2'], dict(sequence=99)), (1, F['l1'], dict(product_id=F['p2']))]))
    except Exception as e: return dict(error=type(e).__name__)
cell('G2', 'G8', 'H18', s_g, o_g2, [('lprod', ['l1', 'l2']), ('lseq', ['l1', 'l2'])])

# ---------- bucle principal ----------
order = []
for rep in (1, 2, 3):
    for cl in CELLS:
        for obs in ('min', 'det'):
            order.append((cl, rep, obs, 'commit'))
            if rep == 1 and cl['rb']: order.append((cl, rep, obs, 'rollback'))
emit(dict(version=release.version, piloto=PILOT, celdas=[c['id'] for c in CELLS], orden=['%s|%d|%s|%s' % (c['id'], r, o, t) for c, r, o, t in order]))
for cl, rep, obs, tx in order:
    r = run_cell(cl, rep, obs, tx); r['clave'] = '%s|%d|%s|%s' % (cl['id'], rep, obs, tx); emit(r)
