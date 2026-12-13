# INV-00.03 · Verificación documental con REA

[Auditoría](INV-00.03/Informe.md) · [Paquete de evidencias de la sesión](REA_INV-00.03.json) · [Mapa](RESEARCH_MAP.md)

**Resultado del 12 de diciembre de 2026.** REA inspeccionó por separado las quince carpetas de investigación y la carpeta de auditoría con inspect_artifact. Las 68 rutas y huellas SHA-256 de la serie coinciden con [Serie_SHA256.txt](INV-00.03/Serie_SHA256.txt). Las cuatro piezas de la auditoría reciben aquí una referencia de integridad. Ninguno de los dieciséis inventarios registró contradicciones de integridad.

Como comprobación complementaria mediante Get-FileHash, los 74 documentos de [Fuentes_SHA256.txt](INV-00.03/Fuentes_SHA256.txt) coinciden con sus entradas. Los cinco maestros tienen las huellas de referencia indicadas al final. No se inspeccionó el árbol completo de rebind ni se ejecutó Odoo. La coincidencia con el corte documental permite detectar cambios de archivos, sin demostrar la corrección científica de las conclusiones ni reproducir los experimentos.

## Evidencias de directorio

La columna de identidad usa rea-directory-tree v1. El paquete conserva la sesión completa de REA. Esta revisión se basa exclusivamente en los identificadores siguientes. Los dos archivos de verificación se guardan fuera de los directorios inspeccionados.

|Carpeta|Archivos|Evidence ID|SHA-256 del árbol|
|---|---:|---|---|
|[INV-01.01.01](INV-01.01.01/Informe.md)|1|`ev_a5984eebc15f5f1e3d5c4ba382e4444238fc338901751caca07690056dd7dced`|`55cdd403f89d51a2987b3575842a9e0533e94096ea6fd435854fd65ffab32642`|
|[INV-01.01.02](INV-01.01.02/Informe.md)|1|`ev_fb82c065e08208fe7066886d78fc7ae9e006e646e8ec236feac43c1927db1433`|`43ec47c31e7684b9dd5ff75a5b9550a2431ddf7c05480ba7405575b464a3aca9`|
|[INV-01.01.03](INV-01.01.03/Informe.md)|1|`ev_5339c18db13665f01ffc644940a03d29db8c0049a51fd6cf14a9972be9640779`|`5d4d728342edfa157554612c4681a6d16fc3ddc68e6baaffe3bd34bdacc684c3`|
|[INV-01.01.04](INV-01.01.04/Informe.md)|1|`ev_7ab2e3336f1cc627bec55ceb789e7dd5dc6038f638a96595e45c3e47a8c3ccbd`|`296e8584fd9d4e02dac9c725428a99dc9d0fc1d527fd0258c63ed75af7201653`|
|[INV-01.01.05](INV-01.01.05/Informe.md)|3|`ev_cbe13e050b7252f77aa87b281a7dd697de4d5cef8acc3a8d65c6ffc22a7ff188`|`d8bc9deb15d67486a11d5000e93fc1513eb81ed586975658f23dc27a2ca15e63`|
|[INV-01.01.05.01](INV-01.01.05.01/Informe.md)|6|`ev_684d241a85f65d0e8b7d5d9f51ad06fd690ac2d7d55c112b7330afb21d8af91e`|`adee979aa6ce86f1315d5ba03c27a1e6aa06a78bb0e02a7a55eaf6704da6e9e9`|
|[INV-01.01.06.01](INV-01.01.06.01/Informe.md)|4|`ev_dd244f6b476734c782dc468190138b3d134b48a32e8770610342713204a73655`|`e47727289912596a152a9d0ea66703aa81d0656729c084a816c94a80ffa3ae32`|
|[INV-01.01.06.02](INV-01.01.06.02/Informe.md)|3|`ev_8886c46166182dcd45bdf37ca847ab06e64a6ec5c3e722a1a247ebbfb84cf0bd`|`2a6bee3065237f103e6d6d3b13487a8e36b3e2a2d1ba43feeb6bc6b38d9aea21`|
|[INV-01.01.06.03](INV-01.01.06.03/Informe.md)|4|`ev_b60812df0b517f3c69e37fb2ddd8bb1616f55c39156e678cb65cce92787072e0`|`b4556de25c885c347d03748b52ee2420c3f6a6cdcc89a39c8cd563279bec99db`|
|[INV-01.01.06.04](INV-01.01.06.04/Informe.md)|5|`ev_48f2f41e51042ea32a4c6f92edb2b4a7c595c09a8942661cde253f09f883e2a4`|`b1ed05fcd13db79ca8c019036eb2e01ecf38ac930c1b62371bbeb4da393d72b0`|
|[INV-01.01.06.04.01](INV-01.01.06.04.01/Informe.md)|11|`ev_add9fe508e146efa2b5c084b61d6c2ea9b306a9862d750da5d364ffd1929b261`|`42006bb3e20a3fba50cecd275258ad7107122f44395ab39712a6710588c045ac`|
|[INV-01.01.06.05.01](INV-01.01.06.05.01/Informe.md)|5|`ev_5879d37e4d42aae25173ad3c19d78d54e7f6495aedd8849a9953cfeb628a405f`|`28a01823d01fa585c75deb39cb392d1a29b35df8de869dc4d474752cdeb40ed3`|
|[INV-01.01.06.05.02](INV-01.01.06.05.02/Informe.md)|6|`ev_3e6c9cc6634588f64b788792dc3948a3a8231cda2a4b15131d760417fd5f52dc`|`2cc8cbdf9979928c05b713bb2eab39d8fe73cd099394bdaacd19fec66eea6074`|
|[INV-01.01.06.05.03](INV-01.01.06.05.03/Informe.md)|7|`ev_0154afd5fc660f58a24bc6961548946387965e9adc0c79b49253c4d1e1bf8478`|`59c944de203c6c4275ed2176202d50aff2edf7406bd5cbfc6358db44ad7de6be`|
|[INV-01.01.06.05.03.01](INV-01.01.06.05.03.01/Informe.md)|10|`ev_4b1ae53c9f9850699edfb7259544e26a4b9902543096ded5d414b428c8b49f59`|`b9fe72c28ef2ebfe90af78dc96955ee576b7cd871d90cbcc3d40ad47c4b55239`|
|[INV-00.03](INV-00.03/Informe.md)|4|`ev_0804f28d4854009156e00fe06348715548461c5c1825ab200d9872eadd47cd87`|`bbfd699737e9b54f2ce09b2a4eecf495547d98a375cfe7de32fc8808a5d3d90e`|

## Huellas del paquete y los documentos maestros

```text
3B42F09F085D861628462C3ACF827822CBB6FC82C2D290C4BF10229FA1BC8EED  REA_INV-00.03.json
B82242B219F1288B3BB5CF35465B8656C440E5EAFA0F341C954435BE639555C4  COVERAGE_MATRIX.md
8B4077F641AD4D2296A66575F14F6336729EB3236046E1D9C0606D8F6C4A645A  KNOWLEDGE_REGISTER.md
67675A10AFC765D09DFFE8BF58D005BADDF88E48EB6746681C90914129184AE2  OPEN_QUESTIONS.md
866B97D7B006D5492B0C49F1CDA39A8891C205937B92E9C9991FF830CE797A90  PRODUCT.md
B7E48CA6E9770361CE2485DCAD744A4DBB7E21B39883D3299A60E4D1DEA81F53  RESEARCH_MAP.md
```
