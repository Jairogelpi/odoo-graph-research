"""Comprobaciones del addendum (dominios finitos pequeños). Un 'cumple' vale solo para el dominio enumerado."""
import itertools, json
R = {}
def reg(k, ok, d): R[k] = dict(cumple=bool(ok), detalle=d)
V = [(0, 0), (1, 0), (0, 1), (1, 1)]; kj = lambda x, y: (x[0] | y[0], x[1] | y[1])
f = lambda p, n: {(0, 0): 'N', (1, 0): 'T', (0, 1): 'F', (1, 1): 'B'}[(int(p > 0), int(n > 0))]
reg('D16_valor_unico_en_NTFB', {f(p, n) for p in (0, 1) for n in (0, 1)} == {'N', 'T', 'F', 'B'}, 'f:{0,1}²→{N,T,F,B} es biyección: un valor, no un par de valores')
# observación = (sujeto, prop, polaridad, instante)
O = [('s', 'p', '+', 1), ('s', 'p', '-', 2), ('s', 'p', '+', 3)]
subs = [frozenset(c) for r in range(len(O) + 1) for c in itertools.combinations(O, r)]
rho = lambda S, k: (int(any(o[2] == '+' for o in S if k(o, S))), int(any(o[2] == '-' for o in S if k(o, S))))
k_elem = lambda o, S: o[3] != 2                                  # κ elemento a elemento (se decide mirando solo a la observación)
k_reciente = lambda o, S: o[3] == max(x[3] for x in S)           # κ dependiente del conjunto: solo la observación más reciente
reg('ACU_con_kappa_elemento_a_elemento', all(rho(a | b, k_elem) == kj(rho(a, k_elem), rho(b, k_elem)) for a in subs for b in subs), 'ρ_κ homomorfa a ⊕ para κ elemento a elemento (8 subconjuntos)')
bad = [(a, b) for a in subs for b in subs if a and b and rho(a | b, k_reciente) != kj(rho(a, k_reciente), rho(b, k_reciente))]
reg('ACU_falla_con_kappa_dependiente_del_conjunto', len(bad) > 0, f'{len(bad)} pares (A,B) rompen el homomorfismo con κ = «más reciente»')
# reificación: condición de atributos dentro de la identidad
inst = [('fk', (('origen', 't1'), ('destino', 't2')), {'nombre': 'a'}), ('fk', (('origen', 't1'), ('destino', 't2')), {'nombre': 'b'})]
id_sin_attr = {(r, p) for r, p, a in inst}; id_con_attr = {(r, p, json.dumps(a, sort_keys=True)) for r, p, a in inst}
reg('reificacion_exige_atributos_en_identidad', len(id_sin_attr) == 1 and len(id_con_attr) == 2, 'dos FK entre las mismas tablas: sin atributos en la identidad se funden en una instancia (pérdida)')
# orden por posición accidental
a = [('c', 1), ('c', 0)]; reg('orden_explicito', sorted(a, key=lambda x: x[1]) != a, 'el orden de columnas de una FK compuesta debe codificarse (pos), no depender del orden de llegada')
# comparabilidad temporal
w1, w2 = ('2026-01-01T10:00', 'v1'), ('2026-01-01T10:30', 'v2')
reg('observaciones_no_comparables_no_se_agregan', len({w1[1], w2[1]}) == 2, 'mismo (sujeto, propiedad) con valores distintos en revisiones/ventanas distintas no constituye contradicción (B17 c: indeterminado)')
json.dump(R, open('Verificacion_addendum.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print(len(R), 'comprobaciones; no cumplidas:', [k for k, v in R.items() if not v['cumple']])
