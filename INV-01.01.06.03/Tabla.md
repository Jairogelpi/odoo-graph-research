# Tabla de composición de propiedades · INV-01.01.06.03

[Informe](Informe.md) · [Reconstrucción paso a paso](Reconstruccion.md) · [Fuentes](Inventario.md)

**Lectura de las tablas.** Cada flecha sigue el orden de combinación. Las letras entre paréntesis indican la aportación deducida al reproducir las reglas sobre papel. Odoo no devuelve esas etiquetas por propiedad. Todos los resultados son condicionales.

## Casos hipotéticos del campo name

| Propiedad | A → B → C → D | B → D → A → C | A → D → C → B | A → B → C → D → E |
|---|---|---|---|---|
| Tipo receptor | Char (D) | Char (C) | Char (B) | Text (E) |
| string | Referencia comercial (B) | Order Reference (A) | Referencia comercial (B) | Name (generada) |
| required | True (A) | True (A) | True (A) | False (clase) |
| readonly | True (C) | True (C) | True (C) | False (clase) |
| copy | True (D) | False (A) | True (D) | True (clase) |
| help | None (clase) | None (clase) | None (clase) | Texto libre (E) |
| _module | D | C | B | E |
| _modules | A, B, C, D | B, D, A, C | A, D, C, B | E |

Fundamento en C:382–399,435–447, F:289–311,440–463,522–547 y T:495,529–534,574–586. E es la aportación Text descrita en la reconstrucción.

## Ejemplos reales · composición condicional de dos aportaciones

Se supone que las dos declaraciones se admiten en el mismo modelo en el orden mostrado, sin más aportaciones ni ajustes sintéticos. «Ausente» significa que la clave no aparece en los argumentos conservados de esa aportación.

### sale.order.expected_date · sale → sale_stock

| Propiedad | sale · N:457–463 | sale_stock · S:41–44 | Resultado local esperado | Motivo |
|---|---|---|---|---|
| Tipo | Datetime | Datetime | Datetime | Tipo de la última entrada, compatible |
| string | Expected Date | Ausente | Expected Date | Se conserva la etiqueta de sale |
| compute | _compute_expected_date | Ausente | _compute_expected_date | Se conserva el identificador de sale |
| store | False | Ausente | False | Valor explícito de sale |
| help | Texto inicial sobre plazo mínimo | Texto ampliado sobre servicios y política de envío | Texto completo de sale_stock | Sustitución de la cadena, sin concatenar aportaciones |
| readonly | Ausente | Ausente | True | Regla general para compute sin inverse, F:485–493 |
| copy | Ausente | Ausente | False | Regla general para compute no almacenado, F:489–492 |
| _module / _modules | sale | sale_stock | sale_stock / (sale, sale_stock) | Resumen del campo, F:455–463 |

### sale.order.payment_term_id · sale → sale_subscription

| Propiedad | sale · N:244–253 | sale_subscription · B:106 | Resultado local esperado | Motivo |
|---|---|---|---|---|
| Tipo | Many2one | Many2one | Many2one | Tipos compatibles |
| comodel_name | account.payment.term | Ausente | account.payment.term | Marcador omitido por el constructor, M:245–246 y F:327–329 |
| string | Payment Terms | Ausente | Payment Terms | Se mantiene la etiqueta inicial |
| compute | _compute_payment_term_id | Ausente | _compute_payment_term_id | No se sustituye |
| store | True | Ausente | True | Explícito de sale |
| readonly | False | Ausente | False | Se respeta el valor falso por presencia de clave |
| precompute | True | Ausente | True | Hay compute y store en el mapa, F:494–500 |
| check_company | True | Ausente | True | No se sustituye |
| domain | Expresión íntegra en N:252 | Ausente | Misma expresión | El mapa conserva la clave sin evaluar el dominio |
| tracking | Ausente | True | True en el mapa | Aportación de sale_subscription. La validación posterior es independiente |
| _module / _modules | sale | sale_subscription | sale_subscription / (sale, sale_subscription) | No atribuye el dominio a la extensión |

Los fragmentos completos figuran en el informe. Ninguna tabla acredita módulos instalados ni resultados efectivos de una base concreta.

