# Registro de contradicciones, correcciones y limitaciones (06.07.08)

Auditoría del [Registro de conocimiento](../KNOWLEDGE_REGISTER.md) (K01–K112). Ninguna entrada se borra; las relaciones se declaran aquí.

## 1. Contradicciones y refinamientos

|ID|Afirmaciones|Naturaleza|Tratamiento|
|---|---|---|---|
|C-1|K102 (validación tras `write`) frente a K111 / 07.07·H17a|**Refutación parcial**: la hipótesis de que la fila aún no contenía el valor nuevo al validar fue refutada|K102 se conserva para «sobre qué campos»; el momento se corrige con K111. La causa (vaciado por un `search` en `modified`) es hipótesis no contrastada (Q71)|
|C-2|K88 (PK `(id1, id2)`) frente a K105|**Refinamiento**: la PK sigue la orientación del campo que creó la tabla|K88 sigue válida como forma general; K105 es la condición efectiva observada|
|C-3|K59 (deducción de un caso) frente a K69|**Promoción**: la deducción se contrastó (metadatos efectivos)|K59 se mantiene como histórica; la clase vigente es K69|
|C-4|K97 / C15|**Corrección** de una referencia (`default_get` ≠ `write`)|Retirada de 06.07.03 con procedencia|
|C-5|K18 (H11 refutada en INV-03.02)|Resultado refutado histórico|Se conserva|
|C-6|K93 (orden diferido, deducido) frente a K107|Confirmación local|Sin conflicto|
|C-7|K85 (par Many2one + One2many en `concat`)|Motivo no documentado|No se infiere ausencia de efecto; abierto|

## 2. Duplicados conceptuales (alias, no se fusionan)

|Concepto|Registros|Ficha canónica propuesta|
|---|---|---|
|`ondelete` por defecto|K73, K75, K98|K98|
|`DELETE` SQL + invalidación en `unlink`|K79, K100|K100|
|`NOT NULL` real vs `required`|K76, K98, K104|K104 (verificación) / K76 (mecanismo)|
|One2many sin almacenamiento propio|K71, K80|K80|
|`Reference` no es relacional|K70, K72|K72|
|Propagación `modified`|K61, K103, K110|K103 (mecanismo) / K110 (orden observado)|

## 3. Limitaciones y generalizaciones no respaldadas

- **No fue una evaluación ciega.** Las predicciones se fijaron leyendo el mismo código que se evaluó y cuatro pilotos previos mostraron resultados cercanos; H17a se conservó aunque un piloto ya la contradecía. El 95,5 % (21/22) mide respaldo de las hipótesis del protocolo, **no** corrección general de Odoo ni predicción independiente.
- **Pseudorréplicas.** Las tres repeticiones son deterministas; no son réplicas independientes.
- **Excepción y reversión (G2).** El resultado local es que, capturando la excepción dentro de la misma transacción y confirmando después, el valor inválido persistió. No se probó la ruta web/RPC ni savepoints (Q74); no implica que Odoo confirme automáticamente operaciones fallidas. Se registra como: *capturar una excepción empresarial no garantiza reversión efectiva*.
- **Alcance.** Superusuario, datos sintéticos, una instalación, modelos de venta y contactos. Las cifras (2 294 Many2one, 8 sin FK, 1 terna compartida) caracterizan esta instalación.
- **Circularidad.** Las expectativas proceden del código; las propiedades de negocio independientes no se especificaron.
- **Permisos y autorización:** solo estático. Q-S15 y Q44 no investigadas.
- **Pendientes del titular:** copia cifrada de recuperación; comprobación efectiva del aislamiento con una identidad no autorizada bajo su control.
