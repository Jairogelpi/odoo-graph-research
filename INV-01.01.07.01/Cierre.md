# Cierre de la fase 07 original (INV-01.01.07.01, revisión de cierre)

12–13 de diciembre de 2026. Se acepta INV-01.01.07.01 dentro de su alcance. Cierra la fase 07 sin resolver artificialmente Q79–Q82 ni las preguntas anteriores.

## Cálculos adicionales (post hoc; `analisis_adicional.py` → `Adicional.json`)
|Magnitud|Resultado|
|---|---|
|Modelos del registro|690 = 356 ordinarios `_auto` + 158 transitorios + 158 abstractos + 18 no abstractos con `_auto=False`|
|Grafo T1 (514 modelos concretos, sin autoaristas)|2 594 pares dirigidos; densidad 0,984 %|
|Componentes débiles|511, 2 y 1|
|Identidades de campos relacionales incluyendo delegados|4 440 en el registro = 4 440 en `ir_model_fields`; sin elementos exclusivos|
|Cascadas por identidad física (tabla origen, columna, tabla destino)|308 en el registro = 308 en PostgreSQL|
|Dependencias entre módulos|3 577 en el catálogo completo (1 637 módulos); 379 entre los 176 instalados|

## Mantenido sin cambios
- P3, P4, P5 y P7 siguen **refutadas** bajo sus definiciones originales; P5 gana evidencia adicional de que la discrepancia desaparece con la identidad física adecuada.
- Resultados congelados (`Resultados.json`, `Topologia.md`) y extracciones sin modificar.

## Precisiones de alcance
- «Solo lectura»: SQL con rol `lector`; el registro lo carga `ensayo` (escritura sobre la copia). Solo se comprobó que el inventario de módulos no cambió.
- Atribución por módulo: el primer elemento de `_modules` es convención del protocolo.
- La revisión independiente (NetworkX, sin nuevas extracciones) confirma integridad y reproducibilidad del análisis, no el procedimiento completo.

## Implicación arquitectónica provisional
Las entidades lógicas y físicas conservan identidades independientes con relaciones explícitas; no se identifica un modelo con una tabla, un campo con una columna ni una relación con una FK (casos: delegados, abstractos sin tabla, tablas compartidas). Las extracciones se conservan como **primer conjunto de referencia** de Odoo Graph Core.
