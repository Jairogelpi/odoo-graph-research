"""Pruebas negativas de los verificadores sobre una COPIA TEMPORAL (git init en directorio temporal). Uso: python -B pruebas_negativas_verificadores.py
Escribe Pruebas_negativas_verificadores.json. No modifica el repositorio."""
import subprocess, shutil, tempfile, sys, os, json, re
from pathlib import Path
R = Path(__file__).resolve().parents[1]; T = Path(tempfile.mkdtemp(prefix='inv0004_neg_'))
G = lambda *a: subprocess.run(['git', *a], cwd=T, capture_output=True, text=True)
tr = subprocess.run(['git', 'ls-files'], cwd=R, capture_output=True, text=True).stdout.splitlines()
for p in tr: (T / p).parent.mkdir(parents=True, exist_ok=True); shutil.copy2(R / p, T / p)
G('init', '-q'); G('config', 'user.email', 'x@x'); G('config', 'user.name', 'x'); G('config', 'core.autocrlf', 'false'); G('add', '-A'); G('commit', '-qm', 'base')
env = dict(os.environ, PYTHONIOENCODING='utf-8', PYTHONHASHSEED='0')
def v2(extra=()):
    r = subprocess.run([sys.executable, '-B', str(R / 'INV-00.04' / 'verificar_repositorio.py'), '--raiz', str(T), '--salida', str(T / 'o.json'), *extra], capture_output=True, text=True, env=env)
    return json.loads((T / 'o.json').read_text(encoding='utf8')), r.returncode
def hist(carpeta, script):
    r = subprocess.run([sys.executable, '-B', script], cwd=T / carpeta, capture_output=True, text=True, env=env, timeout=300); return r.returncode, ([l for l in (r.stdout + r.stderr).splitlines() if l.strip()] or [''])[-1][:100]
def restaurar(): G('reset', '-q', '--hard', 'HEAD'); G('clean', '-fdq')
def edit(p, f): q = T / p; b = q.read_bytes(); q.write_bytes(f(b)); G('add', '-A')
OUT = []
def caso(id_, desc, ejecutar, esperado):
    try: obtenido = ejecutar()
    except Exception as e: obtenido = 'ERROR ' + type(e).__name__
    restaurar(); OUT.append(dict(id=id_, mutacion=desc, esperado=esperado, obtenido=obtenido, detectado=(obtenido == esperado if isinstance(obtenido, str) else None)))
    print(id_, '|', desc[:70], '|', esperado, '->', obtenido)
est = lambda res, rx: next((x['estado'] for x in res if re.search(rx, x['comprobacion'] + ' ' + x['detalle'])), 'AUSENTE')
M = 'INV-01.01.06.05.05.04/Manifiesto_general.sha256'; man = [l.split('  ', 1)[1] for l in (T / M).read_text(encoding='utf8').splitlines()]; pub = next(m for m in man if m.endswith('Informe.md') and not re.search(r'Pilotos?/', m))
def f_flip(b): return b[:10] + bytes([b[10] ^ 1]) + b[11:]
def c1():
    edit(pub, f_flip); res, rc = v2(); return 'FALLO' if rc and est(res, r'manifiesto general') == 'FALLO' else 'NO_DETECTADO'
caso('N01', 'un bit alterado en un archivo del manifiesto general', c1, 'FALLO')
def c2():
    (T / pub).unlink(); G('add', '-A'); res, rc = v2(); return 'FALLO' if est(res, r'manifiesto general') == 'FALLO' else 'NO_DETECTADO'
caso('N02', 'archivo del manifiesto general eliminado', c2, 'FALLO')
def c3():
    edit('INV-01.01.08.02/analizar.py', lambda b: b + b'\n# x\n'); res, rc = v2(); return 'FALLO' if est(res, r'manifiestos \.sha256') == 'FALLO' else 'NO_DETECTADO'
caso('N03', 'analizador congelado de 08.02 modificado (listado en Congelado.sha256)', c3, 'FALLO')
def c4():
    q = T / 'INV-01.01.08.02' / 'Ejecucion.jsonl'; q.write_text('{"k":"ghp_' + 'a1B2c3D4' * 4 + '"}\n'); G('add', '-A'); res, rc = v2(); return est(res, r'patrón «token»')
caso('N04', 'token con forma de credencial en un .jsonl', c4, 'FALLO')
def c5():
    q = T / 'INV-01.01.06.05.05.04' / 'Confidencial' / 'x.txt'; q.parent.mkdir(parents=True, exist_ok=True); q.write_text('x'); G('add', '-f', '-A'); res, rc = v2(); return est(res, r'ninguna ruta restringida')
caso('N05', 'archivo bajo Confidencial/ versionado', c5, 'FALLO')
def c6():
    edit('INV-01.01.09.01/Informe.md', lambda b: b + b'\n[x](No_existe.md)\n'); res, rc = v2(); return est(res, r'enlaces \.md a archivos del repositorio')
caso('N06', 'enlace roto en un .md', c6, 'FALLO')
def c7():
    edit('KNOWLEDGE_REGISTER.md', lambda b: b + b'\n|K100|x|x|x|\n'); res, rc = v2(); return est(res, r'identificadores K')
caso('N07', 'identificador K duplicado', c7, 'FALLO')
def c8():
    (T / 'INV-01.01.06.05.05.04' / 'Confidencial').mkdir(parents=True, exist_ok=True); res, rc = v2(['--acl-comando', 'comando_inexistente_zz']); return est(res, r'ACL')
caso('N08', 'el comando de ACL no existe/falla', c8, 'NO_COMPROBADO')
def c9():
    restaurar(); rc, ult = hist('INV-01.01.08.02', 'verificar_evidencias.py'); base = rc
    q = T / 'INV-01.01.08.02' / 'Extraccion_2_fisico.json'; q.write_bytes(f_flip(q.read_bytes())); rc2, _ = hist('INV-01.01.08.02', 'verificar_evidencias.py'); return 'FALLO' if (base == 0 and rc2 != 0) else 'NO_DETECTADO(base=%s, tras=%s, %s)' % (base, rc2, ult)
caso('N09', 'histórico 08.02: captura corrompida', c9, 'FALLO')
def c10():
    (T / 'INV-01.01.07.01' / 'Extraccion_1.json').unlink(); rc, _ = hist('INV-01.01.07.01', 'verificar_evidencias.py'); return 'FALLO' if rc != 0 else 'NO_DETECTADO'
caso('N10', 'histórico 07.01: captura eliminada', c10, 'FALLO')
def c11():
    shutil.rmtree(T / 'INV-01.01.08.01' / 'Fuentes', ignore_errors=True); rc, ult = hist('INV-01.01.08.01', 'verificar_referencias.py'); return 'FALLO' if rc != 0 else 'FALSO_POSITIVO(rc=0: ' + ult + ')'
caso('N11', 'histórico 08.01: fuentes ausentes (clon público)', c11, 'FALLO')
def c12():
    s = (T / 'INV-01.01.06.05.05.04' / 'verificar_general.py').read_text(encoding='utf8'); return 'FALLO' if ".jsonl" in s.split('txt = [')[1].split(']')[0] else 'NO_DETECTADO(.jsonl no se analiza)'
caso('N12', 'histórico general: ¿analiza .jsonl en el escaneo sensible?', c12, 'FALLO')
def c13():
    s = (T / 'INV-01.01.06.05.05.04' / 'verificar_general.py').read_text(encoding='utf8'); return 'FALLO' if re.search(r'returncode|check=True', s.split('icacls')[1]) else 'NO_DETECTADO(el fallo de icacls se interpreta como ausencia de grupos generales)'
caso('N13', 'histórico general: ¿distingue un icacls fallido?', c13, 'FALLO')
shutil.rmtree(T, ignore_errors=True)
(Path(__file__).parent / 'Pruebas_negativas_verificadores.json').write_text(json.dumps(OUT, ensure_ascii=False, indent=1), encoding='utf8')
print('detectados:', sum(1 for o in OUT if o['obtenido'] == o['esperado']), 'de', len(OUT))
