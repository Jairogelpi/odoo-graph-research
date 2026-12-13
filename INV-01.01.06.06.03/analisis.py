"""Análisis de E-REL-1 con los criterios del Protocolo §6 (escrito después de la captura; solo lectura de las capturas).
Uso: python analisis.py [carpeta_con_capturas]  -> escribe Resultados.csv e Hipotesis.json en esa carpeta."""
import sys, json, csv, hashlib, collections
from pathlib import Path
D = Path(sys.argv[1] if len(sys.argv) > 1 else '.')
H = lambda b: hashlib.sha256(b).hexdigest()
prep = json.loads((D / 'Preparacion.json').read_text(encoding='utf8'))
lines = (D / 'Observaciones.jsonl').read_text(encoding='utf8').splitlines()
assert (D / 'Original.jsonl').read_text(encoding='utf8').splitlines() == [(D / 'Preparacion.json').read_text(encoding='utf8')] + lines
ds = [json.loads(l) for l in lines]
assert [d['clave'] for d in ds] == prep['orden'], 'orden de ejecución distinto del declarado'
bl = (D / 'Bloques.sha256').read_text().splitlines()
assert [l.split()[0] for l in bl[:-1]] == [H(l.encode()) for l in lines] and bl[-1].split()[0] == H(('\n'.join(lines) + '\n').encode())
print('capturas íntegras:', len(ds), 'pruebas')

def steps(arm, pred=lambda n: True, modes=('min', 'det')):
    return [(d['clave'], s) for d in ds if d['clave'][1] == arm and d['clave'][2] in modes for s in d['steps'] if pred(s['n'])]
def classify(sel, extra=None):
    oks = [s['ok'] for _, s in sel if s['ok'] is not None]
    if not oks: return 'inconclusa', 'sin pasos con predicción'
    bad = [(c, s['n'], s['got'], s['exp']) for c, s in sel if s['ok'] is False]
    if not bad: return 'respaldada', f'{len(oks)} pasos con predicción, todos cumplen'
    names = collections.Counter(n for _, n, _, _ in bad); tot = collections.Counter(s['n'] for _, s in sel if s['ok'] is not None)
    if all(names[n] == tot[n] for n in names): return 'refutada', f'pasos que fallan en todas las repeticiones: {dict(names)}; p. ej. {bad[0][1]}: obtuvo {str(bad[0][2])[:120]} esperaba {str(bad[0][3])[:120]}'
    return 'inconclusa', f'fallos no reproducibles: {dict(names)}'
R = {}
# H2 (solo modo min: los atributos del registro sin instrumentación)
m0 = [d for d in ds if d['clave'][1] == 'M0' and d['clave'][2] == 'min']
st = {s['n']: s['got'] for s in m0[0]['steps']}
so, ln = st['interno_so'], st['interno_ln']; fso, fln = st['fields_get_so'], st['fields_get_ln']
chk = [so['compute'] == '_compute_related', so['inverse'] is None, so['search'] == '_search_related', so['compute_sql'] == '_compute_sql_related', so['store'] is False, so['readonly'] is True,
       so['compute_sudo'] is True, so['depends'] == ['company_id.show_sol_numbers'],
       ln['compute'] == '_compute_related', ln['inverse'] is None, ln['search'] is None, ln['compute_sql'] is None, ln['store'] is True, ln['precompute'] is True, ln['readonly'] is True, ln['depends'] == ['order_id.user_id'],
       all(fso.get(k) is None for k in ('compute', 'inverse', 'compute_sudo', 'precompute')), all(fln.get(k) is None for k in ('compute', 'inverse', 'compute_sudo', 'precompute')),
       fso['store'] is False and fln['store'] is True and fso['related'] == so['related'], st['cadena_so'][0][:2] == ['sale.order', 'company_id'] and st['cadena_ln'][0][:2] == ['sale.order.line', 'order_id'],
       st['sql_ir_model_fields_so'][0][1] == so['related'] and st['sql_ir_model_fields_ln'][0][1] == ln['related'],
       'sale.order.show_sol_numbers' in st['dependientes_so'], 'sale.order.line.salesman_id' in st['dependientes_ln']]
nm2 = ['so.compute', 'so.inverse', 'so.search', 'so.compute_sql', 'so.store', 'so.readonly', 'so.compute_sudo', 'so.depends', 'ln.compute', 'ln.inverse', 'ln.search', 'ln.compute_sql', 'ln.store', 'ln.precompute', 'ln.readonly', 'ln.depends',
       'fields_get so sin internos', 'fields_get ln sin internos', 'fields_get coherente', 'cadena', 'ir_model_fields', 'dependiente so', 'dependiente ln']
reps = {tuple(json.dumps(s['got'], sort_keys=True) for s in d['steps']) for d in m0}
R['H2'] = ('respaldada' if all(chk) and len(reps) == 1 else 'refutada' if not all(chk) else 'inconclusa', f'{sum(chk)}/{len(chk)} comprobaciones; fallan: {[n for n, c in zip(nm2, chk) if not c]}; repeticiones idénticas: {len(reps) == 1}')
R['H1'] = classify(steps('S1') + steps('S2'))
indep = lambda n: any(k in n for k in ('sesion_indep', 'rollback', 'commit'))
R['H3'] = classify(steps('P1', lambda n: not indep(n)) + steps('P3'))
R['H4'] = classify(steps('A1', lambda n: not indep(n)) + steps('A3'))
pw = [s['got'].get('salesman_id@sale.order.line') for _, s in steps('A1', lambda n: n == 'pendiente_tras_write')]
R['H4'] = (R['H4'][0], R['H4'][1] + f'; trabajo pendiente tras el write de origen: {set(pw)} líneas')
R['H6'] = classify(steps('A4', lambda n: n in ('linea_sin_comercial', 'tras_asignar', 'tras_vaciar')))
R['H8'] = classify(steps('A4', lambda n: n.startswith('creacion') or n == 'columna_nuevas'))
R['H7'] = classify(steps('A5'))
R['H9'] = classify(steps('P4') + [(c, s) for c, s in steps('S1') if 'True' in s['n'] or 'False' in s['n']])
R['H11'] = classify(steps('P1', indep) + steps('P2') + steps('A1', indep) + steps('A2'))
diffs = []
ix = {tuple(d['clave']): d for d in ds}
for (b, a, m), d in ix.items():
    if m == 'min' and a != 'M0':
        for s, t in zip(d['steps'], ix[(b, a, 'det')]['steps']):
            if s['got'] != t['got']: diffs.append((b, a, s['n']))
sql_diff = sum(1 for (b, a, m), d in ix.items() if m == 'min' and a != 'M0' and d['steps'] and ix[(b, a, 'det')]['ev'] is not None)
R['H10'] = ('respaldada' if not diffs else 'refutada', f'{sum(1 for k in ix if k[2] == "min" and k[1] != "M0")} pares min/det; diferencias: {diffs[:5]}')
u1 = collections.defaultdict(set)
for c, s in steps('U1'): u1[s['n']].add(json.dumps(s['got'], ensure_ascii=False))
R['H5'] = ('caracterización', {n: sorted(v) for n, v in u1.items()})
print(json.dumps(R, ensure_ascii=False, indent=1)[:6000])
(D / 'Hipotesis.json').write_text(json.dumps(R, ensure_ascii=False, indent=1), encoding='utf8')
with (D / 'Resultados.csv').open('w', encoding='utf-8-sig', newline='') as f:
    w = csv.writer(f); w.writerow(['bloque', 'brazo', 'modo', 'paso', 'ok', 'obtenido', 'esperado', 'info'])
    for d in ds:
        for s in d['steps']: w.writerow([*d['clave'], s['n'], s['ok'], json.dumps(s['got'], ensure_ascii=False)[:300], json.dumps(s['exp'], ensure_ascii=False)[:300], s['i']])
# descriptivo: cálculos e invalidaciones en det
cnt = collections.defaultdict(collections.Counter)
for d in ds:
    if d['ev']:
        for e in d['ev']: cnt[d['clave'][1]][e['t'] + ':' + e.get('campo', '')] += 1
print('\nEVENTOS det (suma de 3 bloques):'); [print(' ', a, dict(c)) for a, c in sorted(cnt.items())]
