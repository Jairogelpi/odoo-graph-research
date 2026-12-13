import json,collections,re,statistics,csv
from pathlib import Path
data=[json.loads(x) for x in Path('Observaciones.jsonl').read_text(encoding='utf8').splitlines()]
pg=json.loads(Path('Servidor.json').read_text(encoding='utf8'))
def sqlkey(q):
    return re.sub(r"'\d{4}-\d\d-\d\dT[^']+'","'hora'",' '.join(q.split()))
def statements(d):
    pids=[d['lecturas'][0]['interior']['pid'],d.get('segundo_pid')]
    return [sqlkey(r['sql']) for r in pg if r['pid'] in pids]
def signature(d):
    def norm(r):
        return {i:(f['linea'],f['cabecera'],f['estado']) for i,f in r['filas'].items()}
    return [norm(d['final']),d.get('retorno'),[(norm(x['interior']),norm(x['exterior'])) for x in d['lecturas']],statements(d)]
def row(d):
    arm=d['brazo']
    target=str(d['objetivo'])
    watch=str(d['testigo'])
    ev=d['eventos']
    def triple(read):
        r=read['filas'][target]
        return ','.join(str(v) for v in [r['linea']['price_subtotal'],r['linea']['margin'],r['cabecera']['amount_total'],read['filas'][watch]['linea']['price_subtotal']])
    def num(x):return ' '.join(map(str,x))
    sql=[e for e in ev if e['tipo']=='SQL' and e['estado'].startswith('UPDATE')]
    return [d['bloque'],arm,d['modo'],d['operaciones'],target,d.get('retorno',''),len(statements(d)),num(e['n'] for e in sql),num(e['filas'] for e in sql),';'.join(x['punto']+'='+triple(x['interior'])+'/'+triple(x['exterior']) for x in d['lecturas']),triple(d['final']),d['duracion_ns']]
if __name__=='__main__':
    assert len(data)==120
    by={(d['bloque'],d['brazo'],d['modo']):d for d in data}
    assert len(by)==120
    with open('Resumen.csv','w',encoding='utf-8-sig',newline='') as f:
        writer=csv.writer(f)
        writer.writerow('bloque brazo modo secuencia linea retorno updates_pg eventos_sql filas comparaciones final ns'.split())
        for k,d in sorted(by.items()):writer.writerow(row(d))
    print('pares distintos',[(b,a) for b,a,m in by if m=='det' and signature(by[b,a,m])!=signature(by[b,a,'min'])])
    print('distintos entre bloques',[(b,a,m) for b,a,m in by if b>1 and signature(by[b,a,m])!=signature(by[1,a,m])])
    print('sin muestras',[(b,a,m) for b,a,m in by if a.endswith('s') and (signature(by[b,a,m])[::3]!=signature(by[b,str(int(a[:2])),m])[::3])])
    print('medianas ms',[(m,statistics.median(d['duracion_ns'] for d in data if d['modo']==m)/1e6) for m in ['det','min']])
    print('SQL diferente',[(k,len(statements(d))) for k,d in by.items() if k[2]=='det' and [sqlkey(e['sql']) for e in d['eventos'] if e['tipo']=='SQL' and e['estado'].startswith('UPDATE')]!=statements(d)])

