# Cierre documental de INV-01.01.06.05.04.03

12 de diciembre de 2026. No se repitió ningún experimento ni se cerró ninguna hipótesis adicional. Solo se reanalizaron las capturas guardadas.

## 1. Identificadores

- **Prefijo.** El identificador canónico es **INV-**, el de la carpeta y de los cinco documentos maestros. La instrucción original lo escribió como «NV-01.01.06.05.04.03». Se trata como errata de transcripción, no como una serie distinta. No se renombra nada. Si «NV» fuera intencionado, es una decisión del responsable que no puede deducirse del material.
- **Códigos EXP.** EXP-5302, 5402 y 5403 son identificadores internos de los experimentos. El informe de esta fase usa EXP-5403 (protocolo previo en [Protocolo.md](Protocolo.md), base heredada en [Base.md](Base.md) = EXP-5402). Son números de experimento, no de investigación.

## 2. Correspondencia de recuentos

| Cifra | Qué cuenta | Cómo se obtiene |
|---|---|---|
| **186** | Pruebas ejecutadas y líneas de `Observaciones.jsonl` | 31 condiciones × 3 bloques × 2 modos (`min`, `det`). Coincide con las 186 filas de `Resultados.csv`. |
| **336** | Pedidos leídos tras el cierre de cada prueba (estado final) | 150 pruebas con dos pedidos (pedido de trabajo y testigo) + 36 con un pedido. Los 36 de un pedido son creaciones revertidas (30) y 6 revertidas de otro tipo. |
| **294** | Sentencias de escritura (DML) del registro de PostgreSQL asociadas a las pruebas | 147 en modo `det` + 147 en `min`. 246 corresponden a pruebas revertidas y 48 a confirmadas. Las 18 pruebas rechazadas por `ValidationError` no dejaron DML. |

Desglose de las 336 filas: 36 rechazadas (18 pruebas × 2), 60 confirmadas (30 × 2), 240 revertidas. Las 336 son observaciones del estado final, **no** pruebas independientes. Que haya más filas que pruebas no indica muestras adicionales.

Las 294 son escrituras vistas por el servidor, no por el ORM: incluyen las que se revierten. No deben compararse con las 336.

## 3. K31 · respaldo comprobado

K31 tiene dos partes y ambas se comprueban en las capturas guardadas, no solo en el registro:

1. **La inversa por nombre alcanzó `sale`.** `analisis.py` exige en cada prueba `det` que el método inverso esté en `odoo/addons/sale/models/sale_order.py` línea 543 (aserción `metodo`), y que el número de inversas coincida con el esperado (`inversas`). Pasa en las 93 pruebas `det`.
2. **La protección de P distingue asignación de campo y write anidado.** En el bloque 1, modo `det`: W06, W07 y C01 tienen `P_protegido = True`. W02 y W03 tienen `False`. El análisis lo exige por brazo (aserción `proteccion`).

K31 queda con nivel 4 (validado localmente), sin ampliar a otras versiones o instalaciones.

## 4. W12 y C03

No se ejecutaron en Odoo por una decisión de diseño fijada en el protocolo previo: ambos casos buscaban comprobar si un valor fuera de dominio podía eludir una restricción. Se limitaron a la comprobación aritmética del dominio (250 / 200 = 1,25, fuera de [0, 1]). El rechazo ordinario de valores fuera de rango sí se ensayó (W11, W17). Por eso las hipótesis 05 y 06 se juzgan por **subafirmación** y siguen **parcialmente abiertas**. Ver [Matriz.md](Matriz.md) (5402-05, 5402-06).

## 5. Verificación de huellas

[verificar_huellas.py](verificar_huellas.py) sustituye a `sha256sum -c`, que falla con estos ficheros por CRLF y por rutas relativas al árbol fuente. Solo lee, no modifica nada. Uso: `python verificar_huellas.py --docker odoo20_app` (o `--raiz DIR`). Comprueba las huellas fijadas de `Fuentes.sha256`, `Protocolo.md` y `Base.md`, las 16 fuentes, las 186 líneas y los 3 bloques. Resultado de esta sesión: 0 fallos.
