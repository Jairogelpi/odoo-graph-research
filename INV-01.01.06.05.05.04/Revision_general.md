# Revisión independiente de EXP-5502 · versión general

12 de diciembre de 2026 · Revisor: agente distinto del autor, solo lectura; `analisis.py` reprodujo las clasificaciones. Versión íntegra de la revisión (con las observaciones sobre las sondas de acceso) en el repositorio confidencial. **Aceptada por el responsable el 12-12-2026 según este resumen.**

|Punto|Veredicto|
|---|---|
|Independencia del oráculo|Conforme con reservas|
|Criterios de aceptación|Conforme con reservas (ninguna hipótesis con criterio más laxo que el declarado)|
|Recuentos|Conforme (282 = 47×3×2; 141 pares; 123 en H6; 30 en H1; 174 con SQL)|
|Piloto|No conforme en la declaración; sin efecto probable en los resultados|
|Interferencia (H14)|Conforme con reservas|
|Sondas de acceso|Conforme con reservas (detalle confidencial)|
|Informe|Conforme con reservas|

## Consecuencias científicas aceptadas

|Hallazgo|Consecuencia|
|---|---|
|El oráculo transcribe la definición de caducidad del código evaluado|Demuestra coherencia entre rutas, no corrección empresarial independiente. Acota K45.|
|`esperado_alt` se definió tras ver el comportamiento|Análisis exploratorio, no validación.|
|Los pilotos anteriores se sobrescribieron; el conservado es un ensayo del código final|Historial previo no recuperable. EXP-5502 es una validación sobre condiciones previamente exploradas, no ciega.|
|Validación SQL en 174 de 282 pruebas (61,7 %)|Cobertura parcial: S1, S2, S4, S5, S7; no S3, S6, S8.|
|Repeticiones en el mismo proceso|Pseudo-réplicas: consistencia en el entorno, no replicación independiente.|
|Solo Kiritimati (+14 h) discrimina en H9|Evidencia temporal válida, de alcance reducido.|
|Variable `kir` muerta y bucle de H6 ilegible; «K1–K3» sin definir; H14 vacuo para las sondas de acceso; las 37 comprobaciones requerían `--docker`|Erratas documentadas; sin efecto en resultados.|
|Reserva sobre la prueba de contacto con el proveedor|La decisión es del responsable.|

Otras precisiones aceptadas: Q-S02 se cierra solo en el sentido de que `Field.search` no se invoca (H6 mide `determine_domain`); `laboratorio.py` no figura en `Congelado.sha256`; un único instante (18:41 UTC) y un único proceso; los grupos efectivos del usuario ordinario no se capturaron.

EXP-5502 queda **cerrado dentro de su alcance**. Las limitaciones deben conservarse al usarlo como justificación arquitectónica.
