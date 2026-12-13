# Ciclo de una edición del anticipo

[Informe y referencias](Informe.md) · [Matriz](Matriz.md)

Reconstrucción estática por pedido. A representa el importe no almacenado, P el porcentaje almacenado y T el total. Las flechas muestran rutas posibles. Una excepción puede interrumpir cualquier etapa. La vista y el onchange pueden alterar la petición antes de entrar al ORM.

```mermaid
flowchart TD
    UI["Vista y onchange opcionales"] -.-> W
    UI -.-> C
    AS["Asignar A mediante descriptor"] --> Q{"Estado del registro"}
    Q -->|Existente sin protección| W["write · permisos y orden"]
    Q -->|Protegido| FW["Field.write directo"]
    Q -->|Nuevo sin ID| NEW["Caché y modified en registro nuevo"]
    W --> WP["Agrupar por inverse y proteger por compute e ID"]
    WP --> WC["Convertir, filtrar iguales, escribir y notificar"]
    WC --> WV["Validar fuera del grupo inverso"]
    WV --> WR["Reponer A si falta y procede"]
    C["create · permisos, defaults y precompute"] --> CP["Clasificar por fila y agrupar por inverse"]
    CP --> CI["INSERT y relaciones bajo preparación"]
    CI --> CV["Validar almacenados y acceso"]
    CV --> CR["Proteger por fila y cargar A del grupo"]
    WR --> I["Resolver inverse sobre registros seleccionados"]
    CR --> I
    I --> T{"¿T distinto de cero?"}
    T -->|Sí| DIV["Asignar P según A en caché / T"]
    T -->|No| ZERO["Asignar P igual a cero"]
    DIV --> PRO{"¿P protegido para ese ID?"}
    ZERO --> PRO
    PRO -->|Sí| PF["Field.write de P"]
    PRO -->|No, ID real| PW["write anidado de P con sus controles"]
    PW --> M["modified omite pares protegidos"]
    PF --> R["Regresar a la operación exterior"]
    M --> R
    R --> V["Validación posterior según write o create"]
    DEP["Cambio independiente de P o T"] --> MD["modified con A sin protección"]
    MD --> MISS["Posible invalidación de A"]
    MISS --> READ["Lectura sin caché y sin protección"]
    READ --> COMP["compute de A bajo protección"]
    COMP --> FW
    V --> F["Posible flush de pendientes y columnas sucias"]
    MD --> F
    F --> END{"Desenlace"}
    END --> B["Rollback · verificar estado previo o ausencia"]
    END --> K["Commit de conexión"]
    K --> L["Nueva sesión · SQL de P y T, ORM de A"]
```

**Lectura rápida sin visor Mermaid**

```text
write  → ordenar → proteger → caché → validar otros → reponer A ┐
create → preparar → INSERT → validar almacenados → cargar A    ├→ inverse
                                                              │
                         T = 0 → P := 0  ← decisión sobre T ───┘
                         T ≠ 0 → P := A / T
                                  │
                   ┌──────────────┴──────────────┐
            P protegido                     P sin proteger, ID real
            Field.write                     write de modelo anidado
                   └──────────────┬──────────────┘
                   validaciones de la ruta exterior
                                  ↓
                 sincronización posible → commit o rollback
                                  ↓
                 comprobar P y T por SQL y A mediante ORM
```

**Fronteras.** F:1994–2030 determina la ruta del descriptor. M:3869–3991 y 4134–4233 separan las dos entradas. S:543–548 es la decisión de negocio. E:443–465 y M:6323–6352 delimitan protección y propagación. D:554–582 distingue cierres. El diagrama omite llamadas independientes y sincronizaciones anticipadas. El retorno de Field.write directo no confirma una transacción.
