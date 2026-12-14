"""Verificador determinista (sin LLM). Uso: python -B verificar_registro.py [--dir DIR] [--sellados]. Salida: líneas 'ERROR <código> <detalle>'; rc 1 si hay algún ERROR."""
import sys, re, csv, json, argparse, pathlib, collections, subprocess
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import comun as C
ap = argparse.ArgumentParser(); ap.add_argument('--dir', default=str(pathlib.Path(__file__).resolve().parent)); ap.add_argument('--sellados', action='store_true'); ap.add_argument('--procedencia-obligatoria', action='store_true', help='toda relación debe llevar procedencia (registro real)'); A = ap.parse_args(); D = pathlib.Path(A.dir)
ERR = []; AVISOS = []
def err(c, d): ERR.append((c, d)); print('ERROR %s %s' % (c, d))
def carga(f):
    p = D / f
    if not p.exists(): err('E-ESQUEMA', 'falta el archivo ' + f); return []
    try: return [json.loads(l) for l in p.read_text(encoding='utf-8').splitlines() if l.strip()]
    except Exception as e: err('E-ESQUEMA', '%s no es JSON Lines válido: %s' % (f, e)); return []
ES = json.loads((D / 'esquema_v1.json').read_text(encoding='utf-8')); EN = ES['enums']; COM = ES['comunes']
FICH = {'K': 'K.jsonl', 'Q': 'Q.jsonl', 'QP': 'Q_posteriores.jsonl', 'QS': 'QS.jsonl', 'H': 'H.jsonl', 'REQ': 'REQ.jsonl', 'protocolo': 'protocolo.jsonl', 'evidencia': 'evidencia.jsonl'}
DAT = {k: carga(f) for k, f in FICH.items()}; REL = carga('relaciones.jsonl')
def nulos(o, ruta):
    if o is None: err('E-DESCONOCIDO-FORMA', ruta + ' es null'); return
    if isinstance(o, str) and o == '': err('E-DESCONOCIDO-FORMA', ruta + ' es una cadena vacía'); return
    if isinstance(o, dict):
        if o.get('estado') == 'desconocido' and (set(o) != {'estado', 'motivo'} or not isinstance(o.get('motivo'), str) or not o['motivo']): err('E-DESCONOCIDO-FORMA', ruta + ' con forma de desconocido inválida')
        for k, v in o.items(): nulos(v, ruta + '.' + k)
    elif isinstance(o, list):
        for i, v in enumerate(o): nulos(v, '%s[%d]' % (ruta, i))
claves = collections.Counter(); idx = set()
def revisa_proc(ent, ps, minimo):
    if not isinstance(ps, list) or (minimo and not ps): err('E-REL-SIN-PROC' if ent.startswith('REL-') else 'E-ESQUEMA', '%s sin procedencia' % ent); return
    for p in ps:
        if not isinstance(p, dict) or set(p) != {'archivo', 'linea', 'sha256'} or not isinstance(p['linea'], int) or p['linea'] < 0: err('E-ESQUEMA', '%s procedencia con forma inválida' % ent); continue
        if not (C.RAIZ / p['archivo']).exists(): err('E-PROC-ARCHIVO', '%s → %s' % (ent, p['archivo'])); continue
        if C.hash_ruta(p['archivo']) != p['sha256']: err('E-PROC-HASH', '%s → %s' % (ent, p['archivo']))
def linea_fuente(p):
    try: return C.lineas(p['archivo'])[p['linea'] - 1]
    except Exception: return None
for tf, L in DAT.items():
    tipo = {'QP': 'Q', 'QS': 'QS'}.get(tf, tf); req = ES['tipos'][tipo]['requeridos']
    for e in L:
        cl = e.get('clave', '?'); nulos(e, cl)
        faltan = [c for c in COM + req if c not in e]
        if faltan: err('E-ESQUEMA', '%s sin campos %s' % (cl, faltan)); continue
        if e['tipo'] != tipo: err('E-ESQUEMA', '%s tipo %s ≠ %s' % (cl, e['tipo'], tipo))
        if e['schema_version'] != ES['schema_version']: err('E-ESQUEMA', '%s schema_version inválida' % cl)
        for c, en in (('estado_definicion', 'estado_definicion'), ('visibilidad', 'visibilidad')):
            if e[c] not in EN[en]: err('E-ESQUEMA', '%s %s inválido' % (cl, c))
        if tipo == 'K':
            for c in ('resultado_hipotesis', 'disponibilidad_evidencia'):
                if e[c] not in EN[c]: err('E-ESQUEMA', '%s %s inválido' % (cl, c))
        if tipo == 'Q' and e['origen'] not in EN['origen_q']: err('E-ESQUEMA', '%s origen inválido' % cl)
        claves[cl] += 1; idx.add((tipo, cl)); revisa_proc(cl, e['procedencia'], True)
        if 'definiciones' in e:
            if e['estado_definicion'] == 'definido' and not e['definiciones']: err('E-DEF-SIN-FUENTE', cl + ' definido sin texto de definición')
            if e['estado_definicion'] == 'pendiente_de_recuperar' and e['definiciones']: err('E-DEF-SIN-FUENTE', cl + ' pendiente con definiciones')
            for d in e['definiciones']:
                j = d.get('procedencia_indice'); 
                if not isinstance(j, int) or not 0 <= j < len(e['procedencia']): err('E-ESQUEMA', cl + ' procedencia_indice inválido'); continue
                src = linea_fuente(e['procedencia'][j])
                if src is None or C.redactar(src)[0] != d.get('texto'): err('E-TEXTO-ALTERADO', '%s definición %d' % (cl, j))
        if tipo == 'K' and e['procedencia']:
            src = linea_fuente(e['procedencia'][0]); cel = C.partir_celdas(src) if src else None
            if cel is None or [C.redactar(c)[0] for c in cel] != e['celdas']: err('E-TEXTO-ALTERADO', cl + ' celdas ≠ fuente')
            elif cel[0] != cl: err('E-CORRESP-K', '%s no coincide con la fila fuente %s' % (cl, cel[0]))
        if tipo in ('protocolo', 'evidencia') and (C.RAIZ / e['ruta']).exists() and C.hash_ruta(e['ruta']) != e['sha256']: err('E-PROC-HASH', cl + ' sha256 de la ruta')
for c, n in claves.items():
    if n > 1: err('E-CLAVE-DUP', '%s aparece %d veces' % (c, n))
# correspondencia 1:1 con las fuentes (extracción independiente)
corp = [(f, C.lineas(f)) for f in C.md_corpus()]
kf = {m.group(1) for l in C.lineas('KNOWLEDGE_REGISTER.md') for m in [re.match(r'^\|(K\d+)\|', l)] if m}
def comp(cod, esp, real, nombre):
    c = collections.Counter(real)
    for x in sorted(set(esp) - set(c)): err(cod, '%s falta %s' % (nombre, x))
    for x in sorted(set(c) - set(esp)): err(cod, '%s sobra %s' % (nombre, x))
comp('E-CORRESP-K', kf, [e['clave'] for e in DAT['K']], 'K')
qs = {int(m) for _, ls in corp for l in ls for m in re.findall(r'(?<![\w-])Q0*(\d{1,3})\b(?!-)', l)}
qr = [e['numero'] for e in DAT['Q'] if e.get('origen') == 'historica']
comp('E-CORRESP-Q', qs, qr, 'Q'); 
for e in DAT['Q']:
    if e.get('origen') != 'historica': err('E-CORRESP-Q', '%s en Q.jsonl no es histórica' % e.get('clave'))
comp('E-CORRESP-Q', {m for _, ls in corp for l in ls for m in re.findall(r'\bQ-S\d+\b', l)}, [e['clave'] for e in DAT['QS']], 'Q-S')
comp('E-CORRESP-Q', {m for _, ls in corp for l in ls for m in re.findall(r'\bQ-M10-\d+\b', l)}, [e['clave'] for e in DAT['QP']], 'Q-M10')
for e in DAT['QP']:
    if e.get('origen') != 'posterior_M10': err('E-CORRESP-Q', '%s en Q_posteriores.jsonl no es posterior' % e.get('clave'))
comp('E-CORRESP-REQ', {m for _, ls in corp for l in ls for m in re.findall(r'\bREQ-[A-Z0-9]+-\d+[a-z]?\b', l)}, [e['clave'] for e in DAT['REQ']], 'REQ')
# sin reclasificación
cl = {r['K']: r for r in csv.DictReader(open(C.RAIZ / 'INV-01.01.10.06/Consolidacion/Clasificacion_K.csv', encoding='utf-8'), delimiter=';')}
for e in DAT['K']:
    r = cl.get(e.get('clave'))
    if r and (e.get('clase'), e.get('nivel_declarado'), e.get('resultado_hipotesis'), e.get('disponibilidad_evidencia')) != (r['clase_exclusiva'], r['nivel_declarado'], r['resultado_hipotesis'], r['disponibilidad_evidencia']): err('E-RECLASIF', e['clave'])
# relaciones
RT = ES['relaciones']['tipos']; rids = collections.Counter(); grafo = collections.defaultdict(set); sinproc = 0
for r in REL:
    rid = r.get('rel_id', '?'); nulos(r, rid)
    if any(c not in r for c in ES['relaciones']['requeridos']): err('E-ESQUEMA', '%s relación sin campos requeridos' % rid); continue
    rids[rid] += 1
    if r['schema_version'] != ES['schema_version']: err('E-ESQUEMA', rid + ' schema_version')
    t = RT.get(r['tipo'])
    if t is None: err('E-ESQUEMA', '%s tipo desconocido %s' % (rid, r['tipo'])); continue
    revisa_proc(rid, r['procedencia'], A.procedencia_obligatoria); sinproc += not r['procedencia']
    if r['origen'].get('tipo') not in t['origen'] or r['destino'].get('tipo') not in t['destino']: err('E-ESQUEMA', '%s tipos de extremo no admitidos para %s' % (rid, r['tipo']))
    for lado in ('origen', 'destino'):
        x = r[lado]
        if x.get('resuelto') is False:
            if x.get('motivo') not in ('ambigua', 'inexistente_en_inventario') or not isinstance(x.get('candidatos'), list) or any((x['tipo'], c) not in idx for c in x['candidatos']): err('E-ESQUEMA', '%s extremo no resuelto mal declarado' % rid)
        elif (x.get('tipo'), x.get('clave')) not in idx: err('E-REF-INVALIDA', '%s %s → %s %s' % (rid, lado, x.get('tipo'), x.get('clave')))
    if t['ciclos'] == 'prohibidos' and 'clave' in r['origen'] and 'clave' in r['destino'] and r['destino'].get('resuelto') is not False: grafo[(r['tipo'], r['origen']['tipo'], r['origen']['clave'])].add((r['tipo'], r['destino']['tipo'], r['destino']['clave']))
for c, n in rids.items():
    if n > 1: err('E-CLAVE-DUP', 'rel_id %s aparece %d veces' % (c, n))
estado = {}
def dfs(n, cam):
    estado[n] = 1
    for m in sorted(grafo.get(n, ())):
        if estado.get(m) == 1: err('E-CICLO-PROHIBIDO', ' → '.join(x[2] for x in cam + [n, m]) + ' (' + n[0] + ')'); continue
        if m not in estado: dfs(m, cam + [n])
    estado[n] = 2
for n in sorted(grafo): 
    if n not in estado: dfs(n, [])
# contenido privado
for f in sorted(D.glob('*.jsonl')) + [D / 'cobertura.json']:
    if f.exists() and C.PRIVADO.search(f.read_text(encoding='utf-8')): err('E-PRIVADO', '%s contiene «%s»' % (f.name, C.PRIVADO.search(f.read_text(encoding='utf-8')).group(0)))
if sinproc and not A.procedencia_obligatoria: print('AVISO %d relaciones sin procedencia (permitido por el control C02/C03 congelado; el importador siempre la incluye)' % sinproc)
if A.sellados:
    r = subprocess.run(['git', '-C', str(C.RAIZ), 'diff', '--quiet', '114e9e0', '--', 'INV-01.01.10.05']); 
    if r.returncode: err('E-SELLADOS', 'INV-01.01.10.05 difiere de 114e9e0')
    else: print('OK sellados INV-01.01.10.05 sin cambios desde 114e9e0')
print('RESUMEN errores=%d' % len(ERR)); sys.exit(1 if ERR else 0)
