# Ejecución de un campo calculado

[Condiciones exactas](Condiciones.md) · [Escenarios y errores](Escenarios.md) · [Fuentes](Inventario.md)

Flujo estático del descriptor base. El gráfico resume la ruta normal y la restitución de pendientes. Los reintentos específicos se detallan en los escenarios.

```mermaid
flowchart TD
    A["Field.__get__ · F 1816"] --> B{"Acceso por clase"}
    B -->|Sí| C["Devuelve Field"]
    B -->|No| D["Comprueba acceso y cardinalidad"]
    D -->|Vacío| E["Nulo convertido"]
    D -->|Denegado o varios| F["Excepción"]
    D -->|Uno| G{"compute, store y cola del campo"}
    G -->|Sí| H["recompute · F 2037"]
    G -->|No| I{"Valor disponible y convertible"}
    H -->|ID fuera de cola| I
    H -->|ID pendiente| J["Uno si recursive o lote de pendientes"]
    J --> K["compute_value · F 2084"]
    I -->|Sí| L["Resultado en el entorno de lectura"]
    I -->|No| M{"Almacenado con ID real"}
    M -->|Sí| N["Recuperar mediante _fetch_field"]
    N --> L
    M -->|No| O{"Almacenado con origen utilizable"}
    O -->|Sí| P["Leer el origen"]
    P --> L
    O -->|No| Q{"Par protegido"}
    Q -->|Sí| R["False convertido en caché"]
    R --> L
    Q -->|No| S["Uno si recursive o lote sin valor"]
    S --> K
    K --> T["sudo si procede · field_computed · retirar pendientes almacenados"]
    T --> U["Proteger grupo y registros"]
    U --> V["_compute_field_value → determine · M 4452–4453"]
    V --> W["Método → asignaciones → __set__ → Field.write si protegido"]
    W --> X["Validar si almacenado con ID real y salir de protección"]
    X -->|Desde recompute| I
    X -->|Desde cálculo directo| Y{"Entrada ausente y readonly y no store"}
    Y -->|Sí| Z["ValueError"]
    Y -->|No| AA["Completar ausencias y releer caché"]
    AA --> L
    U -.->|Excepción dentro del bloque| AB["Salir de protección, reencolar almacenados y relanzar"]
    AC["Procesamiento de pendientes por flush"] --> H
    AD["Lectura de campo ausente en precomputación"] --> A
```

**Lectura textual.** El recálculo de pendientes precede a la consulta del valor. El cálculo directo por ausencia viene después de descartar la recuperación desde almacenamiento u origen. Ambos caminos convergen en compute_value. En el retorno, cada uno continúa en su propio llamante. El regreso a la consulta de valor corresponde a la entrada desde el descriptor. Un flush vuelve a su propio flujo.
