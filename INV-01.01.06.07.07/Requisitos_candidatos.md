# Requisitos candidatos (06.07.07) — no vinculantes

|ID|Requisito candidato|Evidencia|
|---|---|---|
|REQ-REL-27|Representar seis niveles al observar a un agente: intención, operación ORM, efecto lógico (Python), efecto físico (PostgreSQL), efecto derivado (recálculos) y resultado confirmado.|E1, E2, P3, G2|
|REQ-REL-28|La clave primaria y la orientación de una tabla Many2many pertenecen a la tabla y a su campo creador, no a cada campo; registrarlo.|H01d|
|REQ-REL-29|Marcar como no garantizada cualquier operación compuesta que dependa del orden efectivo (One2many: diferido frente a inmediato) y verificar el estado posterior.|H05|
|REQ-REL-30|Un compilador no debe capturar excepciones dentro de una transacción que luego confirma; verificar el estado final tras cada operación.|G2|
|REQ-REL-31|Distinguir visibilidad transaccional (misma conexión, otra conexión, confirmado) en el modelo de evidencia.|H19|
