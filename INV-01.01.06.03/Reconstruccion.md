# Reconstrucción simbólica · INV-01.01.06.03

[Informe](Informe.md) · [Tabla comparativa](Tabla.md) · [Fuentes](Inventario.md)

**Deducción estática.** No se ejecutaron estas declaraciones. Se supone un solo nombre técnico de campo, `name`, en el mismo modelo. A, B, C y D representan módulos distintos con una declaración cada uno. Se consideran únicamente los objetos indicados, sin aportaciones sintéticas, traducción explícita ni opciones adicionales. Las letras son símbolos locales, independientes de las claves del inventario.

```python
# A
name = fields.Char(string="Order Reference", required=True, copy=False)
# B
name = fields.Char(string="Referencia comercial")
# C
name = fields.Char(readonly=True)
# D
name = fields.Char(copy=True)
```

Cada orden indicado es **el orden de combinación**, de menor a mayor precedencia. Se obtiene al recorrer en sentido inverso la parte pertinente del MRO filtrado (model_classes.py:382–399). No se afirma que un conjunto concreto de manifiestos permita intercambiar esos módulos. Las tablas muestran el mapa de argumentos acumulados antes de completar atributos. Un guion indica clave ausente.

## 1. Orden A → B → C → D

La proyección del MRO sobre las declaraciones sería D, C, B, A. La última entrada determina el tipo receptor `Char` (model_classes.py:435–447).

| Tras | string | required | readonly | copy |
|---|---|---|---|---|
| A | Order Reference | True | — | False |
| B | Referencia comercial | True | — | False |
| C | Referencia comercial | True | True | False |
| D | Referencia comercial | True | True | True |

En el resultado local previsto, `string` procede de B, `required` de A, `readonly` de C y `copy` de D. Se esperaría `_module='D'` y `_modules=('A','B','C','D')`. A partir de esos dos metadatos solos no se puede atribuir la etiqueta a B.

## 2. Orden B → D → A → C

La proyección del MRO sería C, A, D, B. Se permite que B sea la primera declaración de este supuesto. Si A tuviera que ser necesariamente la primera por dependencias, este orden sería inadmisible para esa instalación.

| Tras | string | required | readonly | copy |
|---|---|---|---|---|
| B | Referencia comercial | — | — | — |
| D | Referencia comercial | — | — | True |
| A | Order Reference | True | — | False |
| C | Order Reference | True | True | False |

A sustituye la etiqueta y la política de copia. C conserva ambas y fija `readonly`. Se esperaría `_module='C'` y `_modules=('B','D','A','C')`. D seguiría en la tupla pese a que su única clave fue sobrescrita.

**Control manteniendo A en primer lugar.** En A → D → C → B los cuatro valores finales serían idénticos a los del primer caso. B, C y D aportan claves disjuntas entre sí. Cambiaría la secuencia de módulos y quedaría B como último. Con A fija al comienzo, ninguna permutación de esas tres declaraciones altera estos cuatro valores.

En los órdenes anteriores, la clave `copy` existe al acabar la mezcla. Aunque una declaración aislada sin esa clave pudiera preparar una función especial por llamarse `name`, esa función no entraría por su mera presencia como atributo derivado. El receptor vuelve a evaluar su propia regla sobre el mapa combinado (fields.py:445–455, fields_textual.py:529–534).

## 3. Cambio de tipo · A → B → C → D → E

Se añade como última declaración hipotética `name = fields.Text(help="Texto libre")`. El receptor que se construiría es `Text`. `Char` y `Text` son clases hermanas derivadas de `BaseString` (fields_textual.py:28,495,574–586).

| Entrada | Prueba del receptor contra el tipo de la entrada | Efecto |
|---|---|---|
| A, B, C y D, una por una | Una instancia de Text no es instancia de Char | Cada fallo vacía argumentos y módulos y omite la entrada. |
| E | Una instancia de Text es instancia de Text | Se conserva `help="Texto libre"` y se añade E. |

Después del bucle se añaden los argumentos propios del receptor, incluida la tupla técnica. La limpieza de los acumuladores no borra los objetos de esa tupla durante el recorrido. Se esperan `_module='E'`, `_modules=('E',)`, `type='text'`, `string='Name'` generado, `required=False`, `readonly=False` y `copy=True` por valores de clase (fields.py:289–311,445–463,537–542). Que `copy` coincida con D no prueba que D sea su origen.

**Prueba de razonamiento adicional.** Si después de E se añadiese otra declaración `Char(readonly=True)`, el receptor sería ahora Char desde el inicio. A–D serían compatibles al principio. E borraría todo lo reunido y se omitiría. Solo la última declaración aportaría claves de usuario. Para `name` quedaría habilitada la regla de `mark_as_copy` por ausencia de `copy`. Esta variante muestra por qué tampoco basta con filtrar las entradas del tipo final y unirlas.

## 4. Condiciones pendientes

Se desconocen para estas hipótesis la admisibilidad del orden de módulos, la jerarquía completa, otras extensiones y los ajustes que pudiera introducir el registro. Las conclusiones se limitan a la preparación local. No prueban la viabilidad del cambio de tipo, su persistencia, la conservación de datos ni el comportamiento de la duplicación.

