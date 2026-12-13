"""Ejecuta todo el desarrollo v3 y escribe Resultados_desarrollo_v3.json en el directorio actual."""
import json, time, sys
import contrato as CT, evaluador as EV, fid_neg as F
t = time.time(); K, O = CT.construir(); out = dict(version='v3', observaciones=len(O)); out['pruebas'] = {}
for C in EV.CAND:
    S = EV.suite(C, K, O); out['pruebas'][C.nombre] = {n: dict(ok=v['ok'], motivo=v['motivo'], resp=v['resp']) for n, v in EV.correr(S, EV.PRUEBAS + EV.FUTURAS).items()}
out['fidelidad'] = F.fidelidad(); out['futuras_sinteticas'] = F.futuras(); out['B10'] = F.b10(); out['extensibilidad_B16'] = F.extensibilidad(); out['reconciliacion_20_mutaciones'] = F.negativas(); out['no_comparable'] = F.no_comparable()
out['segundos'] = round(time.time() - t); open('Resultados_desarrollo_v3.json', 'w', encoding='utf8').write(json.dumps(out, ensure_ascii=False, indent=1, default=str)); print('ok', out['segundos'])
