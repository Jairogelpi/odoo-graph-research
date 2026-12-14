"""Verificador de la documentación GENERAL (no necesita acceso al repositorio confidencial).
Comprueba: manifiesto de ficheros publicables, enlaces, identificadores, ausencia de términos sensibles, exclusión del repositorio confidencial y ACL.
La evidencia confidencial se verifica con Confidencial/herramientas/verificar_confidencial.py (propietario).
Uso: python verificar_general.py [--escribir-manifiesto]"""
import re, sys, hashlib, subprocess
from pathlib import Path
if '--publico' in sys.argv:  # modo público (Fase 3): sin material privado; el modo interno sigue igual
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'INV-01.01.10.08')); import verificacion_publica; sys.exit(verificacion_publica.main(sys.argv))
R = Path(__file__).resolve().parents[1]; fail = 0
def chk(ok, m):
    global fail; fail += not ok; print('OK   ' if ok else 'FALLO', m)
H = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
pub = [p for d in ('INV-01.01.06.05.05.03', 'INV-01.01.06.05.05.04', 'INV-01.01.06.06.01', 'INV-01.01.06.06.02', 'INV-01.01.06.06.03', 'INV-01.01.06.07.01', 'INV-01.01.06.07.02', 'INV-01.01.06.07.03', 'INV-01.01.06.07.04', 'INV-01.01.06.07.05', 'INV-01.01.06.07.06', 'INV-01.01.06.07.07', 'INV-01.01.06.07.08', 'INV-01.01.07.01', 'INV-01.01.08.01', 'INV-01.01.08.02', 'INV-01.01.09.01') if (R / d).is_dir() for p in sorted((R / d).rglob('*')) if p.is_file() and 'Confidencial' not in p.parts and '__pycache__' not in p.parts and 'Fuentes' not in p.parts and p.name != 'Manifiesto_general.sha256']
pub += [R / f'{m}.md' for m in ('KNOWLEDGE_REGISTER', 'OPEN_QUESTIONS', 'RESEARCH_MAP', 'COVERAGE_MATRIX', 'PRODUCT')]
man = R / 'INV-01.01.06.05.05.04' / 'Manifiesto_general.sha256'
if '--escribir-manifiesto' in sys.argv: man.write_text('\n'.join(f'{H(p)}  {p.relative_to(R).as_posix()}' for p in pub if p.name != 'verificar_general.py' or True) + '\n'); print('manifiesto escrito:', len(pub), 'ficheros')
for l in man.read_text().splitlines():
    h, f = l.split('  ', 1); chk((R / f).is_file() and H(R / f) == h, f'manifiesto {f}')
chk({p.relative_to(R).as_posix() for p in pub} == {l.split('  ', 1)[1] for l in man.read_text().splitlines()}, 'el manifiesto lista exactamente los ficheros publicables')
# términos sensibles
bad = re.compile(r'\bP0[456]\b|access_probe|access_mixed|\bM[1-8]_[a-z]|pedidos ajenos|Capturas_05\.03/(Obs|Orig)')
txt = [p for p in pub if p.suffix in ('.md', '.py', '.json', '.csv', '.sha256', '.log')]
for p in txt:
    if p.name == 'verificar_general.py': continue
    m = bad.search(p.read_text(encoding='utf8', errors='replace')); chk(not m, f'sin términos sensibles en {p.relative_to(R).as_posix()}' + (f' ({m.group(0)})' if m else ''))
# enlaces y rutas
for p in [x for x in txt if x.suffix == '.md']:
    for l in re.findall(r'\]\(([^)#\s]+)\)', p.read_text(encoding='utf8')):
        if l.startswith('http') or '*' in l: continue
        t = (p.parent / l).resolve()
        if 'Confidencial' in t.parts: chk(False, f'{p.name}: enlace a repositorio confidencial {l}'); continue
        chk(t.exists(), f'enlace {p.name} -> {l}')
# identificadores
mat = (R / 'INV-01.01.06.05.05.03' / 'Matriz.md').read_text(encoding='utf8'); hs = set(re.findall(r'^\|(H\d+|E-H17)\|', mat, re.M))
chk(len(hs) == 17, f'17 hipótesis en Matriz ({len(hs)})')
M = {m: (R / f'{m}.md').read_text(encoding='utf8') for m in ('KNOWLEDGE_REGISTER', 'OPEN_QUESTIONS', 'PRODUCT', 'COVERAGE_MATRIX')}
for k in [f'K{n}' for n in range(45, 65)]: chk(f'|{k}|' in M['KNOWLEDGE_REGISTER'], f'{k} definido')
for q in ['Q15', 'Q-S10', 'Q-S13', 'Q-S14', 'Q-S15', 'Q-S16'] + [f'Q{n}' for n in range(16, 23)]: chk(q in M['OPEN_QUESTIONS'], f'{q} presente')
for r in [f'REQ-SEC-0{i}' for i in range(1, 8)] + [f'REQ-REL-0{i}' for i in range(1, 5)]: chk(r in M['PRODUCT'] and r in M['COVERAGE_MATRIX'], f'{r} en PRODUCT y COVERAGE_MATRIX')
for h in set(re.findall(r'\bH(1[0-6]|[1-9])\b', ' '.join(M.values()))): chk(f'|H{h}|' in mat, f'H{h} citada existe en Matriz')
# exclusión y ACL
chk('Confidencial' in (R / '.gitignore').read_text() and 'Confidencial' in (R / '.dockerignore').read_text(), '.gitignore y .dockerignore excluyen Confidencial')
chk(not any('Confidencial' in l for l in man.read_text().splitlines()), 'el manifiesto no incluye nada confidencial')
o = subprocess.run(['icacls', str(R / 'INV-01.01.06.05.05.04' / 'Confidencial')], capture_output=True, text=True).stdout
ids = set(re.findall(r'([\w\\ ]+?):\(', o.replace('\n', ' ')))
chk(not any(re.search(r'Usuarios|Users|Everyone|Todos|Codex|Authenticated|Autenticados', i) for i in ids), f'ACL de Confidencial sin grupos generales ({sorted(i.strip() for i in ids)})')
print('fallos:', fail); sys.exit(1 if fail else 0)
