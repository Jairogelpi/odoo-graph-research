# Informe · INV-01.01.09.01 · Naturaleza, cobertura y adquisición automática del conocimiento de Odoo

13 de diciembre de 2026. **Estudio documental:** sin nuevas extracciones ni experimentos; no se modificó Odoo. Documentos: [Addendum fase 08](Addendum_cierre_fase08.md) · [Artefactos del laboratorio](Artefactos_laboratorio.md) · [Inventario de mecanismos](Inventario_mecanismos.md) · [Componentes reutilizables](Componentes_reutilizables.md) · [Matriz de observabilidad](Matriz_observabilidad.md) · [Cobertura por modalidad](Matriz_cobertura_instalacion.md) · [Contrato de observación](Contrato_observacion.md) · [Cobertura y evolución](Cobertura_evolucion.md) · [Arquitectura](Arquitectura_adquisicion.md) · [Protocolo de validación](Protocolo_validacion.md) · [Propuesta de cierre](Propuesta_cierre_fase09.md) · [Preguntas](Preguntas.md) · [Requisitos](Requisitos_candidatos.md).

## 1. Respuesta breve
Un sistema externo puede adquirir automáticamente el **conocimiento estructural** de una instalación local con tres observadores ya construidos y reproducibles (registro, metadatos, catálogo PostgreSQL). Lo **dinámico** (efectos, transacciones), lo **declarativo en XML**, el **código** analizado automáticamente y lo **dependiente del usuario** no están cubiertos por mecanismos reutilizables. La evidencia es de **una** modalidad y una instalación.

## 2. Resultados
1. **Cierre 08:** se aceptaron las precisiones sin repetir extracciones. Los artefactos de laboratorio son 4 módulos, 10 modelos, 63 campos, 24 FK y 11 tablas; sin ellos: 172 módulos, 680 modelos, 9 592 campos y 2 865 FK (heurística por prefijo y módulo; resultados de 08.02 intactos).
2. **Mecanismos:** 12 identificados; 3 estructurales reutilizables (R), 3 del laboratorio (L), análisis estático y observadores dinámicos con rediseño (D); 3 brechas (XML, interfaces externas, permisos).
3. **Observabilidad:** de 35 propiedades, 25 se obtienen por observación directa (13) o combinada (12) con los tres observadores estructurales; 4 se deducen del código (OB09, OB19, OB30, OB32; el análisis automatizado y el de XML no existen aún); 4 exigen ejecutar operaciones o experimentos (OB15, OB27–OB29); 2 no son determinables o dependen del contexto (OB31 permisos, OB35 datos, excluidos por diseño). Recuento comprobado por el [verificador](verificar.py).
4. **Modalidades:** solo la local con código y PostgreSQL tiene evidencia; el resto son hipótesis con condiciones de verificación.
5. **Contrato:** 14 campos y 4 etapas; «ausencia ≠ inexistencia» como estados explícitos.
6. **Arquitectura:** seis responsabilidades; v0.1 = núcleo estructural y de solo lectura con reconciliación y evidencia; lo dinámico, XML y la detección de revisiones son posteriores.
7. **Validación:** desarrollo (07.01+08.02, no ciego) y reservado (no accedido, aún sin designar); criterios provisionales por dimensión.

## 3. Límites y riesgos
- Las fases 01–06.07 se citan a partir de informes aceptados; **no se re-inspeccionaron** aquí sus códigos ni las capturas; la matriz usa clasificaciones por carpeta, no por identificador de conocimiento.
- Las capacidades de Odoo.sh/Online son **conocimiento general no verificado**.
- El extractor del registro ejecuta código de Odoo (superficie de ejecución y rol con escritura en la copia).
- La clasificación de observabilidad es una propuesta; puede cambiar al formalizar (fase 10).
- No se investigaron Q-S15 ni Q44; siguen pendientes la copia cifrada de recuperación y la comprobación de aislamiento.
