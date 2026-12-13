"""Construye Paquete_evaluador_reservado/ copiando el código CONGELADO (sin evaluador, sin oráculos, sin pruebas) y verifica que cada copia es idéntica a prototipos_v4."""
import shutil, pathlib, hashlib
D = pathlib.Path(__file__).resolve().parent; P = D / 'prototipos_v4'; Q = D / 'Paquete_evaluador_reservado'; C = Q / 'codigo'
if C.exists(): shutil.rmtree(C)
C.mkdir(parents=True)
for f in ('base.py', 'a1_relacional.py', 'a2_multigrafo.py', 'a4_hipergrafo.py', 'consultas.py', 'contrato.py'): shutil.copy2(P / f, C / f)
shutil.copy2(D / 'referencia.py', Q / 'referencia.py')
h = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
assert all(h(C / f.name) == h(P / f.name) for f in C.iterdir()); L = sorted(p for p in Q.rglob('*') if p.is_file() and p.name != 'MANIFIESTO.sha256' and '__pycache__' not in p.parts)
open(Q / 'MANIFIESTO.sha256', 'w', encoding='utf8', newline='\n').write(''.join('%s  %s\n' % (h(p), p.relative_to(Q).as_posix()) for p in L)); print(len(L), 'archivos')
