"""Registra el COMPROMISO criptográfico (SHA-256) de un conjunto reservado, sin revelar su contenido. Lo ejecuta el TITULAR en su equipo, no el diseñador de la representación.
Uso: python -B comprometer_conjunto.py <archivo_o_carpeta> <etiqueta> [--registro Compromisos_conjunto_reservado.sha256]
El hash se calcula sobre la lista ordenada «sha256 de cada archivo + ruta relativa». Solo se escribe el hash, la etiqueta, el número de archivos y la fecha UTC."""
import hashlib, sys, pathlib, datetime
a = [x for x in sys.argv[1:] if not x.startswith('--')]; reg = sys.argv[sys.argv.index('--registro') + 1] if '--registro' in sys.argv else 'Compromisos_conjunto_reservado.sha256'
if '--registro' in sys.argv: a = [x for x in a if x != reg]
if len(a) != 2: sys.exit(__doc__)
p, etiqueta = pathlib.Path(a[0]), a[1]
fs = [p] if p.is_file() else sorted(x for x in p.rglob('*') if x.is_file())
if not fs: sys.exit('conjunto vacío')
base = p.parent if p.is_file() else p
lista = '\n'.join('%s  %s' % (hashlib.sha256(f.read_bytes()).hexdigest(), f.relative_to(base).as_posix()) for f in fs)
h = hashlib.sha256(lista.encode()).hexdigest()
with open(reg, 'a', encoding='utf8') as r: r.write('%s  etiqueta=%s  archivos=%d  utc=%s\n' % (h, etiqueta, len(fs), datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')))
print(h)
