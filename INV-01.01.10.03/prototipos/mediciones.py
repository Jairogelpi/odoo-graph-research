"""Mediciones de desarrollo (B21/B22 + coste de construcción, serialización y actualización). Protocolo congelado en Protocolo_mediciones.md ANTES de ejecutar.
Uso: python -B mediciones.py [salida.json]"""
import gc, time, json, platform, sys, tracemalloc, statistics, os, pathlib
import contrato as CT, evaluador as EV
from base import Base
SIZES, REPS = (0.25, 0.5, 1.0), 5
ROT = [(EV.A1, EV.A2, EV.A4), (EV.A2, EV.A4, EV.A1), (EV.A4, EV.A1, EV.A2), (EV.A1, EV.A4, EV.A2), (EV.A2, EV.A1, EV.A4)]   # orden rotado por repetición
QS = EV.V + [('B11', EV.t_B11)]
class Comun(Base):
    nombre = 'comun'
    def _agregar_rels(s, R): pass
def entorno():
    try: import psutil; ram = psutil.virtual_memory().total; cpu = psutil.cpu_count(logical=False), psutil.cpu_count()
    except Exception: ram = cpu = None
    return dict(python=sys.version.split()[0], plataforma=platform.platform(), procesador=platform.processor(), cpus_fisicas_logicas=cpu, ram_bytes=ram, gc='activado (gc.collect() antes de cada medida)', pid_unico=True)
def main(out):
    R = dict(entorno=entorno(), sizes=SIZES, reps=REPS, medidas=[], memoria=[], tamano_datos={})
    for fr in SIZES:
        for rep in range(REPS):
            gc.collect(); t = time.perf_counter(); K, O = CT.construir(fr); t_contrato = time.perf_counter() - t
            Kb, Ob = CT.construir(fr, n=2, fuentes=('fisico',))
            if rep == 0: R['tamano_datos'][str(fr)] = dict(observaciones=len(O), entidades=len({o[1] for o in O if o[0] == 'E'}))
            for C in ROT[rep]:
                gc.collect(); t = time.perf_counter(); r = C(); r.construir(K, O); tb = time.perf_counter() - t
                gc.collect(); res = EV.correr(r, QS)
                gc.collect(); t = time.perf_counter(); b = r.serializar(); ts = time.perf_counter() - t
                gc.collect(); t = time.perf_counter(); C.deserializar(b); td = time.perf_counter() - t
                gc.collect(); t = time.perf_counter(); r.agregar(Kb, Ob); tu = time.perf_counter() - t
                R['medidas'].append(dict(fraccion=fr, rep=rep + 1, candidata=C.nombre, orden=[c.nombre for c in ROT[rep]], t_contrato_comun_s=t_contrato, t_construccion_s=tb, t_comun_s=r.t_comun, t_particular_s=r.t_part,
                                         consultas_s={n: v['s'] for n, v in res.items()}, consultas_ok={n: v['ok'] for n, v in res.items()}, t_serializar_s=ts, tam_serializado_bytes=len(b), t_deserializar_s=td, t_actualizar_s=tu))
            print('fr', fr, 'rep', rep + 1, 'ok', flush=True)
    for fr in SIZES:
        K, O = CT.construir(fr)
        for C in (Comun, EV.A1, EV.A2, EV.A4):
            gc.collect(); tracemalloc.start(); r = C(); r.construir(K, O); cur, pico = tracemalloc.get_traced_memory(); tracemalloc.reset_peak()
            if C is not Comun: EV.correr(r, QS)
            pico_q = tracemalloc.get_traced_memory()[1]; tracemalloc.stop(); R['memoria'].append(dict(fraccion=fr, candidata=C.nombre, retenida_tras_construir_bytes=cur, pico_construccion_bytes=pico, pico_consultas_bytes=pico_q)); del r
    pathlib.Path(out).write_text(json.dumps(R, ensure_ascii=False, indent=1), encoding='utf8')
if __name__ == '__main__': main(sys.argv[1] if len(sys.argv) > 1 else 'Mediciones_desarrollo.json')
