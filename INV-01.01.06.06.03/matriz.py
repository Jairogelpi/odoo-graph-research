"""Genera Matriz.md desde las capturas y Hipotesis.json."""
import json, collections
from pathlib import Path
D = Path(__file__).parent
ds = [json.loads(l) for l in (D / 'Observaciones.jsonl').read_text(encoding='utf8').splitlines()]
hy = json.loads((D / 'Hipotesis.json').read_text(encoding='utf8'))
o = ['# Matriz de resultados · E-REL-1', '', f'{len(ds)} pruebas (13 brazos × 3 bloques × 2 modos). Generada por `matriz.py`. Criterios: [Protocolo.md](Protocolo.md) §6.', '', '## 1. Hipótesis', '', '|ID|Clasificación|Evidencia|', '|---|---|---|']
for h in ('H1', 'H2', 'H3', 'H4', 'H5', 'H6', 'H7', 'H8', 'H9', 'H10', 'H11'):
    e, n = hy[h]; o.append(f'|{h}|{e}|{(n if isinstance(n, str) else "ver §4")[:300].replace("|", "/")}|')
o += ['', '## 2. Pasos con predicción por brazo (cumplen / totales, todas las repeticiones y modos)', '', '|Brazo|Pasos con predicción|Cumplen|Pasos sin predicción (descriptivos)|', '|---|---|---|---|']
by = collections.defaultdict(list)
for d in ds: by[d['clave'][1]].append(d)
for a, xs in sorted(by.items()):
    t = [s for d in xs for s in d['steps'] if s['ok'] is not None]; nn = sorted({s['n'] for d in xs for s in d['steps'] if s['ok'] is None})
    o.append(f'|{a}|{len({s["n"] for s in t})}|{sum(1 for s in t if s["ok"])}/{len(t)}|{", ".join(nn)[:140]}|')
def one(a, n):
    d = next(d for d in ds if d['clave'][1] == a and d['clave'][2] == 'min' and d['clave'][0] == 1); return next(s for s in d['steps'] if s['n'] == n)['got']
o += ['', '## 3. Observaciones descriptivas (bloque 1, modo `min`)', '', '|Dato|Valor|', '|---|---|',
      f'|P1 · caché del campo tras escribir el destino (ids en caché)|`{one("P1", "cache_tras_write")}`|', f'|P1 · caché antes|`{one("P1", "cache_antes")}`|',
      f'|P1 · trabajo pendiente tras el write (no almacenado)|`{one("P1", "pendiente_tras_write")}`|', f'|A1 · trabajo pendiente tras el write de origen (almacenado)|`{one("A1", "pendiente_tras_write")}`|',
      f'|A1 · trabajo pendiente tras la lectura|`{one("A1", "pendiente_tras_lectura")}`|', f'|P3 · testigos en caché antes / tras mover|`{one("P3", "cache_testigos_antes")}` / `{one("P3", "cache_testigos_tras_mover")}`|',
      f'|P4 · columna del destino NULL|`{one("P4", "sql_columna_c3")}`|']
o += ['', '## 4. U1 · caracterización sin predicción (H5; las 6 pruebas dieron lo mismo)', '', '|Operación (usuario ordinario, registros propios salvo el control)|Resultado|', '|---|---|']
d = next(d for d in ds if d['clave'][1] == 'U1' and d['clave'][2] == 'min')
for s in d['steps']: o.append(f'|{s["n"]}|{str(s["got"])[:100]}|')
(D / 'Matriz.md').write_text('\n'.join(o) + '\n', encoding='utf8'); print('ok', len(o))
