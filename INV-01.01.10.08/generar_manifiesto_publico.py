"""Genera Manifiesto_publico.sha256 de forma determinista: SHA-256 (fin de línea normalizado a LF en archivos de texto) de cada archivo versionado, salvo las exclusiones declaradas.
Uso: python -B generar_manifiesto_publico.py [--comprobar]   (sin argumentos escribe; --comprobar solo compara y devuelve rc 1 si difiere)"""
import sys, re, hashlib, subprocess, pathlib
AQUI = pathlib.Path(__file__).resolve().parent; RAIZ = AQUI.parent
MANIFIESTO = 'INV-01.01.10.08/Manifiesto_publico.sha256'
EXCLUSIONES = (MANIFIESTO, 'INV-01.01.10.08/Informe_Fase3.md', 'INV-01.01.10.08/resultados_F3.json', 'INV-01.01.10.08/resultados_F3_regresion.json', 'INV-01.01.10.08/Adenda_Informe_Fase3.md')   # autorreferencia y resultados de la propia fase
PRIVADO = re.compile(r'(^|/)(Confidencial|Fuentes|Pilotos?|rebind|\.claude|\.env)(/|$)|odoo-enterprise-docker')
PERSONAL = re.compile(r'[A-Za-z]:[\\/]|/Users/|/home/')
TEXTO = {'.md', '.py', '.txt', '.json', '.jsonl', '.csv', '.sha256', '.sql', '.yml', '.yaml', '.toml', '.cfg', '.ini', '.sh', '.log'}
def versionados():
    s = subprocess.run(['git', '-C', str(RAIZ), 'ls-files', '-z'], capture_output=True, check=True).stdout.decode('utf-8').split('\0'); return sorted(p for p in s if p)
def huella(p):
    b = (RAIZ / p).read_bytes()
    if pathlib.PurePosixPath(p).suffix.lower() in TEXTO: b = b.replace(b'\r\n', b'\n')
    return hashlib.sha256(b).hexdigest()
def generar():
    ps = [p for p in versionados() if p not in EXCLUSIONES]
    malos = [p for p in ps if PRIVADO.search(p) or PERSONAL.search(p)]
    if malos: raise SystemExit('rutas privadas o personales versionadas: %s' % malos[:5])
    return ''.join('%s  %s\n' % (huella(p), p) for p in ps)
if __name__ == '__main__':
    t = generar(); f = RAIZ / MANIFIESTO
    if '--comprobar' in sys.argv: sys.exit(0 if f.exists() and f.read_bytes() == t.encode('utf-8') else 1)
    f.write_bytes(t.encode('utf-8')); print('manifiesto público: %d archivos' % t.count('\n'))
