"""Clona el repositorio (copia local del árbol versionado) en un directorio temporal y ejecuta cada verificador allí. Uso: python -B clon_limpio.py <directorio_temporal_vacio>
Escribe Reproduccion_clon.json. No modifica el árbol de trabajo."""
import subprocess, sys, json, pathlib, os, time
R = pathlib.Path(__file__).resolve().parents[1]; T = pathlib.Path(sys.argv[1]).resolve()
assert not T.exists() or not any(T.iterdir()), 'directorio no vacío'
subprocess.run(['git', 'clone', '-q', str(R), str(T)], check=True)
vs = sorted(p.relative_to(T).as_posix() for p in T.rglob('verificar*.py'))
out = []
for v in vs:
    t0 = time.time()
    try:
        r = subprocess.run([sys.executable, '-B', pathlib.Path(v).name], cwd=T / pathlib.Path(v).parent, capture_output=True, text=True, timeout=300, env=dict(os.environ, PYTHONIOENCODING='utf-8', PYTHONHASHSEED='0'))
        ult = [l for l in (r.stdout + r.stderr).splitlines() if l.strip()][-1:] or ['']
        nf = sum(l.startswith('FALLO') for l in r.stdout.splitlines()); rc = r.returncode
    except Exception as e: ult, nf, rc = [type(e).__name__], -1, -1
    out.append(dict(verificador=v, codigo_salida=rc, lineas_FALLO=nf, ultima_linea=ult[0][:200], segundos=round(time.time() - t0, 1)))
    print(v, rc, nf, ult[0][:100])
pathlib.Path('Reproduccion_clon.json').write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding='utf8')
