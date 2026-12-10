# Pruebas de extremo a extremo

[Interoperabilidad técnica y semántica](../../../../vigente/references/interoperabilidad.md)


| Prueba | Resultado esperado |
| --- | --- |
| WFS y otra distribución ofrecen el mismo objeto oficialmente identificado | Reconciliación por evidencia entre IDs y vigencia. Si solo hay igualdad de nombre o cercanía, se mantienen dos registros candidatos. |
| Dos fuentes devuelven altura en metros y centímetros con referencia documentada y mismo estadístico e intervalo | Conversión reproducible con unidad original, unidad destino y procedencia. |
| Dos mediciones usan el mismo nombre de campo y unidades, con cero de escala diferente o desconocido | El dato se conserva. La comparación absoluta se retiene hasta resolver la referencia. |
| Un WMS dibuja un área compartida por dos capas | La inspección visual se registra como tal. Una afirmación de área requiere un insumo apto para cálculo y parámetros reproducibles. |
| Un OWL, SHACL o GeoSPARQL devuelve un resultado distinto al esperado | Revisá si los datos, el perfil, la inferencia, el nombre del grafo o la operación del motor explican la discrepancia antes de publicar. |

Considerá acreditada la interoperabilidad **para la pregunta probada** cuando la lectura cumple el contrato técnico y los casos adversos demuestran que el mapeo conserva el significado exigido. Anotá alcance y revisión. Si cambia la fuente, el mapeo o el motor, repetí las pruebas afectadas.

---

[Mapa](../../../../MAPA.md) · doc.9e158d3565488c
