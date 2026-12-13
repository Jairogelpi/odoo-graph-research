"""Verifica E-REL-1 sin reescribir capturas: python verificar_evidencias.py"""
import hashlib, json, subprocess, sys, tempfile, shutil
from pathlib import Path
D = Path(__file__).parent; fails = []
H = lambda b: hashlib.sha256(b).hexdigest()
def ck(n, c):
    print(('OK  ' if c else 'FALLO'), n); (not c) and fails.append(n)
for l in (D / 'Congelado.sha256').read_text().splitlines():
    h, f = l.split(None, 1); ck('congelado ' + f.strip(' *'), H((D / f.strip(' *')).read_bytes().replace(b'\r\n', b'\n')) == h or H((D / f.strip(' *')).read_bytes()) == h)
obs = (D / 'Observaciones.jsonl').read_text(encoding='utf8').splitlines()
ck('Original = Preparacion + Observaciones', (D / 'Original.jsonl').read_text(encoding='utf8').splitlines() == [(D / 'Preparacion.json').read_text(encoding='utf8')] + obs)
bl = (D / 'Bloques.sha256').read_text().splitlines()
ck('Bloques.sha256', [l.split()[0] for l in bl[:-1]] == [H(l.encode()) for l in obs])
ds = [json.loads(l) for l in obs]; prep = json.loads((D / 'Preparacion.json').read_text(encoding='utf8'))
ck('orden declarado = orden ejecutado (78)', [d['clave'] for d in ds] == prep['orden'] and len(ds) == 78)
ck('sin pasos con error de montaje', all('Traceback' not in json.dumps(d) for d in ds))
t = Path(tempfile.mkdtemp())
for f in ('Preparacion.json', 'Observaciones.jsonl', 'Original.jsonl', 'Bloques.sha256'): shutil.copy(D / f, t / f)
subprocess.run([sys.executable, str(D / 'analisis.py'), str(t)], check=True, capture_output=True, env={**__import__('os').environ, 'PYTHONIOENCODING': 'utf-8'})
ck('análisis reproducible (Hipotesis.json)', (t / 'Hipotesis.json').read_text(encoding='utf8') == (D / 'Hipotesis.json').read_text(encoding='utf8'))
ck('análisis reproducible (Resultados.csv)', (t / 'Resultados.csv').read_bytes() == (D / 'Resultados.csv').read_bytes())
shutil.rmtree(t)
ck('hipótesis sin refutadas ni inconclusas salvo H5', all(v[0] in ('respaldada', 'caracterización') for v in json.loads((D / 'Hipotesis.json').read_text(encoding='utf8')).values()))
print('FALLOS:', len(fails)); sys.exit(1 if fails else 0)
