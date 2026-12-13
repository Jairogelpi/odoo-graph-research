"""INV-01.01.08.02 · Extracción de metadatos persistidos de Odoo (estructura, no negocio). Solo por stdin de laboratorio.py. Rol `lector`. No lee ir_model_data, usuarios ni valores."""
import sys, os, json
db = 'inv0802'
assert __debug__ and os.getuid() == 100 and set(os.listdir('/sys/class/net')) == {'lo'}
import psycopg2
cn = psycopg2.connect(host='127.0.0.1', dbname=db, user='lector'); cn.autocommit = True; cr = cn.cursor()
def q(s): cr.execute(s); return cr.fetchall()
out = dict(ir_model=q("SELECT model,state,transient FROM ir_model ORDER BY model"),
    ir_model_fields=q("SELECT model,name,ttype,relation,relation_table,column1,column2,on_delete,store,required,index,state FROM ir_model_fields ORDER BY model,name"),
    ir_model_constraint=q("""SELECT c.name,c.type,m.model,mm.name FROM ir_model_constraint c JOIN ir_model m ON m.id=c.model JOIN ir_module_module mm ON mm.id=c.module ORDER BY 1,3,4"""),
    ir_model_relation=q("""SELECT r.name,m.model,mm.name FROM ir_model_relation r JOIN ir_model m ON m.id=r.model JOIN ir_module_module mm ON mm.id=r.module ORDER BY 1,2,3"""),
    ir_model_inherit=q("""SELECT m.model,p.model,f.name FROM ir_model_inherit i JOIN ir_model m ON m.id=i.model_id JOIN ir_model p ON p.id=i.parent_id LEFT JOIN ir_model_fields f ON f.id=i.parent_field_id ORDER BY 1,2,3"""),
    modulos=q("SELECT name,state FROM ir_module_module ORDER BY name"))
print(json.dumps(out, default=str, ensure_ascii=False, sort_keys=True, separators=(',', ':')), flush=True)
