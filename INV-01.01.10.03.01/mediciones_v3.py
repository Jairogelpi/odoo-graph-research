"""Arnés de mediciones piloto v3 (SOLO para verificar la corrección del arnés; no son resultados comparativos). Un proceso hijo por (tamaño, candidata, repetición, modo). Orden equilibrado por rotación.
Uso: python -B mediciones_v3.py <salida.json>"""
import sys, json, subprocess, pathlib, statistics, platform, os, time, hashlib
AQUI = pathlib.Path(__file__).resolve().parent; P = AQUI / 'prototipos_v3'
SIZES = (0.25, 1.0); ORDENES = [('A1', 'A2', 'A4'), ('A4', 'A2', 'A1')]; REPS = len(ORDENES)
def hijo(fr, c, modo, i):
    o = AQUI / ('_med_%s_%s_%s_%d.json' % (fr, c, modo, i)); subprocess.run([sys.executable, '-B', 'medir_uno.py', str(fr), c, modo, str(AQUI / 'Oraculos_subconjuntos.json'), str(o)], cwd=P, check=True, env=dict(os.environ, PYTHONIOENCODING='utf-8'))
    d = json.loads(o.read_text(encoding='utf8')); o.unlink(); return d
def main(sal):
    try: import psutil; cpu = psutil.cpu_count(logical=False), psutil.cpu_count(); ram = psutil.virtual_memory().total
    except Exception: cpu = ram = None
    R = dict(entorno=dict(python=sys.version.split()[0], plataforma=platform.platform(), procesador=platform.processor(), cpus_fisicas_logicas=cpu, ram_bytes=ram, fecha=time.strftime('%Y-%m-%d')),
             politica=dict(aislamiento='un proceso nuevo por medida', calentamiento='una pasada descartada de consultas antes de medir', cache='las candidatas no tienen caché propia; gc.collect() antes de cada medida', orden=ORDENES, repeticiones=REPS, tamanos=SIZES), medidas=[], alloc=[])
    for fr in SIZES:
        for i, orden in enumerate(ORDENES):
            for c in orden:
                m = hijo(fr, c, 'tiempo', i); m['rep'] = i + 1; m['orden'] = list(orden); R['medidas'].append(m); print('tiempo', fr, i + 1, c, flush=True)
        for c in ('A1', 'A2', 'A4'): a = hijo(fr, c, 'alloc', 0); R['alloc'].append(a); print('alloc', fr, c, flush=True)
    agg = {}
    for fr in SIZES:
        for c in ('A1', 'A2', 'A4'):
            L = [m for m in R['medidas'] if m['fraccion'] == fr and m['candidata'] == c]; d = {}
            for k in ('t_adq_lectura_capturas_s', 't_adq_mas_contrato_s', 't_construccion_total_s', 't_construccion_comun_s', 't_construccion_particular_s', 't_serializar_s', 't_deserializar_s', 't_actualizar_s', 'tam_serializado_bytes', 'rss_tras_construir', 'pico_wset_final'):
                v = [m[k] for m in L if m.get(k) is not None]; d[k] = dict(n=len(v), mediana=statistics.median(v), min=min(v), max=max(v)) if v else None
            d['consulta_total_s'] = dict(valores=[sum(m['consulta_s'].values()) for m in L]); d['todas_las_respuestas_coinciden_con_oraculo'] = all(all(m['coincide_con_oraculo_subconjunto'].values()) for m in L); d['ida_y_vuelta_ok'] = all(m['ida_y_vuelta_ok'] for m in L); agg[str((fr, c))] = d
    R['agregados'] = agg; pathlib.Path(sal).write_text(json.dumps(R, ensure_ascii=False, indent=1), encoding='utf8')
if __name__ == '__main__': main(sys.argv[1] if len(sys.argv) > 1 else 'Mediciones_piloto_v3.json')
