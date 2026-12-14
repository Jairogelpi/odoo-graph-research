# Fase 3 · Reproducibilidad pública · criterios y pruebas (CONGELADOS antes de implementar)

Presupuesto máximo: **3 USD**. No se publica sin autorización. Sin acceso a material confidencial; el manifiesto interno cifrado solo se **documenta** (no se genera).

## Estados (verificación pública)
| Estado | Significado |
|---|---|
| OK | comprobación ejecutada y superada |
| FALLO | ejecutada y no superada, o dependencia **pública** ausente o alterada |
| NO_COMPROBADO_PÚBLICO | dependencia **privada declarada** en `Dependencias_privadas.json` y realmente ausente; solo si todas las evidencias del fallo apuntan a esa dependencia |
| ERROR_ENTORNO | no se pudo ejecutar (sin git, tiempo agotado, intérprete) |
| AVISO | limitación que no invalida la comprobación |
Código de retorno: 1 si hay algún FALLO o ERROR_ENTORNO; NO_COMPROBADO_PÚBLICO y AVISO no fallan. Una dependencia pública ausente **nunca** pasa a NO_COMPROBADO_PÚBLICO.

## Criterios
| ID | Criterio |
|---|---|
| F3-1 | `Manifiesto_publico.sha256` determinista (dos generaciones idénticas), solo archivos versionados, sin él mismo ni las exclusiones declaradas, sin rutas privadas, sin rutas absolutas personales |
| F3-2 | `verificar_general.py --publico` en clon limpio (sin dependencias privadas): 0 FALLO, 0 ERROR_ENTORNO |
| F3-3 | Los 9 verificadores históricos comprobables dan OK y los 6 con dependencia privada dan exactamente NO_COMPROBADO_PÚBLICO (lista cerrada en `Dependencias_privadas.json`) |
| F3-4 | Dos ejecuciones: resultados normalizados (sin tiempos) idénticos |
| F3-5 | Prueba negativa N1: archivo privado sintético (`Confidencial/…`) añadido al manifiesto y versionado ⇒ FALLO |
| F3-6 | Prueba negativa N2: alteración de un archivo público ⇒ FALLO |
| F3-7 | Prueba negativa N3: ausencia de una dependencia pública obligatoria ⇒ FALLO del manifiesto y FALLO (no NO_COMPROBADO_PÚBLICO) del verificador que la usa |
| F3-8 | Modo interno existente sin cambios de comportamiento (`verificar_general.py` sin argumentos: mismas comprobaciones, mismo resultado que antes en este equipo) |
| F3-9 | Manifiestos y documentos sellados intactos (`INV-01.01.10.05` sin cambios desde `114e9e0`); única regeneración permitida: `Manifiesto_general.sha256` porque `verificar_general.py` cambia, declarada |
| F3-10 | Un clon limpio tras ejecutar los verificadores sigue sin cambios (`git status` vacío) |
| F3-11 | Documentado: definiciones, dependencias privadas sin detalle innecesario, qué puede reproducir un tercero y qué solo comprobar por integridad o evidencia documental, formato/procedimiento/gestión de claves del manifiesto interno (sin generarlo) |
## Pruebas (script `pruebas_F3.py`, ejecutado sobre un clon temporal del commit candidato)
T1 clon limpio · T2 verificación pública completa sin dependencias privadas · T3 doble ejecución normalizada · T4 N1 · T5 N2 · T6 N3 · T7 estado de los 6 · T8 modo interno · T9 propiedades del manifiesto y sellados · T10 clon sin cambios tras ejecutar.
