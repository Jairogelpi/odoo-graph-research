"""Lista cada referencia archivo.py:líneas de los documentos 08.01 con la función contenedora y el texto de la primera y última línea citadas.
Uso: python verificar_referencias.py > Verificacion_referencias.md  (la revisión de que el texto respalda la afirmación es humana)."""
import re, sys
from pathlib import Path
D = Path(__file__).resolve().parent; F = D / 'Fuentes'
names = {p.name for p in F.glob('*.py')}
pat = re.compile(r'(?<![\w/])([a-z_]+\.py):(\d+(?:-\d+)?(?:,\d+(?:-\d+)?)*)')
def encl(ls, n):
    ind = lambda t: len(t) - len(t.lstrip())
    cur = ind(ls[n - 1]) if n <= len(ls) and ls[n - 1].strip() else 99
    for i in range(min(n, len(ls)) - 1, -1, -1):
        t = ls[i]; m = re.match(r'\s*(?:async\s+)?(?:def|class)\s+(\w+)', t)
        if m and ind(t) < cur: return m.group(1)
        if t.strip() and not t.lstrip().startswith(('#', '@')): cur = min(cur, ind(t))
    return '-'
cache = {}
print('# Verificación de referencias de línea · 08.01\n\nGenerado por `verificar_referencias.py`.\n\n|Documento|Referencia|Función contenedora|Primera línea|Última línea|\n|---|---|---|---|---|')
bad = 0
for d in ('Informe.md', 'Modelo_logico_fisico.md', 'Matriz_correspondencias.md', 'Catalogo_excepciones.md', 'Protocolo_extraccion_propuesto.md'):
    for n, line in enumerate((D / d).read_text(encoding='utf8').split('\n'), 1):
        for m in pat.finditer(line):
            f = m.group(1)
            if f not in names: continue  # archivos de otras carpetas (p. ej. verificar_referencias.py)
            ls = cache.setdefault(f, (F / f).read_text(encoding='utf8').split('\n'))
            for part in m.group(2).split(','):
                a, _, b = part.partition('-'); a = int(a); b = int(b or a)
                if b > len(ls): print(f'|{d}:{n}|`{f}:{part}`|FUERA DE RANGO|||'); bad += 1; continue
                print(f'|{d}:{n}|`{f}:{part}`|{encl(ls, a)}|`{ls[a-1].strip()[:70]}`|`{ls[b-1].strip()[:70]}`|'.replace('|`|', '|`').replace('``', '` `'))
print(f'\nFuera de rango: {bad}', file=sys.stderr)
