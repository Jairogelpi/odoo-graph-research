# Inventario de evidencias · INV-01.01.06.05.05.03 (EXP-5502) · versión general

12 de diciembre de 2026. Esta carpeta contiene solo la documentación general. **Las capturas originales, el código experimental íntegro, el protocolo congelado original, el análisis y el verificador de evidencias están en un repositorio confidencial de acceso restringido** (ver [05.04](../INV-01.01.06.05.05.04/Cierre.md)); allí se conservan íntegros, con huellas anteriores y posteriores a la reorganización.

|Fichero|Papel|SHA-256 (16)|
|---|---|---|
|[Informe.md](Informe.md)|Informe científico (depurado; original en el repositorio confidencial)|—|
|[Matriz.md](Matriz.md)|Matriz de resultados (depurada, sin las sondas de acceso)|—|
|[Protocolo_depurado.md](Protocolo_depurado.md)|Protocolo congelado, sin los párrafos de las sondas de acceso (declara la huella del original)|—|
|[Congelado.sha256](Congelado.sha256)|Huellas del protocolo y del experimento originales: `Protocolo.md` `69c064ac6c11b4eb`, `experimento.py` `430cc8dd9cfa28b9`|`1be7167fee2bad6a`|
|[Bloques_general.sha256](Bloques_general.sha256)|265 de las 283 huellas de observaciones (se omiten las de las sondas restringidas)|—|
|[laboratorio.py](laboratorio.py)|Orquestación del laboratorio aislado (no sensible)|`e8070c4775b710ea`|
|[Ejecucion.log](Ejecucion.log)|Registro del controlador|`75785cd73083abe8`|

Huellas de los originales confidenciales (no sensibles por sí mismas): `Observaciones.jsonl` `54283fe0f76cfe22`, `Preparacion.json` `b3c29a09e683bf82`, `Original.jsonl` `4055c5147388d0e2`, `Bloques.sha256` `ca49be79d542d27f`, `analisis.py` `34c975785d47051a`.

Fuentes de Odoo (copias de solo lectura): [05.01](../INV-01.01.06.05.05.01/Fuentes.sha256) (13 ficheros) y [05.02](../INV-01.01.06.05.05.02/Fuentes.sha256) (2).

## Verificación

- **General** (cualquier lector): `python ../INV-01.01.06.05.05.04/verificar_general.py`.
- **Confidencial** (propietario): `python ../INV-01.01.06.05.05.04/Confidencial/herramientas/verificar_confidencial.py --docker odoo20_app`. Cubre las 37 comprobaciones de antes y añade el manifiesto previo a la reorganización y la reproducción de los resultados derivados y de `Matriz.md` sobre copias temporales (sin reescribir la evidencia). Sin `--docker` omite las 15 del contenedor.

Cobertura de la validación SQL del oráculo: 174 de 282 pruebas (61,7 %).

## Reproducción

Requiere copiar `experimento.py` y `Protocolo.md` íntegros desde el repositorio confidencial junto a `laboratorio.py`. No se repite EXP-5502.

## Incidencias

1. Primer piloto: fallo por el estado `done`, inexistente en `sale.order` 20.0.
2. El `Piloto/` conservado es un ensayo general del código final; los pilotos anteriores se sobrescribieron.
3. Reorganización de 05.04: ver su cierre.
