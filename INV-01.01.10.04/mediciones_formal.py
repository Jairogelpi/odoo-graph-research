"""Arnés de mediciones FORMAL (v4): 30 repeticiones por tamaño y candidata, 6 permutaciones equilibradas, memoria en 5 ejecuciones independientes. Un proceso hijo por (tamaño, candidata, repetición, modo). Orden equilibrado por rotación.
Uso: python -B mediciones_formal.py <salida.json> [repeticiones] [tamaños,csv] [repeticiones_alloc]"""
import sys, json, subprocess, pathlib, statistics, platform, os, time, hashlib
AQUI = pathlib.Path(__file__).resolve().parent; P = AQUI / 'prototipos_v4'
import itertools
SIZES = (0.25, 0.5, 1.0); PERMS = list(itertools.permutations(('A1', 'A2', 'A4'))); REPS = 30; ALLOC_REPS = 5   # 30 repeticiones = 5 veces cada una de las 6 permutaciones de orden
def hijo(fr, c, modo, i):
    o = AQUI / ('_med_%s_%s_%s_%d.json' % (fr, c, modo, i)); subprocess.run([sys.executable, '-B', 'medir_uno.py', str(fr), c, modo, str(AQUI / 'Oraculos_subconjuntos.json'), str(o)], cwd=P, check=True, env=dict(os.environ, PYTHONIOENCODING='utf-8'))
    d = json.loads(o.read_text(encoding='utf8')); o.unlink(); return d
def main(sal, reps=REPS, sizes=SIZES, alloc=ALLOC_REPS):
    try: import psutil; cpu = psutil.cpu_count(logical=False), psutil.cpu_count(); ram = psutil.virtual_memory().total
    except Exception: cpu = ram = None
    R = dict(entorno=dict(python=sys.version.split()[0], plataforma=platform.platform(), procesador=platform.processor(), cpus_fisicas_logicas=cpu, ram_bytes=ram, equipos=1, inicio=time.strftime('%Y-%m-%dT%H:%M:%S')),
             politica=dict(aislamiento='un proceso nuevo por medida', calentamiento='una pasada de consultas descartada; construcción en frío', cache='sin caché propia; gc.collect() antes de cada medida', permutaciones=PERMS, repeticiones=reps, tamanos=sizes, repeticiones_alloc=alloc), medidas=[], alloc=[])
    for fr in sizes:
        for i in range(reps):
            orden = PERMS[i % 6]
            for pos, c in enumerate(orden):
                m = hijo(fr, c, 'tiempo', i); m['rep'] = i + 1; m['orden'] = list(orden); m['posicion'] = pos + 1; R['medidas'].append(m); print('tiempo', fr, i + 1, c, flush=True)
        for j in range(alloc):
            for c in PERMS[j % 6]: a = hijo(fr, c, 'alloc', j); a['rep'] = j + 1; R['alloc'].append(a); print('alloc', fr, j + 1, c, flush=True)
        pathlib.Path(sal).write_text(json.dumps(R, ensure_ascii=False, indent=1), encoding='utf8')   # guardado incremental por tamaño
    R['entorno']['fin'] = time.strftime('%Y-%m-%dT%H:%M:%S'); pathlib.Path(sal).write_text(json.dumps(R, ensure_ascii=False, indent=1), encoding='utf8')
if __name__ == '__main__':
    a = sys.argv; main(a[1] if len(a) > 1 else 'Mediciones_formal.json', int(a[2]) if len(a) > 2 else REPS, tuple(float(x) for x in a[3].split(',')) if len(a) > 3 else SIZES, int(a[4]) if len(a) > 4 else ALLOC_REPS)
