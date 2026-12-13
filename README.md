# Odoo Graph · investigación fundacional (Odoo 20)

Investigación experimental y documental sobre cómo funciona Odoo 20 (ORM, relaciones, representación en PostgreSQL) para sustentar el diseño de Odoo Graph Core. **No contiene el producto ni código de Odoo**: contiene informes, protocolos, capturas estructurales, scripts de extracción/análisis y verificadores.

- **Documentos maestros:** [KNOWLEDGE_REGISTER](KNOWLEDGE_REGISTER.md) · [OPEN_QUESTIONS](OPEN_QUESTIONS.md) · [RESEARCH_MAP](RESEARCH_MAP.md) · [COVERAGE_MATRIX](COVERAGE_MATRIX.md) · [PRODUCT](PRODUCT.md).
- **Estado:** fases fundacionales 01–09 estudiadas; auditoría previa a la fase 10 en [INV-00.04](INV-00.04/Informe.md). La fase 10 y la implementación **no han comenzado**.
- **Alcance:** una instalación de laboratorio y una versión (Odoo 20.0 Enterprise); los resultados son evidencia local, no garantías generales.

## Qué se puede reproducir desde este repositorio
Ver la [matriz de reproducibilidad](INV-00.04/Matriz_reproducibilidad.md). Verificación (Python 3, sin Odoo):
```
git clone <este repositorio>
python -B INV-00.04/verificar_repositorio.py --reproducir
```
`NO_COMPROBADO` no equivale a «correcto» (acceso efectivo, copia de recuperación, licencia y validez científica requieren intervención humana). Los archivos `.gitattributes` conservan los bytes exactos para que los hashes coincidan.

## Qué NO está publicado
Carpetas `Confidencial/` (evidencia restringida), `Fuentes/` (código propietario de Odoo; solo se publican sus hashes), `Pilotos/`, y el proyecto `rebind/`. Las extracciones nuevas necesitan una instalación de Odoo Enterprise con licencia.

## Licencia
**Sin licencia seleccionada** (decisión del titular pendiente): hasta entonces, todos los derechos reservados. Odoo y Odoo Enterprise pertenecen a sus titulares.
