"""POST HOC (no congelado): detalles y normalización adicional tras la serie congelada. Uso: python posthoc.py. Escribe Posthoc.json."""
import json, re, pathlib, collections
L = lambda f: json.loads(pathlib.Path(f).read_text(encoding='utf8'))
A1, A2 = L('Extraccion_1_registro.json'), L('Extraccion_2_registro.json'); B = L('Extraccion_1_metadatos.json'); C = L('Extraccion_1_fisico.json'); D = L('Discrepancias.json'); Rz = L('Resultados.json')
R = {}
norm = lambda x: re.sub(r'0x[0-9a-f]+', '0xADDR', json.dumps(x, sort_keys=True))
dif = [i for i, (p, q) in enumerate(zip(A1['campos'], A2['campos'])) if p != q]
R['F12_registro'] = dict(campos_distintos=len(dif), tras_normalizar_direcciones_de_memoria_igual=norm(A1) == norm(A2), campo_afectado=sorted({k for i in dif for k in A1['campos'][i] if A1['campos'][i][k] != A2['campos'][i][k]}),
    nota='la diferencia son direcciones de memoria de funciones Python en `ondelete` de campos Selection (identificadores efímeros que el análisis congelado no normalizaba)')
M = {m['nombre']: m for m in A1['modelos']}
R['F9_modelo_presente_en_registro'] = {x['elemento'].split(':')[0]: x['elemento'].split(':')[0] in M for x in D if x['comprobacion'] == 'F9_constraint'}
R['F9_modelo_en_ir_model'] = {m: any(r[0] == m for r in B['ir_model']) for m in R['F9_modelo_presente_en_registro']}
cols = collections.defaultdict(dict)
for c in C['columnas']: cols[c[1] + '.' + c[2]][c[3]] = c
R['F1_default_id'] = {x['elemento']: (cols['public.' + M[x['elemento']]['tabla']].get('id') or [None] * 7)[6] for x in D if x['comprobacion'] == 'F1'}
R['F1_abstractos'] = {x['elemento']: M[x['elemento']]['tabla'] for x in D if x['comprobacion'] == 'F1_abstractos'}
R['F6_tablas'] = [x['elemento'] for x in D if x['comprobacion'] == 'F6']
R['F8_inesperados'] = [x['elemento'] for x in D if x['comprobacion'] == 'F8_inesperados']
R['F9_filas_obsoletas'] = dict(modulo='inv00_lab', nota='dos filas de ir_model_constraint (FK de capability_id y company_id de inv00.effect.attempt) reflejan campos que el modelo actual ya no declara; la tabla física solo tiene las FK de create_uid y write_uid')
pathlib.Path('Posthoc.json').write_text(json.dumps(R, ensure_ascii=False, indent=1, sort_keys=True), encoding='utf8'); print(json.dumps(R, ensure_ascii=False)[:1800])
