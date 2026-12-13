"""INV-01.01.07.01. Análisis fuera de línea de Extraccion_1.json (y comparación con Extraccion_2.json). Uso: python analizar.py Extraccion_1.json Extraccion_2.json
Escribe Resultados.json y Topologia.md. Determinista."""
import json, sys, collections, pathlib
A, B = sys.argv[1:3]
X = json.loads(pathlib.Path(A).read_text(encoding='utf8')); Y = json.loads(pathlib.Path(B).read_text(encoding='utf8'))
M = {m['name']: m for m in X['models']}; F = X['fields']
conc = {n for n, m in M.items() if m['auto'] and not m['abstract']}
T2M = collections.defaultdict(list)
for n in conc: T2M[M[n]['table']].append(n)
DT = {'r': 'restrict', 'a': 'no action', 'c': 'cascade', 'n': 'set null', 'd': 'set default'}
def scc(nodes, adj):
    idx = {}; low = {}; st = []; on = set(); res = []; c = [0]
    for s in nodes:
        if s in idx: continue
        work = [(s, iter(adj.get(s, ())))]; idx[s] = low[s] = c[0]; c[0] += 1; st.append(s); on.add(s)
        while work:
            v, it = work[-1]
            for w in it:
                if w not in idx: idx[w] = low[w] = c[0]; c[0] += 1; st.append(w); on.add(w); work.append((w, iter(adj.get(w, ())))); break
                elif w in on: low[v] = min(low[v], idx[w])
            else:
                work.pop()
                if work: low[work[-1][0]] = min(low[work[-1][0]], low[v])
                if low[v] == idx[v]:
                    comp = []
                    while True:
                        w = st.pop(); on.discard(w); comp.append(w)
                        if w == v: break
                    res.append(comp)
    return res
def wcc(nodes, adj):
    und = collections.defaultdict(set)
    for a, bs in adj.items():
        for b in bs: und[a].add(b); und[b].add(a)
    seen = set(); comps = []
    for s in sorted(nodes):
        if s in seen: continue
        q = [s]; seen.add(s); comp = []
        while q:
            v = q.pop(); comp.append(v)
            for w in und[v]:
                if w not in seen: seen.add(w); q.append(w)
        comps.append(comp)
    return comps
R = {}; chk = {}
# ---- T1: grafo de modelos (modelos concretos; campos relacionales del registro, sin los heredados por delegación)
rel = [f for f in F if f['type'] in ('many2one', 'one2many', 'many2many') and f['model'] in conc and f['comodel'] in conc and not f['inherited']]
adj = collections.defaultdict(set); mech = collections.Counter(); pairs = collections.Counter()
for f in rel:
    adj[f['model']].add(f['comodel']); mech[(f['type'], 'almacenado' if f['store'] else 'no almacenado')] += 1; pairs[(f['model'], f['comodel'])] += 1
indeg = collections.Counter(); outdeg = collections.Counter()
for a, bs in adj.items():
    for b in bs:
        if a != b: outdeg[a] += 1; indeg[b] += 1
comps = wcc(conc, adj); sccs = [c for c in scc(sorted(conc), adj)]
R['T1'] = dict(modelos_concretos=len(conc), transitorios=sum(1 for n in conc if M[n]['transient']), campos_relacionales=len(rel), pares_distintos=len(pairs),
    autoaristas=sum(1 for (a, b) in pairs if a == b), por_mecanismo={'%s/%s' % k: v for k, v in sorted(mech.items())},
    componentes_debiles=len(comps), mayor_componente=max(map(len, comps)), aislados=sum(1 for c in comps if len(c) == 1),
    scc_total=len(sccs), scc_mayor=max(map(len, sccs)), scc_no_triviales=sum(1 for c in sccs if len(c) > 1),
    top_entrada=indeg.most_common(10), top_salida=outdeg.most_common(10))
# ---- cascada física (PostgreSQL) y registrada
fk_by = {(t, c): (rt, d) for t, c, rt, d in X['fks']}
casc_pg = set(); restr_pg = collections.Counter(); setn = 0
for (t, c), (rt, d) in fk_by.items():
    if t in T2M and rt in T2M:
        o, de = T2M[t][0], T2M[rt][0]
        if d == 'c': casc_pg.add((de, o, c))
        elif d == 'r': restr_pg[de] += 1
        elif d == 'n': setn += 1
casc_reg = set()
for f in F:
    if f['type'] == 'many2one' and f['store'] and not f['company_dependent'] and not f['inherited'] and f['model'] in conc and f['comodel'] in conc:
        if (M[f['model']]['table'], f['name']) in fk_by and f['ondelete'] == 'cascade': casc_reg.add((f['comodel'], f['model'], f['name']))
cadj = collections.defaultdict(set)
for de, o, c in casc_pg: cadj[de].add(o)
def clos(r):
    seen = {r}; q = [r]
    while q:
        v = q.pop()
        for w in cadj.get(v, ()):
            if w not in seen: seen.add(w); q.append(w)
    return len(seen) - 1
cs = [c for c in scc(sorted(conc), cadj) if len(c) > 1]
R['cascada'] = dict(aristas_pg=len(casc_pg), aristas_registro=len(casc_reg), restrict_pg=sum(restr_pg.values()), set_null_pg=setn, scc_no_triviales=len(cs),
    scc_tamanos=sorted(map(len, cs), reverse=True)[:10], cierre={r: clos(r) for r in ('res.company', 'res.partner', 'res.users', 'product.template', 'product.product', 'ir.model', 'res.currency') if r in conc},
    mayores_cierres=sorted(((clos(n), n) for n in conc), reverse=True)[:8], mas_restrict=restr_pg.most_common(5))
# ---- T2: tres fuentes
irf = {(r[0], r[1]): r for r in X['ir_model_fields']}
regf = {(f['model'], f['name']): f for f in F if not f['inherited']}
div = collections.Counter(); ej = collections.defaultdict(list)
for k, f in regf.items():
    r = irf.get(k)
    if not r: continue
    _, _, tt, relm, rt, c1, c2, od, st, mods, state, req = r
    def d(tag, a, b):
        if a != b: div[tag] += 1; ej[tag].append([k[0], k[1], a, b])
    d('tipo', tt, f['type'])
    if f['type'] in ('many2one', 'one2many', 'many2many'): d('relacion', relm, f['comodel'])
    if f['type'] == 'many2one' and f['store'] and not f['company_dependent']: d('ondelete', od, f['ondelete'])
    if f['type'] == 'many2many' and f['store']: d('tabla', rt, f['relation']); d('col1', c1, f['column1']); d('col2', c2, f['column2'])
    d('store', bool(st), f['store'])
solo_reg = sorted(k for k in regf if k not in irf); solo_irf = sorted(k for k in irf if k not in regf)
R['T2'] = dict(registro=len(regf), persistidos=len(irf), comunes=len(regf) - len(solo_reg), solo_registro=len(solo_reg), solo_persistido=len(solo_irf),
    divergencias=dict(div), ejemplos={k: v[:5] for k, v in ej.items()}, ejemplos_solo_registro=solo_reg[:8], ejemplos_solo_persistido=solo_irf[:8])
m2o = [f for f in F if f['type'] == 'many2one' and f['store'] and not f['company_dependent'] and not f['inherited'] and f['model'] in conc]
sin_fk = sorted((f['model'], f['name']) for f in m2o if (M[f['model']]['table'], f['name']) not in fk_by)
m2m = {(f['relation'], f['column1'], f['column2']) for f in F if f['type'] == 'many2many' and f['store'] and f['relation']}
m2m_sin_tabla = sorted(r for r, a, b in m2m if r not in set(X['tables']))
m2m_sin_fk = sorted(r for r, a, b in m2m if (r, a) not in fk_by or (r, b) not in fk_by)
cols = {(M[f['model']]['table'], f['name']) for f in m2o}
extra = collections.Counter(); extra_ej = []
rel_tabs = {r for r, a, b in m2m}
for (t, c), (rt, d) in fk_by.items():
    if (t, c) in cols: continue
    cat = 'tabla_relacional' if t in rel_tabs else ('campo_company_dependent_o_heredado_o_no_registrado')
    extra[cat] += 1
    if cat != 'tabla_relacional' and len(extra_ej) < 10: extra_ej.append([t, c, rt])
R['T2']['PG'] = dict(m2o_registro=len(m2o), sin_fk=sin_fk, ternas_m2m=len(m2m), m2m_sin_tabla=m2m_sin_tabla, m2m_sin_fk=m2m_sin_fk, fk_no_explicadas=dict(extra), ejemplos_fk_no_explicadas=extra_ej)
# ---- T3: módulos
deps = collections.defaultdict(set)
for m, d in X['deps']: deps[m].add(d)
memo = {}
def anc(m):
    if m in memo: return memo[m]
    memo[m] = set(); s = set()
    for d in deps.get(m, ()): s |= {d} | anc(d)
    memo[m] = s; return s
own = collections.defaultdict(set)
for m, mod in X['ir_model_owner']: own[m].add(mod)
for n in M:
    if not own[n] and M[n]['module']: own[n].add(M[n]['module'])
ok = bad = sinmod = cross = 0; malos = []
for f in rel + [f for f in F if f['type'] == 'one2many' and False]:
    if not f['modules'] or not own.get(f['comodel']): sinmod += 1; continue
    dm = f['modules'][0]
    if own[f['comodel']] & ({dm} | anc(dm)): ok += 1
    else: bad += 1; malos.append([f['model'], f['name'], dm, sorted(own[f['comodel']])])
    if dm not in own[f['comodel']]: cross += 1
mods_inst = [m for m, s in X['modules'] if s == 'installed']
R['T3'] = dict(modulos=len(X['modules']), instalados=len(mods_inst), dependencias_directas=len(X['deps']), campos_evaluados=ok + bad, consistentes=ok, inconsistentes=bad, sin_atribucion=sinmod,
    campos_con_modulo_distinto_del_destino=cross, ejemplos_inconsistentes=malos[:10], modelos_con_varios_propietarios=sum(1 for n in M if len(own[n]) > 1))
# ---- T4: delegación
reg_inh = {(n, p, f) for n, m in M.items() for p, f in m['inherits'].items()}
per_inh = {(a, b, c) for a, b, c in X['ir_model_inherit'] if a in M and b in M} 
per_inh_pairs = {(a, b) for a, b, c in X['ir_model_inherit']}
reg_pairs = {(n, p) for n, p, f in reg_inh}
deleg = {(f['model'], f['name']) for f in F if f['delegate']}
inh_fields = {(n, f) for n, p, f in reg_inh}
fi = {(f['model'], f['name']): f for f in F}
R['T4'] = dict(modelos_con_inherits=len({n for n, p, f in reg_inh}), pares_registro=len(reg_pairs), pares_persistidos=len(per_inh_pairs), pares_solo_registro=sorted(reg_pairs - per_inh_pairs)[:10],
    pares_solo_persistidos=sorted(per_inh_pairs - reg_pairs)[:10], campos_delegate=len(deleg), delegate_no_en_inherits=sorted(deleg - inh_fields)[:10], inherits_sin_delegate=sorted(inh_fields - deleg)[:10],
    campos_inherits_ondelete=dict(collections.Counter(fi[(n, f)]['ondelete'] for n, p, f in reg_inh if (n, f) in fi)), campos_inherits_required=dict(collections.Counter(fi[(n, f)]['required'] for n, p, f in reg_inh if (n, f) in fi)),
    campos_heredados_relacionales=sum(1 for f in F if f['inherited']))
# ---- T5: aristas sin FK y pseudorrelacionales
refs = [f for f in F if f['type'] in ('reference', 'many2one_reference')]
R['T5'] = dict(reference=sum(f['type'] == 'reference' for f in refs), many2one_reference=sum(f['type'] == 'many2one_reference' for f in refs), almacenados=sum(f['store'] for f in refs),
    many2one_reference_con_model_field=sorted({f['model_field'] for f in refs if f['type'] == 'many2one_reference'})[:10], m2o_sin_fk=sin_fk, m2o_company_dependent=sum(1 for f in F if f['type'] == 'many2one' and f['company_dependent']),
    no_almacenados=dict(collections.Counter('%s/%s' % (f['type'], 'related' if f['related'] else 'calculado' if f['compute'] else 'otro') for f in F if not f['store'] and f['type'] in ('many2one', 'one2many', 'many2many'))))
# ---- comprobaciones congeladas
chk['P1'] = len(m2o) == 2294
chk['P2'] = sum(div.values()) == 0
chk['P3'] = not solo_reg and not solo_irf
chk['P4'] = sin_fk == sorted((m, 'action_id') for m in ('account.report.line', 'account.return.check.template', 'ir.actions.todo', 'ir.embedded.actions', 'ir.filters', 'res.users', 'studio.approval.entry', 'studio.approval.rule')) and not m2m_sin_tabla and not m2m_sin_fk
chk['P5'] = {(a, b, c) for a, b, c in casc_pg} == casc_reg
chk['P6'] = (ok + bad) > 0 and ok / (ok + bad) >= 0.99
chk['P7'] = reg_pairs == per_inh_pairs
chk['P8'] = deleg == inh_fields
chk['P9'] = json.dumps(X, sort_keys=True) == json.dumps(Y, sort_keys=True)
R['comprobaciones'] = {k: ('respaldada' if v else 'refutada') for k, v in chk.items()}
pathlib.Path('Resultados.json').write_text(json.dumps(R, ensure_ascii=False, indent=1, sort_keys=True, default=str), encoding='utf8')
with open('Topologia.md', 'w', encoding='utf8') as o:
    o.write('# Topología observada (generado por analizar.py)\n\n```json\n' + json.dumps(R, ensure_ascii=False, indent=1, sort_keys=True, default=str) + '\n```\n')
print(R['comprobaciones'])
