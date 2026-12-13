"""Recuentos con y sin artefactos del laboratorio (inv00_lab, odoograph_*), solo desde capturas existentes de 08.02. Uso: python artefactos.py. Escribe Artefactos_laboratorio.json."""
import json, pathlib, collections
D = pathlib.Path('../INV-01.01.08.02'); L = lambda n: json.loads((D / n).read_text(encoding='utf8'))
A, B, C = L('Extraccion_1_registro.json'), L('Extraccion_1_metadatos.json'), L('Extraccion_1_fisico.json')
LAB = {'inv00_lab', 'odoograph_capture_lab', 'odoograph_causal_lab', 'odoograph_explorer'}
estado = {m[0]: m[1] for m in B['modulos']}
instal = {m for m, s in estado.items() if s == 'installed'}
# campos aportados solo por módulos del laboratorio
lab_f = [f for f in A['campos'] if f['modulos'] and set(f['modulos']) <= LAB]
mod_lab = {m['nombre'] for m in A['modelos'] if m['nombre'].startswith(('inv00.', 'odoograph.'))}
mod_lab |= {f['modelo'] for f in lab_f if f['nombre'] in ('x_never',)}  # sin heurística adicional
tab_lab = {m['tabla'] for m in A['modelos'] if m['nombre'] in mod_lab}
cam_en_ajenos = [f for f in lab_f if f['modelo'] not in mod_lab]
tabs_fis_lab = {r[2] for r in C['relaciones'] if r[2].startswith(('odoograph_', 'inv00_'))}
rel = lambda f: f['tipo'] in ('many2one', 'one2many', 'many2many', 'many2one_reference', 'reference')
fk = [k for k in C['restricciones'] if k[4] == 'f']
fk_lab = [k for k in fk if k[2] in tabs_fis_lab or k[7] in tabs_fis_lab]
R = dict(
 modulos_laboratorio={m: estado.get(m) for m in sorted(LAB)}, modulos_instalados=len(instal), modulos_instalados_sin_laboratorio=len(instal - LAB),
 modelos=dict(con=len(A['modelos']), laboratorio=len(mod_lab), sin=len(A['modelos']) - len(mod_lab), lista=sorted(mod_lab)),
 campos=dict(con=len(A['campos']), solo_aportados_por_laboratorio=len(lab_f), de_ellos_en_modelos_ajenos=len(cam_en_ajenos), ajenos_ejemplos=sorted({f['modelo'] + '.' + f['nombre'] for f in cam_en_ajenos})[:10]),
 campos_relacionales=dict(con=sum(rel(f) for f in A['campos']), laboratorio=sum(rel(f) for f in lab_f)),
 tablas_fisicas=dict(laboratorio=sorted(tabs_fis_lab), n=len(tabs_fis_lab)),
 fk=dict(con=len(fk), tocan_laboratorio=len(fk_lab), sin=len(fk) - len(fk_lab)),
 objetos_de_tabla_declarados_laboratorio=sum(len(m['objetos_tabla']) for m in A['modelos'] if m['nombre'] in mod_lab),
 ir_model_constraint_laboratorio=sum(1 for r in B['ir_model_constraint'] if r[3] in LAB),
 nota='Heurística: modelo del laboratorio = nombre con prefijo inv00. u odoograph.; campo del laboratorio = todos sus módulos son del laboratorio. No se modificaron las capturas ni los resultados de 08.02.')
pathlib.Path('Artefactos_laboratorio.json').write_text(json.dumps(R, ensure_ascii=False, indent=1, sort_keys=True), encoding='utf8')
print(json.dumps(R, ensure_ascii=False))
