# Seguridad: qué revela el dominio de `verificar_repositorio.py` y cómo sanearlo

**Hecho verificable.** `INV-00.04/verificar_repositorio.py`, línea 72 (patrón `correo_personal`): `[\w.+-]+@(<dominio-de-la-organización>|gmail\.com|outlook\.com)`. Introducido en un único commit (`08e7de9`, 13-dic-2026) y presente en el árbol actual. `git grep -i <dominio-de-la-organización>` → solo ese archivo; no aparece en el repositorio de producto. Autoría de todos los commits: cuenta `noreply` de GitHub.

**Qué revela:** (1) que el titular o su organización usa un dominio de correo concreto, relacionable con una empresa por su nombre público; (2) que el titular maneja direcciones de ese dominio y de proveedores personales (gmail/outlook), como categorías a vigilar. **Qué no revela:** ninguna dirección de correo, usuario, contraseña, clave, ni dato del material confidencial. Riesgo: correlación entre este proyecto y la organización (reputacional/comercial), bajo; no es un secreto.

**Alternativas**
| Opción | Efecto | Coste/riesgo |
|---|---|---|
| S0. No hacer nada | Dominio visible en árbol e historial | Ninguno técnico; exposición continua |
| S1. **Árbol actual**: sustituir por patrón genérico `[\w.+-]+@[\w-]+(\.[\w-]+)+` (detecta cualquier correo) | El dominio deja de estar en `HEAD`; el verificador sigue detectando correos; sigue en el historial | Cambia un verificador histórico (no sellado, pero tiene hash en el manifiesto general: se regenera) y el commit queda visible en el historial como diff que muestra el dominio |
| S2. S1 + lista de dominios vigilados **fuera del repositorio** (archivo local ignorado o variable de entorno) | Igual que S1; permite vigilar dominios concretos sin publicarlos | El verificador necesita ese archivo para el chequeo específico (NO_COMPROBADO si falta) |
| S3. **Historial**: `git filter-repo` sobre `08e7de9` y descendientes + `push --force` | Elimina el dominio de todos los commits propios | Reescribe ~16 commits y todos sus hashes; los documentos citan hashes (`114e9e0`, `af70984`, `a049621`…) y manifiestos; rompe clones y referencias; GitHub puede conservar vistas en caché, forks o PRs; **irreversible y outward-facing: requiere autorización** |

**Recomendación:** S2 ahora (bajo coste, reversible, coherente con la política de no versionar datos del titular) y **no** S3: el dato es de baja sensibilidad y el coste de integridad del historial es alto. Si el titular decide S3, hacer antes una copia espejo del repositorio, listar los hashes citados que cambiarán y reemitir manifiestos. **No se ha modificado nada**; no se ha accedido al contenido confidencial ni a permisos.
