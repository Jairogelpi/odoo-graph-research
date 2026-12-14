"""Pruebas congeladas de la Fase 3 (T1–T10) sobre clones temporales del commit candidato (HEAD). Uso: python -B pruebas_F3.py → resultados_F3.json; rc 0 si todas pasan."""
import sys, os, json, shutil, subprocess, tempfile, pathlib, collections, hashlib
AQUI = pathlib.Path(__file__).resolve().parent; RAIZ = AQUI.parent; ENV = dict(os.environ, PYTHONIOENCODING='utf-8', PYTHONHASHSEED='0')
TMP = pathlib.Path(tempfile.mkdtemp(prefix='f3_')); T = []
def t(n, ok, d=''): T.append({'prueba': n, 'ok': bool(ok), 'detalle': d}); print('OK   ' if ok else 'FALLO', n, d)
def clon(n):
    d = TMP / n; subprocess.run(['git', 'clone', '-q', '--no-hardlinks', str(RAIZ), str(d)], check=True); return d
def pub(c, salida):
    r = subprocess.run([sys.executable, '-B', 'verificar_general.py', '--publico', '--salida', str(salida)], cwd=c / 'INV-01.01.06.05.05.04', capture_output=True, text=True, encoding='utf-8', errors='replace', env=ENV)
    return r.returncode, json.loads(salida.read_text(encoding='utf-8')) if salida.exists() else []
def est(res): return collections.Counter(x['estado'] for x in res)
dep = json.loads((AQUI / 'Dependencias_privadas.json').read_text(encoding='utf-8'))['verificadores']
try:
    c = clon('limpio'); privados = [p for p in c.rglob('*') if p.is_dir() and p.name in ('Pilotos', 'Fuentes', 'Confidencial')] + [p for p in [TMP / 'odoo-enterprise-docker'] if p.exists()]
    t('T1 clon limpio sin material privado', not privados, str(privados[:2]))
    rc, r1 = pub(c, TMP / 'r1.json'); e = est(r1)
    t('T2 verificación pública sin dependencias privadas: 0 FALLO, 0 ERROR_ENTORNO', rc == 0 and not e['FALLO'] and not e['ERROR_ENTORNO'], str(dict(e)))
    rc2, r2 = pub(c, TMP / 'r2.json'); t('T3 dos ejecuciones con resultados normalizados idénticos', r1 == r2 and rc == rc2, '%d líneas' % len(r1))
    ncp = {x['comprobacion'] for x in r1 if x['estado'] == 'NO_COMPROBADO_PÚBLICO' and x['comprobacion'] in dep}; okd = {x['comprobacion'] for x in r1 if x['estado'] == 'OK' and x['comprobacion'].endswith('.py')}
    t('T7 los 6 con dependencia privada = NO_COMPROBADO_PÚBLICO exacto; los verificadores históricos comprobables OK', ncp == set(dep) and len(okd) >= 9 + 3 and not (okd & set(dep)), 'NCP=%d OK_py=%d' % (len(ncp), len(okd)))
    t('T10 el clon queda sin cambios tras ejecutar los verificadores', subprocess.run(['git', '-C', str(c), 'status', '--porcelain'], capture_output=True, text=True).stdout == '')
    # N1 privado sintético
    c = clon('n1'); (c / 'Confidencial').mkdir(); (c / 'Confidencial/sintetico.txt').write_text('sintetico\n'); subprocess.run(['git', '-C', str(c), 'add', '-f', 'Confidencial/sintetico.txt'], check=True)
    with open(c / 'INV-01.01.10.08/Manifiesto_publico.sha256', 'a', encoding='utf-8', newline='\n') as f: f.write('%s  Confidencial/sintetico.txt\n' % hashlib.sha256(b'sintetico\n').hexdigest())
    rc, r = pub(c, TMP / 'n1.json'); t('T4 N1 archivo privado sintético en el manifiesto ⇒ FALLO', rc == 1 and any(x['estado'] == 'FALLO' and 'privado_en_manifiesto' in x['comprobacion'] for x in r) and any(x['estado'] == 'FALLO' and 'privado versionado' in x['comprobacion'] for x in r))
    # N2 alteración
    c = clon('n2'); f = c / 'registro/Informe_Fase2.md'; f.write_bytes(f.read_bytes() + b'x'); rc, r = pub(c, TMP / 'n2.json'); t('T5 N2 alteración de un archivo público ⇒ FALLO', rc == 1 and any(x['estado'] == 'FALLO' and 'hash_distinto' in x['comprobacion'] for x in r))
    # N3 dependencia pública ausente
    c = clon('n3'); (c / 'INV-01.01.10.06/Consolidacion/Clasificacion_K.csv').unlink(); rc, r = pub(c, TMP / 'n3.json'); v = [x for x in r if x['comprobacion'].endswith('verificar_clasificacion_K.py')]
    t('T6 N3 dependencia pública ausente ⇒ FALLO de manifiesto y FALLO (no NO_COMPROBADO_PÚBLICO) del verificador', rc == 1 and any(x['estado'] == 'FALLO' and x['comprobacion'].endswith('ausente') for x in r) and v and v[0]['estado'] == 'FALLO')
finally: shutil.rmtree(TMP, ignore_errors=True)
# T8 modo interno inalterado: se compara la versión previa (a9e1d85) con la actual en el repositorio real
G = RAIZ / 'INV-01.01.06.05.05.04'; prev = G / '_previo_tmp.py'
try:
    prev.write_bytes(subprocess.run(['git', '-C', str(RAIZ), 'show', 'a9e1d85:INV-01.01.06.05.05.04/verificar_general.py'], capture_output=True, check=True).stdout)
    run = lambda n: subprocess.run([sys.executable, '-B', n], cwd=G, capture_output=True, text=True, encoding='utf-8', errors='replace', env=ENV)
    prev.unlink(); b = run('verificar_general.py'); prev.write_bytes(subprocess.run(['git', '-C', str(RAIZ), 'show', 'a9e1d85:INV-01.01.06.05.05.04/verificar_general.py'], capture_output=True, check=True).stdout); a = run('_previo_tmp.py')
    f = lambda s, k: sorted(l for l in s.splitlines() if k not in l and '_previo_tmp' not in l and 'lista exactamente' not in l and not l.startswith('fallos:'))   # la copia temporal previa figura como fichero extra en su propia carpeta
    t('T8 modo interno actual: 0 fallos y mismas comprobaciones que la versión previa (salvo su propia huella y la copia temporal)', b.returncode == 0 and f(a.stdout, 'verificar_general.py') == f(b.stdout, 'verificar_general.py'), '%d líneas; rc actual=%d' % (len(b.stdout.splitlines()), b.returncode))
finally: prev.unlink(missing_ok=True)
# T9 manifiesto y sellados
gm = subprocess.run([sys.executable, '-B', str(AQUI / 'generar_manifiesto_publico.py'), '--comprobar']).returncode == 0
ch = subprocess.run(['git', '-C', str(RAIZ), 'diff', '--name-only', 'a9e1d85', 'HEAD'], capture_output=True, text=True).stdout.split()
sha = [p for p in ch if p.endswith('.sha256') and not p.endswith(('Manifiesto_general.sha256', 'Manifiesto_publico.sha256'))]
sel = subprocess.run(['git', '-C', str(RAIZ), 'diff', '--quiet', '114e9e0', '--', 'INV-01.01.10.05']).returncode == 0
t('T9 manifiesto reproducible, sin otros manifiestos modificados y sellados intactos', gm and not sha and sel, 'cambiados .sha256 ajenos: %s' % sha)
json.dump(T, open(sys.argv[sys.argv.index('--salida') + 1] if '--salida' in sys.argv else AQUI / 'resultados_F3.json', 'w', encoding='utf-8', newline='\n'), ensure_ascii=False, indent=1, sort_keys=True)
print('PRUEBAS %d/%d' % (sum(x['ok'] for x in T), len(T))); sys.exit(0 if all(x['ok'] for x in T) else 1)
