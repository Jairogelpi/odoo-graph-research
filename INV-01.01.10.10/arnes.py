"""Ejecuta las 16 sesiones (8 tareas × B0/B1) con `claude -p`. Uso: python -B arnes.py preparar DIR | ejecutar DIR. Semilla y topes abajo."""
import sys, os, json, random, subprocess, pathlib, shutil, tarfile, io, time
AQUI = pathlib.Path(__file__).resolve().parent; RAIZ = AQUI.parent
BASE, SEMILLA, MODELO, ESFUERZO, TOPE_RUN, TOPE_TOTAL = 'a58437a', 20261214, 'claude-sonnet-5-5', 'medium', 1.0, 15.0
COMUN = ('Eres un agente de investigación de este proyecto. Trabaja solo con los archivos del directorio actual. Responde la pregunta en español, de forma concisa y precisa, '
         'distinguiendo lo demostrado de lo pendiente o desconocido. Termina con una sección «FUENTES» con una línea `ruta:línea` o identificador por cada fuente en que te apoyas. '
         'No menciones qué herramientas o procedimiento has usado.')
B1 = (' Procedimiento de recuperación: antes de leer documentos usa `python recuperar.py buscar <términos>` y `python recuperar.py ver <ID>` (devuelve entidades, relaciones y ruta:línea de origen). '
      'Sigue las dependencias que sean pertinentes y abre las fuentes originales cuando haga falta verificar o el registro no baste; el registro está incompleto.')
def preparar(d):
    d = pathlib.Path(d)
    for cond, nombre in (('B0', 's_a'), ('B1', 's_b')):
        dst = d / nombre; dst.mkdir(parents=True)
        tar = subprocess.run(['git', '-C', str(RAIZ), 'archive', BASE], capture_output=True, check=True).stdout
        tarfile.open(fileobj=io.BytesIO(tar)).extractall(dst, filter='data')
        if cond == 'B0': shutil.rmtree(dst / 'registro')   # el procedimiento actual es leer los documentos
        else: shutil.copy(AQUI / 'recuperar.py', dst / 'recuperar.py')
def orden():
    t = json.loads((AQUI / 'tareas.json').read_text(encoding='utf-8')); o = [(x['id'], c, x['pregunta']) for x in t for c in ('B0', 'B1')]; random.Random(SEMILLA).shuffle(o); return o
def resultado(b):
    fin = [j for j in (json.loads(l) for l in b.decode('utf-8', 'replace').splitlines() if l.startswith('{')) if j.get('type') == 'result']; return fin[-1] if fin else None
def ejecutar(d):
    d = pathlib.Path(d); out = AQUI / 'resultados' / 'crudos'; out.mkdir(parents=True, exist_ok=True); gasto = 0.0
    for n, (tid, cond, preg) in enumerate(orden(), 1):
        f = out / ('%s_%s.jsonl' % (tid, cond))
        if f.exists(): c = (resultado(f.read_bytes()) or {}).get('total_cost_usd', TOPE_RUN); gasto += c; print('ya existe, no se repite', f.name, '%.3f' % c); continue
        if gasto + TOPE_RUN > TOPE_TOTAL: print('DETENIDO por presupuesto antes de', tid, cond); break
        cmd = [shutil.which('claude'), '-p', '--model', MODELO, '--effort', ESFUERZO, '--safe-mode', '--strict-mcp-config', '--tools', 'Read,Grep,Glob,Bash', '--allowedTools', 'Bash(python recuperar.py:*)',
               '--permission-mode', 'default', '--output-format', 'stream-json', '--verbose', '--max-budget-usd', str(TOPE_RUN), '--append-system-prompt', COMUN + (B1 if cond == 'B1' else '')]
        t0 = time.time(); r = subprocess.run(cmd, cwd=d / ('s_a' if cond == 'B0' else 's_b'), input=preg.encode('utf-8'), capture_output=True, timeout=900)
        f.write_bytes(r.stdout)
        fin = resultado(r.stdout); c = fin.get('total_cost_usd', TOPE_RUN) if fin else TOPE_RUN; gasto += c
        print('%2d/16 %s %s %s %.3f USD %.0f s acumulado %.2f' % (n, tid, cond, fin.get('subtype') if fin else 'SIN_RESULTADO', c, time.time() - t0, gasto), flush=True)
if __name__ == '__main__': {'preparar': preparar, 'ejecutar': ejecutar}[sys.argv[1]](sys.argv[2])
