"""Genera Matriz_operaciones.md y Comparacion_ORM_PG.md a partir de Observaciones.jsonl (repetición 1, observación mínima, commit)."""
import json, pathlib
D = pathlib.Path('.'); O = {}
for l in (D / 'Observaciones.jsonl').read_text(encoding='utf8').splitlines():
    r = json.loads(l); O[r['clave']] = r
P = json.loads((D / 'Hipotesis.json').read_text(encoding='utf8'))
cells = []
for k, r in O.items():
    if k.endswith('|1|min|commit'): cells.append(r)
def short(x): return json.dumps(x, ensure_ascii=False, separators=(',', ':'))[:230].replace('|', '/')
with (D / 'Matriz_operaciones.md').open('w', encoding='utf8') as f:
    f.write('# Matriz de operaciones y efectos efectivos (observados)\n\nGenerada por `matriz.py` (repetición 1, observación mínima, commit). Estado SQL desde una segunda conexión. Los eventos (observación detallada) están en `Observaciones.jsonl`.\n\n|Celda|Error|Retorno|Estado antes|Estado después|\n|---|---|---|---|---|\n')
    for r in cells:
        if r['celda'] == 'A1': continue
        f.write('|%s|%s|%s|%s|%s|\n' % (r['celda'], (r['err'] or {}).get('tipo', ''), short(r.get('ret')) if r.get('ret') else '', short(r['antes']), short(r['despues'])))
a = O['A1|1|min|commit']['ret']
with (D / 'Comparacion_ORM_PG.md').open('w', encoding='utf8') as f:
    f.write('# Comparación registro ORM – PostgreSQL (A1)\n\nObservación; la instalación es la copia desechable del laboratorio.\n\n## Many2one nativos\n\n|Campo|`ondelete` (ORM)|`required`|FK real (`confdeltype`, destino)|`NOT NULL` real|\n|---|---|---|---|---|\n')
    for k, v in a['campos'].items(): f.write('|%s|%s|%s|%s|%s|\n' % (k, v['ondelete'], v['required'], short(v['fk']), v['notnull']))
    f.write('\n## Many2many nativos\n\n|Campo|Tabla|Columnas (ORM)|FK col1 / col2|PK real|Índice real|\n|---|---|---|---|---|---|\n')
    for k, v in a['m2m'].items(): f.write('|%s|%s|%s, %s|%s / %s|%s|%s|\n' % (k, v['relation'], v['column1'], v['column2'], short(v['fk1']), short(v['fk2']), short(v['pk']), short(v['indices'])))
    g = a['global_m2o']; m = a['global_m2m']
    f.write('\n## Barrido global (caracterización de la instalación)\n\n- Many2one almacenados con FK esperada: %d; con FK coincidente: %d; sin FK: %d; con acción distinta: %d; `required` sin `NOT NULL`: %d.\n- Sin FK (primeros ejemplos): %s.\n- Ternas de Many2many registradas: %d; ternas compartidas por varios campos: %d; relaciones sin clave primaria detectada: %s.\n' % (g['total'], g['fk_coincide'], g['sin_fk'], g['divergentes'], g['required_vs_notnull'], short(g['ejemplos']), m['ternas'], m['con_varios_campos'], short(m['sin_pk'])))
print('ok')
