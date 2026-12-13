# Ciclo de vida de un valor calculado

[Informe](Informe.md) · [Escenarios](Escenarios.md) · [Inventario](Inventario.md)

Rutas posibles para un importe. Las líneas discontinuas representan caminos alternativos o efectos adicionales. La caché puede conservar el valor mientras cambia el estado de sincronización.

```mermaid
flowchart TD
    A["Lectura · Field.__get__"] --> B{"ID pendiente en calculado almacenado"}
    B -->|Sí| C["recompute → compute_value"]
    B -->|No| D{"Entrada disponible"}
    D -->|Sí| E["Valor devuelto"]
    D -->|No, almacenado real| F["_fetch_field → SELECT → _insert_cache"]
    F --> E
    D -->|No, procede cálculo directo| C
    C --> G["Método → asignación protegida → Field.write"]
    G --> H["Conversión monetaria y comparación"]
    H -->|Igual en caché| I["Sin nueva marca por esta asignación"]
    I --> E
    H -->|Falta o difiere| J["Actualizar field_data"]
    J --> E
    J -->|Almacenado, columna e ID real| K["ID en field_dirty"]
    L["Solicitud de flush"] -.->|Resolver pendientes| C
    L --> M{"Hay modificaciones seleccionadas"}
    K --> M
    M -->|No| N["Sin UPDATE de este importe"]
    M -->|Sí| O["_flush extrae marcas y reúne parámetros"]
    O --> P["_write_multi prepara UPDATE"]
    P --> Q["execute_query → Cursor.execute"]
    Q -->|Éxito y fila afectada| R["Cambio en transacción abierta"]
    Q -->|Error| S["Resultado pendiente de recuperación"]
    R -->|Nueva modificación| G
    R -->|Commit correcto y cambio vigente| T["Cambio confirmado"]
    R -->|Rollback total| U["Cambio revertido"]
    R -->|Rollback a punto anterior al cambio| V["Se revierte el tramo posterior al punto"]
    V --> W["Transacción exterior abierta"]
    W -.-> L
    J -.->|Invalidación, normalmente tras flush| X["Entrada ausente"]
    X -.-> A
    C -.-> Y["Posibles efectos externos de extensiones"]
```

**Lectura textual.** El valor devuelto, el trabajo pendiente y el desenlace de la transacción se observan por separado. Igualdad en memoria evita una marca nueva. Una diferencia puede originar trabajo de sincronización. El UPDATE requiere llegar a la ejecución y afectar a la fila. El cambio puede revertirse antes de confirmarse. Un savepoint delimita un tramo, sin confirmar el conjunto.

**Fuentes.** F:1675–1692,1783–1809,1816–1951,2084–2107. M:3997–4081,5834–5913. E:400–422,550–564. Q:132–185,398–422,554–589. Las rutas alternativas de origen, protección y fallos se explican en el informe y los escenarios.
