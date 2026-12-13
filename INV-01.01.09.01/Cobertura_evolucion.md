# Cobertura y evolución (09.01)
Reutiliza identidad y persistencia ya estudiadas (identidad local, OID efímero, huella de contenido). Sin experimentos nuevos: es el diseño de **cómo detectar**; solo hay una revisión observada.
|Cambio a detectar|Señal observable|Fuente|Comparación|Límite|
|---|---|---|---|---|
|Instalación/eliminación de módulos|inventario de módulos y su digest (ya implementado)|M-08|digest entre revisiones|un módulo desinstalado puede dejar tablas y metadatos|
|Cambios de campos|conjunto de campos efectivos (huella por modelo) y atributos|M-02|diferencia de huellas por sujeto|renombres no distinguibles de alta+baja (fase 10)|
|Cambios de relaciones|conjunto de relaciones (comodelo, ondelete, tabla M2M)|M-02, M-04|ídem|—|
|Cambios de restricciones físicas|conjunto de FK/UNIQUE/CHECK/índices con su huella de definición|M-04|ídem; estado (validada/diferible) separado de identidad|se ignoran OID|
|Cambios de configuración|`ir_model_fields` de campos manuales, módulos|M-03|—|la configuración de negocio queda fuera|
|Observaciones obsoletas|metadatos sin objeto físico (ya observado: 2 filas) o capturas con revisión anterior|M-03 vs M-04|reconciliación F9|el origen del desfase no se determina|
|Diferencias entre revisiones|diff de observaciones normalizadas por sujeto y propiedad|todas|clases: añadido, eliminado, modificado, sin cambio, no comparable|exige dos revisiones del mismo alcance|
**Cobertura:** para cada revisión, el informe de cobertura lista propiedades **obtenidas**, **no observables** y **no observadas** (según la matriz de observabilidad); la cobertura se expresa por propiedad y modalidad, no como un porcentaje único.
**Límite actual:** solo hay una revisión; la detección de cambios es una propuesta sin validar.
