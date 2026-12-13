"""POST HOC: genera Matriz_predicciones.md, Matriz_correspondencias_fisicas.md y Catalogo_discrepancias.md desde Resultados.json y Discrepancias.json. Uso: python matrices.py"""
import json, pathlib
L = lambda f: json.loads(pathlib.Path(f).read_text(encoding='utf8')); R = L('Resultados.json'); D = L('Discrepancias.json'); PH = L('Posthoc.json')
CL = ['coincidencia', 'diferencia_esperada', 'no_explicada', 'no_comparable', 'no_observado']
EXPL = {'F1': 'cinco modelos `ir.actions.*` tienen PK `id` sin secuencia propia (X15) y tres abstractos tienen una vista homónima (X17)', 'F2': '—', 'F3': '—', 'F4': '—', 'F5': 'Many2many: el FK de col2 prevalece sobre col1 (corrección de definición antes de congelar)', 'F6': 'tres ternas Many2many usan la tabla de un modelo (X16)',
        'F7': '—', 'F8': 'dos índices con patrón de campo creados fuera de `index=` y de los objetos de tabla (X18, hipótesis)', 'F9': 'dos filas obsoletas de `ir_model_constraint` del módulo `inv00_lab`', 'F10': '—', 'F11': 'exploratoria', 'F12': 'diferencia solo en direcciones de memoria de funciones Python (post hoc: iguales tras normalizarlas)'}
PRED = {'F1': 'tabla, PK y secuencia por modelo concreto; abstractos sin relación', 'F2': 'tipo físico base por campo almacenado', 'F3': '`required` ⇒ NOT NULL', 'F4': 'propiedades de todas las FK', 'F5': 'FK físicas = FK esperadas ∪ X05', 'F6': 'tablas, PK e índice de las ternas Many2many',
        'F7': 'Constraint/Index declarados existen y coinciden', 'F8': 'índices de campo esperados y sin inesperados', 'F9': 'metadatos persistidos con objeto físico', 'F10': 'nombres y `make_identifier`', 'F11': 'clasificación de objetos físicos', 'F12': 'determinismo de dos extracciones'}
KEYS = {'F1': ['F1', 'F1_abstractos'], 'F2': ['F2'], 'F3': ['F3'], 'F4': ['F4', 'X11_fk_duplicada_misma_columna'], 'F5': ['F5'], 'F6': ['F6'], 'F7': ['F7'], 'F8': ['F8', 'F8_inesperados'], 'F9': ['F9_constraint', 'F9_relation'], 'F10': ['F10', 'X10_nombre_largo'], 'F11': [], 'F12': []}
o = ['# Matriz de predicciones y resultados (08.02)', '', 'Generada por `matrices.py` desde `Resultados.json` (análisis congelado). Veredictos: **respaldada / refutada** (F11 exploratoria). Origen de las predicciones: análisis estático de 08.01 (derivadas del código); un piloto previo informó parcialmente (Protocolo §8): no es una evaluación ciega.', '',
     '|ID|Predicción|Coincide|Dif. esperada|No explicada|No comparable|Veredicto|Causa de la discrepancia|', '|---|---|---|---|---|---|---|---|']
for f, ks in KEYS.items():
    c = {k: sum(R['conteos'].get(x, {}).get(k, 0) for x in ks) for k in CL}
    o.append('|%s|%s|%d|%d|%d|%d|**%s**|%s|' % (f, PRED[f], c['coincidencia'], c['diferencia_esperada'], c['no_explicada'], c['no_comparable'], R['veredictos'][f], EXPL[f]))
pathlib.Path('Matriz_predicciones.md').write_text('\n'.join(o) + '\n', encoding='utf8')
o = ['# Matriz de correspondencias lógico–físicas (08.02)', '', 'Recuento por comprobación y clase (primera extracción; la segunda es idéntica tras normalizar).', '', '|Comprobación|Coincidencia|Diferencia esperada|No explicada|No comparable|No observado|', '|---|---|---|---|---|---|']
for k, v in sorted(R['conteos'].items()): o.append('|%s|%s|' % (k, '|'.join(str(v.get(c, 0)) for c in CL)))
o += ['', '## Objetos físicos clasificados (F11)', '', '```json', json.dumps(R['F11'], ensure_ascii=False, indent=1, sort_keys=True), '```', '', '## Contraste de las excepciones X01–X14', '', '```json', json.dumps(R['excepciones'], ensure_ascii=False, indent=1, sort_keys=True), '```']
pathlib.Path('Matriz_correspondencias_fisicas.md').write_text('\n'.join(o) + '\n', encoding='utf8')
o = ['# Catálogo de discrepancias (08.02)', '', '%d discrepancias no explicadas por las predicciones. `explicacion_post_piloto` se conoce por el piloto previo y **no** cambia el veredicto.' % len(D), '', '|Comprobación|Elemento|Detalle|Explicación post-piloto|', '|---|---|---|---|']
for d in D: o.append('|%s|%s|%s|%s|' % (d['comprobacion'], str(d['elemento']).replace('|', '/'), d['detalle'].replace('|', '/'), d.get('explicacion_post_piloto') or '—'))
o += ['', '## Hechos observados sin predicción previa', '|Hecho|Cifra|', '|---|---|',
      '|FK de campos sin FK (X04)|48: 8 con comodelo `ir_actions` y 40 `company_dependent`; 0 sin explicación|',
      '|Columnas físicas sin campo almacenado en la extracción del registro (X12)|7 (`auth_passkey_key.public_key`, `ir_module_module.web`, `oauth_authorization_code.code_hash`, `oauth_authorization_code.code_index`, `product_product.qty_available`, `res_users.password`, `res_users.totp_secret`)|',
      '|Tablas sin modelo ni Many2many (F11)|12: 5 `odoograph_*` (instrumentación del propio laboratorio) y 7 `orm_signaling_*`|',
      '|Vistas (X13)|10 vistas `v`; 0 vistas materializadas|', '|Secuencias|510 de `id` de modelo, 28 `ir_sequence_*`, 7 `orm_signaling_*_id_seq`|']
pathlib.Path('Catalogo_discrepancias.md').write_text('\n'.join(o) + '\n', encoding='utf8'); print('ok')
