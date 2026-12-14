"""Pruebas de la Fase 4: detector de correos de verificar_repositorio.py. Solo dominios sintéticos; las direcciones se componen en ejecución. Uso: python -B pruebas_F4.py"""
import os, sys, json, shutil, subprocess, tempfile, pathlib
RAIZ = pathlib.Path(__file__).resolve().parents[1]; V = RAIZ / 'INV-00.04' / 'verificar_repositorio.py'
DOM, VIG = 'otra-empresa.zz', 'organizacion-ficticia.zz'
def correo(d, u='persona'): return u + '@' + d
res = []
def t(n, ok, d=''): res.append(ok); print('OK   ' if ok else 'FALLO', n, d)
def repo(archivos, borrar=()):
    d = pathlib.Path(tempfile.mkdtemp(prefix='f4_'))
    g = lambda *a: subprocess.run(['git', '-C', str(d), '-c', 'user.name=p', '-c', 'user.email=p', *a], check=True, capture_output=True)
    g('init', '-q')
    for f, c in dict({'KNOWLEDGE_REGISTER.md': '|K1|a|evidencia|\n'}, **archivos).items(): (d / f).parent.mkdir(parents=True, exist_ok=True); (d / f).write_text(c, encoding='utf-8')
    g('add', '-A'); g('commit', '-qm', 'a')
    for f in borrar: g('rm', '-q', f); g('commit', '-qm', 'b')
    return d
def correr(d, env='', fichero=''):
    cfg = d / 'INV-00.04' / 'dominios_vigilados.local'
    if fichero: cfg.parent.mkdir(exist_ok=True); cfg.write_text(fichero, encoding='utf-8')
    elif cfg.exists(): cfg.unlink()
    out = d.parent / (d.name + '.json')
    r = subprocess.run([sys.executable, '-B', str(V), '--raiz', str(d), '--salida', str(out)], capture_output=True, text=True, encoding='utf-8', errors='replace', env=dict(os.environ, OG_DOMINIOS_VIGILADOS=env, PYTHONIOENCODING='utf-8'))
    j = json.loads(out.read_text(encoding='utf-8')); out.unlink(); return {x['comprobacion'].split(' (')[0]: (x['estado'], x['detalle']) for x in j}, r.stdout
VG, GE, CF, HI = 'correos o menciones de dominios vigilados en archivos versionados', 'correos de otros dominios en archivos versionados', 'dominios vigilados: configuración externa', 'historial git: correos'
dirs = []
def R(*a, **k): dirs.append(repo(*a, **k)); return dirs[-1]
d = R({'a.txt': correo(DOM)}); r, _ = correr(d)
t('P1 sin configuración: el genérico detecta (AVISO) y avisa de la falta de configuración', r[GE][0] == 'AVISO' and r[CF][0] == 'AVISO' and r[VG][0] == 'OK' and r[HI][0] == 'AVISO')
d = R({'a.txt': correo(VIG), 'b.txt': 'servidor mail.%s sin arroba' % VIG})
r, o = correr(d, env=VIG); t('P2 dominio por variable de entorno: correo y mención ⇒ FALLO', r[VG][0] == 'FALLO' and 'a.txt' in r[VG][1] and 'b.txt' in r[VG][1])
t('P3 el dominio configurado no se imprime', VIG not in o)
r, _ = correr(d, fichero='# comentario\n%s\n' % VIG); t('P4 dominio por archivo local ⇒ FALLO', r[VG][0] == 'FALLO' and r[CF][0] == 'OK')
d = R({'m.txt': 'dominio %s citado sin correo' % VIG}); r, _ = correr(d, env=VIG); t('P5 mención sola de dominio configurado ⇒ FALLO', r[VG][0] == 'FALLO')
d = R({'a.txt': correo('gmail.com')}); r, _ = correr(d); t('P6 proveedor personal ⇒ FALLO sin configuración (como antes)', r[VG][0] == 'FALLO')
d = R({'h.txt': correo(DOM), 'z.txt': 'x'}, borrar=['h.txt']); r, _ = correr(d); t('P7 correo borrado del árbol se detecta en el historial', r[GE][0] == 'OK' and r[HI][0] == 'AVISO')
neg = ' '.join(correo(x) for x in ('example.com', 'sub.example.org', 'algo.invalid', 'x.test', 'res.partner', 'sale.order', 'sale.order.line'))
d = R({'a.txt': neg + ' @functools.lru_cache otra-organizacion-ficticia.zz'}); r, _ = correr(d, env=VIG)
t('N1 reservados, notación de registros y dominio parecido ⇒ ni AVISO ni FALLO', r[VG][0] == 'OK' and r[GE][0] == 'OK' and r[HI][0] == 'OK', str((r[VG], r[GE], r[HI])) if r[VG][0] != 'OK' or r[GE][0] != 'OK' else '')
d = R({'a.txt': 'x'}); r, _ = correr(d, env='esto no es un dominio'); t('N2 configuración inválida ⇒ FALLO', r.get('dominios vigilados: configuración inválida', ('',))[0] == 'FALLO')
# C5 antes/después en el repositorio real
ant = pathlib.Path(tempfile.mkdtemp(prefix='f4_')) / 'ant.py'; dirs.append(ant.parent)
ant.write_bytes(subprocess.run(['git', '-C', str(RAIZ), 'show', '5a7d90f:INV-00.04/verificar_repositorio.py'], capture_output=True, check=True).stdout)
def real(script):
    out = ant.parent / 'o.json'; subprocess.run([sys.executable, '-B', str(script), '--raiz', str(RAIZ), '--salida', str(out)], capture_output=True, env=dict(os.environ, PYTHONIOENCODING='utf-8'))
    return {x['comprobacion'].split(' (')[0]: x['estado'] for x in json.loads(out.read_text(encoding='utf-8')) if 'correo_personal' not in x['comprobacion'] and x['comprobacion'].split(' (')[0] not in (VG, GE, CF, HI)}
a, b = real(ant), real(V); dif = {k: (a.get(k), b.get(k)) for k in set(a) | set(b) if a.get(k) != b.get(k)}
t('C5 antes/después: mismas filas y estados ajenos al correo', not dif, '%d filas; diferencias: %s' % (len(b), dif))
for d in dirs: shutil.rmtree(d, ignore_errors=True)
print('PRUEBAS %d/%d' % (sum(res), len(res))); sys.exit(0 if all(res) else 1)
