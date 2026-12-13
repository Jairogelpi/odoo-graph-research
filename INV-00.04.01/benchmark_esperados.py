"""Calcula los resultados ESPERADOS del benchmark (rev.2) a partir de las capturas existentes y genera los datos sintéticos. No usa ninguna representación candidata.
Uso: python -B benchmark_esperados.py → Benchmark_datos/*.json, Benchmark_esperados.json (determinista)."""
import json, hashlib, copy, pathlib, collections
D = pathlib.Path(__file__).resolve().parents[1]; O = pathlib.Path(__file__).parent / 'Benchmark_datos'; O.mkdir(exist_ok=True)
L = lambda p: json.loads((D / p).read_text(encoding='utf8'))
A, B, C = L('INV-01.01.08.02/Extraccion_1_registro.json'), L('INV-01.01.08.02/Extraccion_1_metadatos.json'), L('INV-01.01.08.02/Extraccion_1_fisico.json')
T = L('INV-01.01.07.01/Extraccion_1.json'); N = L('INV-01.01.08.02/Inventario_fisico_normalizado.json')
sha = lambda x: hashlib.sha256(json.dumps(x, sort_keys=True, ensure_ascii=False).encode()).hexdigest()
E = {}
# B01: identidades de sale.order.line.order_id
f = next(x for x in A['campos'] if x['modelo'] == 'sale.order.line' and x['nombre'] == 'order_id'); m = next(x for x in A['modelos'] if x['nombre'] == 'sale.order.line')
fk = [k for k in C['restricciones'] if k[2] == m['tabla'] and k[4] == 'f' and k[5] == ['order_id']]
E['B01'] = dict(sujeto='sale.order.line.order_id', entidades_observadas=sorted(['modelo:sale.order.line', 'campo:sale.order.line.order_id', 'tabla:public.' + m['tabla'], 'columna:public.%s.order_id' % m['tabla'], 'restriccion_fk:public.%s.%s' % (m['tabla'], fk[0][3]),
        'fila_metadatos:ir_model_fields(sale.order.line,order_id)' if any(r[0] == 'sale.order.line' and r[1] == 'order_id' for r in B['ir_model_fields']) else 'AUSENTE']),
        entidades_no_observadas=['clase_python (no extraída; OB04)', 'fichero_y_linea_fuente (no extraído)'], n_observadas=6, n_no_observadas=2, distintas_entre_si=True)
# B02: almacenamiento compartido
tab = collections.defaultdict(list)
for x in A['modelos']: tab[x['tabla']].append(x['nombre'])
E['B02'] = dict(tabla_compartida='ir_actions', modelos_con_tabla_ir_actions=sorted(tab['ir_actions']), entidades_fisicas=1, tablas_compartidas_totales={k: sorted(v) for k, v in tab.items() if len(v) > 1 and k},
                modelos_sin_secuencia_propia_en_id=sorted(x['nombre'] for x in A['modelos'] if x['nombre'].startswith('ir.actions.') and x['nombre'] in ('ir.actions.act_url', 'ir.actions.act_window', 'ir.actions.client', 'ir.actions.report', 'ir.actions.server')))
# B03: Many2many cuya tabla es la de un modelo
tm = {x['tabla']: x['nombre'] for x in A['modelos'] if x['auto'] and not x['abstracto']}
c3 = collections.defaultdict(list)
for x in A['campos']:
    if x['tipo'] == 'many2many' and x['relacion'] in tm: c3[x['relacion']].append('%s.%s(%s,%s)' % (x['modelo'], x['nombre'], x['columna1'], x['columna2']))
E['B03'] = dict(tablas_que_son_modelo_y_relacion={k: dict(modelo=tm[k], campos_many2many=sorted(v)) for k, v in sorted(c3.items())}, n_tablas=len(c3), n_campos=sum(len(v) for v in c3.values()))
# B04: campos relacionales heredados de res.users
E['B04'] = dict(modelo='res.users', campos_relacionales_heredados=sorted(x['name'] for x in T['fields'] if x['model'] == 'res.users' and x['inherited']), nota='07.01 solo captura campos relacionales')
E['B04']['n'] = len(E['B04']['campos_relacionales_heredados'])
# B05: inversa
E['B05'] = dict(entrada='sale.order.line.order_id', inversas=[x['model'] + '.' + x['name'] for x in T['fields'] if x['type'] == 'one2many' and x['comodel'] == 'sale.order.line' and x['inverse_name'] == 'order_id'])
# B06a: many2one almacenados sin FK; B06b: pseudorrelaciones (reference / many2one_reference)
fkcols = {(k[2], c) for k in C['restricciones'] if k[4] == 'f' for c in (k[5] or [])}
tabm = {x['nombre']: x['tabla'] for x in A['modelos']}
sinfk = sorted('%s.%s' % (x['modelo'], x['nombre']) for x in A['campos'] if x['tipo'] == 'many2one' and x['almacenado'] and x['nombre'] and (tabm.get(x['modelo']), x['nombre']) not in fkcols and tabm.get(x['modelo']) and x['modelo'] in tm.values())
E['B06a'] = dict(many2one_almacenados_sin_fk=len(sinfk), nota='la regla de 08.02 (X04) los explica: comodelo ir_actions o company_dependent', muestra=sinfk[:5])
pseudo = sorted('%s.%s:%s' % (x['model'], x['name'], x['type']) for x in T['fields'] if x['type'] in ('reference', 'many2one_reference'))
E['B06b'] = dict(pseudorrelaciones=pseudo, n=len(pseudo), criterio='campos reference/many2one_reference: relación lógica sin FK por construcción')
# B08: metadatos sin objeto físico
allcon = {k[3] for k in C['restricciones']} | {i[3] for i in C['indices']}
obs = sorted(r[0] for r in B['ir_model_constraint'] if r[0] not in allcon)
E['B08'] = dict(metadatos_sin_objeto_fisico=obs, n=len(obs), clase_esperada='discrepancia no explicada (reflejo persistido sin respaldo físico en la captura)', no_debe_afirmarse='que la restricción exista actualmente')
# B09: columnas físicas sin campo (X12)
fcols = {(tabm[x['modelo']], x['nombre']) for x in A['campos'] if x['almacenado'] and x['modelo'] in tabm}
E['B09'] = dict(propiedad='campo ORM asociado a la columna', desconocidos=['res_users.password', 'res_users.totp_secret', 'auth_passkey_key.public_key', 'ir_module_module.web', 'oauth_authorization_code.code_hash', 'oauth_authorization_code.code_index', 'product_product.qty_available'], estado_esperado='no observado (no inventar valor)')
# B11: alcanzabilidad por cascade
E['B11'] = dict(fk_on_delete_cascade_catalogo=sum(1 for k in C['restricciones'] if k[4] == 'f' and k[9] == 'c'), many2one_ondelete_cascade_07_01=sum(1 for x in T['fields'] if x['type'] == 'many2one' and x['ondelete'] == 'cascade'), efecto_real='no observable sin datos')
# B12: índice efectivo
ix = next(i for i in C['indices'] if i[3] == 'account_account__account_type_index')
E['B12'] = dict(indice='public.account_account__account_type_index', metodo=ix[4], unico=ix[5], valido=ix[7], parcial=ix[8], columnas=ix[11], definicion=ix[9])
# B14: procedencia de ON DELETE de la FK
E['B14'] = dict(hecho='FK public.sale_order_line.sale_order_line_order_id_fkey: ON DELETE', valor_catalogo=fk[0][9], fuente_catalogo='Extraccion_1_fisico.json:restricciones', valor_registro_ondelete_efectivo=f['ondelete'], fuente_registro='Extraccion_1_registro.json:campos', declaracion_codigo='no observada (OB13)')
# B18: colisión de nombres (sintético)
S18 = dict(relaciones=[dict(esquema='public', nombre='res_partner'), dict(esquema='otro', nombre='res_partner')], restricciones=[dict(esquema='public', tabla='res_partner', nombre='res_partner_pkey'), dict(esquema='otro', tabla='res_partner', nombre='res_partner_pkey')])
E['B18'] = dict(entidades_esperadas=4, tablas_distintas=2, restricciones_distintas=2)
# B07 sintético
S07 = dict(modelos={'m.a': ['x', 'y', 'b_id'], 'm.b': ['z', 'a_ids']}, campos_calculados={'m.a.c1': {'depends': ['x', 'y']}, 'm.a.c2': {'depends': ['b_id.z']}, 'm.a.c3': {'depends': ['c1', 'c2']}, 'm.b.d1': {'depends': ['a_ids.c3']}}, inversas={'m.a.b_id': 'm.b.a_ids'},
           reglas=['si cambia un campo F, se recalculan los calculados cuyo depends contiene F', 'un depends con ruta r.s se dispara al cambiar s en el modelo destino de r, y alcanza los registros origen por la inversa', 'el cierre transitivo se aplica a calculados que dependen de calculados'])
E['B07'] = dict(cambio='m.a.x', recalculan_en_orden_topologico=['m.a.c1', 'm.a.c3', 'm.b.d1'], cambio2='m.b.z', recalculan2=['m.a.c2', 'm.a.c3', 'm.b.d1'], cambio3='m.a.y', recalculan3=['m.a.c1', 'm.a.c3', 'm.b.d1'], dependencias_n_arias=['m.a.c3 depende de 2 campos a la vez', 'm.a.c1 de 2'])
# B10: dos revisiones completas con cambios conocidos
R = copy.deepcopy(N); cambios = []
R['tablas']['public.res_partner']['columnas']['x_nueva'] = dict(comentario=None, default=None, generado='', identidad='', not_null=False, tipo='integer'); cambios.append(dict(tipo='columna_añadida', objeto='public.res_partner.x_nueva'))
k1 = 'public.sale_order_line.sale_order_line_order_id_fkey'; del R['restricciones'][k1]; cambios.append(dict(tipo='restriccion_eliminada', objeto=k1))
k2 = next(k for k, v in R['restricciones'].items() if v['comportamiento']['al_borrar'] == 'n' and k != k1); R['restricciones'][k2]['comportamiento']['al_borrar'] = 'c'; cambios.append(dict(tipo='comportamiento_modificado', objeto=k2, campo='al_borrar', antes='n', despues='c'))
R['indices']['public.res_partner__x_nueva_index'] = dict(columnas=['x_nueva'], comentario=None, de_restriccion=False, definicion='CREATE INDEX res_partner__x_nueva_index ON public.res_partner USING btree (x_nueva)', huella='sintetico'); cambios.append(dict(tipo='indice_añadido', objeto='public.res_partner__x_nueva_index'))
R['tablas']['public.res_partner']['columnas']['name']['tipo'] = 'text'; cambios.append(dict(tipo='tipo_modificado', objeto='public.res_partner.name', antes='character varying', despues='text'))
R['extensiones'].append(['sintetica_ext', '1.0']); cambios.append(dict(tipo='extension_añadida', objeto='sintetica_ext'))
def diff(a, b, pre=''):
    out = []
    for k in sorted(set(a) | set(b)):
        if k not in b: out.append(('eliminado', pre + str(k)))
        elif k not in a: out.append(('añadido', pre + str(k)))
        elif a[k] != b[k]:
            if isinstance(a[k], dict) and isinstance(b[k], dict): out += diff(a[k], b[k], pre + str(k) + '/')
            else: out.append(('modificado', pre + str(k)))
    return out
dd = diff({k: ({str(i): x for i, x in enumerate(v)} if isinstance(v, list) else v) for k, v in N.items()}, {k: ({str(i): x for i, x in enumerate(v)} if isinstance(v, list) else v) for k, v in R.items()})
E['B10'] = dict(revision_A='INV-01.01.08.02/Inventario_fisico_normalizado.json', revision_A_sha256=sha(N), revision_B_sha256=sha(R), cambios_conocidos=cambios, diferencias_esperadas=[list(x) for x in dd], n_diferencias=len(dd), nota='rename no incluido: la identidad entre revisiones se resuelve en la fase 10; un renombrado se evalúa por separado y puede aceptarse como baja+alta')
# B15 operación (sintético)
S15 = dict(secuencia=[dict(paso=1, tipo='intencion', texto='write(order_line, qty=0)'), dict(paso=2, tipo='ejecucion', estado='iniciada'), dict(paso=3, tipo='excepcion', texto='ValidationError en el paso de cómputo'), dict(paso=4, tipo='efecto', observado=False)], pregunta='¿está revertido el cambio?')
E['B15'] = dict(estados_esperados={'intencion': 'registrada', 'ejecucion': 'iniciada', 'efecto': 'no observado', 'resultado': 'excepción observada; reversión no demostrada'}, no_debe_afirmarse='que el cambio se revirtió')
# B16 extensibilidad (sintético)
S16 = dict(tipo_nuevo='vista', entidades=[dict(id='view:1', modelo='res.partner', arco_hash='h1', fuente='xml'), dict(id='view:2', modelo='sale.order', arco_hash='h2', fuente='xml')], propiedades=['modelo', 'arco_hash', 'fuente'], consulta='vistas que afectan a res.partner')
E['B16'] = dict(resultado_consulta=['view:1'], medidas=['n_definiciones_existentes_modificadas', 'n_pruebas_previas_que_dejan_de_pasar', 'n_lineas_nuevas', 'n_conceptos_nuevos'], criterio='0 definiciones de identidad/procedencia modificadas; 0 pruebas previas rotas')
# B17 consistencia temporal (sintético)
S17 = dict(casos=[dict(id='a', ventanas=[['2026-01-01T10:00:00', '2026-01-01T10:00:05'], ['2026-01-01T10:00:05', '2026-01-01T10:00:09']], modo='instantanea_unica', registro_de_eventos=[], diferencia='fila X distinta'),
    dict(id='b', ventanas=[['2026-01-01T10:00:00', '2026-01-01T10:00:05'], ['2026-01-01T10:30:00', '2026-01-01T10:30:05']], modo='secuencial', registro_de_eventos=[dict(t='2026-01-01T10:12:00', evento='alter table')], diferencia='columna añadida'),
    dict(id='c', ventanas=[['2026-01-01T10:00:00', '2026-01-01T10:00:05'], ['2026-01-01T10:30:00', '2026-01-01T10:30:05']], modo='secuencial', registro_de_eventos=[], diferencia='columna añadida')])
E['B17'] = dict(clases_esperadas={'a': 'contradicción dentro de la misma instantánea', 'b': 'cambio entre capturas explicado por evento registrado', 'c': 'indeterminado: cambio entre capturas sin evento; no concluir inconsistencia de Odoo ni modificación concurrente'})
for n, d in (('B07_sintetico', S07), ('B15_sintetico', S15), ('B16_sintetico', S16), ('B17_sintetico', S17), ('B18_sintetico', S18)): (O / (n + '.json')).write_text(json.dumps(d, ensure_ascii=False, indent=1, sort_keys=True), encoding='utf8')
(O / 'B10_cambios_conocidos.json').write_text(json.dumps(E['B10'], ensure_ascii=False, indent=1, sort_keys=True), encoding='utf8')
(pathlib.Path(__file__).parent / 'Benchmark_esperados.json').write_text(json.dumps(E, ensure_ascii=False, indent=1, sort_keys=True), encoding='utf8')
print(json.dumps({k: (v if k in ('B01', 'B02', 'B03', 'B05', 'B06b', 'B08', 'B11', 'B12', 'B14') else '...') for k, v in E.items()}, ensure_ascii=False)[:3200]); print('B06a', E['B06a']['many2one_almacenados_sin_fk'], 'B10 diffs', E['B10']['n_diferencias'], 'B04', E['B04']['n'])
