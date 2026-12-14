"""Importador determinista (sin LLM). Uso: python -B importar_registro.py [--salida DIR]. El registro es derivado; los documentos originales siguen siendo la fuente de autoridad."""
import sys, re, csv, json, collections, pathlib, argparse
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import comun as C
SV = '1.0'
ap = argparse.ArgumentParser(); ap.add_argument('--salida', default=str(pathlib.Path(__file__).resolve().parent)); SAL = pathlib.Path(ap.parse_args().salida); SAL.mkdir(parents=True, exist_ok=True)
CORPUS = C.md_corpus()
def base(tipo, clave, procs, estado, **kw): return dict(tipo=tipo, id=clave, clave=clave, schema_version=SV, procedencia=procs, estado_definicion=estado, visibilidad='publica', **kw)
def desconocido(m): return {'estado': 'desconocido', 'motivo': m}
def primera(rx):
    for f in CORPUS:
        for i, l in enumerate(C.lineas(f), 1):
            if re.search(rx, l): return f, i
RQ = r'(?<![\w-])Q0*(\d{1,3})\b(?!-)'; RR = r'\bREQ-[A-Z0-9]+-\d+[a-z]?\b'
def qk(n): return 'Q%02d' % n if n < 10 else 'Q%d' % n
# ---- K
csvk = {r['K']: r for r in csv.DictReader(open(C.RAIZ / 'INV-01.01.10.06/Consolidacion/Clasificacion_K.csv', encoding='utf-8'), delimiter=';')}
KFILE = 'KNOWLEDGE_REGISTER.md'; K = []; Kl = {}
for i, l in enumerate(C.lineas(KFILE), 1):
    m = re.match(r'^\|(K\d+)\|', l)
    if not m: continue
    cel = C.partir_celdas(l); cr = [C.redactar(c) for c in cel]; r = csvk[m.group(1)]
    enl = [{'celda': j, 'destino': (d if t != 'no_publicado' else C.MARCA_EXTERNA), 'clase': t} for j, c in enumerate(cel) for d, t in C.enlaces(c)]
    lim = cr[4][0] if len(cel) > 4 else desconocido('la fila no tiene columna Límite en el documento original')
    K.append(base('K', m.group(1), [C.proc(KFILE, i)], 'definido', celdas=[c for c, _ in cr], nivel_declarado=r['nivel_declarado'], clase=r['clase_exclusiva'], resultado_hipotesis=r['resultado_hipotesis'], disponibilidad_evidencia=r['disponibilidad_evidencia'], limite=lim, enlaces=enl, redacciones=sum(n for _, n in cr))); Kl[m.group(1)] = (i, cel)
# ---- Q, QS, REQ, H
def definiciones(rx_fila, ident):
    d = collections.defaultdict(list)
    for f in CORPUS:
        for i, l in enumerate(C.lineas(f), 1):
            m = re.match(rx_fila, l)
            if m: d[ident(m)].append((f, i, l))
    return d
def con_defs(tipo, clave, dfs, rx_pri, **kw):
    if dfs:
        return base(tipo, clave, [C.proc(f, i) for f, i, _ in dfs], 'definido', definiciones=[{'texto': C.redactar(t)[0], 'procedencia_indice': j} for j, (_, _, t) in enumerate(dfs)], **kw)
    f, i = primera(rx_pri); return base(tipo, clave, [C.proc(f, i)], 'pendiente_de_recuperar', definiciones=[], **kw)
qd = definiciones(r'^\|\s*Q(\d+)\b', lambda m: int(m.group(1))); qsd = definiciones(r'^\|\s*(Q-S\d+)\b', lambda m: m.group(1))
reqd = definiciones(r'.*?\*\*(REQ-[A-Z0-9]+-\d+[a-z]?)\*\*', lambda m: m.group(1)); reqd2 = collections.defaultdict(list)
for f in CORPUS:
    for i, l in enumerate(C.lineas(f), 1):
        for m in re.finditer(r'\*\*(' + RR[2:-2] + r')\*\*', l): reqd2[m.group(1)].append((f, i, l))
allq = collections.defaultdict(set)
for f in CORPUS:
    for l in C.lineas(f):
        for m in re.finditer(RQ, l): allq[int(m.group(1))].add(m.group(0))
Q = [con_defs('Q', qk(n), qd.get(n, []), r'(?<![\w-])Q0*%d\b(?!-)' % n, origen='historica', numero=n, variantes_textuales=sorted(allq[n])) for n in sorted(allq)]
QS_ids = sorted({m for f in CORPUS for l in C.lineas(f) for m in re.findall(r'\bQ-S\d+\b', l)})
QS = [con_defs('QS', q, qsd.get(q, []), re.escape(q) + r'\b', variantes_textuales=[q]) for q in QS_ids]
req_ids = sorted({m for f in CORPUS for l in C.lineas(f) for m in re.findall(RR, l)})
cit = collections.defaultdict(set)
for f in CORPUS:
    for l in C.lineas(f):
        for m in re.findall(RR, l): cit[m].add(f)
REQ = [con_defs('REQ', r, reqd2.get(r, []), re.escape(r), citado_en=sorted(cit[r])) for r in req_ids]
ADEN = 'INV-01.01.10.07/Adenda_1_cierre_tecnico.md'; QP = []
for i, l in enumerate(C.lineas(ADEN), 1):
    m = re.match(r'^- \*\*(Q-M10-(\d+))\*\*', l)
    if m: QP.append(base('Q', m.group(1), [C.proc(ADEN, i)], 'definido', origen='posterior_M10', numero='M10-' + m.group(2), definiciones=[{'texto': C.redactar(l)[0], 'procedencia_indice': 0}], variantes_textuales=[m.group(1)]))
H = {}
rxh = r'^(?:\|\s*|\*\*|#+\s*|-\s*\*{0,2})(H\d+[a-z]?)\b'
for f in CORPUS:
    for i, l in enumerate(C.lineas(f), 1):
        m = re.match(rxh, l)
        if m: H.setdefault((str(pathlib.PurePosixPath(f).parent), m.group(1)), []).append((f, i, l))
Hl = [con_defs('H', c + '::' + h, d, r'x^', carpeta=c) for (c, h), d in sorted(H.items())]
hdef = {h for _, h in H}; hall = {m for f in CORPUS for l in C.lineas(f) for m in re.findall(r'(?<![\w-])H\d{1,2}[a-z]?\b', l)}
for h in sorted(hall - hdef):
    f, i = primera(r'(?<![\w-])' + re.escape(h) + r'\b'); Hl.append(base('H', '?::' + h, [C.proc(f, i)], 'pendiente_de_recuperar', carpeta='?', definiciones=[]))
PROT = [base('protocolo', 'PROT:' + p, [C.proc(p, 0)], 'definido', ruta=p, sha256=C.hash_ruta(p)) for p in C.rastreados() if re.match(r'Protocolo[^/]*\.md$', p.rsplit('/', 1)[-1])]
evr = sorted({urld for _, c in Kl.values() for d, t in C.enlaces(c[3]) if t == 'archivo' for urld in [__import__('urllib.parse').parse.unquote(d.split('#')[0]).strip().rstrip('/')]})
EV = [base('evidencia', 'EV:' + e, [C.proc(e, 0)], 'definido', ruta=e, sha256=C.hash_ruta(e)) for e in evr]
# ---- relaciones
ent = {(e['tipo'], e['clave']) for L in (K, Q, QS, REQ, Hl, PROT, EV) for e in L}; hids = collections.defaultdict(list)
for e in Hl: hids[e['clave'].split('::')[1]].append(e['clave'])
def ext(tipo, clave, num=None):
    if (tipo, clave) in ent: return {'tipo': tipo, 'clave': clave}
    return {'tipo': tipo, 'id': clave, 'resuelto': False, 'motivo': 'inexistente_en_inventario', 'candidatos': []}
def toks(t):
    out = []
    for m in re.finditer(r'(?<![\w-])K(\d{1,3})(?:\s*[–-]\s*K?(\d{1,3}))?\b', t):
        a, b = int(m.group(1)), int(m.group(2) or m.group(1)); rg = range(a, b + 1) if 0 < b - a <= 60 else [a] + ([b] if m.group(2) else [])
        out += [('K', 'K%02d' % n if n < 10 else 'K%d' % n) for n in rg]
    for m in re.finditer(RQ.replace(r'\b(?!-)', r'(?:\s*[–-]\s*Q?(\d{1,3}))?\b(?!-)'), t):
        a, b = int(m.group(1)), int(m.group(2) or m.group(1)); rg = range(a, b + 1) if 0 < b - a <= 60 else [a] + ([b] if m.group(2) else [])
        out += [('Q', qk(n)) for n in rg]
    out += [('QS', q) for q in re.findall(r'\bQ-S\d+\b', t)] + [('REQ', r) for r in re.findall(RR, t)]
    return list(dict.fromkeys(out))
rel = {}
def r_(tipo, o, d, archivo, linea):
    if o == d: return
    rel.setdefault((tipo, o, json.dumps(d, sort_keys=True), archivo, linea), None)
for e in K:
    i, cel = Kl[e['clave']]; o = ('K', e['clave'])
    for tp, c in {x for j, c in enumerate(cel) if j >= 1 for x in toks(c)}: r_('cita', o, ext(tp, c), KFILE, i)
    for d, t in C.enlaces(cel[3]):
        if t == 'archivo': r_('evidenciada_por', o, ext('evidencia', 'EV:' + __import__('urllib.parse').parse.unquote(d.split('#')[0]).strip().rstrip('/')), KFILE, i)
    if e['resultado_hipotesis'] == 'refutada':
        for h in sorted({h for c in cel for h in re.findall(r'(?<![\w-])H\d{1,2}[a-z]?\b', c)}):
            cand = sorted(hids.get(h, [])); r_('refuta', o, ext('H', cand[0]) if len(cand) == 1 else {'tipo': 'H', 'id': h, 'resuelto': False, 'motivo': 'ambigua' if cand else 'inexistente_en_inventario', 'candidatos': cand}, KFILE, i)
dep = False
for i, l in enumerate(C.lineas('OPEN_QUESTIONS.md'), 1):
    if re.match(r'^\|ID', l): dep = 'Depende de' in l
    m = re.match(r'^\|\s*Q(\d+)\b', l)
    if not m: continue
    o = ('Q', qk(int(m.group(1)))); cel = C.partir_celdas(l)
    for j, c in enumerate(cel):
        if j == 0: continue
        for tp, cl in toks(c):
            if tp in ('K', 'Q') and dep and j == 1: r_('depende_de', o, ext(tp, cl), 'OPEN_QUESTIONS.md', i)
            else: r_('cita', o, ext(tp, cl), 'OPEN_QUESTIONS.md', i)
for rid, dfs in reqd2.items():
    for f, i, l in dfs:
        if len({x for x in re.findall(r'\*\*(' + RR[2:-2] + r')\*\*', l)}) == 1:
            for tp, cl in toks(re.sub(RR, '', l)):
                if tp in ('K', 'Q'): r_('requisito_origen', ('REQ', rid), ext(tp, cl), f, i)
RELS = []
for n, k in enumerate(sorted(rel), 1):
    tipo, o, d, f, i = k; RELS.append({'rel_id': 'REL-%06d' % n, 'tipo': tipo, 'origen': {'tipo': o[0], 'clave': o[1]}, 'destino': json.loads(d), 'procedencia': [C.proc(f, i)], 'schema_version': SV})
# ---- salida
def w(nombre, filas): (SAL / nombre).write_text(''.join(json.dumps(x, ensure_ascii=False, sort_keys=True) + '\n' for x in filas), encoding='utf-8', newline='\n')
for nombre, L in (('K.jsonl', K), ('Q.jsonl', Q), ('Q_posteriores.jsonl', QP), ('QS.jsonl', QS), ('H.jsonl', Hl), ('REQ.jsonl', REQ), ('protocolo.jsonl', PROT), ('evidencia.jsonl', EV), ('relaciones.jsonl', RELS)): w(nombre, L)
cnt = lambda L, f: sum(1 for e in L if f(e))
nr = [r for r in RELS if r['destino'].get('resuelto') is False]
cob = {'schema_version': SV, 'fuente_de_verdad': 'documentos originales; este registro es derivado', 'entidades': {'K': len(K), 'Q_historicas': len(Q), 'Q_posteriores_M10': len(QP), 'Q-S': len(QS), 'REQ': len(REQ), 'H_recuperadas': len(Hl), 'protocolos': len(PROT), 'evidencias': len(EV)},
       'historicas_K_Q_REQ': len(K) + len(Q) + len(REQ),
       'definiciones': {t: {'definido': cnt(L, lambda e: e['estado_definicion'] == 'definido'), 'pendiente_de_recuperar': cnt(L, lambda e: e['estado_definicion'] == 'pendiente_de_recuperar')} for t, L in (('K', K), ('Q', Q), ('Q-S', QS), ('REQ', REQ), ('H', Hl))},
       'Q_con_fila_en_OPEN_QUESTIONS': sum(1 for e in Q if any(p['archivo'] == 'OPEN_QUESTIONS.md' for p in e['procedencia']) and e['estado_definicion'] == 'definido'),
       'K': {'sin_columna_limite': cnt(K, lambda e: isinstance(e['limite'], dict)), 'con_redacciones': cnt(K, lambda e: e['redacciones'] > 0), 'redacciones_total': sum(e['redacciones'] for e in K), 'enlaces_por_clase': dict(collections.Counter(x['clase'] for e in K for x in e['enlaces']))},
       'relaciones': {'total': len(RELS), 'por_tipo': dict(collections.Counter(r['tipo'] for r in RELS)), 'no_resueltas': len(nr), 'no_resueltas_por_motivo': dict(collections.Counter(r['destino']['motivo'] for r in nr))},
       'H': {'carpetas_con_definicion_heuristica': len({c for c, _ in H}), 'ids_distintos': len(hall), 'ids_sin_posicion_de_definicion': sorted(hall - hdef), 'limite': 'No hay inventario autoritativo de H. La identidad (carpeta, id) y la posición de definición se infieren por patrón de línea; las líneas de informes y matrices pueden ser referencias y no definiciones.'},
       'limitaciones': ['Las referencias a H no se resuelven (el mismo id se reutiliza entre fases); solo se enlazan las hipótesis refutadas citadas en su fila.', 'Las filas Q-S no generan relaciones (tipo de origen no admitido por el esquema v1).', 'Los REQ definidos varios por línea no generan requisito_origen.', 'Q sin fila propia en OPEN_QUESTIONS quedan pendiente_de_recuperar; no se completan.', 'La procedencia lleva el SHA-256 normalizado a fin de línea LF del documento fuente; si el documento cambia el registro debe regenerarse.']}
(SAL / 'cobertura.json').write_text(json.dumps(cob, ensure_ascii=False, sort_keys=True, indent=1) + '\n', encoding='utf-8', newline='\n')
print(json.dumps({k: cob[k] for k in ('entidades', 'historicas_K_Q_REQ', 'definiciones', 'relaciones')}, ensure_ascii=False))
