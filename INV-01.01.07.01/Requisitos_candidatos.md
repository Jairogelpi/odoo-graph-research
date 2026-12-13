# Requisitos candidatos (07.01)
|ID|Requisito candidato|Evidencia|
|---|---|---|
|REQ-TOP-01|El extractor distingue campos delegados (`inherited`), campos de modelos abstractos sin tabla y tablas compartidas por varios modelos; sin esa distinción las comparaciones entre fuentes producen falsas discrepancias.|P3–P5, Posthoc|
|REQ-TOP-02|El grafo de impacto conserva el tipo de arista (cascade, restrict, set null, solo lógica, sin FK, pseudorrelacional); la alcanzabilidad bruta es casi total (511/514 modelos).|T1, cascada|
|REQ-TOP-03|La atribución por módulo se toma del registro (`_modules`), nunca de `ir_model_fields.modules`.|T3|
|REQ-TOP-04|Enumerar el cierre de cascada de un modelo con control de ciclos y de autorreferencias.|cascada|
|REQ-TOP-05|Informar cada cifra topológica con instalación, módulos y fuente; no generalizar.|Protocolo §7|
