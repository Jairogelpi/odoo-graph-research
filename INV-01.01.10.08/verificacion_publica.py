"""Modo público de verificar_general.py (`python verificar_general.py --publico`). Solo lee; ejecuta los verificadores versionados en el propio clon.
Estados: OK · FALLO · NO_COMPROBADO_PÚBLICO · ERROR_ENTORNO · AVISO (ver Criterios_F3.md). Opciones: --salida FICHERO.json (resultado normalizado, sin tiempos)."""
import sys, os, re, json, subprocess, pathlib, collections
AQUI = pathlib.Path(__file__).resolve().parent; RAIZ = AQUI.parent; sys.path.insert(0, str(AQUI))
import generar_manifiesto_publico as G
RES = []
def reg(estado, comp, detalle=''): RES.append({'estado': estado, 'comprobacion': comp, 'detalle': detalle})
def main(argv):
    try: ver = G.versionados()
    except Exception as e: reg('ERROR_ENTORNO', 'git ls-files', type(e).__name__); return cierre(argv)
    # 1 integridad criptográfica del manifiesto público
    mf = RAIZ / G.MANIFIESTO
    if not mf.exists(): reg('FALLO', 'Manifiesto_publico.sha256', 'no existe')
    else:
        ent = [l.split('  ', 1) for l in mf.read_text(encoding='utf-8').splitlines() if l.strip()]; cat = collections.defaultdict(list)
        for h, p in ent:
            if G.PRIVADO.search(p): cat['privado_en_manifiesto'].append(p)
            elif G.PERSONAL.search(p): cat['ruta_personal'].append(p)
            elif p not in ver or not (RAIZ / p).is_file(): cat['ausente'].append(p)
            elif G.huella(p) != h: cat['hash_distinto'].append(p)
        en = {p for _, p in ent}; cat['versionado_fuera_del_manifiesto'] = [p for p in ver if p not in en and p not in G.EXCLUSIONES]
        for k in ('privado_en_manifiesto', 'ruta_personal', 'ausente', 'hash_distinto', 'versionado_fuera_del_manifiesto'): reg('FALLO' if cat[k] else 'OK', 'integridad: ' + k, '%d %s' % (len(cat[k]), cat[k][:3]) if cat[k] else '')
        reg('OK', 'integridad: entradas del manifiesto comprobadas', str(len(ent)))
    priv = [p for p in ver if G.PRIVADO.search(p)]; reg('FALLO' if priv else 'OK', 'ningún archivo privado versionado', str(priv[:3]) if priv else '')
    # 2 verificadores
    tab = json.loads((AQUI / 'Dependencias_privadas.json').read_text(encoding='utf-8')); dep = tab['verificadores']; arg = tab['argumentos_verificadores_publicos']
    vs = [p for p in ver if re.search(r'(^|/)verificar[^/]*\.py$', p) and p not in ('INV-00.04/verificar_repositorio.py', 'INV-01.01.06.05.05.04/verificar_general.py') or p in dep] + tab['comprobaciones_adicionales']
    for v in sorted(set(vs)):
        if v not in ver: reg('FALLO', v, 'verificador declarado y ausente'); continue
        try: r = subprocess.run([sys.executable, '-B', pathlib.Path(v).name] + arg.get(v, []), cwd=RAIZ / pathlib.Path(v).parent, capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=300, env=dict(os.environ, PYTHONHASHSEED='0', PYTHONIOENCODING='utf-8'))
        except Exception as e: reg('ERROR_ENTORNO', v, type(e).__name__); continue
        if r.returncode == 0: reg('OK', v, 'declarado con dependencia privada pero se comprobó' if v in dep else ''); continue
        txt = r.stdout + r.stderr; ev = [l for l in txt.splitlines() if l.startswith(('FALLO', 'ERROR')) or re.search(r'FileNotFoundError|No such file|no puede encontrar', l)]
        d = dep.get(v)
        if d and ev and all(any(t in l for t in d['elementos_privados'] + d['lineas_consecuencia']) for l in ev) and any(not (RAIZ / pathlib.Path(v).parent / t).exists() and not (RAIZ / t).exists() for t in d['elementos_privados'][:1]): reg('NO_COMPROBADO_PÚBLICO', v, d['motivo'])
        else: reg('FALLO', v, (ev or txt.splitlines() or [''])[-1][:140] if not d else 'fallo no atribuible a la dependencia declarada: ' + (next((l for l in ev if not any(t in l for t in d['elementos_privados'] + d['lineas_consecuencia'])), ev[0] if ev else ''))[:120])
    # 3 verificador del repositorio (integridad, seguridad de publicación)
    try:
        r = subprocess.run([sys.executable, '-B', 'verificar_repositorio.py', '--raiz', str(RAIZ)], cwd=RAIZ / 'INV-00.04', capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=300, env=dict(os.environ, PYTHONIOENCODING='utf-8'))
        c = collections.Counter(l.split()[1] for l in r.stdout.splitlines() if re.match(r'^\w+\s+(OK|AVISO|FALLO|NO_COMPROBADO|NO_PUBLICO)\s', l))
        reg('FALLO' if r.returncode else 'OK', 'INV-00.04/verificar_repositorio.py', json.dumps(dict(sorted(c.items())), ensure_ascii=False))
        if c['NO_COMPROBADO'] or c['AVISO']: reg('AVISO', 'verificar_repositorio: pendientes propios', '%d NO_COMPROBADO (decisiones del titular o no automatizable) y %d AVISO; ver su salida' % (c['NO_COMPROBADO'], c['AVISO']))
        if c['NO_PUBLICO']: reg('NO_COMPROBADO_PÚBLICO', 'verificar_repositorio: elementos no publicados por diseño', str(c['NO_PUBLICO']))
    except Exception as e: reg('ERROR_ENTORNO', 'INV-00.04/verificar_repositorio.py', type(e).__name__)
    st = subprocess.run(['git', '-C', str(RAIZ), 'status', '--porcelain'], capture_output=True, text=True).stdout.splitlines()
    reg('AVISO' if st else 'OK', 'los verificadores no modificaron el árbol', '%d cambios' % len(st) if st else '')
    return cierre(argv)
def cierre(argv):
    for x in RES: print('%-22s %s%s' % (x['estado'], x['comprobacion'], ' | ' + x['detalle'] if x['detalle'] else ''))
    c = collections.Counter(x['estado'] for x in RES); print('RESUMEN:', dict(sorted(c.items())), '— NO_COMPROBADO_PÚBLICO no es éxito: exige acceso autorizado al material privado')
    if '--salida' in argv: pathlib.Path(argv[argv.index('--salida') + 1]).write_text(json.dumps(RES, ensure_ascii=False, indent=1, sort_keys=True), encoding='utf-8')
    return 1 if c['FALLO'] or c['ERROR_ENTORNO'] else 0
