"""Contrato común (capa A3): capturas → observaciones canónicas. NO usa resultados de referencia del benchmark ni responde consultas.
Observación = tupla: ('E',sujeto,cap,loc) | ('P',sujeto,prop,valor_json,cap,loc) | ('R',rtipo,((rol,sujeto),..),attrs_json,cap,loc)
Captura (acto) K = dict(id, fuente, archivo, sha256, herramienta, contexto, ventana, revision, instalacion, cobertura{tipo:nivel}).
El sujeto es 'tipo:clave'. OIDs y direcciones de memoria se excluyen. Valores como JSON canónico (conserva tipo)."""
import json, hashlib, pathlib
RAIZ = pathlib.Path(__file__).resolve().parents[2]
J = lambda v: json.dumps(v, ensure_ascii=False, sort_keys=True, separators=(',', ':'))
H = lambda b: hashlib.sha256(b).hexdigest()
FUENTES = dict(registro='INV-01.01.08.02/Extraccion_%d_registro.json', metadatos='INV-01.01.08.02/Extraccion_%d_metadatos.json',
               fisico='INV-01.01.08.02/Extraccion_%d_fisico.json', relacional='INV-01.01.07.01/Extraccion_%d.json')
COBERTURA = dict(  # nivel declarado de cada extractor (Matriz_extractores, 00.04): completa | parcial
    fisico=dict(tabla='completa', columna='completa', restriccion='completa', indice='completa', secuencia='completa', extension='completa'),
    registro=dict(modelo='completa', campo='parcial', almacena_columna='parcial'),
    metadatos=dict(fila_modelo='completa', fila_campo='completa', fila_restriccion='completa'),
    relacional=dict(campo_relacional='completa'))
NO_EXTRAIDO = {'clase_python': 'no extraído (OB04)', 'fuente_declaracion': 'no extraído (OB09/OB19)', 'declaracion_ondelete': 'no extraído (OB13)'}
NO_OBSERVABLE = {'autorizacion', 'efecto_real'}
CONSTITUYENTES = {'campo': ['modelo', 'columna', 'tabla', 'restriccion', 'fila_campo', 'clase_python', 'fuente_declaracion']}
def cargar(fuente, n=1):
    p = RAIZ / (FUENTES[fuente] % n); b = p.read_bytes(); return json.loads(b.decode('utf8')), H(b), p.relative_to(RAIZ).as_posix()
def captura(fuente, n, rev, data, sha, arch, inst='inst:lab20'):
    h = data.get('herramientas') or {'version': data.get('version')}
    return dict(id='cap:' + H(('%s|%s|%s|%s' % (fuente, sha, J(h), n)).encode())[:12], fuente=fuente, orden=n, archivo=arch, sha256=sha, herramienta=h, contexto=dict(tipo='laboratorio', db='inv00_lab'),
                ventana=None, revision=rev, instalacion=inst, estatus='observacion', cobertura=COBERTURA.get(fuente, {}))
class Gen:
    def __init__(s, cap): s.cap, s.o = cap['id'], []
    def E(s, suj, loc): s.o.append(('E', suj, s.cap, loc))
    def P(s, suj, prop, v, loc): s.o.append(('P', suj, prop, J(v), s.cap, loc))
    def N(s, suj, prop, v, loc): s.o.append(('N', suj, prop, J(v), s.cap, loc))   # observación negativa explícita (v3)
    def R(s, rt, parts, attrs, loc): s.o.append(('R', rt, tuple(sorted(parts, key=lambda x: x[0])), J(attrs), s.cap, loc))   # participantes en orden canónico estable por rol (v3)
def obs_fisico(C, cap, sel=None):
    g = Gen(cap); ok = (lambda t: True) if sel is None else (lambda t: t in sel)
    for i, r in enumerate(C['relaciones']):
        if not ok(r[2]): continue
        s = 'tabla:%s.%s' % (r[1], r[2]); L = 'relaciones[%d]' % i; g.E(s, L)
        for n, v in zip(('clase', 'persistencia', 'particion', 'comentario', 'huella_vista'), r[3:8]): g.P(s, n, v, L)
        g.P(s, 'esquema', r[1], L); g.P(s, 'nombre', r[2], L)
    for i, r in enumerate(C['columnas']):
        if not ok(r[1]): continue
        s = 'columna:%s.%s.%s' % tuple(r[:3]); L = 'columnas[%d]' % i; g.E(s, L)
        for n, v in zip(('tipo', 'not_null', 'atributo_5', 'default', 'generado', 'identidad', 'comentario'), r[3:10]): g.P(s, n, v, L)
        g.P(s, 'nombre', r[2], L); g.R('contiene', (('origen', 'tabla:%s.%s' % tuple(r[:2])), ('destino', s)), {}, L)
    for i, k in enumerate(C['restricciones']):
        if not ok(k[2]): continue
        s = 'restriccion:%s.%s.%s' % tuple(k[1:4]); L = 'restricciones[%d]' % i; g.E(s, L); tb = 'tabla:%s.%s' % tuple(k[1:3])
        for n, v in zip(('tipo', 'columnas', 'destino_esquema', 'destino_tabla', 'columnas_destino', 'al_borrar', 'al_actualizar', 'coincidencia', 'diferible', 'diferida', 'validada', 'definicion', 'comentario'), k[4:17]): g.P(s, n, v, L)
        g.P(s, 'nombre', k[3], L); g.P(s, 'tabla', k[2], L); g.P(s, 'esquema', k[1], L); g.R('define', (('origen', tb), ('destino', s)), {}, L)
        for pos, c in enumerate(k[5] or []): g.R('restringe', (('origen', 'columna:%s.%s.%s' % (k[1], k[2], c)), ('destino', s)), dict(pos=pos), L)
        if k[4] == 'f' and k[7]: g.R('referencia', (('origen', tb), ('destino', 'tabla:%s.%s' % (k[6], k[7]))), dict(restriccion=k[3], columnas=k[5], columnas_destino=k[8], al_borrar=k[9]), L)
    for i, x in enumerate(C['indices']):
        if not ok(x[2]): continue
        s = 'indice:%s.%s' % (x[1], x[3]); L = 'indices[%d]' % i; g.E(s, L)
        for n, v in zip(('tabla', 'metodo', 'unico', 'primario', 'valido', 'parcial', 'definicion', 'comentario', 'columnas', 'de_restriccion'), x[2:3] + x[4:13]): g.P(s, n, v, L)
        g.P(s, 'nombre', x[3], L); g.P(s, 'esquema', x[1], L); g.R('define', (('origen', 'tabla:%s.%s' % (x[1], x[2])), ('destino', s)), {}, L)
    for i, q in enumerate(C['secuencias']):
        s = 'secuencia:%s.%s' % tuple(q[1:3]); L = 'secuencias[%d]' % i; g.E(s, L)
        for n, v in zip(('tipo', 'inicio', 'incremento', 'minimo', 'maximo', 'ciclica', 'propietaria'), q[3:10]): g.P(s, n, v, L)
    for i, x in enumerate(C['esquemas']): g.E('esquema:' + x, 'esquemas[%d]' % i)
    for i, x in enumerate(C['extensiones']): g.E('extension:' + x[0], 'extensiones[%d]' % i); g.P('extension:' + x[0], 'version', x[1], 'extensiones[%d]' % i)
    return g.o
def obs_registro(A, cap, sel=None):
    g = Gen(cap); tabla = {}
    for i, m in enumerate(A['modelos']):
        if sel is not None and m['tabla'] not in sel: continue
        s = 'modelo:' + m['nombre']; L = 'modelos[%d]' % i; g.E(s, L); tabla[m['nombre']] = m['tabla']
        for n in ('abstracto', 'auto', 'log_access', 'parent_store', 'transitorio', 'tabla', 'objetos_tabla'): g.P(s, n, m[n], L)
        if m['tabla'] and m['tabla'] != '_unknown': g.R('almacena_en', (('origen', s), ('destino', 'tabla:public.' + m['tabla'])), {}, L)
    for i, f in enumerate(A['campos']):
        if f['modelo'] not in tabla: continue
        s = 'campo:%s.%s' % (f['modelo'], f['nombre']); L = 'campos[%d]' % i; g.E(s, L)
        for n, v in f.items():
            if n not in ('modelo', 'nombre', 'ondelete', 'comodelo') or n in ('modelo',): g.P(s, {'tipo_columna': 'tipo_columna'}.get(n, n), v, L)
        g.P(s, 'ondelete_efectivo', f['ondelete'], L); g.P(s, 'comodelo', f['comodelo'], L)
        g.R('declarado_en', (('origen', s), ('destino', 'modelo:' + f['modelo'])), {}, L)
        if f['comodelo']: g.R('apunta_a', (('origen', s), ('destino', 'modelo:' + f['comodelo'])), {}, L)
        if f['almacenado'] and f['tipo'] not in ('many2many', 'one2many') and tabla[f['modelo']] not in (None, '_unknown'):
            g.R('almacena_columna', (('origen', s), ('destino', 'columna:public.%s.%s' % (tabla[f['modelo']], f['nombre']))), {}, L)
        if f['tipo'] == 'many2many' and f['relacion']:
            g.R('relacion_m2m', (('campo', s), ('tabla', 'tabla:public.' + f['relacion']), ('modelo_origen', 'modelo:' + f['modelo']), ('modelo_destino', 'modelo:' + (f['comodelo'] or '?'))), dict(columna1=f['columna1'], columna2=f['columna2']), L)
    return g.o
def obs_metadatos(B, cap, mods=None):
    g = Gen(cap)
    for i, r in enumerate(B['ir_model_fields']):
        if mods is not None and r[0] not in mods: continue
        s = 'fila_campo:%s.%s' % (r[0], r[1]); L = 'ir_model_fields[%d]' % i; g.E(s, L)
        for n, v in zip(('ttype', 'relation', 'relation_table', 'column1', 'column2', 'on_delete', 'store', 'required', 'index', 'state'), r[2:12]): g.P(s, n, v, L)
        g.R('reflejado_en', (('origen', 'campo:%s.%s' % (r[0], r[1])), ('destino', s)), {}, L)
    for i, r in enumerate(B['ir_model_constraint']):
        if mods is not None and r[2] not in mods: continue
        s = 'fila_restriccion:%s' % r[0]; L = 'ir_model_constraint[%d]' % i; g.E(s, L)
        for n, v in zip(('nombre', 'tipo', 'modelo', 'modulo'), r): g.P(s, n, v, L)
    for i, r in enumerate(B['ir_model_inherit']):
        if mods is not None and (r[0] not in mods or r[1] not in mods): continue
        g.R('hereda', (('origen', 'modelo:' + r[0]), ('destino', 'modelo:' + r[1])), dict(campo=r[2]), 'ir_model_inherit[%d]' % i)
    return g.o
def obs_relacional(T, cap, mods=None):
    g = Gen(cap)
    for i, f in enumerate(T['fields']):
        if mods is not None and f['model'] not in mods: continue
        s = 'campo:%s.%s' % (f['model'], f['name']); L = 'fields[%d]' % i; g.E(s, L)
        for n, k in (('tipo', 'type'), ('comodelo', 'comodel'), ('nombre_inversa', 'inverse_name'), ('heredado', 'inherited'), ('ondelete_efectivo', 'ondelete'), ('almacenado', 'store'), ('requerido', 'required'), ('relacion', 'relation'), ('company_dependent', 'company_dependent'), ('modulos', 'modules')): g.P(s, n, f[k], L)
        if f['type'] == 'one2many' and f['comodel'] and f['inverse_name']:
            g.R('inversa_de', (('origen', s), ('destino', 'campo:%s.%s' % (f['comodel'], f['inverse_name']))), {}, L)
    return g.o
def construir(raiz_fraccion=1.0, rev='A', n=1, fuentes=('registro', 'metadatos', 'fisico', 'relacional'), mut_fisico=None):
    D = {f: cargar(f, n) for f in fuentes}
    if mut_fisico and 'fisico' in D: D['fisico'] = (mut_fisico(D['fisico'][0]), D['fisico'][1] + '+mut', D['fisico'][2])
    sel = seleccion({k: cargar(k, 1) for k in ('fisico', 'registro')}, raiz_fraccion) if raiz_fraccion < 1.0 else None   # la selección usa siempre las capturas n=1: mismo subconjunto para cualquier acto
    K, O = [], []
    for f in fuentes:
        data, sha, arch = D[f]; cap = captura(f, n, rev, data, sha, arch); K.append(cap)
        if f == 'fisico': O += obs_fisico(data, cap, sel and sel['tablas'])
        elif f == 'registro': O += obs_registro(data, cap, sel and sel['tablas'])
        elif f == 'metadatos': O += obs_metadatos(data, cap, sel and sel['modelos'])
        else: O += obs_relacional(data, cap, sel and sel['modelos'])
    return K, O
def seleccion(D, fr):
    """Subconjunto coherente: tablas elegidas por orden hash estable, con sus destinos de FK a un salto; los modelos son los que se almacenan en ellas."""
    C = D['fisico'][0]; tabs = sorted({r[2] for r in C['relaciones']}, key=lambda t: H(t.encode())); fk = {}
    for k in C['restricciones']:
        if k[4] == 'f' and k[7]: fk.setdefault(k[2], set()).add(k[7])
    def cierre(n):
        S = set(tabs[:n])
        for t in list(S): S |= fk.get(t, set())  # un salto: las referencias salientes no quedan colgando
        return S
    lo, hi = 1, len(tabs)
    while lo < hi:
        mid = (lo + hi) // 2
        if len(cierre(mid)) >= fr * len(tabs): hi = mid
        else: lo = mid + 1
    S = cierre(lo)
    A = D['registro'][0]; modelos = {m['nombre'] for m in A['modelos'] if m['tabla'] in S}
    return dict(tablas=S, modelos=modelos)
def sintetico(nombre):
    """Datos sintéticos de desarrollo (B07, B15, B16, B17, B18), como observaciones de un acto de captura propio."""
    p = RAIZ / 'INV-00.04.01/Benchmark_datos' / (nombre + '_sintetico.json'); b = p.read_bytes(); d = json.loads(b)
    cap = captura('sintetico_' + nombre, 1, 'A' if nombre == 'B16' else 'S', dict(version='sintetico'), H(b), p.relative_to(RAIZ).as_posix(), inst='inst:lab20' if nombre == 'B16' else 'inst:sintetica'); cap['cobertura'] = {}; g = Gen(cap)   # B16 AMPLÍA la instalación existente: misma identidad local (v3: la instalación forma parte de la identidad)
    if nombre == 'B18':
        for i, r in enumerate(d['relaciones']): g.E('tabla:%s.%s' % (r['esquema'], r['nombre']), 'relaciones[%d]' % i)
        for i, r in enumerate(d['restricciones']): g.E('restriccion:%s.%s.%s' % (r['esquema'], r['tabla'], r['nombre']), 'restricciones[%d]' % i)
    elif nombre == 'B07':
        como = {}
        for k, v in d['inversas'].items():
            ma, mb = k.rsplit('.', 1)[0], v.rsplit('.', 1)[0]; como[(ma, k.rsplit('.', 1)[1])] = mb; como[(mb, v.rsplit('.', 1)[1])] = ma
        for m, fs in d['modelos'].items():
            for f in fs: g.E('campo:%s.%s' % (m, f), m)
        for c, v in d['campos_calculados'].items():
            m = c.rsplit('.', 1)[0]; g.E('campo:' + c, c)
            for pos, dep in enumerate(v['depends']):
                ruta = dep.split('.'); tgt = m
                for f1 in ruta[:-1]:
                    g.R('disparo', (('origen', 'campo:%s.%s' % (tgt, f1)), ('destino', 'campo:' + c)), {}, c); tgt = como[(tgt, f1)]
                fc = 'campo:%s.%s' % (tgt, ruta[-1]); g.R('calculo', (('origen', fc), ('destino', 'campo:' + c)), dict(pos=pos), c); g.R('disparo', (('origen', fc), ('destino', 'campo:' + c)), {}, c)
    elif nombre == 'B16':
        for i, e in enumerate(d['entidades']):
            s = 'vista:' + e['id'].split(':')[1]; g.E(s, 'entidades[%d]' % i)
            for pr in d['propiedades']: g.P(s, pr, e[pr] if pr in e else None, 'entidades[%d]' % i)
            g.R('afecta', (('origen', s), ('destino', 'modelo:' + e['modelo'])), {}, 'entidades[%d]' % i)
    elif nombre == 'B15':
        for i, p_ in enumerate(d['secuencia']):
            s = 'paso:op1.%d' % p_['paso']; g.E(s, 'secuencia[%d]' % i)
            for k, v in p_.items(): g.P(s, k, v, 'secuencia[%d]' % i)
    elif nombre == 'B17':
        for c in d['casos']:
            for j, w in enumerate(c['ventanas']): 
                g.E('captura_t:%s%d' % (c['id'], j), c['id']); g.P('captura_t:%s%d' % (c['id'], j), 'ventana', w, c['id']); g.P('captura_t:%s%d' % (c['id'], j), 'modo', c['modo'], c['id'])
            for ev in c['registro_de_eventos']: g.E('evento:%s' % c['id'], c['id']); g.P('evento:%s' % c['id'], 't', ev['t'], c['id'])
    return [cap], g.o
