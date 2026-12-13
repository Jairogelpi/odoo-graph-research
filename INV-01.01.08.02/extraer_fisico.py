"""INV-01.01.08.02 · Extracción física (catálogo de PostgreSQL). Solo por stdin de laboratorio.py, red aislada, copia desechable.
Independiente de Odoo: solo psycopg2 y el rol `lector` (solo lectura). No lee filas de negocio, credenciales ni valores: únicamente el catálogo. Emite un JSON."""
import sys, os, json, platform
db = 'inv0802'
assert __debug__ and os.getuid() == 100 and set(os.listdir('/sys/class/net')) == {'lo'}
import psycopg2
cn = psycopg2.connect(host='127.0.0.1', dbname=db, user='lector'); cn.autocommit = True; cr = cn.cursor()
def q(s, a=None): cr.execute(s, a); return cr.fetchall()
NS = "n.nspname NOT LIKE 'pg\\_%%' AND n.nspname <> 'information_schema'"
out = dict(herramientas=dict(python=sys.version.split()[0], psycopg2=psycopg2.__version__, plataforma=platform.platform(), postgresql=q('SHOW server_version')[0][0]))
# --- verificación del alcance efectivo de los permisos de lectura
perm = dict(usuario=q('SELECT current_user')[0][0], solo_lectura_por_defecto=q('SHOW default_transaction_read_only')[0][0],
            superusuario=q("SELECT rolsuper FROM pg_roles WHERE rolname=current_user")[0][0], crear_en_public=q("SELECT has_schema_privilege(current_user,'public','CREATE')")[0][0])
try:
    cr.execute('CREATE TABLE zz_sonda_escritura(x int)'); perm['sonda_escritura'] = 'PERMITIDA (inesperado)'
except psycopg2.Error as e: perm['sonda_escritura'] = type(e).__name__
try:
    cr.execute('CREATE TEMP TABLE zz_sonda_temp(x int)'); perm['sonda_temporal'] = 'permitida'
except psycopg2.Error as e: perm['sonda_temporal'] = type(e).__name__
out['permisos'] = perm
out['esquemas'] = [r[0] for r in q("SELECT n.nspname FROM pg_namespace n WHERE %s ORDER BY 1" % NS)]
out['extensiones'] = q("SELECT extname, extversion FROM pg_extension ORDER BY 1")
out['relaciones'] = q("""SELECT c.oid::int, n.nspname, c.relname, c.relkind, c.relpersistence, c.relispartition, obj_description(c.oid,'pg_class'),
    CASE WHEN c.relkind IN ('v','m') THEN md5(pg_get_viewdef(c.oid)) END
    FROM pg_class c JOIN pg_namespace n ON n.oid=c.relnamespace WHERE %s AND c.relkind IN ('r','p','v','m','f') ORDER BY 2,3""" % NS)
out['columnas'] = q("""SELECT n.nspname, c.relname, a.attname, format_type(a.atttypid,a.atttypmod), a.attnotnull, a.atthasdef,
    pg_get_expr(d.adbin,d.adrelid), a.attgenerated, a.attidentity, col_description(c.oid,a.attnum)
    FROM pg_attribute a JOIN pg_class c ON c.oid=a.attrelid JOIN pg_namespace n ON n.oid=c.relnamespace LEFT JOIN pg_attrdef d ON d.adrelid=a.attrelid AND d.adnum=a.attnum
    WHERE %s AND c.relkind IN ('r','p','v','m','f') AND a.attnum>0 AND NOT a.attisdropped ORDER BY 1,2,a.attnum""" % NS)
out['columnas_eliminadas'] = q("""SELECT n.nspname, c.relname, count(*) FROM pg_attribute a JOIN pg_class c ON c.oid=a.attrelid JOIN pg_namespace n ON n.oid=c.relnamespace
    WHERE %s AND c.relkind='r' AND a.attisdropped GROUP BY 1,2 ORDER BY 1,2""" % NS)
out['restricciones'] = q("""SELECT k.oid::int, n.nspname, c.relname, k.conname, k.contype,
    (SELECT array_agg(a.attname ORDER BY u.o) FROM unnest(k.conkey) WITH ORDINALITY u(n,o) JOIN pg_attribute a ON a.attrelid=k.conrelid AND a.attnum=u.n),
    rn.nspname, rc.relname,
    (SELECT array_agg(a.attname ORDER BY u.o) FROM unnest(k.confkey) WITH ORDINALITY u(n,o) JOIN pg_attribute a ON a.attrelid=k.confrelid AND a.attnum=u.n),
    k.confdeltype, k.confupdtype, k.confmatchtype, k.condeferrable, k.condeferred, k.convalidated, pg_get_constraintdef(k.oid), obj_description(k.oid,'pg_constraint')
    FROM pg_constraint k JOIN pg_class c ON c.oid=k.conrelid JOIN pg_namespace n ON n.oid=c.relnamespace
    LEFT JOIN pg_class rc ON rc.oid=k.confrelid LEFT JOIN pg_namespace rn ON rn.oid=rc.relnamespace WHERE %s ORDER BY 2,3,4""" % NS)
out['indices'] = q("""SELECT i.indexrelid::int, n.nspname, t.relname, ic.relname, am.amname, i.indisunique, i.indisprimary, i.indisvalid, i.indpred IS NOT NULL,
    pg_get_indexdef(i.indexrelid), obj_description(i.indexrelid,'pg_class'),
    (SELECT array_agg(CASE WHEN u.n=0 THEN NULL ELSE (SELECT attname FROM pg_attribute WHERE attrelid=i.indrelid AND attnum=u.n) END ORDER BY u.o) FROM unnest(string_to_array(i.indkey::text,' ')::int[]) WITH ORDINALITY u(n,o)),
    EXISTS (SELECT 1 FROM pg_constraint k WHERE k.conindid=i.indexrelid AND k.conrelid=i.indrelid)
    FROM pg_index i JOIN pg_class ic ON ic.oid=i.indexrelid JOIN pg_class t ON t.oid=i.indrelid JOIN pg_namespace n ON n.oid=t.relnamespace JOIN pg_am am ON am.oid=ic.relam
    WHERE %s ORDER BY 2,3,4""" % NS)
out['secuencias'] = q("""SELECT c.oid::int, n.nspname, c.relname, format_type(s.seqtypid,NULL), s.seqstart, s.seqincrement, s.seqmin, s.seqmax, s.seqcycle,
    (SELECT t.relname||'.'||a.attname FROM pg_depend d JOIN pg_class t ON t.oid=d.refobjid JOIN pg_attribute a ON a.attrelid=d.refobjid AND a.attnum=d.refobjsubid WHERE d.objid=c.oid AND d.classid='pg_class'::regclass AND d.refclassid='pg_class'::regclass AND d.deptype IN ('a','i') LIMIT 1)
    FROM pg_class c JOIN pg_namespace n ON n.oid=c.relnamespace JOIN pg_sequence s ON s.seqrelid=c.oid WHERE %s ORDER BY 2,3""" % NS)
print(json.dumps(out, default=str, ensure_ascii=False, sort_keys=True, separators=(',', ':')), flush=True)
