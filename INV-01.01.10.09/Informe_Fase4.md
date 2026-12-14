# Fase 4 · Saneamiento · informe de aceptación

Commit evaluado: `2742a79` (criterios congelados antes, en el commit anterior). **No publicada.**

## Resultados
| Criterio | Resultado |
|---|---|
| C1 dominio ausente de HEAD | 0 archivos |
| C2–C4 positivos, negativos y sin configuración | `pruebas_F4.py` P1–P7, N1–N2 en verde (dominios sintéticos) |
| C5 antes/después en el repositorio real | 25 filas ajenas al correo, sin diferencias |
| C6 manifiestos y modos | público regenerado (668 archivos); general regenerado sin cambios; interno 0 fallos; público en clon del commit: OK 23 · NO_COMPROBADO_PÚBLICO 7 · AVISO 1 · 0 FALLO |
| C7 documentos sellados | sin cambios desde `114e9e0` |
Pruebas: 10/10. Un primer intento dio 9/10: la comparación C5 descartaba la fila del historial solo en la versión anterior porque su nombre cambió; se corrigió el filtro de la prueba, no el detector ni los criterios. Antes, la prueba no arrancó porque al repositorio sintético le faltaba el registro K mínimo.

## Cambios de comportamiento declarados
1. Correos de otros dominios: antes no se detectaban; ahora AVISO (2 archivos y 1 dirección en el historial). No bloquean.
2. **Defecto previo hallado:** el escaneo de correos del historial usaba `\w` dentro de corchetes, que `git grep -E` no interpreta, así que en la práctica no detectaba direcciones. Corregido; resultado sobre el historial actual: 0 vigiladas.
3. Las menciones (sin arroba) de dominios configurados externamente son FALLO.
4. Sin configuración externa (p. ej. en un clon), un correo del dominio de la organización da AVISO, no FALLO; gmail/outlook siguen en FALLO.
5. En este equipo se creó `INV-00.04/dominios_vigilados.local` (ignorado por Git) para conservar el FALLO anterior.
6. Se sustituyó el dominio también en `INV-01.01.10.06/Consolidacion/Seguridad_dominio_verificador.md` (documento no sellado).

## Historial Git
**El dominio permanece en el historial Git, incluido el ya publicado, por decisión expresa del titular.** No se reescribió.

## Límites
Detector por expresión regular: no ve direcciones ofuscadas ni binarios. La exclusión de `res.partner`/`sale.order[.line]` es una lista cerrada. Sin revisión independiente. No se repitió la batería de la Fase 3.

## Coste y dictamen
≈ 0,8 USD estimado al redactar (tope 1 USD), sin contar la respuesta final; no es facturación y no puede comprobarse. **Dictamen: CUMPLE C1–C7.**
