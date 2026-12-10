# Tres tiempos y evidencia

[Modelado y evidencia](../../../../../vigente/references/modelado.md)


| Campo | Qué describe | Ejemplo |
| --- | --- | --- |
| Vigencia o tiempo del fenómeno | Cuándo aplica o ocurrió el hecho | Corte informado para una franja horaria |
| Publicación o revisión de la fuente | Cuándo se emitió el parte o la edición | Hora de emisión de Vialidad, edición de capa |
| Captura o registro | Cuándo llegó al sistema | Ejecución de ingesta y fecha de observación local |

Guardá precisión temporal y zona horaria cuando sean conocidas. Si la fuente dice «durante agosto», conservá la resolución mensual y su significado de intervalo. Elegí explícitamente extremos y solapamiento en consultas, por ejemplo `[inicio, fin)` como convención interna. Un extremo desconocido, un intervalo abierto y una vigencia afirmada hasta una fecha son estados distintos.

Para cada afirmación sensible conservá fuente y localizador —página, fila, ID, consulta o distribución—, revisión del recurso, actividad de transformación, versión del método y agente responsable cuando conste. Podés usar `prov:wasDerivedFrom`, `prov:wasGeneratedBy` y `prov:used` según sus roles. Cuando haya documentos contradictorios, conservá las aserciones rivales y documentá adjudicación y ámbito de aplicación. La revisión actual de un grafo no debe reescribir lo que se conocía antes. [PROV-O](https://www.w3.org/TR/prov-o/) · [OWL-Time](https://www.w3.org/TR/owl-time/).

---

[Mapa](../../../../../MAPA.md) · doc.74c9e4af789a9d
