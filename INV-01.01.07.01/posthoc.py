"""POST HOC (no congelado): explica las cuatro predicciones refutadas de analizar.py. Uso: python posthoc.py Extraccion_1.json. Escribe Posthoc.json."""
import json, sys, collections, pathlib
X = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding='utf8')); F = X['fields']; M = {m['name']: m for m in X['models']}; R = {}
irf = {(r[0], r[1]) for r in X['ir_model_fields']}; reg_ni = {(f['model'], f['name']) for f in F if not f['inherited']}; inh = {(f['model'], f['name']) for f in F if f['inherited']}
R['P3'] = dict(solo_persistido=len(irf - reg_ni), de_ellos_heredados_por_delegacion=len((irf - reg_ni) & inh), resto=sorted(irf - reg_ni - inh)[:5])
sp = [f for f in F if f['relation'] == 'ir_attachment_spreadsheet_mixin_rel']
R['P4'] = dict(campos=[[f['model'], f['name'], f['store']] for f in sp], modelo_abstracto=[M[f['model']]['abstract'] for f in sp], tabla_existe='ir_attachment_spreadsheet_mixin_rel' in X['tables'])
conc = {n for n, m in M.items() if m['auto'] and not m['abstract']}; T = collections.defaultdict(list)
for n in conc: T[M[n]['table']].append(n)
R['P5'] = dict(tablas_compartidas_por_varios_modelos={t: v for t, v in T.items() if len(v) > 1})
w = {(a, b) for a, b, c in X['ir_model_inherit'] if c}; r = {(n, p) for n, m in M.items() for p in m['inherits']}
R['P7'] = dict(filas_sin_campo_padre=sum(1 for x in X['ir_model_inherit'] if x[2] is None), filas_con_campo_padre=len(w), coinciden_con_inherits_del_registro=w == r)
pathlib.Path('Posthoc.json').write_text(json.dumps(R, ensure_ascii=False, indent=1, sort_keys=True), encoding='utf8'); print(R)
