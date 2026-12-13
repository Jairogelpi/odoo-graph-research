"""Oráculo SUPLEMENTARIO de B06a, calculado directamente desde las capturas JSON con diccionarios y conjuntos (no usa contrato.py, ni las candidatas, ni consultas.py).
Regla (benchmark rev.2, B06a / X04 de 08.02): Many2one ALMACENADOS de modelos reales (auto = true, no abstractos, con tabla) cuya columna no está cubierta por ninguna FK del catálogo;
motivo = company_dependent, o comodelo ir.actions.actions, u otro. NO modifica Benchmark_esperados.json; se cruza con él (48, muestra, 8 + 40). Limitación: comparte con el resto mi lectura de la regla X04."""
import json, pathlib
R = pathlib.Path(__file__).resolve().parents[1]
A = json.loads((R / 'INV-01.01.08.02/Extraccion_1_registro.json').read_text(encoding='utf8')); F = json.loads((R / 'INV-01.01.08.02/Extraccion_1_fisico.json').read_text(encoding='utf8'))
E = json.loads((R / 'INV-00.04.01/Benchmark_esperados.json').read_text(encoding='utf8'))['B06a']
tabla = {m['nombre']: m['tabla'] for m in A['modelos'] if m['auto'] is True and m['abstracto'] is False and m['tabla'] not in (None, '_unknown')}
cubiertas = {(k[1], k[2], c) for k in F['restricciones'] if k[4] == 'f' for c in (k[5] or [])}
cols = {(c[0], c[1], c[2]) for c in F['columnas']}; out = {}
for f in A['campos']:
    if f['tipo'] != 'many2one' or f['almacenado'] is not True or f['modelo'] not in tabla: continue
    k = ('public', tabla[f['modelo']], f['nombre'])
    if k in cols and k not in cubiertas: out['%s.%s' % (f['modelo'], f['nombre'])] = 'company_dependent' if f['company_dependent'] is True else ('comodelo_ir_actions' if f['comodelo'] == 'ir.actions.actions' else 'otro')
cruce = dict(n=len(out) == E['many2one_almacenados_sin_fk'], muestra=set(E['muestra']) <= set(out), motivos={m: list(out.values()).count(m) for m in set(out.values())})
(pathlib.Path(__file__).parent / 'Oraculo_suplementario_B06a.json').write_text(json.dumps(dict(sin_fk=dict(sorted(out.items())), cruce_con_oraculo_congelado=cruce, fuente='capturas 08.02 Extraccion_1 (registro, fisico); procedimiento independiente de la representación'), ensure_ascii=False, indent=1), encoding='utf8')
print(len(out), cruce)
