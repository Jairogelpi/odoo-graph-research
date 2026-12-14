"""M10 · VARIANTE EXPERIMENTAL de ingesta por trozos (no forma parte del Core; el Core no se modifica). Misma semántica que `observation.ingesta.ingerir`:
una transacción por captura, mismas reglas de identidad/hash/idempotencia, pero consume un ITERADOR de observaciones en trozos y conserva en memoria solo los hashes vistos.
Los datos pasan a tablas temporales del servidor por trozos; la captura y las tablas definitivas se insertan al final (mismo orden de dependencias que el Core)."""
import sys, os, pathlib
REPO = pathlib.Path(os.environ.get('OGC_REPO', r'C:\Users\User\Desktop\odoo-graph-core')); sys.path.insert(0, str(REPO))
from odoo_graph_core.observation.canonico import preparar, registro_captura
from odoo_graph_core.observation.ingesta import cargar_catalogo, _copiar, Recibo
from odoo_graph_core.contracts.valores import canon, sha256_hex
from odoo_graph_core.contracts.models import CONTRATO_VERSION
from odoo_graph_core.errores import CapturaReutilizada
def ingerir_por_trozos(conn, captura, iterador, trozo):
    c = captura; cat = cargar_catalogo(conn); vistos = set(); recibidas = duplicadas = 0
    try:
        with conn.transaction():
            with conn.cursor() as cur:
                cur.execute('CREATE TEMP TABLE t_ent (tipo text, clave text) ON COMMIT DROP'); cur.execute('CREATE TEMP TABLE t_rel (rel_hash text, tipo_rel text, aridad int, canonico text, atr text) ON COMMIT DROP')
                cur.execute('CREATE TEMP TABLE t_par (rel_hash text, posicion int, tipo_rel text, rol text, tipo text, clave text) ON COMMIT DROP')
                cur.execute('CREATE TEMP TABLE t_obs (obs_hash text, clase text, loc text, reg text) ON COMMIT DROP'); cur.execute('CREATE TEMP TABLE t_e (obs_hash text, tipo text, clave text) ON COMMIT DROP')
                cur.execute('CREATE TEMP TABLE t_p (obs_hash text, clase text, tipo text, clave text, prop text, valor text) ON COMMIT DROP'); cur.execute('CREATE TEMP TABLE t_r (obs_hash text, rel_hash text) ON COMMIT DROP')
            buf = []
            def vaciar():
                nonlocal recibidas, duplicadas
                if not buf: return
                p = preparar(c, buf, cat); recibidas += len(buf); duplicadas += p.duplicadas; nuevos = {h: v for h, v in p.obs.items() if h not in vistos}; duplicadas += len(p.obs) - len(nuevos); vistos.update(nuevos)
                _copiar(conn, 't_ent', ('tipo', 'clave'), sorted(p.entidades))
                _copiar(conn, 't_rel', ('rel_hash', 'tipo_rel', 'aridad', 'canonico', 'atr'), [(h, t, n, rc, ac) for h, (t, n, rc, ac, _) in p.relaciones.items()])
                _copiar(conn, 't_par', ('rel_hash', 'posicion', 'tipo_rel', 'rol', 'tipo', 'clave'), [(h, i, t, *pt) for h, (t, _, _, _, partes) in p.relaciones.items() for i, pt in enumerate(partes)])
                _copiar(conn, 't_obs', ('obs_hash', 'clase', 'loc', 'reg'), [(h, cl, loc, reg) for h, (cl, loc, reg, _) in nuevos.items()])
                _copiar(conn, 't_e', ('obs_hash', 'tipo', 'clave'), [(h, *d) for h, (cl, _, _, d) in nuevos.items() if cl == 'E'])
                _copiar(conn, 't_p', ('obs_hash', 'clase', 'tipo', 'clave', 'prop', 'valor'), [(h, cl, *d) for h, (cl, _, _, d) in nuevos.items() if cl in ('P', 'N')])
                _copiar(conn, 't_r', ('obs_hash', 'rel_hash'), [(h, d[0]) for h, (cl, _, _, d) in nuevos.items() if cl == 'R'])
                buf.clear()
            for o in iterador:
                buf.append(o)
                if len(buf) >= trozo: vaciar()
            vaciar()
            contexto_hash = sha256_hex(canon(c.contexto)); contenido = sha256_hex(canon(['captura', CONTRATO_VERSION, registro_captura(c), sorted(vistos)]))
            previa = conn.execute('SELECT contenido_hash FROM ogc.captura WHERE inst=%s AND captura_key=%s', (c.inst, c.captura_key)).fetchone()
            if previa:
                if previa[0] != contenido: raise CapturaReutilizada('captura reutilizada con contenido distinto')
                return Recibo(c.inst, c.captura_key, True, contenido, recibidas, duplicadas, len(vistos))
            conn.execute('INSERT INTO ogc.instalacion (inst) VALUES (%s) ON CONFLICT DO NOTHING', (c.inst,)); conn.execute('INSERT INTO ogc.revision (inst, rev) VALUES (%s, %s) ON CONFLICT DO NOTHING', (c.inst, c.rev))
            conn.execute('INSERT INTO ogc.contexto (inst, contexto_hash, canonico, aux) VALUES (%s, %s, %s, %s::jsonb) ON CONFLICT DO NOTHING', (c.inst, contexto_hash, canon(c.contexto), canon(c.contexto)))
            if c.evidencia_sha256: conn.execute('INSERT INTO ogc.evidencia (sha256, tamano, ubicacion) VALUES (%s, %s, %s) ON CONFLICT DO NOTHING', (c.evidencia_sha256, c.evidencia_tamano, c.evidencia_ubicacion))
            ver = conn.execute('SELECT max(version) FROM ogc.esquema_migracion').fetchone()[0]
            conn.execute('INSERT INTO ogc.captura (inst, captura_key, rev, orden, fuente, evidencia_sha256, herramienta_canonico, ventana_canonico, contexto_hash, estatus, cobertura_canonico, cobertura_aux, contrato_version, schema_version, n_observaciones, contenido_hash) '
                         'VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s::jsonb,%s,%s,%s,%s)', (c.inst, c.captura_key, c.rev, c.orden, c.fuente, c.evidencia_sha256, canon(c.herramienta), canon(c.ventana), contexto_hash, c.estatus, canon(c.cobertura), canon(c.cobertura), c.contrato_version, ver, len(vistos), contenido))
            k = (c.inst, c.captura_key)
            conn.execute('INSERT INTO ogc.entidad (inst, tipo, clave) SELECT DISTINCT %s, tipo, clave FROM t_ent ON CONFLICT DO NOTHING', (c.inst,))
            conn.execute('INSERT INTO ogc.relacion (inst, rel_hash, tipo_rel, aridad, canonico, atributos_canonico, atributos_aux) SELECT DISTINCT %s, rel_hash, tipo_rel, aridad, canonico, atr, atr::jsonb FROM t_rel ON CONFLICT DO NOTHING', (c.inst,))
            conn.execute('INSERT INTO ogc.participante (inst, rel_hash, posicion, tipo_rel, rol, tipo, clave) SELECT DISTINCT %s, rel_hash, posicion, tipo_rel, rol, tipo, clave FROM t_par ON CONFLICT DO NOTHING', (c.inst,))
            n = conn.execute('INSERT INTO ogc.observacion (inst, captura_key, obs_hash, clase, localizador, registro_canonico) SELECT %s, %s, obs_hash, clase, loc, reg FROM t_obs', k).rowcount
            conn.execute("INSERT INTO ogc.obs_existencia (inst, captura_key, obs_hash, clase, tipo, clave) SELECT %s, %s, obs_hash, 'E', tipo, clave FROM t_e", k)
            conn.execute('INSERT INTO ogc.obs_propiedad (inst, captura_key, obs_hash, clase, tipo, clave, propiedad, valor_canonico, valor_aux) SELECT %s, %s, obs_hash, clase, tipo, clave, prop, valor, valor::jsonb FROM t_p', k)
            conn.execute("INSERT INTO ogc.obs_relacion (inst, captura_key, obs_hash, clase, rel_hash) SELECT %s, %s, obs_hash, 'R', rel_hash FROM t_r", k)
        conn.commit()
    except BaseException:
        conn.rollback(); raise
    return Recibo(c.inst, c.captura_key, False, contenido, recibidas, duplicadas, len(vistos), n)
