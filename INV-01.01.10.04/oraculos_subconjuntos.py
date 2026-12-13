"""Oráculos de los subconjuntos de medición (25/50/100 %): respuestas de la REFERENCIA sencilla (referencia.py, independiente de las candidatas) con las MISMAS consultas generales.
Se contrastan en el 100 % con la verificación contra el oráculo congelado (ver_Bxx). Escribe Oraculos_subconjuntos.json (respuestas canónicas y SHA-256)."""
import sys, json, hashlib, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent / 'prototipos_v4')); sys.path.insert(0, str(pathlib.Path(__file__).parent))
import contrato as CT, evaluador as EV
from referencia import Ref
def ref(K, O): r = Ref(); r.construir(K, O); return r
out = {}; K18, O18 = CT.sintetico('B18')
for fr in (tuple(float(x) for x in sys.argv[1].split(',')) if len(sys.argv) > 1 else (0.25, 0.5, 1.0)):
    K, O = CT.construir(fr); S = dict(main=ref(K, O), b18=ref(K18, O18)); res = EV.correr(S, EV.PRUEBAS); d = {}
    for n, v in res.items():
        canon = json.loads(EV.J(v['resp'])); d[n] = dict(sha256=hashlib.sha256(EV.J(v['resp']).encode()).hexdigest(), resp=canon, verifica_contra_oraculo_congelado=bool(v['ok']) if fr == 1.0 else None)
    out[str(fr)] = dict(observaciones=len(O), pruebas=d); print(fr, len(O), {n: x['verifica_contra_oraculo_congelado'] for n, x in d.items()}, flush=True)
pathlib.Path(__file__).with_name('Oraculos_subconjuntos.json').write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding='utf8')
