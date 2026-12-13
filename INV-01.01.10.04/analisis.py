"""Análisis comparativo PREDECLARADO (Protocolo_formal_v3.md §6) de Mediciones_formal.json. No selecciona ganadora; no usa ponderaciones ni umbrales posteriores a ver los datos.
Uso: python -B analisis.py <Mediciones_formal.json> <salida_prefijo>   (escribe <prefijo>.json y <prefijo>.md)"""
import sys, json, statistics as st, random, itertools, collections
R = json.load(open(sys.argv[1], encoding='utf8')); pref = sys.argv[2]; C = ('A1', 'A2', 'A4'); PARES = [('A1', 'A2'), ('A1', 'A4'), ('A2', 'A4')]
REL_MIN, ABS_T, ABS_MB, ALFA, PERM, SEMILLA = 0.10, 0.05, 10e6, 0.05, 20000, 20260101      # predeclarados
METR = {'t_adq_lectura_capturas_s': 't', 't_adq_mas_contrato_s': 't', 't_construccion_total_s': 't', 't_construccion_comun_s': 't', 't_construccion_particular_s': 't', 'consulta_total_s': 't', 'verificacion_total_s': 't', 'evidencia_B14_s': 't',
        't_hash_respuestas_s': 't', 't_serializar_s': 't', 't_deserializar_s': 't', 't_actualizar_s': 't', 'rss_tras_construir': 'b', 'pico_wset_final': 'b', 'tam_serializado_bytes': 'b'}
MALLOC = {'alloc_retenida_tras_construir': 'b', 'alloc_pico_construccion': 'b', 'alloc_pico_consultas': 'b'}
def val(m, k):
    if k == 'consulta_total_s': return sum(m['consulta_s'].values())
    if k == 'verificacion_total_s': return sum(m['verificacion_s'].values())
    if k == 'evidencia_B14_s': return m['verificacion_s']['B14']
    return m[k]
def q(x, p): x = sorted(x); i = (len(x) - 1) * p; a = int(i); return x[a] + (x[min(a + 1, len(x) - 1)] - x[a]) * (i - a)
def resumen(x): md = st.median(x); return dict(n=len(x), mediana=md, q1=q(x, .25), q3=q(x, .75), min=min(x), max=max(x), mad=st.median([abs(v - md) for v in x]), media=st.mean(x), desv=st.pstdev(x) if len(x) > 1 else 0.0)
def signflip(d, rng):
    if len(d) <= 12:   # exacto
        obs = abs(sum(d)); n = 0; tot = 0
        for s in itertools.product((1, -1), repeat=len(d)): tot += 1; n += abs(sum(a * b for a, b in zip(s, d))) >= obs - 1e-15
        return n / tot
    obs = abs(sum(d)); n = sum(abs(sum(v if rng.random() < .5 else -v for v in d)) >= obs - 1e-15 for _ in range(PERM)); return (n + 1) / (PERM + 1)
rng = random.Random(SEMILLA); out = dict(predeclarado=dict(rel_min=REL_MIN, abs_tiempo_s=ABS_T, abs_memoria_bytes=ABS_MB, alfa=ALFA, correccion='Holm sobre toda la familia (tamaño × métrica × par)', permutaciones=PERM, semilla=SEMILLA), perfiles={}, pares=[], posicion={}, alloc={}, pares_alloc=[])
def tabla(L, claves, base, kind, destino, pares_out, tag):
    for fr in sorted({m['fraccion'] for m in L}):
        for k, tipo in claves.items():
            por = {c: {m['rep']: val(m, k) if base else m[k] for m in L if m['fraccion'] == fr and m['candidata'] == c} for c in C}
            out[destino].setdefault(str(fr), {})[k] = {c: resumen(list(por[c].values())) for c in C}
            for a, b in PARES:
                reps = sorted(set(por[a]) & set(por[b])); d = [por[a][r] - por[b][r] for r in reps]
                if len(d) < 2: continue
                md = st.median(d); ref = st.median(list(por[b].values())); rel = md / ref if ref else 0.0; est = sum((x > 0) == (md > 0) for x in d if x != 0) / max(1, sum(x != 0 for x in d))
                pares_out.append(dict(tamano=fr, metrica=k, par=[a, b], n=len(d), mediana_dif=md, rel_vs_b=rel, estabilidad_signo=est, p=signflip(d, rng), piso=(ABS_T if tipo == 't' else ABS_MB), tipo=tipo))
tabla(R['medidas'], METR, True, None, 'perfiles', out['pares'], 'm'); tabla(R['alloc'], MALLOC, False, None, 'alloc', out['pares_alloc'], 'a')
for fam in (out['pares'], out['pares_alloc']):
    P = sorted(range(len(fam)), key=lambda i: fam[i]['p']); mx = 0.0
    for r_, i in enumerate(P): mx = max(mx, min(1.0, (len(P) - r_) * fam[i]['p'])); fam[i]['p_holm'] = mx
    for x in fam: x['significativa'] = x['p_holm'] < ALFA; x['relevante'] = abs(x['rel_vs_b']) >= REL_MIN and abs(x['mediana_dif']) >= x['piso']; x['clase'] = ('significativa y relevante' if x['significativa'] and x['relevante'] else 'significativa, no relevante' if x['significativa'] else 'relevante, no significativa' if x['relevante'] else 'ni significativa ni relevante')
for fr in sorted({m['fraccion'] for m in R['medidas']}):
    for k in ('t_construccion_total_s', 'consulta_total_s', 't_serializar_s'):
        out['posicion'].setdefault(str(fr), {})[k] = {p: st.median([val(m, k) for m in R['medidas'] if m['fraccion'] == fr and m['posicion'] == p]) for p in (1, 2, 3)}
cl = collections.Counter(x['clase'] for x in out['pares']); out['conteo_clases'] = dict(cl); out['conteo_clases_alloc'] = dict(collections.Counter(x['clase'] for x in out['pares_alloc']))
out['correccion_funcional'] = dict(respuestas_coinciden_con_oraculo=all(all(m['coincide_con_oraculo_subconjunto'].values()) for m in R['medidas']), ida_y_vuelta=all(m['ida_y_vuelta_ok'] for m in R['medidas']), medidas=len(R['medidas']))
json.dump(out, open(pref + '.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
fmt = lambda v, t: ('%.4f s' % v) if t == 't' else ('%.1f MB' % (v / 1e6))
L = ['# Análisis comparativo (generado por analisis.py)', '', 'Sin ganadora, sin ponderaciones. Umbrales predeclarados: relevancia práctica |Δ mediana| ≥ 10 % de la mediana de referencia **y** ≥ 0,05 s (tiempo) o 10 MB (memoria); significación: prueba de signos permutados sobre diferencias emparejadas por repetición, Holm sobre toda la familia, α = 0,05.', '']
for fr, mets in out['perfiles'].items():
    L += ['## Tamaño %s %%' % (float(fr) * 100), '|Métrica|A1 mediana [Q1–Q3]|A2 mediana [Q1–Q3]|A4 mediana [Q1–Q3]|', '|---|---|---|---|']
    for k, d in mets.items(): t = METR[k]; L.append('|%s|%s|' % (k, '|'.join('%s [%s–%s]' % (fmt(d[c]['mediana'], t), fmt(d[c]['q1'], t), fmt(d[c]['q3'], t)) for c in C)))
    L.append('')
L += ['## Diferencias emparejadas (tiempo y memoria RSS/pico/tamaño)', '|Tamaño|Métrica|Par|Δ mediana|Δ relativa|signo estable|p Holm|Clase|', '|---|---|---|---|---|---|---|---|']
for x in out['pares']: L.append('|%s|%s|%s-%s|%s|%+.1f %%|%.0f %%|%.4f|%s|' % (float(x['tamano']) * 100, x['metrica'], x['par'][0], x['par'][1], fmt(x['mediana_dif'], x['tipo']), 100 * x['rel_vs_b'], 100 * x['estabilidad_signo'], x['p_holm'], x['clase']))
L += ['', '## Asignaciones de Python (5 ejecuciones independientes; n = 5: con 2^5 = 32 signos la p mínima es 0,0625, así que ninguna puede ser significativa)', '|Tamaño|Métrica|Par|Δ mediana|Δ relativa|Clase|', '|---|---|---|---|---|---|']
for x in out['pares_alloc']: L.append('|%s|%s|%s-%s|%s|%+.1f %%|%s|' % (float(x['tamano']) * 100, x['metrica'], x['par'][0], x['par'][1], fmt(x['mediana_dif'], 'b'), 100 * x['rel_vs_b'], x['clase']))
L += ['', '## Efecto de la posición en el orden (mediana por posición 1/2/3)']
for fr, d in out['posicion'].items():
    for k, v in d.items(): L.append('- %s %%, %s: %s' % (float(fr) * 100, k, ' / '.join('%.4f' % v[p] for p in (1, 2, 3))))
L += ['', 'Conteo de clases: %s' % json.dumps(out['conteo_clases'], ensure_ascii=False), 'Corrección funcional: %s' % json.dumps(out['correccion_funcional'])]
open(pref + '.md', 'w', encoding='utf8').write('\n'.join(L) + '\n'); print(out['conteo_clases'], out['correccion_funcional'])
