"""Recuperación selectiva sobre registro/ (solo lectura). python recuperar.py buscar TERMINOS... | python recuperar.py ver ID [ID...]
Las fuentes originales (ruta:línea) son la autoridad; el registro está incompleto y puede no contener lo que buscas."""
import sys, json, glob, unicodedata, pathlib, collections
sys.stdout.reconfigure(encoding='utf-8')
R = pathlib.Path(__file__).resolve().parent / 'registro'
E = {}; REL = []
for f in sorted(R.glob('*.jsonl')):
    for l in f.read_text(encoding='utf-8').splitlines():
        x = json.loads(l)
        if f.name == 'relaciones.jsonl': REL.append(x)
        else: E[x['clave']] = x
def norm(s): return ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if unicodedata.category(c) != 'Mn')
def texto(e): return ' | '.join(e['celdas']) if e['tipo'] == 'K' else ' '.join(d['texto'] for d in e.get('definiciones', [])) or e.get('ruta', '')
def proc(e): return ', '.join('%s:%d' % (p['archivo'], p['linea']) for p in e['procedencia'][:3])
def linea(k, n=160):
    e = E[k]; return '%s [%s%s] %s  <%s>' % (k, e['tipo'], '; PENDIENTE de recuperar' if e['estado_definicion'] == 'pendiente_de_recuperar' else '', texto(e)[:n], proc(e))
a = sys.argv[1:]
if len(a) >= 2 and a[0] == 'buscar':
    ts = [norm(t) for t in a[1:]]
    sc = {k: sum(t in norm(k + ' ' + texto(e)) for t in ts) for k, e in E.items()}
    top = sorted((k for k in sc if sc[k]), key=lambda k: (-sc[k], k))[:12]
    for k in top: print(linea(k))
    print('(%d coincidencias; se muestran %d)' % (sum(1 for v in sc.values() if v), len(top)))
elif len(a) >= 2 and a[0] == 'ver':
    for q in a[1:]:
        ks = [k for k in E if k == q or k.endswith('::' + q)]
        if not ks: print(q, ': no está en el registro (no implica que no exista en las fuentes)'); continue
        if len(ks) > 1: print(q, ': identificador AMBIGUO, %d entidades' % len(ks))
        for k in ks[:8]:
            print(linea(k, 1500))
            vec = [(r['tipo'], '→', r['destino']) for r in REL if r['origen'].get('clave') == k] + [(r['tipo'], '←', r['origen']) for r in REL if r['destino'].get('clave') == k]
            for t, d, x in vec[:15]:
                c = x.get('clave'); print('   %s %s %s' % (t, d, linea(c, 120) if c in E else '%s %s (no resuelto: %s)' % (x['tipo'], x.get('id'), x.get('motivo'))))
else: print(__doc__)
