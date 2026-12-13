"""POST HOC (no congelado): cálculos adicionales de la revisión de cierre de la fase 07. Uso: python analisis_adicional.py Extraccion_1.json. Escribe Adicional.json."""
import json, sys, collections, pathlib
X = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding='utf8')); F = X['fields']; M = {m['name']: m for m in X['models']}; R = {}
conc = {n for n, m in M.items() if m['auto'] and not m['abstract']}
R['distribucion_registro'] = dict(total=len(M), ordinarios_auto=sum(1 for m in M.values() if m['auto'] and not m['abstract'] and not m['transient']), transitorios=sum(1 for m in M.values() if m['transient']),
    abstractos=sum(1 for m in M.values() if m['abstract']), no_abstractos_auto_false=sum(1 for m in M.values() if not m['abstract'] and not m['auto']))
adj = collections.defaultdict(set)
for f in F:
    if f['type'] in ('many2one', 'one2many', 'many2many') and f['model'] in conc and f['comodel'] in conc and not f['inherited'] and f['model'] != f['comodel']: adj[f['model']].add(f['comodel'])
n = len(conc); e = sum(len(v) for v in adj.values()); R['densidad_sin_autoaristas'] = dict(nodos=n, pares_dirigidos=e, densidad_porcentaje=round(100 * e / (n * (n - 1)), 3))
und = collections.defaultdict(set)
for a, bs in adj.items():
    for b in bs: und[a].add(b); und[b].add(a)
seen = set(); sizes = []
for s in sorted(conc):
    if s in seen: continue
    q = [s]; seen.add(s); k = 0
    while q:
        v = q.pop(); k += 1
        for w in und[v]:
            if w not in seen: seen.add(w); q.append(w)
    sizes.append(k)
R['componentes_debiles'] = sorted(sizes, reverse=True)
irf = {(r[0], r[1]) for r in X['ir_model_fields']}; reg = {(f['model'], f['name']) for f in F}
R['identidades_campos_relacionales'] = dict(registro_con_delegados=len(reg), persistidos=len(irf), solo_registro=len(reg - irf), solo_persistido=len(irf - reg))
tab = {n: M[n]['table'] for n in conc}; fkset = {(t, c, rt) for t, c, rt, d in X['fks'] if d == 'c'}; tabs = set(tab.values())
casc_pg = {(t, c, rt) for t, c, rt in fkset if t in tabs and rt in tabs}
casc_reg = {(tab[f['model']], f['name'], tab[f['comodel']]) for f in F if f['type'] == 'many2one' and f['store'] and not f['company_dependent'] and not f['inherited'] and f['model'] in conc and f['comodel'] in conc
            and f['ondelete'] == 'cascade' and any((tab[f['model']], f['name'], rt) in fkset for rt in [tab[f['comodel']]])}
R['cascadas_identidad_fisica'] = dict(registro=len(casc_reg), postgresql=len(casc_pg), iguales=casc_reg == casc_pg, solo_registro=sorted(casc_reg - casc_pg), solo_postgresql=sorted(casc_pg - casc_reg))
inst = {m for m, s in X['modules'] if s == 'installed'}
R['dependencias'] = dict(catalogo_completo=len(X['deps']), entre_instalados=sum(1 for a, b in X['deps'] if a in inst and b in inst), modulos_catalogo=len(X['modules']), instalados=len(inst))
pathlib.Path('Adicional.json').write_text(json.dumps(R, ensure_ascii=False, indent=1, sort_keys=True), encoding='utf8'); print(json.dumps(R, ensure_ascii=False))
