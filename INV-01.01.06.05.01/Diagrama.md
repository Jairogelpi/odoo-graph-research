# Vínculo entre el campo y su cálculo

[Informe](Informe.md) · [Claves de fuentes](Inventario.md)

El diagrama representa relaciones del código. Las líneas discontinuas indican inspección de metadatos o una extensión condicionada a la composición. La ruta de llamada describe el código base sin fijar una instalación.

```mermaid
flowchart TD
    A["sale.order.line.price_subtotal · Monetary<br/>L 240–242"] --> B["Field.compute conserva el texto _compute_amount<br/>F 327–329, 522–531"]
    T["price_tax y price_total<br/>L 243–248"] -->|mismo nombre de método| X["Referencia textual"]
    B --> X
    X -.-> G["get_depends si no hay depends prioritario<br/>F 599–636"]
    G -.-> H["resolve_mro busca funciones y sus metadatos<br/>F 51–64"]
    H -.-> I["@api.depends en sale · cinco nombres<br/>L 1079, D 227–231"]
    X --> V["determine con el conjunto de registros<br/>M 4452–4453, F 77–87"]
    V --> J["getattr según la clase efectiva y su MRO"]
    J -->|si se alcanza la definición de sale| K["SaleOrderLine._compute_amount<br/>L 1080–1089"]
    K --> P["Preparar base de impuestos<br/>L 1048–1071"]
    E["sale_loyalty · especialización posible<br/>X 52–57"] -.->|super según MRO| P
    P --> R["Añadir y redondear detalles<br/>L 1085–1086"]
    R --> S["price_subtotal ← total_excluded_currency"]
    R --> U["price_total ← total_included_currency"]
    S --> Z["price_tax ← price_total menos price_subtotal"]
    U --> Z
```

**Lectura textual.** El campo guarda un nombre. Para reunir dependencias se inspeccionan definiciones de clase. Para seleccionar la implementación se busca el atributo sobre el conjunto de registros. Si se alcanza el método de sale, este prepara una base, solicita detalles fiscales y redondeo, y asigna tres resultados. Una contribución al auxiliar puede intervenir sin cambiar el nombre almacenado.

**Alternativa admitida.** Con un invocable directo, F:625–626 considera esa referencia individual y F:83–85 le pasa los registros como primer argumento. Se omite la búsqueda por nombre del cálculo. El cuerpo del invocable aún podría llamar a otros métodos.
