"""Catálogo unificado de requisitos (REQ-*) desde los archivos .md versionados. Clasificación PROVISIONAL por familia (ver REGLAS). Uso: python -B catalogo_requisitos.py → Catalogo_requisitos.csv/.md"""
import re, subprocess, csv, collections, os, pathlib
R = pathlib.Path(__file__).resolve().parents[1]; os.chdir(R)
tr = subprocess.run(['git', 'ls-files', '*.md'], capture_output=True, text=True).stdout.splitlines() + ['INV-00.04/Hallazgos_requisitos.md']
D = {}
for p in tr:
    if 'Corte_anterior' in p or not os.path.exists(p): continue
    s = open(p, encoding='utf8', errors='replace').read()
    for m in re.finditer(r'^\|\s*(REQ-[A-Z]+-\d+)\s*\|([^|\n]{10,400})', s, re.M): D.setdefault(m.group(1), (p, m.group(2).strip()))
    for m in re.finditer(r'\*\*(REQ-[A-Z]+-\d+)\*\*\s*([^;.\n]{10,300})', s): D.setdefault(m.group(1), (p, m.group(2).strip()))
ids = set(); t = open('PRODUCT.md', encoding='utf8').read()
for m in re.finditer(r'REQ-([A-Z]+)-(\d+)(?:\.\.(\d+))?', t):
    for n in range(int(m.group(2)), int(m.group(3) or m.group(2)) + 1): ids.add('REQ-%s-%02d' % (m.group(1), n))
ids |= set(D); ids = {i for i in ids if '-AUD-' not in i}
REGLAS = {  # familia: (clase, nota)
 'TOP': ('V01', 'topología estructural'), 'FIS': ('V01', 'representación física'), 'OBS': ('V01', 'contrato de observación'), 'REL': ('EXT', 'semántica de relaciones y operaciones; REL-01..04 V01'),
 'SEC': ('EXT', 'conocimiento ≠ autoridad; bloquea ejecutar operaciones'), 'SRCH': ('POST', 'búsqueda'), 'INV': ('VAL', 'invariantes empresariales (AUD-04)'), 'CAU': ('VAL', 'causal; separado hasta AUD-01'), 'CONS': ('VAL', 'sin texto localizado')}
NOM = {'V01': 'Obligatorio v0.1', 'EXT': 'Obligatorio para extensibilidad', 'POST': 'Fase posterior', 'HIP': 'Hipótesis de producto', 'REC': 'Rechazado', 'VAL': 'Pendiente de validación'}
rows = []
for i in sorted(ids, key=lambda x: (x.split('-')[1], int(x.split('-')[2]))):
    fam, n = i.split('-')[1], int(i.split('-')[2]); c, nota = REGLAS[fam]
    if fam == 'REL': c = 'V01' if n <= 4 else ('POST' if n == 32 else 'EXT')
    if fam == 'OBS' and n == 9: c = 'EXT'
    src, txt = D.get(i, ('PRODUCT.md (texto agrupado en prosa)', '(texto individual no localizado)'))
    rows.append(dict(id=i, familia=fam, clase=c, clase_nombre=NOM[c], texto=txt[:200], fuente=src, nota=nota, texto_localizado='si' if i in D else 'no'))
with open('INV-00.04/Catalogo_requisitos.csv', 'w', newline='', encoding='utf8') as f: w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
cc = collections.Counter(r['clase_nombre'] for r in rows); cf = collections.Counter((r['familia'], r['clase']) for r in rows)
o = ['# Catálogo unificado de requisitos (INV-00.04)', '', 'Generado por [catalogo_requisitos.py](catalogo_requisitos.py) desde los .md versionados ([CSV](Catalogo_requisitos.csv)). **La clasificación es provisional y por familia** (REGLAS en el script); no sustituye la reconciliación individual (AUD-01). No hay requisitos «rechazados» todavía. «Obligatorio v0.1» no obliga a implementar el producto: v0.1 = núcleo estructural y de solo lectura ([09.01](../INV-01.01.09.01/Arquitectura_adquisicion.md)).', '',
     '**Total: %d identificadores** (%d con texto individual localizado; %d sin él). Por clase: %s.' % (len(rows), sum(r['texto_localizado'] == 'si' for r in rows), sum(r['texto_localizado'] == 'no' for r in rows), dict(cc)), '', '|Familia|Clase|n|Criterio|', '|---|---|---|---|']
for (f, c), n in sorted(cf.items()): o.append('|%s|%s|%d|%s|' % (f, NOM[c], n, REGLAS[f][1]))
o += ['', '## Requisitos nuevos de esta auditoría (propuestos)', '|ID|Requisito|Clase|', '|---|---|---|',
 '|REQ-AUD-01|Consistencia temporal: las capturas de una misma observación comparable declaran su ventana temporal y el modo de consistencia (instantánea única, secuencial, concurrente); una contradicción solo se interpreta como tal si la consistencia lo permite.|V01|',
 '|REQ-AUD-02|La revisión de una observación distingue: versión de Odoo, módulos, código de módulos (huella), personalizaciones/campos manuales, estructura física y momento; el digest de módulos no basta.|V01|',
 '|REQ-AUD-03|El reconciliador compara definiciones efectivas (columnas, método, predicado, validez) y no solo nombres ni comentarios; distingue esquemas.|V01|',
 '|REQ-AUD-04|Toda verificación declara su tipo (integridad documental, reproducibilidad, validez científica, seguridad) y distingue «no comprobado» de «correcto».|V01|',
 '|REQ-AUD-05|Distinguir propiedad declarada en el código de propiedad efectiva en el registro (p. ej. `ondelete`) y conservar ambas procedencias.|EXT|',
 '|REQ-AUD-06|El núcleo debe poder incorporar vistas, automatizaciones y agentes sin rediseñar la identidad ni la procedencia.|EXT|']
pathlib.Path('INV-00.04/Catalogo_requisitos.md').write_text('\n'.join(o) + '\n', encoding='utf8'); print(dict(cc), len(rows))
