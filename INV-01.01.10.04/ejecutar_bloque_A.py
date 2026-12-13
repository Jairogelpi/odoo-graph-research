"""Ejecuta TODO el bloque A de 10.04 desde la raíz del repositorio (idealmente un clon limpio del commit de congelación) y deja los resultados en INV-01.01.10.04/resultados/.
Sin parches posteriores: cada resultado procede de una única ejecución de este guion con el código congelado. Uso: python -B INV-01.01.10.04/ejecutar_bloque_A.py [--rapido]"""
import subprocess, sys, pathlib, os, time, json, hashlib
RAIZ = pathlib.Path(__file__).resolve().parents[1]; D = RAIZ / 'INV-01.01.10.04'; P = D / 'prototipos_v4'; OUT = D / 'resultados'; OUT.mkdir(exist_ok=True)
ENV = dict(os.environ, PYTHONIOENCODING='utf-8'); LOG = []
def paso(nombre, cmd, cwd):
    t = time.time(); r = subprocess.run([sys.executable, '-B'] + cmd, cwd=cwd, env=ENV, capture_output=True, text=True); LOG.append(dict(paso=nombre, codigo=r.returncode, segundos=round(time.time() - t), ultima_linea=(r.stdout.strip().splitlines() or [''])[-1][:300], err=r.stderr.strip()[-300:]))
    print(nombre, r.returncode, round(time.time() - t), flush=True); (OUT / 'ejecucion.json').write_text(json.dumps(LOG, ensure_ascii=False, indent=1), encoding='utf8')
    if r.returncode: sys.exit('FALLÓ ' + nombre)
def verificar_manifiesto():
    bad = []
    for l in (D / 'Manifiesto_congelacion.sha256').read_text(encoding='utf8').splitlines():
        h, f = l.split('  ', 1); p = RAIZ / f
        if not p.exists() or hashlib.sha256(p.read_bytes()).hexdigest() != h: bad.append(f)
    LOG.append(dict(paso='verificar_manifiesto_congelacion', fallos=bad)); (OUT / 'ejecucion.json').write_text(json.dumps(LOG, ensure_ascii=False, indent=1), encoding='utf8')
    if bad: sys.exit('MANIFIESTO NO COINCIDE: %s' % bad)
    print('manifiesto OK', flush=True)
rapido = '--rapido' in sys.argv
verificar_manifiesto()
paso('pruebas_unitarias', ['test_unitarios.py'], P)
paso('reproduccion_defectos_v4', ['test_defectos.py', 'prototipos_v4', str(OUT / 'Defectos_en_v4.json')], D)
paso('diferencial_contra_referencia', ['test_diferencial.py', 'prototipos_v4', str(OUT / 'Diferencial_v4.json'), '10' if rapido else '60'], D)
paso('evaluador_pruebas_negativas', ['test_evaluador.py', str(OUT / 'Evaluador_negativas_v4.json')], D)
paso('oraculo_B06a_independiente_reproducido', ['oraculo_B06a_independiente.py'], D)
paso('desarrollo_completo', ['correr_desarrollo.py', str(OUT / 'Resultados_desarrollo_v4.json')], P)
if not rapido:
    paso('oraculos_subconjuntos', ['oraculos_subconjuntos.py'], D)
    paso('mediciones_formales', ['mediciones_formal.py', str(OUT / 'Mediciones_formal.json')], D)
    paso('analisis', ['analisis.py', str(OUT / 'Mediciones_formal.json'), str(OUT / 'Analisis_comparativo')], D)
print('FIN bloque A', flush=True)
