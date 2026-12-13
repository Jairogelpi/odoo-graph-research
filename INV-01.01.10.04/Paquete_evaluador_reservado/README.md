# Paquete para el evaluador independiente (bloque B de 10.04)
**Contenido:** `codigo/` (candidatas A1, A2 y A4, capa común y consultas generales **congeladas**), `referencia.py` (implementación de referencia sencilla), `Interfaz_publica.md`, `ejemplo_minimo.py`, `ejemplo_entrada.json`, `formato_resultados.json`, `MANIFIESTO.sha256`.
**No contiene** preguntas, instancias, resultados esperados ni descripción del conjunto reservado.
## Qué debe hacer el evaluador
1. Verificar el manifiesto (`sha256sum -c MANIFIESTO.sha256`) y que el manifiesto de congelación del repositorio (`INV-01.01.10.04/Manifiesto_congelacion.sha256`) coincide con `codigo/`.
2. **Antes de ejecutar nada**, clasificar cada capacidad reservada como **obligatoria de v0.1**, **extensibilidad futura** o **fuera del alcance**, y registrar esa clasificación con fecha y hash.
3. Escribir **sus propios adaptadores** (instancia → observaciones `E/P/N/R` + capturas) usando **solo** la interfaz pública de `Interfaz_publica.md`. No se entrega ningún adaptador del conjunto reservado.
4. Ejecutar cada instancia **una vez** por candidata (A1, A2, A4), con las seis permutaciones de orden de candidatas si mide rendimiento.
5. Registrar cada resultado con el formato de `formato_resultados.json`, distinguiendo: **correcta · incorrecta · abstención explícita (con motivo) · operación no soportada · error de ejecución**.
6. No modificar los prototipos. Si hallara un defecto: registrarlo, **conservar** el resultado original, y marcar cualquier resultado posterior a la corrección como *corrección post-apertura* (no ciego).
## Dependencias
Python 3.14 (biblioteca estándar). `psutil` solo si mide memoria.
## Cómo empezar
`python -B ejemplo_minimo.py` (desde esta carpeta) construye una representación mínima en las tres candidatas y ejecuta consultas básicas.
