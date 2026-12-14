"""Verificador determinista mínimo de la clasificación de las entradas K (Fase 0).
Uso: python -B verificar_clasificacion_K.py [--generar]    (sin argumentos solo verifica; --generar reescribe Clasificacion_K.csv)
Deriva todo de KNOWLEDGE_REGISTER.md y de los archivos versionados (git ls-files); no clasifica nada por criterio propio: aplica reglas fijas sobre el texto de cada fila."""
import re, csv, sys, io, hashlib, subprocess, pathlib
AQUI = pathlib.Path(__file__).resolve().parent; RAIZ = AQUI.parents[1]; CSV = AQUI / 'Clasificacion_K.csv'
COLS = ['K', 'nivel_declarado', 'clase_exclusiva', 'resultado_hipotesis', 'disponibilidad_evidencia', 'suficiencia_segun_nivel', 'n_enlaces_archivo', 'n_enlaces_externos', 'n_enlaces_no_publicados', 'sin_limite']
CLASES = ['A demostrada en su alcance (nivel 4)', 'B parcial (nivel 3)', 'C parcial (nivel 2, sin ejecucion)', 'D no evaluada (nivel 1 o hipotesis de diseno)', 'E sin nivel asignable (evidencia fuera del repositorio)']
ESPERADO = dict(total=183, A=43, B=51, C=79, D=5, E=5, refutadas=2, sin_limite=167, sin_ningun_enlace=109, sin_enlace_a_archivo_del_repo=113)
def derivar():
    tracked = set(subprocess.run(['git', 'ls-files'], cwd=RAIZ, capture_output=True, text=True, encoding='utf8').stdout.splitlines())
    filas = []
    for l in (RAIZ / 'KNOWLEDGE_REGISTER.md').read_text(encoding='utf8').splitlines():
        if not re.match(r'\|K\d+\|', l): continue
        p = l.strip('|').split('|'); k = p[0]; nivel = p[1].strip(); afirm = p[2]; lim = p[4].strip() if len(p) > 4 else ''
        enl = re.findall(r'\]\(([^)#]+)', l); ext = [x for x in enl if x.startswith('..')]; arch = [x for x in enl if not x.startswith('..')]; nopub = [x for x in arch if x not in tracked]
        m = re.match(r'([1-4])\b', nivel); d = int(m.group(1)) if m else 0
        clase = CLASES[4] if d == 0 else CLASES[0] if d == 4 else CLASES[1] if d == 3 else CLASES[3] if (d == 1 or 'hip' in nivel.lower()) else CLASES[2]
        refut = 'refutada' if re.search(r'\bH\d+[a-z]?\b[^.]{0,40}refutada|\(H\d+[a-z]?\s+refutada\)|H\d+[a-z]? refutada', afirm) else 'no_registrado_en_la_fila'
        disp = 'ausente' if 'Sin evidencia propia' in nivel else 'privada' if (ext or 'restringido' in afirm or 'confidencial' in afirm.lower()) else 'publica'
        suf = {4: 'ejecutada', 3: 'parcial', 2: 'sin_ejecucion', 1: 'insuficiente', 0: 'no_valorable'}[d]
        filas.append([k, nivel[:40] if d else 'sin_nivel', clase, refut, disp, suf, len(arch), len(ext), len(nopub), 'si' if not lim else 'no'])
    return filas
def a_csv(filas):
    b = io.StringIO(newline=''); w = csv.writer(b, delimiter=';', lineterminator='\n'); w.writerow(COLS); w.writerows(filas); return b.getvalue()
def main():
    f1 = derivar(); t1 = a_csv(f1); t2 = a_csv(derivar()); fallos = []
    ok = lambda c, m: None if c else fallos.append(m)
    if '--generar' in sys.argv: CSV.write_text(t1, encoding='utf8', newline='\n'); print('generado', CSV.name)
    ok(t1 == t2, 'derivación no determinista'); ok(hashlib.sha256(t1.encode()).hexdigest() == hashlib.sha256(t2.encode()).hexdigest(), 'hash distinto')
    ids = [r[0] for r in f1]; ok(len(ids) == len(set(ids)), 'K duplicado en el registro'); ok(ids == ['K%02d' % i for i in range(1, len(ids) + 1)], 'ids no contiguos o mal ordenados')
    ok(CSV.exists() and CSV.read_text(encoding='utf8') == t1, 'Clasificacion_K.csv no coincide con la derivación (usar --generar)')
    csv_ids = [r['K'] for r in csv.DictReader(CSV.open(encoding='utf8', newline=''), delimiter=';')] if CSV.exists() else []
    ok(sorted(csv_ids) == sorted(ids) and all(csv_ids.count(i) == 1 for i in ids), 'cada K debe aparecer exactamente una vez en el CSV')
    ok(all(r[2] in CLASES for r in f1), 'clase fuera del dominio'); n = {c[0]: sum(r[2] == c for r in f1) for c in CLASES}
    ok(sum(n.values()) == len(ids), 'las clases no son exhaustivas y excluyentes')
    obt = dict(total=len(ids), A=n['A'], B=n['B'], C=n['C'], D=n['D'], E=n['E'], refutadas=sum(r[3] == 'refutada' for r in f1), sin_limite=sum(r[9] == 'si' for r in f1), sin_ningun_enlace=sum(r[6] + r[7] == 0 for r in f1), sin_enlace_a_archivo_del_repo=sum(r[6] == 0 for r in f1))
    for k, v in ESPERADO.items(): ok(obt[k] == v, '%s: esperado %s, obtenido %s' % (k, v, obt[k]))
    print(obt); print('sha256(csv derivado) =', hashlib.sha256(t1.encode()).hexdigest()); print('FALLOS:', len(fallos)); [print(' -', f) for f in fallos]; return 1 if fallos else 0
if __name__ == '__main__': sys.exit(main())
