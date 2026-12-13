# Propiedades de los campos calculados

[Informe](Informe.md) · [Claves de fuentes](Inventario.md)

**Alcance.** La primera columna de valores procede de la clase Field. La regla se aplica a los argumentos ya combinados, con compute verdadero en sentido lógico y sin related. La última columna es una predicción para L:240–242 sin otras aportaciones. Una clave explícita con valor False cuenta como presente.

|Propiedad|Valor de clase|Regla para el cálculo ordinario|price_subtotal y procedencia|Fuente|
|---|---|---|---|---|
|string|None|Se conserva la etiqueta proporcionada. Si falta o es falsa y no hay related, se genera desde el nombre.|"Subtotal" explícito|F:307,537–542, L:241|
|compute|None|Conserva el nombre o invocable. Un valor falso no activa esta rama.|"_compute_amount" explícito, cadena|F:296,485,522–531, L:241|
|store|True|Se toma el valor presente o False por omisión.|True explícito|F:289,489, L:241|
|inverse|None|Nombre o invocable opcional. Esta rama no crea una inversa. Su valor lógico interviene al deducir readonly.|None de clase, omitido|F:300,493|
|readonly|False|Si falta, se usa `not attrs.get('inverse')`. Una inversa verdadera produce False por omisión. Prevalece el argumento explícito.|True derivado por ausencia de inversa y de readonly|F:310,493|
|copy|True|Si no se cumple simultáneamente store verdadero y readonly ya presente con valor falso, se usa copy explícito o False. En la excepción se deja copy intacto.|False derivado|F:292,491–493|
|compute_sudo|False|Se toma el valor explícito o el store ya resuelto.|True derivado de store=True|F:297,489–490|
|precompute|False|Si se solicita y faltan compute y related, o si store es falso, avisa y lo cambia a False. En otro caso la solicitud sobrevive a esta comprobación.|True explícito conservado en esta etapa|F:298,494–500, L:241|

## Por qué importa el orden

F:489–493 resuelve primero store y compute_sudo, luego copy y finalmente readonly. Para copy consulta `attrs.get('readonly', True)`. Con store=True, inversa presente y readonly omitido, se deducen copy=False y readonly=False. Con store=True y readonly=False explícito, copy omitido puede conservar el True de clase. Son casos deducidos del código. No se crearon campos para probarlos.

F:445–463 combina argumentos mediante actualización sucesiva. Una base incompatible hace que se descarten los argumentos y módulos acumulados hasta ese punto. Otras reglas pueden intervenir, por ejemplo el nombre state en F:466–468 y company_dependent en F:501–512. Ninguna de esas condiciones aparece en la declaración de L:240–242.

## Ramas y límites

- **Relacionado.** F:476–484 elimina compute si existe y avisa si su valor era verdadero. Si se omiten, store y copy quedan en False, readonly en True y compute_sudo toma related_sudo o True. F:673–674 asigna después el invocable interno `self._compute_related`.
- **SQL.** F:299,471–475 trata compute_sql como parámetro independiente. Advierte si falta un compute verdadero o si compute_sudo no se indicó explícitamente.
- **Configuración.** F:557–590 comprueba parámetros, elige la rama, avisa sobre required y readonly no booleanos y sobre ciertas dependencias de contexto en campos almacenados. Marca _setup_done y reinicia propiedades cacheadas. No demuestra qué método se seleccionará en una llamada.
- **Precomputación.** F:224–227 documenta la condición de ausencia de valor explícito y predeterminado al crear. F:934,958–962,986–987 muestra una comprobación posterior que puede desactivar la opción por una dependencia calculada almacenada sin precompute mientras el control sigue activo. El True de la tabla no garantiza cuándo se obtendrá el valor.
- **Alcance empresarial.** Los indicadores describen configuración. No se verificaron columnas, copias, permisos, escrituras, tiempos de cálculo ni importes.
