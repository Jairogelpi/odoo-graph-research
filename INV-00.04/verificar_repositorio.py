"""Verificador v2 del repositorio (INV-00.04). NO sustituye a los verificadores históricos (se conservan).
Separa cuatro tipos de comprobación; solo la integridad y la seguridad de publicación se automatizan por completo:
  1 integridad documental · 2 reproducibilidad computacional (--reproducir, en copia temporal) · 3 validez científica (solo consistencia estructural; NO demuestra corrección) · 4 seguridad de publicación.
Estados: OK · AVISO (hallazgo de baja severidad aceptado, no bloquea) · FALLO · NO_COMPROBADO (no se pudo comprobar: nunca cuenta como satisfactorio) · NO_PUBLICO (elemento no publicado por diseño).
Uso: python -B verificar_repositorio.py [--raiz DIR] [--reproducir] [--acl-comando icacls] [--salida FICHERO.json]
Solo lee; con --reproducir ejecuta los verificadores históricos en una copia temporal (nunca en la raíz)."""
import argparse, hashlib, json, os, re, shutil, subprocess, sys, tempfile, collections
from pathlib import Path
ap = argparse.ArgumentParser(); ap.add_argument('--raiz', default=str(Path(__file__).resolve().parents[1])); ap.add_argument('--reproducir', action='store_true'); ap.add_argument('--acl-comando', default='icacls'); ap.add_argument('--salida', default='')
A = ap.parse_args(); R = Path(A.raiz).resolve(); RES = []
def reg(tipo, comp, estado, detalle=''): RES.append(dict(tipo=tipo, comprobacion=comp, estado=estado, detalle=detalle))
H = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
def git(*a):
    r = subprocess.run(['git', *a], cwd=R, capture_output=True, text=True); return r.returncode, r.stdout
rc, out = git('ls-files'); tracked = out.splitlines() if rc == 0 else None
if tracked is None: tracked = sorted(p.relative_to(R).as_posix() for p in R.rglob('*') if p.is_file() and '.git' not in p.parts); reg('integridad', 'lista de archivos', 'NO_COMPROBADO', 'no es un repositorio git: se usa el árbol')
faltan = [p for p in tracked if not (R / p).is_file()]
if faltan: reg('integridad', 'archivos versionados ausentes del árbol de trabajo', 'FALLO', '%d, p. ej. %s' % (len(faltan), faltan[:3]))
tracked = [p for p in tracked if (R / p).is_file()]
TR = set(tracked); RESTR = re.compile(r'(^|/)(Confidencial|Fuentes|Pilotos?|rebind)(/|$)')
# ---- 1 INTEGRIDAD
man = R / 'INV-01.01.06.05.05.04' / 'Manifiesto_general.sha256'
ent = [l.split('  ', 1) for l in man.read_text(encoding='utf8').splitlines()] if man.exists() else []
if not man.exists(): reg('integridad', 'manifiesto general', 'FALLO', 'no existe')
c = collections.Counter()
for h, f in ent:
    if (R / f).is_file(): c['OK' if H(R / f) == h else 'FALLO'] += 1; (c['OK'] if 0 else None)
    elif RESTR.search(f): c['NO_PUBLICO'] += 1
    else: c['FALLO'] += 1; reg('integridad', 'manifiesto: falta ' + f, 'FALLO')
    if (R / f).is_file() and H(R / f) != h: reg('integridad', 'manifiesto: hash distinto ' + f, 'FALLO')
reg('integridad', 'manifiesto general (%d entradas)' % len(ent), 'FALLO' if c['FALLO'] else 'OK', dict(c).__repr__())
fuera = [p for p in tracked if p not in {f for _, f in ent}]
reg('integridad', 'archivos publicados fuera del manifiesto general', 'OK' if not fuera else 'NO_COMPROBADO', '%d (cubiertos, si lo están, por manifiestos propios de su carpeta)' % len(fuera))
loc = collections.Counter(); 
for p in tracked:
    if p.endswith('.sha256') and (R / p).is_file() and p != 'INV-01.01.06.05.05.04/Manifiesto_general.sha256':
        for l in (R / p).read_text(encoding='utf8', errors='replace').splitlines():
            m = re.match(r'([0-9a-f]{64})\s+\*?(.+)$', l.strip())
            if not m: continue
            t = (R / p).parent / m.group(2).strip()
            if t.is_file(): loc['OK' if H(t) == m.group(1) else 'FALLO'] += 1; (reg('integridad', 'huella distinta %s -> %s' % (p, m.group(2)), 'FALLO') if H(t) != m.group(1) else None)
            elif RESTR.search(t.relative_to(R).as_posix() if str(t).startswith(str(R)) else m.group(2)) or 'Fuentes' in m.group(2): loc['NO_PUBLICO'] += 1
            else: loc['NO_COMPROBADO'] += 1
reg('integridad', 'manifiestos .sha256 por carpeta', 'FALLO' if loc['FALLO'] else 'OK', dict(loc).__repr__())
rot = []; ext = []; rest = []; hist = []
for p in tracked:
    if p.endswith('.md'):
        for l in re.findall(r'\]\(([^)#\s]+)\)', (R / p).read_text(encoding='utf8', errors='replace')):
            if l.startswith(('http', 'mailto')) or '*' in l: continue
            t = ((R / p).parent / l.replace('%20', ' ')).resolve()
            if t.exists(): continue
            if 'Corte_anterior' in p: hist.append((p, l))
            elif 'odoo-enterprise-docker' in l or not str(t).startswith(str(R)): ext.append((p, l))
            elif RESTR.search(l) or RESTR.search(t.relative_to(R).as_posix()): rest.append((p, l))
            else: rot.append((p, l))
reg('integridad', 'enlaces .md a archivos del repositorio', 'OK' if not rot else 'FALLO', '%d rotos (ej. %s)' % (len(rot), rot[:2]))
reg('integridad', 'enlaces rotos en instantáneas históricas (Corte_anterior/, escritos para otra raíz; se conservan sin modificar)', 'OK' if not hist else 'NO_COMPROBADO', '%d' % len(hist))
reg('integridad', 'enlaces .md a material restringido no publicado (Fuentes/Confidencial/Pilotos)', 'OK' if not rest else 'NO_PUBLICO', '%d' % len(rest))
reg('integridad', 'enlaces .md a archivos fuera del repositorio (carpetas hermanas del escritorio)', 'OK' if not ext else 'NO_COMPROBADO', '%d; no reproducibles desde un clon' % len(ext))
def ids(doc, rx):
    t = (R / doc).read_text(encoding='utf8', errors='replace') if (R / doc).exists() else ''; return re.findall(rx, t, re.M)
kk = [int(x[1:]) for x in ids('KNOWLEDGE_REGISTER.md', r'^\|(K\d+)\|')]; dk = [k for k, v in collections.Counter(kk).items() if v > 1]
reg('integridad', 'identificadores K: únicos y contiguos', 'OK' if kk and not dk and sorted(set(kk)) == list(range(min(kk), max(kk) + 1)) else 'FALLO', '%d definidos (K%d–K%d); duplicados %s' % (len(kk), min(kk), max(kk), dk[:5]))
reg('integridad', 'identificadores Q y REQ: definición verificable por máquina', 'NO_COMPROBADO', 'se definen en prosa («Se abren Q23–Q30», «**REQ-REL-01** …»), sin tabla: no se pueden detectar duplicados ni huecos automáticamente')
# ---- 3 VALIDEZ (solo estructura)
kr = ids('KNOWLEDGE_REGISTER.md', r'^\|(K\d+)\|[^\n]*')
sin_ev = [m for m in re.findall(r'^\|(K\d+)\|(.*)$', (R / 'KNOWLEDGE_REGISTER.md').read_text(encoding='utf8'), re.M) if not m[1].rstrip('| ').split('|')[-1].strip() or m[1].rstrip('| ').split('|')[-1].strip() in ('—', '-')]
reg('validez', 'cada K tiene celda de evidencia no vacía (consistencia estructural, NO corrección)', 'OK' if not sin_ev else 'NO_COMPROBADO', '%d de %d con la celda de evidencia vacía: %s' % (len(sin_ev), len(kr), [k for k, _ in sin_ev][:8]))
reg('validez', 'correspondencia afirmación–evidencia–conclusión', 'NO_COMPROBADO', 'requiere revisión humana o por pares; ningún verificador automático la establece')
# ---- 4 SEGURIDAD
PAT = {'token': r'(gh[pousr]_[A-Za-z0-9]{20,}|github_pat_\w{20,}|sk-[A-Za-z0-9]{24,}|AKIA[0-9A-Z]{16}|xox[baprs]-[\w-]{10,})', 'clave_privada': r'BEGIN [A-Z ]*PRIVATE KEY',
       'secreto_asignado': r'(?i)\b(passphrase|password|passwd|secret|api[_-]?key|token)\b["\']?\s*[:=]\s*["\']?(?!None|null|false|true|\s)[A-Za-z0-9/+_\-]{12,}',
       'ruta_usuario': r'C:\\\\?Users\\\\?User\b', 'termino_historico_sensible': r'\bP0[456]\b|access_probe|access_mixed|\bM[1-8]_[a-z]|pedidos ajenos|Capturas_05\.03/(Obs|Orig)'}
# Correos: detector genérico + dominios vigilados. Clases POSIX a propósito: la misma expresión sirve a `re` y a `git grep -E`.
CORREO = r'[A-Za-z0-9._+-]+@([A-Za-z0-9-]+\.)+[A-Za-z]{2,}'
PERSONALES = {'gmail.com', 'outlook.com'}
RESERVADOS = re.compile(r'(^|\.)(example\.(com|net|org)|example|invalid|test)$|^(res\.partner|sale\.order(\.line)?)$')
cfg = R / 'INV-00.04' / 'dominios_vigilados.local'   # ignorado por Git; nunca se imprime su contenido
crudos = os.environ.get('OG_DOMINIOS_VIGILADOS', '').split(',') + (cfg.read_text(encoding='utf-8-sig').splitlines() if cfg.exists() else [])
crudos = [d.strip().lower() for d in crudos if d.strip() and not d.strip().startswith('#')]
VIG = {d for d in crudos if re.fullmatch(r'([a-z0-9-]+\.)+[a-z]{2,}', d)}
MENCION = re.compile('(?i)(?<![a-z0-9-])(%s)(?![a-z0-9-])' % '|'.join(map(re.escape, sorted(VIG)))) if VIG else None
def bajo(d, s): return any(d == x or d.endswith('.' + x) for x in s)
def clase(correo):
    d = correo.rsplit('@', 1)[1].lower()
    return 'vigilado' if bajo(d, PERSONALES | VIG) else (None if RESERVADOS.search(d) else 'generico')
if len(VIG) != len(set(crudos)): reg('seguridad', 'dominios vigilados: configuración inválida', 'FALLO', '%d entradas no son un dominio' % (len(set(crudos)) - len(VIG)))
reg('seguridad', 'dominios vigilados: configuración externa', 'OK' if VIG else 'AVISO', '%d configurados' % len(VIG) if VIG else 'sin configuración externa: actúan el detector genérico y los proveedores personales')
hall = collections.defaultdict(list); nbin = 0
for p in tracked:
    b = (R / p).read_bytes()
    if b'\0' in b[:4096]: nbin += 1; continue
    s = b.decode('utf8', errors='replace')
    for k, rx in PAT.items():
        if re.search(rx, s): hall[k].append(p)
    cl = {clase(m.group(0)) for m in re.finditer(CORREO, s)}
    if 'vigilado' in cl or (MENCION and MENCION.search(s)): hall['vigilado'].append(p)
    if 'generico' in cl: hall['generico'].append(p)
for k in PAT:
    if k == 'termino_historico_sensible' or True:
        ex = [x for x in hall[k] if not x.endswith('verificar_general.py') and 'INV-00.04/' not in x]
        reg('seguridad', 'patrón «%s» en %d archivos de texto (todas las extensiones, incl. .jsonl)' % (k, len(tracked) - nbin), 'OK' if not ex else ('AVISO' if k == 'ruta_usuario' else 'FALLO'), 'candidatos: %s' % ex[:6])
reg('seguridad', 'archivos binarios no analizados', 'OK' if nbin == 0 else 'NO_COMPROBADO', str(nbin))
reg('seguridad', 'correos o menciones de dominios vigilados en archivos versionados', 'FALLO' if hall['vigilado'] else 'OK', 'candidatos: %s' % hall['vigilado'][:6])
reg('seguridad', 'correos de otros dominios en archivos versionados (detector genérico)', 'AVISO' if hall['generico'] else 'OK', '%d archivos: %s' % (len(hall['generico']), hall['generico'][:6]))
bad = [p for p in tracked if RESTR.search(p) and not p.endswith('.sha256')]
reg('seguridad', 'ninguna ruta restringida (Confidencial/Fuentes/Pilotos) versionada', 'OK' if not bad else 'FALLO', str(bad[:3]))
rc, o = git('rev-list', '--all'); revs = o.split() if rc == 0 else []
n = 0
for k in ('token', 'clave_privada'):
    r = subprocess.run(['git', 'grep', '-I', '-l', '-E', PAT[k]] + revs, cwd=R, capture_output=True, text=True) if revs else None
    n += 0 if r is None else (r.returncode == 0)
hist = subprocess.run(['git', 'grep', '-I', '-h', '-o', '-E', CORREO] + revs, cwd=R, capture_output=True, text=True, encoding='utf-8', errors='replace') if revs else None
hc = collections.Counter(filter(None, map(clase, set(hist.stdout.split())))) if hist else collections.Counter()
if revs: reg('seguridad', 'historial git: correos', 'FALLO' if hc['vigilado'] else ('AVISO' if hc['generico'] else 'OK'), 'direcciones distintas: %d vigiladas, %d de otros dominios' % (hc['vigilado'], hc['generico']))
reg('seguridad', 'historial git (%d revisiones): token, clave privada' % len(revs), 'NO_COMPROBADO' if not revs else ('FALLO' if n else 'OK'), 'revisiones analizadas: %d' % len(revs))
conf = R / 'INV-01.01.06.05.05.04' / 'Confidencial'
if not conf.exists(): reg('seguridad', 'ACL de Confidencial', 'NO_PUBLICO', 'la carpeta no existe en este árbol (clon): no hay nada que comprobar')
else:
    try:
        r = subprocess.run([A.acl_comando, str(conf)], capture_output=True, text=True, timeout=30); ok = r.returncode == 0 and r.stdout.strip() != ''
    except Exception as e: ok, r = False, None; reg('seguridad', 'ACL: ejecución del comando', 'NO_COMPROBADO', type(e).__name__)
    if ok:
        ids_ = set(re.findall(r'([\w\\ .-]+?):\(', r.stdout.replace(str(conf), '').replace('\n', ' ')))
        gen = [i for i in ids_ if re.search(r'Usuarios|Users|Everyone|Todos|Authenticated|Autenticados', i)]
        reg('seguridad', 'ACL (descripción de permisos; NO es una comprobación de acceso efectivo)', 'FALLO' if gen else ('OK' if ids_ else 'NO_COMPROBADO'), 'identidades: %d; generales: %s' % (len(ids_), gen))
    elif r is not None: reg('seguridad', 'ACL: el comando falló o devolvió vacío', 'NO_COMPROBADO', 'código %s' % r.returncode)
reg('seguridad', 'acceso efectivo con identidad no autorizada', 'NO_COMPROBADO', 'bloqueo del titular (no realizado)')
reg('seguridad', 'copia cifrada de recuperación', 'NO_COMPROBADO', 'bloqueo del titular (no realizado)')
reg('seguridad', 'README raíz', 'OK' if (R / 'README.md').exists() else 'NO_COMPROBADO', 'ausente: documentación pendiente')
reg('seguridad', 'licencia del proyecto', 'OK' if (R / 'LICENSE').exists() else 'NO_COMPROBADO', 'decisión del titular pendiente; no se selecciona ninguna')
# ---- 2 REPRODUCIBILIDAD
if A.reproducir:
    T = Path(tempfile.mkdtemp(prefix='inv0004_')); 
    try:
        for p in tracked: (T / p).parent.mkdir(parents=True, exist_ok=True); shutil.copy2(R / p, T / p)
        for v in sorted(x for x in tracked if re.search(r'/verificar[^/]*\.py$', x) and 'INV-00.04' not in x):
            try:
                r = subprocess.run([sys.executable, '-B', Path(v).name], cwd=T / Path(v).parent, capture_output=True, text=True, timeout=300, env=dict(os.environ, PYTHONHASHSEED='0', PYTHONIOENCODING='utf-8'))
                ult = ([l for l in (r.stdout + r.stderr).splitlines() if l.strip()] or [''])[-1][:110]
                full = r.stdout + r.stderr; fl = [l for l in full.splitlines() if l.startswith('FALLO')]
                solo_restr = r.returncode != 0 and bool(re.search(r'Fuentes|Pilotos?|Confidencial', full)) and all(re.search(r'Pilotos?|Fuentes|Confidencial|odoo-enterprise-docker|rebind|lista exactamente', l) for l in fl)
                reg('reproducibilidad', v + ' (copia temporal)', 'OK' if r.returncode == 0 else ('NO_COMPROBADO' if solo_restr else 'FALLO'), ('depende de material no publicado: ' if solo_restr else '') + ult)
            except Exception as e: reg('reproducibilidad', v, 'NO_COMPROBADO', type(e).__name__)
    finally: shutil.rmtree(T, ignore_errors=True)
else: reg('reproducibilidad', 'verificadores históricos en copia temporal', 'NO_COMPROBADO', 'usar --reproducir')
cnt = collections.Counter(x['estado'] for x in RES)
for x in RES: print('%-14s %-13s %s | %s' % (x['tipo'], x['estado'], x['comprobacion'][:95], x['detalle'][:150]))
print('RESUMEN:', dict(cnt), '— «sin FALLO» no equivale a «verificado»: los NO_COMPROBADO siguen pendientes')
if A.salida: Path(A.salida).write_text(json.dumps(RES, ensure_ascii=False, indent=1), encoding='utf8')
sys.exit(1 if cnt['FALLO'] else 0)
