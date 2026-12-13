"""Suplemento posterior a v2: latencia de las 12 consultas Q al 100 % con el código v2 (índice por tipo en A2/A4). 5 repeticiones, orden rotado. No sustituye a Mediciones_desarrollo.json (v1, protocolo congelado)."""
import sys, json, gc, time, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent / 'prototipos'))
import contrato as CT, evaluador as EV, mediciones as M
K, O = CT.construir(); R = []
for rep in range(5):
    for C in M.ROT[rep]:
        gc.collect(); r = EV.construir(C, K, O); gc.collect(); res = EV.correr(r, M.QS); R.append(dict(rep=rep + 1, candidata=C.nombre, orden=[c.nombre for c in M.ROT[rep]], consultas_s={n: v['s'] for n, v in res.items()}, ok=all(v['ok'] for v in res.values())))
pathlib.Path(__file__).with_name('Mediciones_v2_consultas.json').write_text(json.dumps(R, indent=1), encoding='utf8')
