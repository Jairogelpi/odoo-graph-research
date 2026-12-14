"""M10 · análisis determinista de los resultados (fijado antes de ejecutar). Uso: python -B analisis.py RESULTADOS.jsonl SALIDA.json"""
import sys, json, statistics as S, collections
def ols(x, y):
    n = len(x); mx, my = sum(x) / n, sum(y) / n; sxx = sum((a - mx) ** 2 for a in x); b = sum((a - mx) * (c - my) for a, c in zip(x, y)) / sxx; a0 = my - b * mx
    sst = sum((c - my) ** 2 for c in y); sse = sum((c - (a0 + b * a)) ** 2 for a, c in zip(x, y)); return b, a0, (1 - sse / sst) if sst else 1.0
R = [json.loads(l) for l in open(sys.argv[1], encoding='utf8')]
ok = [r for r in R if not r.get('calentamiento') and not r.get('error') and not r.get('omitida') and 'pico_ventana_ingesta' in r]; fallidas = [dict(id=r['id'], causa=r.get('omitida') or str(r.get('error'))[-200:]) for r in R if not r.get('calentamiento') and (r.get('error') or r.get('omitida'))]
celdas = collections.defaultdict(list)
for r in ok: p = r['params']; celdas[(p['variante'], p['trozo'] or 0, p['n'])].append(r)
MB = 2 ** 20; out = dict(corridas_validas=len(ok), excluidas=fallidas, celdas={}, hipotesis={})
for k, rs in sorted(celdas.items()):
    inc = [(r['pico_ventana_ingesta'] - r['rss_inicial']) / MB for r in rs]; tot = [r['pico_ventana_ingesta'] / MB for r in rs]; t = [r['t_entrada_s'] + r['t_ingesta_s'] for r in rs]; m = S.median(inc)
    out['celdas']['%s|%d|%d' % k] = dict(n_corridas=len(rs), pico_incremental_MB=dict(mediana=m, min=min(inc), max=max(inc), cv=(S.pstdev(inc) / S.mean(inc) if S.mean(inc) else 0)), pico_total_MB_mediana=S.median(tot), rss_final_menos_inicial_MB=S.median([(r['rss_final'] - r['rss_inicial']) / MB for r in rs]), tiempo_total_s_mediana=S.median(t),
                                  bytes_entrada=rs[0]['bytes_entrada'], bd_incremento_MB=S.median([r['bytes_bd_incremento'] / MB for r in rs]), docker_mem_max=max([x for r in rs for x in r.get('docker_mem_muestras', [])] or [''], key=lambda s: float(s.replace('MiB', '').replace('GiB', '000').replace('KiB', '0.001') or 0) if s else 0))
A = [r for r in ok if r['params']['variante'] == 'actual']
if len(A) >= 10:
    b, a0, r2 = ols([r['params']['n'] / 1000 for r in A], [(r['pico_ventana_ingesta'] - r['rss_inicial']) / MB for r in A]); out['hipotesis']['H1'] = dict(pendiente_MB_por_1000_obs=b, intercepto_MB=a0, R2=r2, cumple=bool(r2 >= 0.95 and b > 0))
T = [r for r in ok if r['params']['variante'] == 'trozos' and r['params']['trozo'] == 10000]
nmax = max([r['params']['n'] for r in A] or [0]); c = lambda v, tr, n: out['celdas'].get('%s|%d|%d' % (v, tr, n))
if A and T and len(T) >= 8 and 'H1' in out['hipotesis']:
    bt, _, r2t = ols([r['params']['n'] / 1000 for r in T], [(r['pico_ventana_ingesta'] - r['rss_inicial']) / MB for r in T]); big = [n for n in (100000, nmax) if c('actual', 0, n) and c('trozos', 10000, n)]
    razon = {n: c('trozos', 10000, n)['pico_incremental_MB']['mediana'] / c('actual', 0, n)['pico_incremental_MB']['mediana'] for n in big}; tz = {n: c('trozos', 10000, n)['tiempo_total_s_mediana'] / c('actual', 0, n)['tiempo_total_s_mediana'] for n in big}
    out['hipotesis']['H2'] = dict(pendiente_trozos=bt, R2_trozos=r2t, razon_pendientes=bt / out['hipotesis']['H1']['pendiente_MB_por_1000_obs'], razon_picos_por_N=razon, cumple=bool(razon and all(v <= 0.5 for v in razon.values()) and bt / out['hipotesis']['H1']['pendiente_MB_por_1000_obs'] <= 0.25))
    out['hipotesis']['H4'] = dict(razon_tiempo_por_N=tz, cumple=bool(tz and all(v <= 1.25 for v in tz.values())))
eq = collections.defaultdict(set); div = 0
for r in ok:
    if 'equivalencia' in r: eq[r['params']['n']].add(json.dumps(r['equivalencia'], sort_keys=True)); div += r.get('verificacion_integridad', 0)
out['hipotesis']['H3'] = dict(N_con_huella=sorted(eq), huellas_distintas_por_N={n: len(v) for n, v in eq.items()}, divergencias_totales=div, cumple=bool(eq and all(len(v) == 1 for v in eq.values()) and div == 0))
cvs = [v['pico_incremental_MB']['cv'] for v in out['celdas'].values()]; out['hipotesis']['H5'] = dict(cv_max=max(cvs) if cvs else None, celdas_con_cv_ge_10pct=[k for k, v in out['celdas'].items() if v['pico_incremental_MB']['cv'] >= 0.10], cumple=bool(cvs and max(cvs) < 0.10))
if c('actual', 0, nmax): out['hipotesis']['pico_total_actual_nmax_GiB'] = c('actual', 0, nmax)['pico_total_MB_mediana'] / 1024
json.dump(out, open(sys.argv[2], 'w', encoding='utf8'), indent=1, ensure_ascii=False, sort_keys=True); print(json.dumps(out['hipotesis'], indent=1, sort_keys=True)[:3000])
