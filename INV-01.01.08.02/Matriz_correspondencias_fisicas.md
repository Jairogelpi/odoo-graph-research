# Matriz de correspondencias lógico–físicas (08.02)

Recuento por comprobación y clase (primera extracción; la segunda es idéntica tras normalizar).

|Comprobación|Coincidencia|Diferencia esperada|No explicada|No comparable|No observado|
|---|---|---|---|---|---|
|F1|509|0|5|0|0|
|F10|291|0|0|0|0|
|F1_abstractos|155|0|3|0|0|
|F1_auto_false|0|0|0|18|0|
|F2|7188|0|0|10|0|
|F2_tamano_varchar|0|0|0|1|0|
|F3|1099|0|0|0|0|
|F4|2889|0|0|0|0|
|F5|2887|2|0|0|0|
|F6|354|1|3|0|0|
|F7|291|0|0|0|0|
|F8|762|0|0|0|0|
|F8_inesperados|0|0|2|0|0|
|F9_constraint|3173|0|2|0|0|
|F9_relation|307|0|0|0|0|
|X04_m2o_sin_fk|0|48|0|0|0|
|X06_jsonb|241|0|0|0|0|
|X10_nombre_largo|2|0|0|0|0|
|X11_fk_duplicada_misma_columna|0|0|0|0|0|
|X12_columna_sin_campo|0|0|0|7|0|
|X13_vistas|0|0|0|10|0|

## Objetos físicos clasificados (F11)

```json
{
 "columnas_eliminadas_tablas": 0,
 "esquemas": [
  "public"
 ],
 "extensiones": [
  [
   "pg_trgm",
   "1.6"
  ],
  [
   "plpgsql",
   "1.0"
  ],
  [
   "vector",
   "0.8.7"
  ]
 ],
 "otras_secuencias": [
  [
   "orm_signaling_assets_id_seq",
   "orm_signaling_assets.id"
  ],
  [
   "orm_signaling_default_id_seq",
   "orm_signaling_default.id"
  ],
  [
   "orm_signaling_groups_id_seq",
   "orm_signaling_groups.id"
  ],
  [
   "orm_signaling_registry_id_seq",
   "orm_signaling_registry.id"
  ],
  [
   "orm_signaling_routing_id_seq",
   "orm_signaling_routing.id"
  ],
  [
   "orm_signaling_stable_id_seq",
   "orm_signaling_stable.id"
  ],
  [
   "orm_signaling_templates_id_seq",
   "orm_signaling_templates.id"
  ]
 ],
 "otras_tablas": [
  "odoograph_causal_event",
  "odoograph_causal_loss",
  "odoograph_causal_marker",
  "odoograph_lab_event",
  "odoograph_lab_marker",
  "orm_signaling_assets",
  "orm_signaling_default",
  "orm_signaling_groups",
  "orm_signaling_registry",
  "orm_signaling_routing",
  "orm_signaling_stable",
  "orm_signaling_templates"
 ],
 "relaciones": {
  "otra": 12,
  "tabla_de_modelo": 513,
  "tabla_many2many": 301,
  "tabla_modelo_auto_false": 2,
  "vista_v": 10
 },
 "secuencias": {
  "id_de_modelo": 510,
  "ir_sequence": 28,
  "otra": 7
 }
}
```

## Contraste de las excepciones X01–X14

```json
{
 "X01_abstractos": 158,
 "X02_ternas_sin_tabla": [
  "ir_attachment_spreadsheet_mixin_rel"
 ],
 "X03_tablas_compartidas": {
  "ir_actions": [
   "ir.actions.act_window_close",
   "ir.actions.actions"
  ]
 },
 "X04_m2o_sin_fk": {
  "comodelo ir_actions": 8,
  "company_dependent": 40
 },
 "X05_fk_en_tablas_auto_false": 2,
 "X06_jsonb": {
  "coincidencia": 241
 },
 "X07_orientacion_pk": {
  "pk=(c1,c2)": 301,
  "pk=(c2,c1)": 53
 },
 "X08_declarados_ausentes": 0,
 "X09_indices_sin_comentario": 0,
 "X10_nombres_largos": {
  "coincidencia": 2
 },
 "X11_duplicadas": 0,
 "X11_fk_compuestas": 0,
 "X12_columnas_sin_campo": 7,
 "X13_vistas": {
  "no_comparable": 10
 },
 "X14_oid": {
  "indices": {
   "mismo_oid": 2124,
   "objetos": 2124,
   "oid_distinto": 0,
   "solo_en_uno": 0
  },
  "relaciones": {
   "mismo_oid": 838,
   "objetos": 838,
   "oid_distinto": 0,
   "solo_en_uno": 0
  },
  "restricciones": {
   "mismo_oid": 3926,
   "objetos": 3926,
   "oid_distinto": 0,
   "solo_en_uno": 0
  },
  "secuencias": {
   "mismo_oid": 545,
   "objetos": 545,
   "oid_distinto": 0,
   "solo_en_uno": 0
  }
 }
}
```
