"""INV-01.01.08.02 · Reconciliación registro–metadatos–catálogo físico. Uso: python analizar.py <prefijo1> <prefijo2>   (p. ej. Extraccion_1 Extraccion_2)
Lee <prefijo>_registro.json, _metadatos.json y _fisico.json. Escribe Resultados.json, Inventario_fisico_normalizado.json, Reconciliacion.json, Discrepancias.json y las matrices .md. Determinista."""
import json, sys, zlib, hashlib, collections, pathlib
P1, P2 = sys.argv[1:3]
def load(p, k): return json.loads(pathlib.Path('%s_%s.json' % (p, k)).read_text(encoding='utf8'))
A, B, C = load(P1, 'registro'), load(P1, 'metadatos'), load(P1, 'fisico')
C2 = load(P2, 'fisico'); A2 = load(P2, 'registro'); B2 = load(P2, 'metadatos')
def mk(i): return i if len(i) <= 63 else '%s_%08x' % (i[:54], zlib.crc32(i.encode()))
CL = ['coincidencia', 'diferencia_esperada', 'no_explicada', 'no_comparable', 'no_observado']
cnt = collections.defaultdict(collections.Counter); ej = collections.defaultdict(lambda: collections.defaultdict(list)); DISC = []
def POST(chk, item, why):
    # Explicaciones conocidas por los pilotos ANTES de congelar; no cambian la clase ni el veredicto de la predicción.
    if chk == 'F1' and str(item).startswith('ir.actions.') and 'secuencia False' in why: return 'X15 subtabla de ir_actions: PK id sin secuencia propia'
    if chk == 'F6' and 'PK [\'id\']' in why: return 'X16 Many2many cuya tabla relacional es la tabla de un modelo'
    if chk == 'F1_abstractos' and 'relación física v' in why: return 'X17 modelo abstracto con vista homónima'
    if chk == 'F8_inesperados': return 'X18 (hipótesis) índice con patrón de campo creado fuera de index=/table objects'
    return None
def reg(chk, cls, item, why=''):
    cnt[chk][cls] += 1
    if len(ej[chk][cls]) < 8: ej[chk][cls].append([item, why] if why else item)
    if cls == 'no_explicada': DISC.append(dict(comprobacion=chk, elemento=item, detalle=why, explicacion_post_piloto=POST(chk, item, why)))
# ---------- índices físicos
M = {m['nombre']: m for m in A['modelos']}
auto = {n for n, m in M.items() if m['auto'] and not m['abstracto']}
tab_models = collections.defaultdict(list)
for n, m in M.items():
    if not m['abstracto']: tab_models[m['tabla']].append(n)
REL = {(r[1], r[2]): r for r in C['relaciones']}
COLS = collections.defaultdict(dict)
for s, t, c, ty, nn, hd, df, gn, idn, cm in C['columnas']: COLS[(s, t)][c] = dict(tipo=ty, notnull=nn, tiene_default=hd, default=df, generado=gn, identidad=idn, comentario=cm)
CON = collections.defaultdict(list)
for k in C['restricciones']: CON[(k[1], k[2])].append(k)
IDX = collections.defaultdict(list); IDXN = {}
for i in C['indices']: IDX[(i[1], i[2])].append(i); IDXN[(i[1], i[3])] = i
SEQ = {(s[1], s[2]): s for s in C['secuencias']}
SEQ_OWN = {s[9] for s in C['secuencias'] if s[9]}
S = 'public'
# ---------- F1: tablas, PK y secuencia
for n in sorted(auto):
    T = M[n]['tabla']; r = REL.get((S, T))
    if not r or r[3] not in ('r', 'p'): reg('F1', 'no_explicada', n, 'sin tabla ordinaria'); continue
    pk = [k for k in CON[(S, T)] if k[4] == 'p']
    ok = len(pk) == 1 and pk[0][5] == ['id']
    seqok = (T + '.id') in SEQ_OWN
    if ok and seqok: reg('F1', 'coincidencia', n)
    else: reg('F1', 'no_explicada', n, 'PK %s secuencia %s' % (ok, seqok))
for n, m in sorted(M.items()):
    if m['abstracto']:
        r = REL.get((S, m['tabla']))
        if r and len(tab_models[m['tabla']]) == 0: reg('F1_abstractos', 'no_explicada', n, 'abstracto con relación física ' + r[3])
        else: reg('F1_abstractos', 'coincidencia', n)
    elif not m['auto']:
        r = REL.get((S, m['tabla'])); reg('F1_auto_false', 'no_comparable', n, r[3] if r else 'sin relación')
# ---------- F2/F3: columnas
TY = {'int4': 'integer', 'bool': 'boolean', 'jsonb': 'jsonb', 'date': 'date', 'timestamp': 'timestamp without time zone', 'numeric': 'numeric', 'float8': 'double precision', 'varchar': 'character varying', 'text': 'text'}
expected_cols = collections.defaultdict(set)
for f in A['campos']:
    if f['modelo'] not in auto or not f['almacenado'] or not f['tipo_columna']: continue
    T = M[f['modelo']]['tabla']; expected_cols[T].add(f['nombre'])
    col = COLS.get((S, T), {}).get(f['nombre']); key = '%s.%s' % (f['modelo'], f['nombre'])
    if not col: reg('F2', 'no_explicada', key, 'columna ausente'); continue
    base = col['tipo'].split('(')[0]; exp = TY.get(f['tipo_columna'][0])
    if exp is None: reg('F2', 'no_comparable', key, f['tipo_columna'][0])
    elif base == exp:
        reg('F2', 'coincidencia', key)
        if f['tipo_columna'][0] == 'varchar' and f['tamano'] and col['tipo'] != 'character varying(%d)' % f['tamano']: reg('F2_tamano_varchar', 'no_comparable', key, col['tipo'])
    else: reg('F2', 'no_explicada', key, '%s≠%s' % (base, exp))
    if f['traducible'] or f['company_dependent']: reg('X06_jsonb', 'coincidencia' if base == 'jsonb' else 'no_explicada', key)
    if f['requerido']:
        reg('F3', 'coincidencia' if col['notnull'] else 'no_explicada', key, '' if col['notnull'] else 'requerido sin NOT NULL')
reqs = {(M[f['modelo']]['tabla'], f['nombre']) for f in A['campos'] if f['modelo'] in auto and f['requerido'] and f['almacenado'] and f['tipo_columna']}
for (s, t), cols in COLS.items():
    if REL.get((s, t), [0] * 4)[3] != 'r' or t not in expected_cols: continue
    for c, d in cols.items():
        if d['notnull'] and c != 'id' and (t, c) not in reqs: reg('F3_notnull_extra', 'no_comparable', '%s.%s' % (t, c))
        if c not in expected_cols[t]: reg('X12_columna_sin_campo', 'no_explicada' if False else 'no_comparable', '%s.%s' % (t, c))
for (s, t), cols in COLS.items():
    pass
# ---------- F4: propiedades de todas las FK
FKS = [k for k in C['restricciones'] if k[4] == 'f']
for k in FKS:
    nm = '%s.%s' % (k[2], k[3]); bad = []
    if len(k[5]) != 1: bad.append('compuesta')
    if k[10] != 'a': bad.append('update=' + k[10])
    if k[11] != 's': bad.append('match=' + k[11])
    if k[12] or k[13]: bad.append('diferible')
    if not k[14]: bad.append('no validada')
    reg('F4', 'no_explicada' if bad else 'coincidencia', nm, ','.join(bad))
dup = collections.Counter((k[2], tuple(k[5])) for k in FKS)
for key, v in dup.items():
    if v > 1: reg('X11_fk_duplicada_misma_columna', 'no_explicada', '%s.%s' % key)
# ---------- F5: FK esperadas
DL = {'restrict': 'r', 'no action': 'a', 'cascade': 'c', 'set null': 'n', 'set default': 'd'}
E = {}
for f in A['campos']:
    if f['tipo'] != 'many2one' or not f['almacenado'] or f['company_dependent'] or f['modelo'] not in auto or f['comodelo'] not in auto: continue
    ct = M[f['comodelo']]['tabla']
    if ct == 'ir_actions': continue
    E[(M[f['modelo']]['tabla'], f['nombre'], ct, DL[(f['ondelete'] or 'set null').lower()])] = 'm2o:%s.%s' % (f['modelo'], f['nombre'])
TERN = collections.defaultdict(list)
for f in A['campos']:
    if f['tipo'] == 'many2many' and f['almacenado'] and f['relacion']: TERN[(f['relacion'], f['columna1'], f['columna2'])].append(f)
ternas_sin_tabla_esperada = set(); M2MFK = {}
for (rel, c1, c2), fs in TERN.items():
    conc = [f for f in fs if f['modelo'] in auto]
    if not conc: ternas_sin_tabla_esperada.add(rel); continue
    M2MFK.setdefault((rel, c1, 1), (M[conc[0]['modelo']]['tabla'], 'c'))
    if fs[-1]['comodelo'] in auto: M2MFK[(rel, c2, 2)] = (M[fs[-1]['comodelo']]['tabla'], DL[(fs[-1]['ondelete'] or 'cascade').lower()])
for (rel, col, prio) in sorted(M2MFK):
    if prio == 1 and (rel, col, 2) in M2MFK: continue  # el FK de la columna2 (force=True) prevalece sobre el de la columna1 (force=False)
    rt, dl = M2MFK[(rel, col, prio)]; E[(rel, col, rt, dl)] = 'm2m%d:%s' % (prio, rel)
PF = {}
for k in FKS:
    if len(k[5]) == 1: PF[(k[2], k[5][0], k[7], k[9])] = k[3]
auto_false_tables = {m['tabla'] for n, m in M.items() if not m['abstracto'] and not m['auto']}
for key in sorted(PF):
    if key in E: reg('F5', 'coincidencia', key)
    elif key[0] in auto_false_tables: reg('F5', 'diferencia_esperada', key, 'X05 modelo _auto=False con tabla propia')
    else: reg('F5', 'no_explicada', key, 'FK física no esperada')
for key in sorted(E):
    if key in PF: continue
    if key[0] in ternas_sin_tabla_esperada: reg('F5', 'diferencia_esperada', key, 'X02'); continue
    reg('F5', 'no_explicada', key, 'FK esperada ausente (%s)' % E[key])
x04 = []
for f in A['campos']:
    if f['tipo'] == 'many2one' and f['almacenado'] and f['modelo'] in auto:
        T = M[f['modelo']]['tabla']
        if not any(k[2] == T and k[5] == [f['nombre']] for k in FKS):
            why = 'company_dependent' if f['company_dependent'] else ('comodelo ir_actions' if f['comodelo'] in M and M[f['comodelo']]['tabla'] == 'ir_actions' else ('comodelo no _auto' if f['comodelo'] not in auto else 'otro'))
            x04.append(why); reg('X04_m2o_sin_fk', 'diferencia_esperada' if why != 'otro' else 'no_explicada', '%s.%s' % (f['modelo'], f['nombre']), why)
# ---------- F6: tablas Many2many
x07 = collections.Counter()
for (rel, c1, c2), fs in sorted(TERN.items()):
    r = REL.get((S, rel))
    if not r:
        reg('F6', 'diferencia_esperada' if rel in ternas_sin_tabla_esperada else 'no_explicada', rel, 'tabla ausente' + (' (X02)' if rel in ternas_sin_tabla_esperada else '')); continue
    pk = [k for k in CON[(S, rel)] if k[4] == 'p']; pkc = pk[0][5] if pk else None
    others = [i for i in IDX[(S, rel)] if not i[6]]
    okpk = pkc is not None and sorted(pkc) == sorted([c1, c2])
    okidx = len(others) == 1 and okpk and others[0][11] == pkc[::-1]
    if okpk: x07['pk=(c1,c2)' if pkc == [c1, c2] else 'pk=(c2,c1)'] += 1
    reg('F6', 'coincidencia' if okpk and okidx else 'no_explicada', rel, '' if okpk and okidx else 'PK %s índices %s' % (pkc, [i[11] for i in others]))
# ---------- F7: Constraint/Index declarados
x09 = 0
for n in sorted(auto):
    T = M[n]['tabla']
    for o in M[n]['objetos_tabla']:
        key = '%s:%s' % (n, o['nombre_completo'])
        if o['error'] or not o['definicion']: reg('F7', 'no_comparable', key, o['error'] or 'sin definición'); continue
        if o['clase'] == 'Constraint':
            ks = [k for k in CON[(S, T)] if k[3] == o['nombre_completo']]
            if not ks: reg('F7', 'no_explicada', key, 'restricción declarada ausente (X08)'); continue
            k = ks[0]
            reg('F7', 'coincidencia' if (k[16] == o['definicion'] or k[15] == o['definicion']) else 'no_explicada', key, '' if (k[16] == o['definicion'] or k[15] == o['definicion']) else 'definición distinta')
        else:
            i = IDXN.get((S, o['nombre_completo']))
            if not i or i[2] != T: reg('F7', 'no_explicada', key, 'índice declarado ausente (X08)'); continue
            if i[10] == o['definicion']: reg('F7', 'coincidencia', key)
            elif i[10] is None: reg('F7', 'diferencia_esperada', key, 'X09 índice sin comentario'); x09 += 1
            else: reg('F7', 'no_explicada', key, 'definición distinta')
# ---------- F8: índices de campo
exp_idx = {}
DECL = {o['nombre_completo'] for m in M.values() for o in m['objetos_tabla'] if o['nombre_completo']}
for f in A['campos']:
    if f['modelo'] not in auto or not f['almacenado'] or not f['tipo_columna'] or f['indice'] in (None, False, 'False', 'None', ''): continue
    if f['traducible'] and f['indice'] != 'trigram': continue
    if f['indice'] == 'trigram' and not A['has_trigram']: continue
    T = M[f['modelo']]['tabla']; exp_idx[mk('%s__%s_index' % (T, f['nombre']))] = '%s.%s' % (f['modelo'], f['nombre'])
for nm, who in sorted(exp_idx.items()):
    reg('F8', 'coincidencia' if (S, nm) in IDXN else 'no_explicada', who, '' if (S, nm) in IDXN else 'índice de campo ausente')
for (s, nm), i in sorted(IDXN.items()):
    if '__' in nm and nm.endswith('_index') and nm not in exp_idx and nm not in DECL: reg('F8_inesperados', 'no_explicada', nm, 'índice con patrón de campo no esperado')
# ---------- F9: metadatos persistidos frente al catálogo
modtab = {m: M[m]['tabla'] for m in M}; ALLCON = {k[3] for k in C['restricciones']}
for name, typ, model, mod in B['ir_model_constraint']:
    T = modtab.get(model)
    if typ == 'i': ok = (S, name) in IDXN
    else: ok = name in ALLCON or (typ == 'u' and (S, name) in IDXN)
    reg('F9_constraint', 'coincidencia' if ok else 'no_explicada', '%s:%s' % (model, name), '' if ok else 'ausente en catálogo (tipo %s)' % typ)
for name, model, mod in B['ir_model_relation']:
    reg('F9_relation', 'coincidencia' if (S, name) in REL else ('diferencia_esperada' if name in ternas_sin_tabla_esperada else 'no_explicada'), name, '')
# ---------- F10: nombres
for n in sorted(auto):
    T = M[n]['tabla']
    for o in M[n]['objetos_tabla']:
        if o['nombre'] is None or o['nombre_completo'] is None: continue
        calc = mk('%s_%s' % (T, o['nombre'])); long = len('%s_%s' % (T, o['nombre'])) > 63
        reg('F10', 'coincidencia' if calc == o['nombre_completo'] else 'no_explicada', '%s:%s' % (n, o['nombre_completo']))
        if long: reg('X10_nombre_largo', 'coincidencia' if (S, o['nombre_completo']) in IDXN or any(k[3] == o['nombre_completo'] for k in CON.get((S, T), [])) else 'no_explicada', '%s:%s' % (n, o['nombre_completo']))
# ---------- F11: clasificación de todos los objetos físicos
m2m_tabs = {r for r, a, b in TERN}; auto_tabs = {M[n]['tabla'] for n in auto}
f11 = collections.Counter(); otras = []
for (s, t), r in sorted(REL.items()):
    if r[3] in ('v', 'm'): f11['vista_' + r[3]] += 1; reg('X13_vistas', 'no_comparable', t, r[3]); continue
    if t in auto_tabs: f11['tabla_de_modelo'] += 1
    elif t in m2m_tabs: f11['tabla_many2many'] += 1
    elif t in auto_false_tables: f11['tabla_modelo_auto_false'] += 1
    else: f11['otra'] += 1; otras.append(t)
sq = collections.Counter(); sqo = []
for (s, nm), q in sorted(SEQ.items()):
    if q[9] and q[9].endswith('.id') and q[9][:-3] in auto_tabs | auto_false_tables: sq['id_de_modelo'] += 1
    elif nm.startswith('ir_sequence_'): sq['ir_sequence'] += 1
    else: sq['otra'] += 1; sqo.append([nm, q[9]])
# ---------- X01, X03, X05, X11, X14
x03 = {t: v for t, v in tab_models.items() if len(v) > 1}
x11c = sum(1 for k in FKS if len(k[5]) > 1)
def oids(C_, key, idx): return {tuple(r[1:4]) if key != 'indices' else (r[1], r[2], r[3]): r[0] for r in C_[key]}
x14 = {}
for key, kx in (('relaciones', (1, 2)), ('restricciones', (1, 2, 3)), ('indices', (1, 2, 3)), ('secuencias', (1, 2))):
    d1 = {tuple(r[i] for i in kx): r[0] for r in C[key]}; d2 = {tuple(r[i] for i in kx): r[0] for r in C2[key]}
    x14[key] = dict(objetos=len(d1), mismo_oid=sum(1 for k, v in d1.items() if d2.get(k) == v), oid_distinto=sum(1 for k, v in d1.items() if k in d2 and d2[k] != v), solo_en_uno=len(set(d1) ^ set(d2)))
# ---------- A frente a B
bf = {(r[0], r[1]): r for r in B['ir_model_fields']}; ab = collections.Counter()
for f in A['campos']:
    r = bf.get((f['modelo'], f['nombre']))
    if not r: ab['sin_fila_en_B'] += 1; continue
    ab['comparados'] += 1
    if bool(r[8]) != f['almacenado']: ab['store_distinto'] += 1
    if bool(r[9]) != f['requerido']: ab['required_distinto'] += 1
# ---------- normalización e inventario
def h(x): return hashlib.sha256(json.dumps(x, sort_keys=True, ensure_ascii=False, separators=(',', ':'), default=str).encode()).hexdigest()
def normalizar(C_):
    inv = dict(esquemas=C_['esquemas'], extensiones=C_['extensiones'], tablas={}, restricciones={}, indices={}, secuencias={})
    cols = collections.defaultdict(dict)
    for s, t, c, ty, nn, hd, df, gn, idn, cm in C_['columnas']: cols[(s, t)][c] = dict(tipo=ty, not_null=nn, default=df, generado=gn, identidad=idn, comentario=cm)
    for r in C_['relaciones']: inv['tablas']['%s.%s' % (r[1], r[2])] = dict(clase=r[3], persistencia=r[4], particion=r[5], comentario=r[6], huella_vista=r[7], columnas=cols[(r[1], r[2])])
    for k in C_['restricciones']:
        ident = '%s.%s.%s' % (k[1], k[2], k[3]); definicion = k[15]
        inv['restricciones'][ident] = dict(identidad_local=ident, tipo=k[4], estructura=dict(columnas=k[5], destino='%s.%s' % (k[6], k[7]) if k[7] else None, columnas_destino=k[8]),
            comportamiento=dict(al_borrar=k[9], al_actualizar=k[10], coincidencia=k[11]) if k[4] == 'f' else None, estado=dict(diferible=k[12], diferida=k[13], validada=k[14]), comentario=k[16], huella=hashlib.sha256((definicion or '').encode()).hexdigest())
    for i in C_['indices']: inv['indices']['%s.%s' % (i[1], i[3])] = dict(tabla=i[2], metodo=i[4], unico=i[5], primario=i[6], valido=i[7], parcial=i[8], definicion=i[9], comentario=i[10], columnas=i[11], de_restriccion=i[12], huella=hashlib.sha256(i[9].encode()).hexdigest())
    for s in C_['secuencias']: inv['secuencias']['%s.%s' % (s[1], s[2])] = dict(tipo=s[3], inicio=s[4], incremento=s[5], minimo=s[6], maximo=s[7], ciclica=s[8], propietaria=s[9])
    return inv
N1, N2 = normalizar(C), normalizar(C2)
detterm = dict(fisico_normalizado_igual=N1 == N2, huella1=h(N1), huella2=h(N2), fisico_crudo_igual=C == C2, registro_igual=A == A2, metadatos_iguales=B == B2)
# ---------- veredictos
def un(c): return cnt[c]['no_explicada']
def tot(c): return sum(cnt[c].values())
f7_missing = sum(1 for d in DISC if d['comprobacion'] == 'F7' and 'ausente' in d['detalle']); f7_diff = sum(1 for d in DISC if d['comprobacion'] == 'F7' and 'definición distinta' in d['detalle']); F7e = cnt['F7']; f7_exist = (F7e['coincidencia'] + F7e['diferencia_esperada'] + sum(1 for d in DISC if d['comprobacion'] == 'F7' and 'definición distinta' in d['detalle'])); f7_decl = F7e['coincidencia'] + F7e['diferencia_esperada'] + F7e['no_explicada']
ver = {
 'F1': un('F1') == 0 and un('F1_abstractos') == 0,
 'F2': un('F2') == 0, 'F3': un('F3') == 0, 'F4': un('F4') == 0 and un('X11_fk_duplicada_misma_columna') == 0,
 'F5': un('F5') == 0,
 'F6': un('F6') == 0 and sorted(r for r in ternas_sin_tabla_esperada) == ['ir_attachment_spreadsheet_mixin_rel'] and cnt['F6']['diferencia_esperada'] == 1,
 'F7': f7_decl > 0 and (f7_decl - f7_missing) / f7_decl >= 0.99 and f7_diff / max(1, f7_decl - f7_missing) <= 0.01,
 'F8': un('F8') == 0 and un('F8_inesperados') == 0, 'F9': un('F9_constraint') == 0 and un('F9_relation') == 0, 'F10': un('F10') == 0 and un('X10_nombre_largo') == 0,
 'F11': None, 'F12': detterm['fisico_normalizado_igual'] and detterm['registro_igual'] and detterm['metadatos_iguales']}
R = dict(veredictos={k: ('exploratoria' if v is None else 'respaldada' if v else 'refutada') for k, v in ver.items()}, determinismo=detterm,
         permisos=C['permisos'], herramientas=dict(fisico=C['herramientas'], registro=A['herramientas']),
         conteos={k: dict(v) for k, v in sorted(cnt.items())}, ejemplos={k: {c: v for c, v in d.items()} for k, d in sorted(ej.items())},
         F11=dict(relaciones=dict(f11), otras_tablas=otras[:30], secuencias=dict(sq), otras_secuencias=sqo[:20], extensiones=C['extensiones'], esquemas=C['esquemas'], columnas_eliminadas_tablas=len(C['columnas_eliminadas'])),
         excepciones=dict(X01_abstractos=sum(1 for m in M.values() if m['abstracto']), X02_ternas_sin_tabla=sorted(ternas_sin_tabla_esperada), X03_tablas_compartidas=x03, X04_m2o_sin_fk=dict(collections.Counter(x04)),
             X05_fk_en_tablas_auto_false=sum(1 for key in PF if key not in E and key[0] in auto_false_tables), X06_jsonb=dict(cnt['X06_jsonb']), X07_orientacion_pk=dict(x07), X08_declarados_ausentes=f7_missing,
             X09_indices_sin_comentario=x09, X10_nombres_largos=dict(cnt['X10_nombre_largo']), X11_fk_compuestas=x11c, X11_duplicadas=cnt['X11_fk_duplicada_misma_columna']['no_explicada'],
             X12_columnas_sin_campo=cnt['X12_columna_sin_campo']['no_comparable'], X13_vistas=dict(cnt['X13_vistas']), X14_oid=x14), A_frente_a_B=dict(ab), tamano=dict(restricciones=len(C['restricciones']), indices=len(C['indices']), relaciones=len(C['relaciones']), columnas=len(C['columnas'])))
pathlib.Path('Resultados.json').write_text(json.dumps(R, ensure_ascii=False, indent=1, sort_keys=True, default=str), encoding='utf8')
pathlib.Path('Inventario_fisico_normalizado.json').write_text(json.dumps(N1, ensure_ascii=False, sort_keys=True, separators=(',', ':'), default=str), encoding='utf8')
pathlib.Path('Discrepancias.json').write_text(json.dumps(DISC, ensure_ascii=False, indent=1, sort_keys=True, default=str), encoding='utf8')
pathlib.Path('Reconciliacion.json').write_text(json.dumps({k: dict(v) for k, v in sorted(cnt.items())}, ensure_ascii=False, indent=1, sort_keys=True), encoding='utf8')
print(json.dumps(R['veredictos']), json.dumps(detterm)[:300])
