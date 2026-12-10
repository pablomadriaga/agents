# 1. Identificá qué se repite

[Identidad, deduplicación y revisión en observatorios](../../../../investigacion-observatorios/identidad-deduplicacion-y-revision.md)


| Unidad | Qué identifica | Evidencia y tratamiento |
| --- | --- | --- |
| Localizador | Una URL o ruta observada en un contexto de acceso | Guardá la forma original, la clave de comparación, la regla usada y el destino tras redirecciones. Una URL puede servir representaciones distintas según el momento, los filtros o la negociación de contenido. |
| Captura | Un intento de observación concreto | Es un evento con `capture_id`, fuente, instante, parámetros relevantes, resultado y referencia a la captura antecedente si corresponde. Dos capturas pueden compartir un cuerpo. |
| Bytes | La secuencia exacta de un objeto almacenado | Usá `(algoritmo, digest, longitud)` y registrá qué bytes se midieron. Conservá los vínculos de todas las capturas al objeto. |
| Contenido extraído | Una representación reproducible para comparar | Guardá el ID del objeto de entrada, el lector, el perfil, su versión, el alcance y la huella del resultado. Una extracción parcial o vacía requiere un estado explícito. |
| Documento | Una obra, publicación o producto editorial que se sigue a lo largo del tiempo | Identificador editorial en su espacio de nombres o vínculo respaldado por el emisor. Tratá copias, reproducciones y variantes como relaciones explícitas. |
| Revisión y manifestación | Un estado editorial del documento y cada representación concreta de ese estado | Registrá `revision_id`, `document_id`, relación con el antecedente, atribución y manifestaciones capturadas. Dos formatos pueden compartir revisión. Una reextracción genera una nueva representación derivada con su propia procedencia. |
| Registro de fuente | Una observación o fila con su grano y ámbito originales | Clave de origen con espacio de nombres, revisión de entrada y localización en la evidencia. Documentá la estabilidad de esa clave y el contrato del productor para reutilización, altas y bajas. |
| Afirmación sobre un hecho | Una fuente sostiene un valor para un sujeto, una medida y un alcance | Identificá medida, definición, unidad, período, cobertura, etapa y denominador si aplica. Preservá afirmaciones de distintas fuentes, revisiones y dependencias entre ellas. |
| Entidad | Un referente del dominio al que pueden apuntar varios registros | ID interno estable, miembros con vigencia, vínculos de evidencia y decisiones revisables. El grano del dominio define la identidad y las cardinalidades admisibles. |

Guardá relaciones con tipo y dirección. Una declaración de equivalencia, un vínculo de revisión, una cita y una copia tienen consecuencias distintas para navegar, contar y corroborar. DataCite distingue relaciones entre versiones sucesivas y entre una versión y el recurso que agrupa versiones. PROV-O aporta vocabulario para revisión, derivación, cita y fuente primaria. [DataCite, versionado](https://support.datacite.org/docs/versioning) · [W3C PROV-O](https://www.w3.org/TR/prov-o/)

El grano de una publicación debe quedar en su contrato. Un conteo de capturas, un conteo de revisiones y un conteo de entidades responden preguntas diferentes. Para una serie de hechos, incluí la definición de la variable, cobertura, período, unidad, método y revisión que produjo cada valor. Hacé visibles los registros pendientes y su efecto posible sobre el agregado.

---

[Mapa](../../../../MAPA.md) · doc.29c8cf03cb1e00
