"""Utilidades compartidas por el importador y el verificador (solo biblioteca estándar)."""
import re, hashlib, subprocess, pathlib, functools, urllib.parse
RAIZ = pathlib.Path(__file__).resolve().parent.parent
PRIVADO = re.compile(r'odoo-enterprise-docker|Confidencial|Fuentes/|Pilotos/|rebind|[\w.+-]+@[\w-]+(?:\.[\w-]+)+')  # C9; distingue mayúsculas a propósito
TEXTO = {'.md', '.py', '.txt', '.json', '.jsonl', '.csv', '.sha256', '.sql', '.yml', '.yaml', '.toml', '.cfg', '.ini', '.sh'}
MARCA_EXTERNA = '[externa_no_publicada]'
@functools.lru_cache(None)
def rastreados():
    s = subprocess.run(['git', '-C', str(RAIZ), 'ls-files', '-z'], capture_output=True).stdout.decode('utf-8').split('\0')
    return tuple(sorted(p for p in s if p))
def md_corpus(): return [p for p in rastreados() if p.endswith('.md') and not p.startswith('registro/')]
@functools.lru_cache(None)
def lineas(arch): return re.split(r'\r\n|\n|\r', (RAIZ / arch).read_bytes().decode('utf-8', 'replace'))
def _hash_fichero(p):
    b = p.read_bytes()
    if p.suffix.lower() in TEXTO: b = b.replace(b'\r\n', b'\n')   # estable entre copias con distinto fin de línea
    return hashlib.sha256(b).hexdigest()
@functools.lru_cache(None)
def hash_ruta(arch):
    p = RAIZ / arch
    if p.is_dir():
        h = hashlib.sha256()
        for r in rastreados():
            if r.startswith(arch.rstrip('/') + '/'): h.update(('%s %s\n' % (r, _hash_fichero(RAIZ / r))).encode('utf-8'))
        return h.hexdigest()
    return _hash_fichero(p)
def proc(arch, linea): return {'archivo': arch, 'linea': linea, 'sha256': hash_ruta(arch)}
def partir_celdas(linea): return [c.strip() for c in linea.strip().strip('|').split('|')]
def es_publicable(destino):
    d = urllib.parse.unquote(destino.split('#')[0]).strip()
    if re.match(r'https?://', destino): return 'externo'
    if not d or d.startswith('..') or PRIVADO.search(d): return 'no_publicado'
    r = rastreados()
    return 'archivo' if d in r or any(x.startswith(d.rstrip('/') + '/') for x in r) else 'no_publicado'
def redactar(t):
    """Sustituye destinos de enlace no publicables y fichas privadas. Devuelve (texto, nº de sustituciones)."""
    n = [0]
    def enlace(m):
        if es_publicable(m.group(1)) == 'no_publicado': n[0] += 1; return '](' + MARCA_EXTERNA + ')'
        return m.group(0)
    t = re.sub(r'\]\(([^)]*)\)', enlace, t)
    t, k = PRIVADO.subn('[redactado]', t)
    return t, n[0] + k
def enlaces(t): return [(m.group(1), es_publicable(m.group(1))) for m in re.finditer(r'\]\(([^)]*)\)', t)]
