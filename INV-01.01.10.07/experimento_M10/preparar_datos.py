"""M10 · prepara la entrada del experimento: la captura pública MAYOR (de las 4 de 07.01/08.02) como JSONL de observaciones del contrato 1.0.
Uso: python -B preparar_datos.py DIR_SALIDA   (variable OGC_REPO = ruta del repositorio de producto; solo lectura de fixtures públicos)."""
import sys, os, json, hashlib, pathlib
REPO = pathlib.Path(os.environ.get('OGC_REPO', r'C:\Users\User\Desktop\odoo-graph-core')); sys.path[:0] = [str(REPO), str(REPO / 'tests' / 'adaptadores')]
import puente
out = pathlib.Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
L = puente.lotes(); cap, obs = max(L, key=lambda x: len(x[1]))
with open(out / 'obs_capmayor.jsonl', 'w', encoding='utf8', newline='\n') as f:
    for o in obs: f.write(json.dumps(o.model_dump(), ensure_ascii=False, sort_keys=True) + '\n')
(out / 'captura_mayor.json').write_text(json.dumps(cap.model_dump(), ensure_ascii=False, sort_keys=True), encoding='utf8')
h = hashlib.sha256((out / 'obs_capmayor.jsonl').read_bytes()).hexdigest()
print(json.dumps(dict(captura_key=cap.captura_key, observaciones=len(obs), sha256_jsonl=h, bytes=(out / 'obs_capmayor.jsonl').stat().st_size, capturas_tamanos=sorted(len(b) for _, b in L))))
