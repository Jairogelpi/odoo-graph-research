# Protocolo propuesto para INV-01.01.06.07.07 (validación experimental integrada)

**Propuesta, no ejecutada ni congelada.** Requiere aprobación antes de ejecutar. Basado en Q23–Q70 de las fases 06.07.01–06.07.06.

## 1. Principios

- Laboratorio **efímero** copiado de `inv00_lab` (como en E-REL-1); nunca sobre el original ni sobre evidencias confidenciales.
- Hipótesis, predicciones y criterios **congelados con hash antes** de ejecutar; resultados no esperados se registran, no se reinterpretan.
- **Oráculo independiente** en cada experimento: consulta directa a PostgreSQL (`psycopg`) frente al ORM; comparar siempre las dos lecturas.
- Experimentos **discriminantes**: cada uno separa dos explicaciones; no se enumeran todas las combinaciones.
- **Quedan fuera** Q-S15, Q44 (`bypass_search_access`) y cualquier prueba de seguridad con identidades no autorizadas; la parte de permisos de Q51 solo se contrasta con ocultación por dominio o archivado.

## 2. Hipótesis agrupadas por mecanismo (sin redundancias)

|Grupo|Preguntas|Experimento discriminante|
|---|---|---|
|A. Registro ORM frente a PostgreSQL|Q30–Q32, Q38, Q47, Q48, Q52, Q66|Un recorrido de consulta: `pg_constraint`, `pg_index`, `information_schema` contra `ir.model.fields`/`ir.model.relation` y el registro. Sin escritura.|
|B. Comandos y orden|Q57–Q59, Q63; secuencias de 06.07.05|Con O2M cascada (`order_line`) y no cascada (`child_ids`): `[LINK x, UNLINK x]`, `[DELETE x, UPDATE x]`, `[CLEAR, CREATE]` frente a `[CREATE, CLEAR]`; estado final por SQL.|
|C. Uno frente a varios orígenes|06.07.05|Mismos comandos sobre 1 y 3 orígenes en O2M y M2M (`LINK`, `SET`, `CREATE`).|
|D. Dominio, archivado y colección|Q35, Q39, Q43, Q45, Q50, Q51, Q56|Registros archivados y fuera de dominio en `child_ids` y `category_id`; contar ORM frente a SQL; `SET`/`CLEAR` con archivados.|
|E. Eliminación|Q33, Q60, Q61, Q64, Q65, Q70|Borrar pedido con líneas (cascada), borrar partner con hijos (`set null`), borrar categoría con `restrict` forzado en copia; comprobar `@api.ondelete`, recálculos y filas por SQL.|
|F. Propagación|Q46, Q64, Q67, Q69|Campo calculado almacenado dependiente de hijos: observar marcado y recálculo tras `set null`, cascada y `UNLINK`.|
|G. Compañías|Q37, Q62, Q68|`check_company` tras `write` con hijos de otra compañía (datos de laboratorio, sin cambiar permisos).|
|H. Persistencia|Q23, Q41, Q53|Escritura sobre `related` sin `inverse` y sobre M2M calculado (`invoice_ids`): efecto y retorno.|

## 3. Diseño

1. **Línea base** (A) con la copia; hash del volcado de catálogo.
2. **Bloques** B+C, D, E, F, G, H con replicación mínima suficiente para descartar azar (el ORM es determinista: 1 réplica por celda más una repetición de confirmación).
3. **Commit y rollback:** cada celda de E y F se ejecuta en dos modos: con `commit` (se lee de otra conexión) y con `rollback` (comprobar que no deja efecto ni cachés obsoletas).
4. **Instrumentación:** log de SQL (`log_statement` en el laboratorio) y lectura de `tocompute` para observar marcado antes de `flush`.
5. **Criterios:** predicción explícita por celda (esperado/no esperado) y regla de decisión; resultados clasificados *respaldada, no respaldada, caracterización*.

## 4. Límites de generalización

Una instalación, una versión (20.0+e), datos de laboratorio, módulos instalados; resultados sobre un modelo no se extienden a otros con distinto `ondelete` o `_inherits`; el SQL dinámico no se explora; no se prueban seguridad ni rendimiento.

## 5. Decisiones que necesito del propietario

Aprobar el protocolo; confirmar que Q44 y toda prueba de identidades no autorizadas quedan excluidas; autorizar la copia efímera del laboratorio.
