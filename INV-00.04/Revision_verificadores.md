# Revisión de verificadores (INV-00.04)

Se **conservan** todos los verificadores históricos (sin modificar). Se añade [verificar_repositorio.py](verificar_repositorio.py) (v2), que separa cuatro tipos de verificación y devuelve `NO_COMPROBADO` en lugar de «correcto» cuando no puede comprobar. Pruebas negativas sobre una copia temporal: [pruebas_negativas_verificadores.py](pruebas_negativas_verificadores.py) ([JSON](Pruebas_negativas_verificadores.json)).

## 1. Las cuatro verificaciones
|Tipo|Qué establece|Qué NO establece|Automatizable|
|---|---|---|---|
|1 Integridad documental|archivos, hashes, identificadores, enlaces|que lo afirmado sea cierto|sí|
|2 Reproducibilidad computacional|que se regeneran resultados y métricas desde las capturas|que las capturas sean correctas|sí (en copia temporal)|
|3 Validez científica|—|correspondencia afirmación–evidencia–conclusión|no (revisión humana/pares); v2 solo comprueba que cada K tenga celda de evidencia|
|4 Seguridad de publicación|ausencia de patrones de credenciales/datos, rutas restringidas no versionadas, ACL descrita|acceso efectivo con una identidad no autorizada; licencia|parcial|

## 2. Pruebas negativas de los verificadores
|ID|Mutación|Esperado|Obtenido|
|---|---|---|---|
|N01|un bit alterado en un archivo del manifiesto general|FALLO|FALLO|
|N02|archivo del manifiesto general eliminado|FALLO|FALLO|
|N03|analizador congelado de 08.02 modificado (listado en Congelado.sha256)|FALLO|FALLO|
|N04|token con forma de credencial en un .jsonl|FALLO|FALLO|
|N05|archivo bajo Confidencial/ versionado|FALLO|FALLO|
|N06|enlace roto en un .md|FALLO|FALLO|
|N07|identificador K duplicado|FALLO|FALLO|
|N08|el comando de ACL no existe/falla|NO_COMPROBADO|NO_COMPROBADO|
|N09|histórico 08.02: captura corrompida|FALLO|FALLO|
|N10|histórico 07.01: captura eliminada|FALLO|FALLO|
|N11|histórico 08.01: fuentes ausentes (clon público)|FALLO|FALSO_POSITIVO(rc=0: Fuera de rango: 0)|
|N12|histórico general: ¿analiza .jsonl en el escaneo sensible?|FALLO|NO_DETECTADO(.jsonl no se analiza)|
|N13|histórico general: ¿distingue un icacls fallido?|FALLO|NO_DETECTADO(el fallo de icacls se interpreta como ausencia de grupos generales)|

**10 de 13 detectadas.** Los tres fallos son defectos de verificadores históricos (no de las evidencias): N11 (falso positivo con fuentes ausentes), N12 (`.jsonl` no analizado), N13 (un `icacls` fallido se lee como «sin grupos generales»). Se corrigen **solo en v2**, no en los históricos.

## 3. Revisión por verificador (clon limpio / copia temporal, con bytes preservados)
|Verificador|Resultado en copia|Observación|
|---|---|---|
|06.05.04.03 verificar_huellas|OK|—|
|06.05.05.04 verificar_general|FALLO (61)|esperado en un clon: 45 pilotos ausentes del manifiesto, otras comprobaciones; ver H-02/H-03|
|06.06.03 verificar_evidencias|OK|—|
|06.07.03–06 verificar_referencias|FALLO (excepción)|`FileNotFoundError` sin `Fuentes/` (no publicadas); debería informar «no comprobable»|
|06.07.07 verificar_evidencias|FALLO (excepción)|requiere `Pilotos/` (no publicados)|
|06.07.08 verificar_sintesis|OK|—|
|07.01 / 08.02 verificar_evidencias|OK|regeneran resultados **en su carpeta** (08.02 sobrescribe sus salidas antes de compararlas; con bytes idénticos no hay efecto, pero no es «solo lectura»)|
|08.01 verificar_referencias|OK (falso positivo)|sin `Fuentes/` informa «Fuera de rango: 0» (N11)|
|09.01 verificar|OK|regenera `Artefactos_laboratorio.json` en su carpeta|

## 4. Correcciones aplicadas en v2
1. El estado `NO_COMPROBADO` nunca cuenta como satisfactorio. 2. Escanea **todos** los archivos de texto versionados (incl. `.jsonl`), todo el árbol y el historial git. 3. ACL: un comando fallido o vacío → `NO_COMPROBADO`; y la descripción de ACL **no** se presenta como acceso efectivo. 4. Los verificadores históricos se ejecutan en **copia temporal**. 5. Distingue enlaces a material restringido, externo e histórico. 6. Portable (sin `icacls` obligatorio).

## 5. Defectos no resueltos
Q y REQ no tienen tabla de definiciones (identificadores en prosa): duplicados y huecos no son comprobables por máquina (H-13).
