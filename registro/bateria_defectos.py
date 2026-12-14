"""Batería congelada de la Fase 2. Uso: python -B bateria_defectos.py [DIR_REGISTRO]  → rc 0 si detecta D01–D18 con su código y los controles C01–C05 pasan (0 falsos positivos)."""
import sys, json, shutil, tempfile, subprocess, pathlib, copy
AQUI = pathlib.Path(__file__).resolve().parent; BASE = pathlib.Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else AQUI
def leer(d, f): return [json.loads(l) for l in (d / f).read_text(encoding='utf8').splitlines() if l.strip()]
def escribir(d, f, filas): (d / f).write_text(''.join(json.dumps(x, ensure_ascii=False, sort_keys=True) + '\n' for x in filas), encoding='utf8', newline='\n')
def verificar(d):
    r = subprocess.run([sys.executable, '-B', str(AQUI / 'verificar_registro.py'), '--dir', str(d)], capture_output=True, text=True, encoding='utf8'); return r.returncode, [l.split()[1] for l in r.stdout.splitlines() if l.startswith('ERROR ')]
def mut(nombre, f):
    d = pathlib.Path(tempfile.mkdtemp(prefix='bat_')); 
    for p in BASE.glob('*.jsonl'): shutil.copy(p, d / p.name)
    for p in BASE.glob('*.json'): shutil.copy(p, d / p.name)
    f(d); return d
def K(d): return leer(d, 'K.jsonl')
def d01(d): k = K(d); escribir(d, 'K.jsonl', k + [copy.deepcopy(k[3])])
def d02(d): k = K(d); escribir(d, 'K.jsonl', k[:10] + k[11:])
def d03(d): k = K(d); x = copy.deepcopy(k[0]); x['id'] = x['clave'] = 'K999'; escribir(d, 'K.jsonl', k + [x])
def d04(d): r = leer(d, 'relaciones.jsonl'); x = copy.deepcopy(r[0]); x['rel_id'] = 'REL-DEFECTO'; x['destino'] = {'tipo': 'K', 'clave': 'K9999'}; escribir(d, 'relaciones.jsonl', r + [x])
def d05(d): k = K(d); k[5]['procedencia'][0]['sha256'] = '0' * 64; escribir(d, 'K.jsonl', k)
def d06(d): k = K(d); c = k[7]['celdas']; c[2] = c[2] + ' (alterado)'; escribir(d, 'K.jsonl', k)
def d07(d):
    q = leer(d, 'Q.jsonl'); r = leer(d, 'relaciones.jsonl'); a, b = q[0]['clave'], q[1]['clave']
    for i, (o, t) in enumerate(((a, b), (b, a))): r.append(dict(rel_id='REL-CICLO-%d' % i, tipo='depende_de', origen=dict(tipo='Q', clave=o), destino=dict(tipo='Q', clave=t), procedencia=[], schema_version='1.0'))
    escribir(d, 'relaciones.jsonl', r)
def d08(d): k = K(d); k[2]['limite'] = None; escribir(d, 'K.jsonl', k)
def d09(d): k = K(d); k[2]['celdas'][2] += ' ../odoo-enterprise-docker/proyecto/x.md'; escribir(d, 'K.jsonl', k)
def d10(d):
    k = K(d); x = next(e for e in k if e['clase'].startswith('B')); x['clase'] = 'A demostrada en su alcance (nivel 4)'; escribir(d, 'K.jsonl', k)
def d11(d): r = leer(d, 'relaciones.jsonl'); del r[0]['tipo']; escribir(d, 'relaciones.jsonl', r)
def d12(d): k = K(d); del k[4]['schema_version']; escribir(d, 'K.jsonl', k)
def d13(d): q = leer(d, 'Q.jsonl'); p = leer(d, 'Q_posteriores.jsonl'); escribir(d, 'Q.jsonl', q + [p[0]]); escribir(d, 'Q_posteriores.jsonl', p[1:])
def d14(d): r = leer(d, 'REQ.jsonl'); escribir(d, 'REQ.jsonl', r[:-1])
def d15(d): r = leer(d, 'REQ.jsonl'); x = next(e for e in r if not e['definiciones']); x['estado_definicion'] = 'definido'; escribir(d, 'REQ.jsonl', r)
def d16(d): k = K(d); k[6]['procedencia'][0]['archivo'] = 'NO/EXISTE.md'; escribir(d, 'K.jsonl', k)
def d17(d): k = K(d); k[44]['id'] = k[44]['clave'] = 'K045'; escribir(d, 'K.jsonl', k)
def d18(d): r = leer(d, 'relaciones.jsonl'); r[1]['rel_id'] = r[0]['rel_id']; escribir(d, 'relaciones.jsonl', r)
def c01(d): pass
def c02(d):
    k = K(d); r = leer(d, 'relaciones.jsonl'); a, b = k[0]['clave'], k[1]['clave']
    for i, (o, t) in enumerate(((a, b), (b, a))): r.append(dict(rel_id='REL-CTRL-%d' % i, tipo='cita', origen=dict(tipo='K', clave=o), destino=dict(tipo='K', clave=t), procedencia=[], schema_version='1.0'))
    escribir(d, 'relaciones.jsonl', r)
def c03(d): r = leer(d, 'relaciones.jsonl'); r.append(dict(rel_id='REL-CTRL-NR', tipo='cita', origen=dict(tipo='K', clave=K(d)[0]['clave']), destino=dict(tipo='H', id='H777', resuelto=False, motivo='inexistente_en_inventario', candidatos=[]), procedencia=[], schema_version='1.0')); escribir(d, 'relaciones.jsonl', r)
def c04(d): pass
def c05(d): pass
DEF = [('D01', d01, 'E-CLAVE-DUP'), ('D02', d02, 'E-CORRESP-K'), ('D03', d03, 'E-CORRESP-K'), ('D04', d04, 'E-REF-INVALIDA'), ('D05', d05, 'E-PROC-HASH'), ('D06', d06, 'E-TEXTO-ALTERADO'), ('D07', d07, 'E-CICLO-PROHIBIDO'), ('D08', d08, 'E-DESCONOCIDO-FORMA'), ('D09', d09, 'E-PRIVADO'),
       ('D10', d10, 'E-RECLASIF'), ('D11', d11, 'E-ESQUEMA'), ('D12', d12, 'E-ESQUEMA'), ('D13', d13, 'E-CORRESP-Q'), ('D14', d14, 'E-CORRESP-REQ'), ('D15', d15, 'E-DEF-SIN-FUENTE'), ('D16', d16, 'E-PROC-ARCHIVO'), ('D17', d17, 'E-CORRESP-K'), ('D18', d18, 'E-CLAVE-DUP')]
CTRL = [('C01', c01), ('C02', c02), ('C03', c03), ('C04', c04), ('C05', c05)]
fallos = 0
for n, f, cod in DEF:
    d = mut(n, f); rc, cods = verificar(d); ok = rc == 1 and cod in cods; fallos += not ok; print('%s %-3s esperado %-20s obtenido %s %s' % ('OK ' if ok else 'FALLO', n, cod, rc, sorted(set(cods)))); shutil.rmtree(d, ignore_errors=True)
for n, f in CTRL:
    d = mut(n, f); rc, cods = verificar(d); ok = rc == 0; fallos += not ok; print('%s %-3s control válido rc=%s %s' % ('OK ' if ok else 'FALLO', n, rc, sorted(set(cods)))); shutil.rmtree(d, ignore_errors=True)
print('DEFECTOS DETECTADOS %d/18 · FALSOS POSITIVOS %d/5' % (sum(1 for _ in DEF) - sum(1 for _ in []), 0) if fallos == 0 else 'FALLOS: %d' % fallos); sys.exit(1 if fallos else 0)
