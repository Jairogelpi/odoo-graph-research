"""Análisis de INV-01.01.06.07.07 (criterios fijados en el Protocolo §6). Uso: python analisis.py [carpeta] (por defecto '.')."""
import json, sys, csv, pathlib, collections
from predicciones import PRED, HIP
D = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else '.')
obs = [json.loads(l) for l in (D / 'Observaciones.jsonl').read_text(encoding='utf8').splitlines() if l.strip()]
prep = json.loads((D / 'Preparacion.json').read_text(encoding='utf8'))
assert [o['clave'] for o in obs] == prep['orden']
def sub(got, exp): return all(got.get(k) == v for k, v in exp.items()) if isinstance(got, dict) else False
def check(r):
    p = PRED[r['celda']]; f = {}
    e = r['err']['tipo'] if r['err'] else None
    f['err'] = e == p['err']
    f['testigos'] = r['testigos']['antes'] == r['testigos']['despues']
    if r['tx'] == 'rollback' or p.get('igual_antes') or p['err'] is not None:
        f['igual_antes'] = r['despues'] == r['antes']
    elif r['err'] is None and 'despues' in p:
        f['despues'] = all(r['despues'].get(k) == v for k, v in p['despues'].items())
    if r['tx'] == 'commit' and r['err'] is None:
        if r['celda'] == 'A1':
            g, e = r['ret'], p['ret']
            f['campos'] = g['campos'] == e['campos']
            f['global'] = g['global_m2o']['divergentes'] == e['global_m2o']['divergentes']
            f['m2m_rel'] = all({k: v for k, v in g['m2m'][n].items() if k not in ('pk', 'indices')} == e['m2m'][n] for n in e['m2m'])
            f['m2m_pk'] = all(g['m2m'][n]['pk'] == [[g['m2m'][n]['column1'], g['m2m'][n]['column2']]] or g['m2m'][n]['pk'] == [[g['m2m'][n]['column2'], g['m2m'][n]['column1']]]
                              for n in e['m2m']) and all(g['m2m'][n]['indices'] == [list(reversed(g['m2m'][n]['pk'][0]))] for n in e['m2m'])
        elif 'ret' in p: f['ret'] = sub(r.get('ret') or {}, p['ret'])
        if 'vista' in p: f['vista'] = sub(r.get('vista_orm_fria') or {}, p['vista'])
        if 'pend' in p: f['pend'] = all(x in (r.get('pend') or []) for x in p['pend'])
        f['T1_aislamiento'] = r['otra_conexion_antes_commit'] == r['antes']
        f['T3_flush_visible'] = r['misma_conexion'] == r['despues']
    if r['tx'] == 'rollback' and r['err'] is None: f['T1_aislamiento'] = r['otra_conexion_antes_commit'] == r['antes']
    if p.get('ev') and r['obs'] == 'det' and r['tx'] == 'commit': f['ev'] = bool(r.get('evchk')) and all(r['evchk'].values())
    return f
rows, bycell = [], collections.defaultdict(list)
for r in obs:
    f = check(r); ok = all(f.values()); rows.append((r['clave'], ok, ';'.join(k for k, v in f.items() if not v))); bycell[r['celda']].append((r, f, ok))
# min frente a det
mind = {}
for c, lst in bycell.items():
    ok = True
    for rep in (1, 2, 3):
        for tx in ('commit', 'rollback'):
            a = [r for r, f, o in lst if r['rep'] == rep and r['tx'] == tx and r['obs'] == 'min']; b = [r for r, f, o in lst if r['rep'] == rep and r['tx'] == tx and r['obs'] == 'det']
            if a and b and (a[0]['despues'], a[0]['err'], a[0].get('ret')) != (b[0]['despues'], b[0]['err'], b[0].get('ret')): ok = False
    mind[c] = ok
with (D / 'Resultados.csv').open('w', newline='', encoding='utf8') as fh:
    w = csv.writer(fh); w.writerow(['clave', 'cumple', 'fallos']); w.writerows(rows)
GEN = ('T1_aislamiento', 'T3_flush_visible')
def estado(item):
    c, _, k = item.partition(':'); lst = bycell[c]; keys = {kk for r, f, o in lst for kk in f if kk not in GEN and (not k or kk == k)}
    res = {}
    for kk in keys:
        v = [f[kk] for r, f, o in lst if kk in f]
        res[kk] = 'cumple' if all(v) else 'falla' if not any(v) else 'inconsistente'
    return 'falla' if 'falla' in res.values() else 'inconsistente' if 'inconsistente' in res.values() else 'cumple', res
cell_status = {c: estado(c)[0] for c in bycell}
hip = {}
for h, items in HIP.items():
    st = {i: estado(i) for i in items}
    cells = {i.partition(':')[0] for i in items}
    hip[h] = dict(celdas=items, estado={i: v[0] for i, v in st.items()}, detalle={i: v[1] for i, v in st.items()}, min_igual_det={c: mind[c] for c in cells},
                  clasificacion='refutada' if any(v[0] == 'falla' for v in st.values()) else 'respaldada' if all(v[0] == 'cumple' for v in st.values()) and all(mind[c] for c in cells) else 'inconclusa')
gen = dict(H19_transaccion=all(f.get(k, True) for lst in bycell.values() for r, f, o in lst for k in ('T1_aislamiento', 'T3_flush_visible')) and all(f.get('igual_antes', True) for lst in bycell.values() for r, f, o in lst if r['tx'] == 'rollback'),
           H20_min_igual_det=all(mind.values()))
(D / 'Hipotesis.json').write_text(json.dumps(dict(hipotesis=hip, generales=gen, celdas=cell_status), indent=1, ensure_ascii=False), encoding='utf8')
with (D / 'Matriz.md').open('w', encoding='utf8') as fh:
    fh.write('# Matriz de hipótesis y resultados (INV-01.01.06.07.07)\n\n|Hipótesis|Celdas|Clasificación|Detalle|\n|---|---|---|---|\n')
    for h, v in hip.items(): fh.write('|%s|%s|**%s**|%s|\n' % (h, ', '.join(v['celdas']), v['clasificacion'], '; '.join('%s=%s' % (c, s) for c, s in v['estado'].items())))
    fh.write('\n|General|Resultado|\n|---|---|\n|H19 transacciones (aislamiento, flush visible, rollback)|%s|\n|H20 observación mínima = detallada|%s|\n' % (gen['H19_transaccion'], gen['H20_min_igual_det']))
print(json.dumps({h: v['clasificacion'] for h, v in hip.items()}), gen)
for k, ok, fl in rows:
    if not ok: print('FALLA', k, fl)
