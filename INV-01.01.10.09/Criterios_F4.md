# Fase 4 · Saneamiento · criterios (CONGELADOS antes de implementar)

Presupuesto máximo: 1 USD. No se publica. No se reescribe el historial Git (decisión expresa del titular). Sin dominios reales en pruebas, ejemplos ni mensajes.

## Diseño
- Detector **genérico** de correos (cualquier dominio): **AVISO** con nº de archivos. Excluye dominios reservados (example.com/net/org, *.example, *.invalid, *.test) y la notación de registros `res.partner`, `sale.order`, `sale.order.line`.
- Proveedores personales ya vigilados (gmail.com, outlook.com): **FALLO**, como antes.
- Dominios vigilados **externos**: variable `OG_DOMINIOS_VIGILADOS` (separados por coma) y/o archivo ignorado `INV-00.04/dominios_vigilados.local` (uno por línea). Cualquier correo o mención de ellos en un archivo versionado: **FALLO**. El informe nunca imprime el dominio. Entrada inválida: FALLO.
- Sin configuración externa: la detección genérica sigue activa y se emite un AVISO explícito.

## Criterios
| ID | Criterio |
|---|---|
| C1 | El dominio de la organización no aparece en ningún archivo de HEAD (`git grep -i` = 0 archivos) |
| C2 | Positivos: correo de dominio arbitrario sintético ⇒ AVISO; correo y mención de dominio configurado (variable y archivo) ⇒ FALLO; gmail/outlook ⇒ FALLO; correo en historial (borrado del árbol) ⇒ detectado |
| C3 | Negativos: dominios reservados y notación de registros ⇒ ni AVISO ni FALLO |
| C4 | Sin configuración: el genérico detecta y hay AVISO de «sin configuración externa» |
| C5 | Antes/después en el repositorio real: mismas filas y estados en todas las comprobaciones ajenas al correo |
| C6 | Manifiestos público y general regenerados; verificación interna 0 fallos; verificación pública 0 FALLO (sin repetir T1–T10) |
| C7 | `INV-01.01.10.05` sin cambios desde `114e9e0` |
