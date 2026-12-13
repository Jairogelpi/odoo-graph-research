"""Contrastes posteriores para las capturas EXP-5302, sin Odoo."""
from resumen import data, statements, signature, sqlkey, pg
assert __debug__ and len(data)==120 and len(pg)==264
index={(r['bloque'],r['brazo'],r['modo']):r for r in data}
assert len(index)==120
for key,r in index.items():
    b,a,m=key
    assert signature(r)==signature(index[1,a,'min'])
    if a.endswith('s'):
        ref=index[b,str(int(a[:2])),m]
        assert signature(r)[::3]==signature(ref)[::3]
    if m!='det': continue
    ev=r['eventos']
    writes=[e for e in ev if e['tipo']=='SQL' and e['estado'].startswith('UPDATE')]
    assert [sqlkey(e['sql']) for e in writes]==statements(r)
    assert all(e['filas']==(2 if a=='10' else 1) for e in writes)
    calls=[e for e in ev if e.get('evento')=='call']
    first=[e['op'] for e in calls if e['tipo']=='_compute_amount']
    if a in ('0','1','13b','14b'): assert not writes and not first
    if a in ('3','4','5','6','7','8','12','13','14','03s','04s'):
        assert first==[{'6':'S','8':'G'}.get(a,'R')]
        group=[e for e in writes if any('_read_group' in f for f in e['pila'])]
        if a=='12':
            assert not group and writes[1]['op']=='M'
            continue
        assert len(group)==1 and group[0]==writes[-2]
        n=group[0]['n']
        assert any('sale_margin/models/sale_order.py:25 _compute_margin' in f for f in group[0]['pila'])
        assert any('sale.order.line.margin' in e.get('to_flush',[]) and e['n']<n for e in calls)
        assert any(e['tipo']=='flush_model' and 'margin' in e['claves'] and e['n']<n for e in calls)
        assert any(n<e['n']<writes[-1]['n'] and 'SUM("sale_order_line"."margin")' in e.get('sql','') for e in ev)
        assert 'odoo/orm/environments.py:420 flush_all' in writes[-1]['pila']
        assert all(any(e['tipo']==t and e['n']<writes[-1]['n'] for e in calls) for t in ('_compute_amounts','_compute_amount_unpaid'))
    if a in ('3','4','5'):
        print('bloque',b,'brazo',a,'eventos',[e['n'] for e in writes])
print('Contrastes superados')
