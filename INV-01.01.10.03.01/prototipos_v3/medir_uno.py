"""Hijo de medición: UNA candidata, UN tamaño, UNA repetición, en un proceso nuevo (aislamiento). Modo `tiempo`: tiempos y RSS; modo `alloc`: asignaciones de Python (tracemalloc), sin medir tiempos.
Uso: python -B medir_uno.py <fraccion> <candidata A1|A2|A4> <modo> <oraculos.json> <salida.json>"""
import sys, gc, time, json, hashlib, os, platform
import contrato as CT, evaluador as EV
from base import Base
fr, cn, modo, orc, out = float(sys.argv[1]), sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5]
C = {c.nombre: c for c in EV.CAND}[cn]
try:
    import psutil; P = psutil.Process(); rss = lambda: P.memory_info().rss; pico = lambda: getattr(P.memory_info(), 'peak_wset', None)
except Exception: rss = pico = lambda: None
R = dict(fraccion=fr, candidata=cn, modo=modo, pid=os.getpid(), python=sys.version.split()[0])
gc.collect(); R['rss_inicio'] = rss()
if modo == 'alloc':
    import tracemalloc; K, O = CT.construir(fr); gc.collect(); tracemalloc.start(); r = C(); r.construir(K, O); cur, pk = tracemalloc.get_traced_memory(); R['alloc_retenida_tras_construir'] = cur; R['alloc_pico_construccion'] = pk
    tracemalloc.reset_peak(); S = dict(main=r, b18=EV.construir(C, *CT.sintetico('B18'))); EV.correr(S); R['alloc_pico_consultas'] = tracemalloc.get_traced_memory()[1]; tracemalloc.stop()
else:
    t = time.perf_counter(); [CT.cargar(f, 1) for f in ('registro', 'metadatos', 'fisico', 'relacional')]; R['t_adq_lectura_capturas_s'] = time.perf_counter() - t
    gc.collect(); t = time.perf_counter(); K, O = CT.construir(fr); R['t_adq_mas_contrato_s'] = time.perf_counter() - t; Kb, Ob = CT.construir(fr, n=2, fuentes=('fisico',))
    R['observaciones'] = len(O); R['rss_tras_contrato'] = rss(); gc.collect(); t = time.perf_counter(); r = C(); r.construir(K, O); R['t_construccion_total_s'] = time.perf_counter() - t
    R['t_construccion_comun_s'], R['t_construccion_particular_s'] = r.t_comun, r.t_part                         # capturados ANTES de cualquier actualización
    R['rss_tras_construir'] = rss(); R['pico_wset_tras_construir'] = pico(); S = dict(main=r, b18=EV.construir(C, *CT.sintetico('B18')))
    orac = json.load(open(orc, encoding='utf8'))[str(fr)]['pruebas']; EV.correr(S)                                       # calentamiento (descartado)
    gc.collect(); res = EV.correr(S); R['consulta_s'] = {n: v['s_consulta'] for n, v in res.items()}; R['verificacion_s'] = {n: v['s_verificacion'] for n, v in res.items()}
    t = time.perf_counter(); h = {n: hashlib.sha256(EV.J(v['resp']).encode()).hexdigest() for n, v in res.items()}; R['t_hash_respuestas_s'] = time.perf_counter() - t
    R['coincide_con_oraculo_subconjunto'] = {n: h[n] == orac[n]['sha256'] for n in res}
    gc.collect(); t = time.perf_counter(); b = r.serializar(); R['t_serializar_s'] = time.perf_counter() - t; R['tam_serializado_bytes'] = len(b)
    gc.collect(); t = time.perf_counter(); r2 = C.deserializar(b); R['t_deserializar_s'] = time.perf_counter() - t
    R['ida_y_vuelta_ok'] = EV.ver_B23(res, EV.correr(dict(main=r2, b18=S['b18'])))[0]
    gc.collect(); t = time.perf_counter(); r.agregar(Kb, Ob); R['t_actualizar_s'] = time.perf_counter() - t; R['rss_final'] = rss(); R['pico_wset_final'] = pico()
open(out, 'w', encoding='utf8').write(json.dumps(R))
