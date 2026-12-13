# Requisitos candidatos · INV-01.01.06.07.04 (no vinculantes)

- **REQ-REL-10.** Una relación Many2many se describe en cuatro niveles distintos: campo, tabla, dirección (terna) y conexión física; las conexiones físicas se representan una vez.
- **REQ-REL-11.** Detectar y clasificar campos que comparten almacenamiento: hermanos (misma terna), inversos (terna cruzada) y unidireccionales; registrar el origen (módulo) de cada campo y si la terna es implícita o explícita.
- **REQ-REL-12.** Marcar las colecciones derivadas sin almacenamiento propio y su fuente (`invoice_ids` ← `invoice_lines`).
- **REQ-REL-13.** Registrar dependencias físicas ocultas: SQL directo sobre tablas de relación en otros módulos y personalizaciones `x_` que reutilizan tablas.
- **REQ-REL-14.** Para la colección de un Many2many, distinguir persistido, devuelto y visible, y las condiciones que los separan (caso ordinario).
