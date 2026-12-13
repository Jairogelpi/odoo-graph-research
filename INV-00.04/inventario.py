"""Inventario completo y conciliación con el manifiesto general (INV-00.04). Solo lectura. Uso: python -B inventario.py
Escribe Inventario_completo.csv, Conciliacion_manifiesto.json. Las clases son una heurística por ruta/nombre (ver REGLAS)."""
import subprocess, hashlib, csv, json, re, os, collections, pathlib
R = pathlib.Path(__file__).resolve().parents[1]; os.chdir(R)
git = lambda *a: subprocess.run(['git', *a], capture_output=True, text=True, check=True).stdout.splitlines()
tracked = set(git('ls-tree', '-r', '--name-only', 'origin/main')); nuevos = sorted(set(git('ls-files')) - tracked);  # línea base = lo publicado en origin/main
man = [l.split('  ', 1)[1] for l in open('INV-01.01.06.05.05.04/Manifiesto_general.sha256', encoding='utf8').read().splitlines()]
H = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()
REGLAS = [  # (clase, patrón sobre la ruta) en orden
 ('Evidencia restringida', r'(^|/)Confidencial/'), ('Piloto', r'(^|/)Pilotos?/'), ('Evidencia restringida', r'(^|/)Fuentes/(?!.*\.sha256$)'),
 ('Resultado post hoc', r'(posthoc|Posthoc|analisis_adicional|Adicional|matrices\.py|Matriz_predicciones|Matriz_correspondencias_fisicas|Catalogo_discrepancias|Artefactos_laboratorio)'),
 ('Evidencia primaria', r'(Extraccion_\d+_|Extraccion_\d\.json|Observaciones\.jsonl|Observaciones\.json|Original\.jsonl|Ejecucion\.log|Resultados\.csv|Capturas|Preparacion\.json)'),
 ('Resultado congelado', r'(Resultados\.json|Inventario_fisico_normalizado|Discrepancias\.json|Reconciliacion\.json|Hipotesis\.json|Congelado\.sha256|Bloques\.sha256|Fuentes\.sha256)'),
 ('Protocolo', r'(Protocolo|Revision1/)'), ('Documento histórico', r'^INV-00\.03/'),
 ('Código experimental', r'\.(py|sh)$'), ('Evidencia derivada', r'(Informe|Cierre|Matriz|Cobertura|Modelo|Catalogo|Topologia|Comparacion|Contradicciones|Propuesta|Contrato|Arquitectura|Addendum|Revision_general|KNOWLEDGE|OPEN_QUESTIONS|RESEARCH_MAP|COVERAGE|PRODUCT)'),
]
def clase(p):
    for c, rx in REGLAS:
        if re.search(rx, p): return c
    return 'Material auxiliar'
rows = []
for p in sorted(tracked):
    if not os.path.exists(p): continue
    rows.append(dict(ruta=p, publicado='si', bytes=os.path.getsize(p), sha256=H(p), clase=clase(p), en_manifiesto='si' if p in man else 'no', carpeta=p.split('/')[0]))
for p in nuevos: rows.append(dict(ruta=p, publicado='pendiente (nuevo en INV-00.04)', bytes=os.path.getsize(p), sha256=H(p), clase=clase(p), en_manifiesto='no', carpeta=p.split('/')[0]))
ign = [l for l in git('ls-files', '--others', '--ignored', '--exclude-standard', '--directory') if not l.startswith(('rebind/', '.claude/'))]
loc = []
for d in ign:
    if d.endswith('/'):
        for r_, _, fs in os.walk(d):
            if '__pycache__' in r_: continue
            loc += [os.path.join(r_, f).replace('\\', '/') for f in fs]
    else: loc.append(d)
loc = [p for p in loc if '__pycache__' not in p]
nconf = sum('Confidencial' in p for p in loc)
for p in sorted(q for q in loc if 'Confidencial' not in q): rows.append(dict(ruta=p, publicado='no', bytes=os.path.getsize(p), sha256='' if 'Confidencial' in p else H(p), clase=clase(p), en_manifiesto='si' if p in man else 'no', carpeta=p.split('/')[0]))
rows.append(dict(ruta='(%d archivos bajo Confidencial/: nombres no publicados)' % nconf, publicado='no', bytes=0, sha256='', clase='Evidencia restringida', en_manifiesto='no', carpeta='INV-01.01.06.05.05.04'))
with open('INV-00.04/Inventario_completo.csv', 'w', newline='', encoding='utf8') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
ausentes = [m for m in man if m not in tracked]
fuera = [p for p in tracked if p not in man]
def tipo_aus(m): return 'piloto' if re.search(r'Pilotos?/', m) else ('fuentes' if '/Fuentes/' in m else 'otro')
C = dict(
 publicados=len(tracked), nuevos_pendientes_de_publicar=len(nuevos), local_adicional_no_publicado=len(loc), confidencial_nombres_omitidos=nconf, manifiesto_entradas=len(man), manifiesto_unicas=len(set(man)),
 manifiesto_presentes_en_git=len(man) - len(ausentes), manifiesto_ausentes_en_git=len(ausentes), ausentes_por_tipo=dict(collections.Counter(map(tipo_aus, ausentes))), ausentes_existen_localmente=sum(os.path.exists(m) for m in ausentes),
 publicados_fuera_del_manifiesto=len(fuera), fuera_por_carpeta=dict(sorted(collections.Counter(p.split('/')[0] if '/' in p else '(raíz)' for p in fuera).items())),
 por_clase_publicados=dict(sorted(collections.Counter(r['clase'] for r in rows if r['publicado'] == 'si').items())),
 por_clase_solo_local=dict(sorted(collections.Counter(r['clase'] for r in rows if r['publicado'] == 'no').items())),
 con_fuentes_publicadas=sum('/Fuentes/' in p and not p.endswith('.sha256') for p in tracked), con_confidencial_publicadas=sum('Confidencial/' in p for p in tracked),
 reglas='heurística por ruta; ver REGLAS en inventario.py')
pathlib.Path('INV-00.04/Conciliacion_manifiesto.json').write_text(json.dumps(C, ensure_ascii=False, indent=1, sort_keys=True), encoding='utf8'); print(json.dumps(C, ensure_ascii=False, indent=1))
print('ausentes (muestra):', ausentes[:4], [m for m in ausentes if tipo_aus(m) == 'otro'][:5])
