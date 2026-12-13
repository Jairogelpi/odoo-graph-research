"""Verifica huellas de INV-01.01.06.05.04.03 sin modificar nada. Solo lectura.
Uso: python verificar_huellas.py [--docker CONTENEDOR | --raiz DIR_FUENTES]
Tolera CRLF; Fuentes.sha256 usa rutas relativas a /opt/odoo/odoo (o a --raiz)."""
import sys,hashlib,subprocess,re
from pathlib import Path
H=lambda b:hashlib.sha256(b).hexdigest()
D=Path(__file__).parent
def entradas(p):
    for l in (D/p).read_bytes().decode('utf8').splitlines():
        if l.strip():
            h,_,r=l.strip().partition(' ');yield h,r.lstrip(' *').strip()
fail=0
def chk(ok,msg):
    global fail;fail+=not ok;print('OK ' if ok else 'FALLO',msg)
chk(H((D/'Fuentes.sha256').read_bytes())=='38af937259cd02262e304ecad0c5435a616df1fdde472327927d767bb41d0f48','Fuentes.sha256 (huella fijada en laboratorio.py)')
chk(H((D/'Protocolo.md').read_bytes())=='3eca93375a5cfd16d6fdf7e52029b0eb900cc8ab80004f659bde92ecdb592ee5','Protocolo.md')
chk(H((D/'Base.md').read_bytes())=='2ca9e3c676bcd78afcd5b4a44ce4643820050a33c9e411fce676e6c3e5e6c4eb','Base.md')
a=sys.argv[1:]
for h,r in entradas('Fuentes.sha256'):
    if a[:1]==['--docker']:
        out=subprocess.run(['docker','exec',a[1],'sha256sum','/opt/odoo/odoo/'+r],capture_output=True,text=True).stdout.split()
        chk(bool(out) and out[0]==h,'fuente '+r)
    elif a[:1]==['--raiz']:
        p=Path(a[1])/r;chk(p.is_file() and H(p.read_bytes())==h,'fuente '+r)
if not a:print('(fuentes no comprobadas: indique --docker o --raiz)')
lines=(D/'Observaciones.jsonl').read_bytes().decode('utf8').split('\n')
lines=[l.rstrip('\r') for l in lines if l.strip()]
hs={h for h,_ in entradas('Bloques.sha256')}
chk(len(lines)==186 and all(H(l.encode()) in hs for l in lines),'186 huellas por observacion')
chk(all(H(('\n'.join(lines[i:i+62])+'\n').encode()) in hs for i in range(0,186,62)),'3 huellas de bloque')
sys.exit(1 if fail else 0)
