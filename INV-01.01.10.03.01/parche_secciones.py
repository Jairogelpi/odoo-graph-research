"""Re-ejecuta SOLO las secciones afectadas por los dos cambios posteriores a la primera ejecución completa (B16 en la instalación existente; verdad de G01) y las fusiona en Resultados_desarrollo_v3.json."""
import sys, json, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent / 'prototipos_v3')); import fid_neg as F
p = pathlib.Path(__file__).parent / 'Resultados_desarrollo_v3.json'; R = json.loads(p.read_text(encoding='utf8'))
R['extensibilidad_B16'] = F.extensibilidad(); neg = F.negativas(); R['reconciliacion_20_mutaciones'] = neg; R['nota_parche'] = 'extensibilidad_B16 y reconciliacion_20_mutaciones re-ejecutadas tras dos cambios (ver Informe_diferencias); el resto procede de la primera ejecución completa del mismo código.'
p.write_text(json.dumps(R, ensure_ascii=False, indent=1, default=str), encoding='utf8'); print(R['extensibilidad_B16']['A1']['consulta_ok'], [m['id'] for m in neg if not all(m[c]['clasificacion'] for c in ('A1','A2','A4'))])
