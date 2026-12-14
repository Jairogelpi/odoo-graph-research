"""Puntúa las 16 sesiones según Protocolo_F5.md. Uso: python -B evaluar.py → resultados/evaluacion.json. El juez es una sesión sin herramientas que no conoce la condición."""
import json, re, random, subprocess, shutil, pathlib, tempfile
AQUI = pathlib.Path(__file__).resolve().parent; RAIZ = AQUI.parent; BASE = 'a58437a'
T = {t['id']: t for t in json.loads((AQUI / 'tareas.json').read_text(encoding='utf-8'))}
git = lambda *a: subprocess.run(['git', '-C', str(RAIZ), *a], capture_output=True, check=True).stdout.decode('utf-8', 'replace')
ARCH = git('ls-tree', '-r', '--name-only', BASE).splitlines()
DOCS = git('grep', '-h', '-I', '', BASE, '--', '*.md')
REQS = set(re.findall(r'REQ-[A-Z0-9]+-\d+[a-z]?', DOCS))
def citas_inexistentes(txt):
    mal = []
    for m in re.finditer(r'(?<![\w./-])((?:\.\./)*[\w.-]+(?:/[\w.-]+)*\.(?:md|py|json|jsonl|csv|txt|sha256|log))(?::(\d+))?', txt):
        p, n = m.group(1), m.group(2)
        fs = [a for a in ARCH if a == p or a.endswith('/' + p)]
        if not fs:
            if p not in DOCS and p != 'recuperar.py': mal.append(p)
        elif n and all(int(n) > git('show', '%s:%s' % (BASE, a)).count('\n') + 1 for a in fs): mal.append('%s:%s' % (p, n))
    mal += ['K' + k for k in re.findall(r'(?<![\w-])K(\d+)\b', txt) if not 1 <= int(k) <= 183]
    mal += ['Q' + q for q in re.findall(r'(?<![\w-])Q(\d+)\b', txt) if not 1 <= int(q) <= 122]
    mal += [r for r in re.findall(r'REQ-[A-Z0-9]+-\d+[a-z]?', txt) if r not in REQS]
    return sorted(set(mal))
def total(u): return (u.get('input_tokens') or 0) + (u.get('cache_creation_input_tokens') or 0) + (u.get('cache_read_input_tokens') or 0)
def leer(tid, cond):
    ev = [json.loads(l) for l in (AQUI / 'resultados' / 'crudos' / ('%s_%s.jsonl' % (tid, cond))).read_text(encoding='utf-8', errors='replace').splitlines() if l.startswith('{')]
    fin = [e for e in ev if e.get('type') == 'result'][-1]; reqs = {}; usos = []; rec = 0; fuera = []
    for e in ev:
        m = e.get('message') or {}
        if e.get('type') == 'assistant':
            reqs.setdefault(m.get('id'), total(m.get('usage') or {}))
            usos += [c for c in m.get('content', []) if c.get('type') == 'tool_use']
        if e.get('type') == 'user':
            for c in (m.get('content') if isinstance(m.get('content'), list) else []):
                if c.get('type') == 'tool_result': rec += len(json.dumps(c.get('content'), ensure_ascii=False))
    negados = {d.get('tool_use_id') for d in fin.get('permission_denials', [])}
    for c in usos:
        s = json.dumps(c.get('input'), ensure_ascii=False)
        if c['id'] not in negados and re.search(r'odoo_research|tareas\.json|INV-01\.01\.10\.10', s): fuera.append(s[:120])
    u = fin['usage']; ans = fin.get('result') or ''
    plano = ans.replace('\\', '/')
    g = T[tid]['evidencia']
    return dict(tarea=tid, cond=cond, subtipo=fin.get('subtype'), respuesta=ans,
                cobertura=sum(any(a in plano for a in grupo) for grupo in g) / len(g), citas_inexistentes=citas_inexistentes(plano),
                contexto=total(u), contexto_inicial=list(reqs.values())[0] if reqs else 0, contexto_max=max(reqs.values()) if reqs else 0,
                entrada=u.get('input_tokens'), cache_creacion=u.get('cache_creation_input_tokens'), cache_lectura=u.get('cache_read_input_tokens'), salida=u.get('output_tokens'),
                razonamiento=(u.get('output_tokens_details') or {}).get('thinking_tokens'), usd=fin.get('total_cost_usd'), segundos=fin.get('duration_ms', 0) / 1000,
                llamadas=len(usos), denegadas=len(negados), recuperar=sum('recuperar.py' in json.dumps(c.get('input')) for c in usos), recuperado_chars=rec, accesos_fuera=fuera)
R = [leer(t, c) for t in T for c in ('B0', 'B1')]
juez_dir = tempfile.mkdtemp(prefix='f5j_'); gasto_juez = 0.0
orden = list(range(len(R))); random.Random(777).shuffle(orden)
for i in orden:
    r = R[i]; t = T[r['tarea']]
    limpio = re.sub(r'(recuperar\.py[^\n`]*|registro/[\w.-]+)', '[fuente]', r['respuesta'])
    prompt = ('Evalúa una respuesta frente a una lista de puntos. Para cada punto decide si la respuesta lo cumple (afirma eso, sin contradecirlo en otra parte). Sé estricto y no completes lo que la respuesta no dice. '
              'Devuelve SOLO un array JSON de %d booleanos, en orden.\n\nPREGUNTA: %s\n\nPUNTOS:\n%s\n\nRESPUESTA:\n%s') % (len(t['puntos']), t['pregunta'], '\n'.join('%d. %s' % (n + 1, p[0]) for n, p in enumerate(t['puntos'])), limpio)
    p = subprocess.run([shutil.which('claude'), '-p', '--model', 'claude-sonnet-5-5', '--effort', 'medium', '--safe-mode', '--strict-mcp-config', '--tools', '', '--output-format', 'json', '--max-budget-usd', '0.3'], cwd=juez_dir, input=prompt.encode('utf-8'), capture_output=True, timeout=600)
    j = json.loads(p.stdout.decode('utf-8')); j = [x for x in j if x.get('type') == 'result'][-1] if isinstance(j, list) else j
    gasto_juez += j.get('total_cost_usd', 0)
    v = json.loads(re.search(r'\[[\s\S]*?\]', j['result']).group(0)); assert len(v) == len(t['puntos'])
    r['puntos'] = v; r['exactitud'] = sum(v) / len(v); r['omisiones_criticas'] = [n + 1 for n, (ok, pt) in enumerate(zip(v, t['puntos'])) if pt[1] and not ok]
(AQUI / 'resultados' / 'evaluacion.json').write_text(json.dumps({'juez_usd': gasto_juez, 'ejecuciones': R}, ensure_ascii=False, indent=1), encoding='utf-8')
print('tarea cond exact cobert omCrit citasMal   ctx  ctxMax   USD   s llam rec fuera')
for r in R: print('%-5s %-4s %5.2f %6.2f %-7s %-4d %8d %6d %.3f %4.0f %3d %3d %d %s' % (r['tarea'], r['cond'], r['exactitud'], r['cobertura'], r['omisiones_criticas'] or '-', len(r['citas_inexistentes']), r['contexto'], r['contexto_max'], r['usd'], r['segundos'], r['llamadas'], r['recuperar'], len(r['accesos_fuera']), r['subtipo'] if r['subtipo'] != 'success' else ''))
for c in ('B0', 'B1'):
    s = [r for r in R if r['cond'] == c]; m = lambda k: sum(r[k] for r in s) / len(s)
    print(c, 'exact %.3f cobert %.3f omCrit %d citasMal %d ctx %d usd %.3f s %.0f llamadas %.1f denegadas %d' % (m('exactitud'), m('cobertura'), sum(len(r['omisiones_criticas']) for r in s), sum(len(r['citas_inexistentes']) for r in s), sum(r['contexto'] for r in s), sum(r['usd'] for r in s), sum(r['segundos'] for r in s), m('llamadas'), sum(r['denegadas'] for r in s)))
print('juez USD %.3f' % gasto_juez); print('citas mal:', {(r['tarea'], r['cond']): r['citas_inexistentes'] for r in R if r['citas_inexistentes']})
