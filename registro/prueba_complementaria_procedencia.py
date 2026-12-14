"""Prueba complementaria (la batería congelada no se toca). Distingue los controles sintéticos históricos (C02/C03, procedencia vacía, modo por defecto)
de las relaciones reales del registro (procedencia obligatoria). Uso: python -B prueba_complementaria_procedencia.py → rc 0 si todo pasa."""
import sys, json, shutil, tempfile, subprocess, pathlib
AQUI = pathlib.Path(__file__).resolve().parent
def ver(d, *a): r = subprocess.run([sys.executable, '-B', str(AQUI / 'verificar_registro.py'), '--dir', str(d), *a], capture_output=True, text=True, encoding='utf-8'); return r.returncode, r.stdout
def copia():
    d = pathlib.Path(tempfile.mkdtemp(prefix='proc_'))
    for p in list(AQUI.glob('*.jsonl')) + list(AQUI.glob('*.json')): shutil.copy(p, d / p.name)
    return d
rel = [json.loads(l) for l in (AQUI / 'relaciones.jsonl').read_text(encoding='utf-8').splitlines()]
res = []
res.append(('las %d relaciones importadas llevan procedencia' % len(rel), all(r['procedencia'] for r in rel)))
rc, out = ver(AQUI, '--procedencia-obligatoria'); res.append(('el registro real pasa en modo obligatorio', rc == 0))
d = copia(); rel[0]['procedencia'] = []; (d / 'relaciones.jsonl').write_text(''.join(json.dumps(r, ensure_ascii=False, sort_keys=True) + '\n' for r in rel), encoding='utf-8', newline='\n')
rc, out = ver(d, '--procedencia-obligatoria'); res.append(('relación sin procedencia RECHAZADA en modo obligatorio', rc == 1 and 'E-REL-SIN-PROC' in out))
rc, out = ver(d); res.append(('el mismo fichero pasa con aviso en modo histórico (controles C02/C03 congelados)', rc == 0 and 'AVISO' in out))
shutil.rmtree(d, ignore_errors=True)
for n, ok in res: print('OK  ' if ok else 'FALLO', n)
sys.exit(0 if all(ok for _, ok in res) else 1)
