# Diagramas · Many2many

## 1. Construcción y materialización

```mermaid
flowchart TD
  A["Declaración<br/>comodel_name, relation?, column1?, column2?, ondelete, domain, context, compute?"] --> B["_setup_relation (:1310-1363)<br/>ondelete ∈ {cascade, restrict}"]
  B -->|"store"| C["¿faltan relation/columnas?<br/>relation = t1_t2_rel (orden alfabético)<br/>column1 = tabla_modelo_id · column2 = tabla_comodelo_id"]
  B -->|"no store"| N["relation = column1 = column2 = None<br/>(colección derivada)"]
  C --> D["many2many_relations[(rel,col1,col2)] ← (modelo, campo)<br/>colisión → TypeError salvo mismo campo / ambos explícitos / un _auto=False"]
  D --> E["setup_inverses: campos con terna (rel,col2,col1) → inversos"]
  D --> F["update_db: CREATE TABLE rel(id1,id2, PK(id1,id2)) + índice (id2,id1)"]
  F --> G["FK col1→modelo (cascade, force=False) · FK col2→comodelo (ondelete)<br/>solo si la tabla respectiva es ordinaria"]
```

## 2. Identidades

```mermaid
flowchart LR
  F1["campo A.m2m<br/>(rel, c1, c2)"] --- T[("tabla rel")]
  F2["campo B.m2m inverso<br/>(rel, c2, c1)"] --- T
  F3["campo C hermano de A<br/>(rel, c1, c2)"] --- T
  X["SQL directo de otro módulo"] -.-> T
  T --> P["conexión física: fila (id1, id2)"]
```
Línea discontinua: dependencia física que no pasa por ningún campo.

## 3. Lectura y escritura

```mermaid
flowchart TD
  R["read: JOIN rel ∧ comodel._search(dominio) con sudo, active_test=False, orden del comodelo"] --> CA["caché: tupla de ids"]
  CA --> V["convert_to_record: filtra acceso y active"]
  W["write_batch"] --> O1["relación vieja (sudo si almacenado) · inaccesibles · inactivos aparte"]
  O1 --> O2["comandos → relation_add/remove/set/delete"]
  O2 --> O3["comprobar acceso y dominio de lo añadido"]
  O3 --> O4["INSERT ON CONFLICT DO NOTHING · DELETE de pares"]
  O4 --> O5["caché de hermanos (dominio) · caché de inversos (dominio) · modified()"]
```
