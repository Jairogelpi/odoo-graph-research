# Diagrama de ejecución · `related` (estático)

Basado en [Informe.md](Informe.md). Caso principal `sale.order.show_sol_numbers` (no almacenado); contraste `sale.order.line.salesman_id` (almacenado).

## 1. Lectura

```mermaid
flowchart TD
    A["record.show_sol_numbers"] --> B{"check_field_access(read)<br/>groups del campo, usuario"}
    B -- denegado --> X["AccessError"]
    B -- ok --> P{"recálculo pendiente<br/>(almacenado)?"}
    P -- sí --> Y["recompute(record)"]
    P -- no --> K
    Y --> K{"valor en la caché<br/>del campo?"}
    K -- "sí (acierto)" --> F["devolver el valor cacheado<br/>(sin comprobar el origen)"]
    K -- "no" --> C{"store?"}
    C -- "sí (contraste)" --> E["leer de la base (fetch)"]
    C -- "no (principal)" --> D["compute_value(prefetch)<br/>records.sudo() si compute_sudo"]
    D --> G["_compute_related: por cada salto<br/>values = [v[nombre][:1]]"]
    G --> H["destino: value[related_field.name]<br/>_process_related"]
    H --> I["caché (la clave no incluye usuario<br/>si no hay depends_context)"]
```

## 2. Propagación (modified)

```mermaid
flowchart TD
    W["write / create<br/>de company_id o res.company.show_sol_numbers"] --> M["modified(fnames)"]
    M --> T["trigger tree (prefijos de la ruta)<br/>self.sudo(), active_test=False"]
    T --> Q{"campo dependiente"}
    Q -- "no almacenado" --> V["_invalidate_cache<br/>(solo si hay datos en caché)"]
    Q -- "almacenado" --> R["marcar para recalcular<br/>(flush / siguiente lectura)"]
    T --> S["hacia atrás: inversos del many2one<br/>o search(field in ids)"]
```

## 3. Escritura (solo si hay inverse)

```mermaid
flowchart TD
    A["write(show_sol_numbers)"] --> B{"inverse sintetizado?<br/>inherited o campo y destino no readonly"}
    B -- no --> C["sin efecto sobre el destino"]
    B -- sí --> D["Field.write (caché) → modified → determine_inverse"]
    D --> E["_inverse_related: camino [:1]<br/>escribe destino si ambos reales o ambos nuevos<br/>(permisos del usuario)"]
```
