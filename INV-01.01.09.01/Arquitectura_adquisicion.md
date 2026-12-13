# Arquitectura conceptual de adquisición (09.01)
Separación de responsabilidades; **sin tecnologías definitivas**. «v0.1» = necesario para el primer núcleo; «posterior» = puede incorporarse después.
|Responsabilidad|Función|Entradas → salidas|v0.1|Apoyo en lo existente|
|---|---|---|---|---|
|Observadores|obtener capturas originales por un mecanismo (registro, metadatos, catálogo; más adelante código, XML, ORM, SQL, transacciones)|instalación → capturas con procedencia|**sí:** registro, metadatos, catálogo. **Posterior:** código, XML, dinámicos|M-02, M-03, M-04|
|Normalizadores|quitar lo efímero, unificar formas, orden estable, huellas|captura → observación normalizada|**sí**|post hoc de 08.02; X14|
|Resolución de identidades|decidir qué observaciones se refieren al mismo sujeto|observaciones → sujetos|**mínima:** identidad local provisional (esquema+tabla+nombre; modelo+campo); la identidad definitiva, renombrados y evolución → fase 10|08.01–08.02 (capas)|
|Reconciliación|comparar fuentes y clasificar diferencias, sin eliminar|observaciones → correspondencias y clases|**sí (reglas como datos)**|analizar.py, cinco clases|
|Registro de evidencias|almacenar capturas, hashes, manifiestos e historial inmutable|capturas → evidencia verificable|**sí**|manifiestos, verificadores|
|Evaluación de cobertura|medir qué propiedades se obtuvieron, cuáles no y por qué|observaciones + matriz de observabilidad → informe de cobertura|**sí (básica)**|esta matriz|
|Detección de revisiones|comparar revisiones y marcar obsoleto|dos revisiones → diferencias|**posterior** (v0.2), con el digest ya disponible|M-08|
|Observadores dinámicos (ORM/SQL/transacciones)|operaciones y efectos|—|**posterior**|M-06, M-07|
**Flujo:** Observador → (original) → Registro de evidencias; Normalizador → Resolución → Reconciliación → Cobertura. Cada paso es repetible desde el original.
**Decisión para v0.1 (propuesta):** un núcleo **estructural y de solo lectura** (registro + metadatos + catálogo), con observaciones conformes al contrato y reconciliación de cinco clases; sin observación dinámica.
**Riesgos:** (1) el extractor del registro necesita ejecutar código de Odoo (superficie de ejecución); (2) se desconoce la cobertura en otras modalidades; (3) los observadores dinámicos existentes pertenecen al laboratorio.
