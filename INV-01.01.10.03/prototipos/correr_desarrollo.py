"""Resultados de desarrollo (pruebas V, futuras, fidelidad, extensibilidad, negativas). Escribe Resultados_desarrollo.json. Uso: python -B correr_desarrollo.py"""
import json, sys, time, pathlib
import contrato as CT, evaluador as EV, fid_neg as F
t0 = time.time(); K, O = CT.construir(); R = dict(observaciones=len(O), capturas=[{k: v for k, v in c.items() if k != 'cobertura'} for c in K], pruebas={})
for C in EV.CAND:
    r = EV.construir(C, K, O); res = EV.correr(r, EV.V + EV.FUT_PRINCIPALES); R['pruebas'][C.nombre] = {n: dict(ok=v['ok'], respuesta=v['resp']) for n, v in res.items()}
R['B18'] = F.sinteticas_B18(); R['fidelidad'] = F.fidelidad(); R['futuras_sinteticas'] = F.futuras(); R['B10'] = F.b10(); R['extensibilidad_B16'] = F.extensibilidad(); R['negativas'] = F.negativas(); R['segundos'] = round(time.time() - t0)
pathlib.Path('Resultados_desarrollo.json').write_text(json.dumps(R, ensure_ascii=False, indent=1, default=str), encoding='utf8'); print('ok', R['segundos'])
