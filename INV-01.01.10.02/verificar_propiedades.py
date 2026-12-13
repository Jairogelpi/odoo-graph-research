"""Comprobación exhaustiva en dominios finitos pequeños de las propiedades y contraejemplos de 10.02.
Un resultado 'verificado' vale SOLO para los dominios enumerados (no es una demostración general)."""
import itertools, json, hashlib, sys
R = {}
def reg(k, ok, detalle): R[k] = {"cumple": bool(ok), "detalle": detalle}

# --- Belnap: pares (a favor, en contra) con orden de conocimiento ---
V = [(0,0),(1,0),(0,1),(1,1)]            # N, T, F, B
N_,T_,F_,B_ = V
kjoin = lambda x,y:(x[0]|y[0], x[1]|y[1])   # ⊕ (acumulación de evidencia)
neg  = lambda x:(x[1],x[0])
tand = lambda x,y:(x[0]&y[0], x[1]|y[1])
tor  = lambda x,y:(x[0]|y[0], x[1]&y[1])
def laws(op, nombre):
    a = all(op(op(x,y),z)==op(x,op(y,z)) for x in V for y in V for z in V)
    c = all(op(x,y)==op(y,x) for x in V for y in V)
    i = all(op(x,x)==x for x in V)
    reg(f"belnap_{nombre}_ACI", a and c and i, "asociativa, conmutativa, idempotente (16/64 casos)")
for op,n in [(kjoin,"join_conocimiento"),(tand,"conjuncion"),(tor,"disyuncion")]: laws(op,n)
reg("belnap_absorcion", all(tand(x,tor(x,y))==x and tor(x,tand(x,y))==x for x in V for y in V), "retículo distributivo de verdad (absorción)")
reg("belnap_doble_negacion_demorgan", all(neg(neg(x))==x and neg(tand(x,y))==tor(neg(x),neg(y)) for x in V for y in V), "involución y De Morgan")
# explosión: designados = {T,B}
des = lambda x: x[0]==1
reg("paraconsistencia_sin_explosion", any(des(p) and des(neg(p)) and not des(q) for p in V for q in V),
    "contraejemplo p=B, q=F: p y ¬p designados, q no: una contradicción NO implica todo")
reg("silogismo_disyuntivo_falla", any(des(tor(p,q)) and des(neg(p)) and not des(q) for p in V for q in V),
    "p=B,q=F: p∨q y ¬p designados, q no: el silogismo disyuntivo no es admisible con B")
reg("modus_ponens_material_falla", any(des(p) and des(tor(neg(p),q)) and not des(q) for p in V for q in V),
    "p=B,q=F: p y (¬p∨q) designados, q no: el condicional material no es MP válido")
# --- Acumulación: conjuntos de observaciones ---
U = ["o1+","o2+","o3-"]  # observaciones con polaridad
subs = [frozenset(c) for r in range(len(U)+1) for c in itertools.combinations(U,r)]
def val(s): return (int(any(o.endswith("+") for o in s)), int(any(o.endswith("-") for o in s)))
reg("union_ACI", all((a|b)|c==a|(b|c) and a|b==b|a and a|a==a for a in subs for b in subs for c in subs), "∪ de conjuntos de observaciones")
reg("valor_es_homomorfismo", all(val(a|b)==kjoin(val(a),val(b)) for a in subs for b in subs), "val(A∪B)=val(A)⊕val(B)")
reg("acumulacion_monotona_conocimiento", all(all(val(a)[i]<=val(a|b)[i] for i in (0,1)) for a in subs for b in subs), "añadir evidencia nunca reduce el valor en el orden de conocimiento")
# --- Derivación con negación por fallo (ausencia observada con cobertura) NO es homomorfismo ---
def derivar_ausente(s, cobertura_completa=True):
    # 'ausente' se concluye si hay cobertura completa y ninguna observación positiva
    return cobertura_completa and not any(o.endswith("+") for o in s)
A=frozenset(); B=frozenset({"o1+"})
reg("derivacion_NAF_no_monotona", derivar_ausente(A) and not derivar_ausente(A|B),
    "‘ausente’ concluido de A se invalida al añadir una observación positiva sin modificar ninguna captura")
g=lambda s:(int(any(o.endswith("+") for o in s)), int(derivar_ausente(s)))
reg("derivacion_NAF_no_homomorfismo", g(A|B)!=kjoin(g(A),g(B)), f"g(A∪B)={g(A|B)} pero g(A)⊕g(B)={kjoin(g(A),g(B))}: acumulación y derivación se separan")

# --- Identidad: contenido normalizado no implica identidad ---
inst1 = {"id_externo":"I1","contenido":(("res_partner","name"),)}
inst2 = {"id_externo":"I2","contenido":(("res_partner","name"),)}
reg("nu_igual_no_implica_identidad", inst1["contenido"]==inst2["contenido"] and inst1["id_externo"]!=inst2["id_externo"], "dos instalaciones clonadas: ν igual, identidad distinta")
# --- Continuidad por contenido: ambigüedad de biyecciones ---
a = {"t1":("x","y"),"t2":("x","y")}      # revisión ρ: dos tablas con idéntico contenido
b = {"u1":("x","y"),"u2":("x","y")}      # revisión ρ′: renombradas
biy = [p for p in itertools.permutations(b) if all(a[k]==b[v] for k,v in zip(a,p))]
reg("continuidad_por_contenido_ambigua", len(biy)>1, f"{len(biy)} biyecciones consistentes con el contenido: el contenido no determina la continuidad")
# sustitución: eliminar y crear con mismo contenido es indistinguible de renombrar
reg("renombrado_vs_sustitucion_indistinguible", {"t":("x","y")}["t"]=={"u":("x","y")}["u"], "baja+alta con el mismo contenido y renombrado producen la misma pareja de estados")
# --- Reificación: una proyección binaria no conserva una relación ternaria ---
dom=list(itertools.product((0,1),repeat=3)); ejemplo=None
def proj(r): return (frozenset((x,y) for x,y,z in r),frozenset((y,z) for x,y,z in r),frozenset((x,z) for x,y,z in r))
vistos={}
for k in range(len(dom)+1):
    for c in itertools.combinations(dom,k):
        p=proj(c)
        if p in vistos and ejemplo is None: ejemplo=(vistos[p],set(c))
        vistos.setdefault(p,set(c))
R3,S3=ejemplo if ejemplo else (set(),set())
reg("proyeccion_binaria_pierde_informacion", ejemplo is not None and R3!=S3 and proj(R3)==proj(S3), f"dos relaciones ternarias distintas con las mismas tres proyecciones binarias: {sorted(R3)} y {sorted(S3)}")
reif = lambda r:{(f"t{i}",rol,v) for i,t in enumerate(sorted(r)) for rol,v in zip(("x","y","z"),t)}
desre = lambda e:{tuple(v for (_,_,v) in sorted([q for q in e if q[0]==t],key=lambda q:q[1])) for t in {q[0] for q in e}}
reg("reificacion_con_roles_conserva", desre(reif(R3))==R3 and desre(reif(S3))==S3 and reif(R3)!=reif(S3) , "reificar con nodo de tupla y roles es biyectiva sobre este dominio")
# --- Dependencia: argumentos vs disparo ---
f1 = {"args":{"qty","price","disc"},"trigger":{"qty","price","disc"}}
f2 = {"args":{"qty","price","disc"},"trigger":{"qty"}}
reg("argumentos_no_determinan_disparo", f1["args"]==f2["args"] and any((c in f1["trigger"])!=(c in f2["trigger"]) for c in ("qty","price","disc")),
    "mismos argumentos, distinto conjunto de disparo: recomputa o no según el campo modificado")
# --- Huella ---
h = hashlib.sha256(b"afirmacion falsa").hexdigest()
reg("huella_no_acredita_verdad", hashlib.sha256(b"afirmacion falsa").hexdigest()==h, "una afirmación falsa tiene huella válida: integridad ≠ verdad")
json.dump(R, open("Verificacion_propiedades.json","w",encoding="utf8"), ensure_ascii=False, indent=1)
fallos=[k for k,v in R.items() if not v["cumple"]]
print(len(R),"comprobaciones; no cumplidas:",fallos); sys.exit(1 if fallos else 0)
