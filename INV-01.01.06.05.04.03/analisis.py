"""Análisis local sin cargar Odoo. Usar Python sin -O."""
import json,re,hashlib,csv,collections
from pathlib import Path
from decimal import Decimal as D, ROUND_HALF_UP
def cents(v):return D(str(v)).quantize(D('.01'),rounding=ROUND_HALF_UP)
A,P,T='prepayment_amount','prepayment_percent','amount_total'
def load(n):return json.loads(Path(n).read_text(encoding='utf8'))
p=load('Preparacion.json')
lines=Path('Observaciones.jsonl').read_text(encoding='utf8').splitlines()
ds=list(map(json.loads,lines))
pg=load('Servidor.json')
assert __debug__ and len(ds)==186 and p['orden']==[d['clave'] for d in ds]
assert Path('Original.jsonl').read_text(encoding='utf8').splitlines()==[Path('Preparacion.json').read_text(encoding='utf8')]+lines
hashes=Path('Bloques.sha256').read_text()
for l in lines:assert hashlib.sha256(l.encode()).hexdigest() in hashes
for i in range(0,186,62):assert hashlib.sha256(('\n'.join(lines[i:i+62])+'\n').encode()).hexdigest() in hashes
ix={tuple(d['clave']):d for d in ds}
assert len(ix)==186
def pid(d):return d['lecturas'][0]['interior']['pid']
assert len({pid(d) for d in ds})==186
def norm(q):return ' '.join(re.sub(r"'\d{4}-\d\d-\d\dT[^']+'","'hora'",q).split())
def sql(d):return [norm(r['sql']) for r in pg if r['pid']==pid(d)]
def business(r):return {k:v[:3] for k,v in r['rows'].items()}
def sig(d):
    return [d.get('ok'),d.get('error'),d.get('leido'),[(business(r['interior']),business(r['exterior'])) for r in d['lecturas']],business(d['final']),d['reconstruido'],d['cierre'],sql(d)]
def events(d,kind,phase='operacion',ev='call'):
    return [z for z in d['eventos'] if z['tipo']==kind and z['fase']==phase and z.get('evento')==ev]
def inside(z,n):return any(f.endswith(' '+n) for f in z.get('pila',[]))
def checks(d):return [z for z in events(d,'__get__',ev='return') if z['campo']==P and inside(z,'_check_prepayment_percent')]
def assignments(d):return [z for z in events(d,'__set__') if z['campo']==P and inside(z,'_inverse_prepayment_amount')]
def run():
    issues=collections.defaultdict(list)
    totals=collections.Counter()
    def check(v,n):
        if not v:issues[n].append(d['clave'])
    def paths(d):
        return [(z['tipo'],z.get('campo'),z.get('leido'),z.get('valor'),z.get('ids'),z.get('cambian')) for z in d['eventos'] if z['fase']=='operacion' and z['tipo'] in ('__get__','__set__','_filter_not_equal','_check_prepayment_percent','_inverse_prepayment_amount') and not any('NewId' in str(x) for x in (z.get('ids'),z.get('cambian')))]
    with open('Resultados.csv','w',encoding='utf-8-sig',newline='') as f:
        out=csv.writer(f)
        out.writerow('fila bloque brazo modo uid estado cierre inversa_ids P_protegido P_examinado P_asignado A_lectura SQL_interior SQL_final A_fresco DML'.split())
        for i,d in enumerate(ds,1):
            b,a,m=d['clave']
            totals[d.get('error',d['cierre'])]+=1
            base=d['lecturas'][0]['exterior']['rows']
            end=d['final']['rows']
            check(d['ausente'] and d['sesion']['rows']==end,'lector')
            check(end['232']==base['232'],'testigo')
            if d['cierre']=='B':check(end==base,'rollback')
            else:check(business(d['final'])==business(d['lecturas'][-1]['interior']),'commit')
            for r in d['lecturas']:
                check(r['exterior']['rows']==base,'visibilidad')
                for k,v in r['interior']['rows'].items():check(0<=D(v[0])<=1,'dominio interior')
            for k,(pct,total,state,xmin) in end.items():
                totals['filas']+=1
                check(0<=D(pct)<=1 and cents(D(pct)*D(total))==D(str(d['reconstruido'][k])),'oraculo')
                if d['cierre']=='C' and k!='232':
                    same=cents(d['peticion'][0][A] if isinstance(d['peticion'],list) else d['peticion'][A])==D(str(d['reconstruido'][k]))
                    totals['solicitud igual' if same else 'solicitud distinta']+=1
                    check(same==(a!='W16'),'solicitud')
            check(sig(d)==sig(ix[1,a,'min']),'bloques')
            if a.startswith('U'):check(sig(d)[:-1]==sig(ix[b,d['op'],m])[:-1],'usuario')
            if a.startswith('S'):
                s=sig(d);r=sig(ix[b,d['op'],m])
                check(s[:2]+s[4:]==r[:2]+r[4:],'observador')
            inv=events(d,'_inverse_prepayment_amount')
            prot=[P in d['estados'][z['s']]['protegidos'] for z in inv]
            if m=='det':
                check(paths(d)==paths(ix[1,a,'det']),'trayectoria')
                check(all(z.get('su')==d['su'] for z in inv),'privilegio')
                check(all(z['su'] for z in events(d,'_check_prepayment_percent')),'validacion sudo')
                if a in ('W04','W05'):
                    diff=[z['cambian'] for z in events(d,'_filter_not_equal',ev='return') if z['campo']==A]
                    check(diff==([[]] if a=='W04' else [[230]]),'igualdad')
                if a in ('W01','W13'):check(bool(events(d,'_compute_prepayment_amount','lectura')),'dependencia')
                if a=='W08':check([z['leido'] for z in events(d,'__get__',ev='return') if z['campo']==A and inside(z,'_inverse_prepayment_amount')]==[50.0],'conversion')
                if a in ('C01','C02','C04','UC01'):
                    prepared=events(d,'_prepare_create_values',ev='return')[0]['valores'][0]
                    check((P in prepared['precomputed'])==(a!='C02') and prepared['val'][P]==.1,'preparacion')
                check(sig(d)==sig(ix[b,a,'min']),'pares')
                check([norm(z['sql']) for z in d['eventos'] if z['tipo']=='SQL']==sql(d),'SQL')
                check(len(inv)==int(d['op'] not in ('W00','W01','W09','W13','W17','C00')),'inversas')
                check(all(z['archivo']=='odoo/addons/sale/models/sale_order.py' and z['linea']==543 for z in inv),'metodo')
                check(bool(events(d,'_compute_prepayment_amount','externo')),'calculo externo')
                check(len(assignments(d))==len(inv),'asignaciones')
                if inv:
                    check(prot==[d['op'] in ('C01','C02','C04','C05','W06','W07','W15')],'proteccion')
                    check(bool([z for z in events(d,'write') if 'vals' in z and inside(z,'_inverse_prepayment_amount')])!=prot[0],'write destino')
                if a=='C05':check(inv[0]['ids']==d['creados'][1:],'lote')
            out.writerow([i,b,a,m,d['uid'],d.get('error','OK'),d['cierre'],[z['ids'] for z in inv],prot,[(z['n'],z['leido']) for z in checks(d)],[(z['n'],z['valor']) for z in assignments(d)],d.get('leido'),business(d['lecturas'][-1]['interior']) if len(d['lecturas'])>1 else '',business(d['final']),d['reconstruido'],len(sql(d))])
    assert not issues,dict(issues)
    print(totals,'DML',len(pg),sum(len(sql(d)) for d in ds))
    print({k:(len(v),v[:4]) for k,v in issues.items()})
    for arm in ['W12','C03']:print(arm,'solo aritmética',D(250)/D(200),0<=D(250)/D(200)<=1)
if __name__=='__main__':run()
