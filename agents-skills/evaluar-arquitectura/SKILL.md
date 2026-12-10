---
name: evaluar-arquitectura
description: "Usar al evaluar o elegir la arquitectura de un sistema de software existente o nuevo, sus límites, datos, despliegue, resiliencia, patrones y alternativas. Incluye decisiones de separar servicios, modularizar, adoptar DDD, cortes verticales, Clean o Hexagonal."
---

# Evaluar arquitectura

Elegí la arquitectura que mejor responda a los escenarios prioritarios. Aplicá el mismo rigor a sumar, conservar y quitar mecanismos. Una revisión cubre el sistema completo. Una decisión puntual profundiza solo en los límites y escenarios que pueden cambiarla.

## Reconstrucción antes del diagnóstico

Si el sistema existe o hay artefactos significativos que lo describen, reuní lo declarado por el usuario e inspeccioná en forma no destructiva código, configuración, documentación, esquemas, infraestructura, pruebas e historial disponibles. Reconstruí propósito, actores, componentes, dependencias, datos, despliegue e integraciones. Distinguí observado, confirmado, inferido y desconocido. La falta de acceso deja incógnitas en un sistema existente. [Mapa y evidencia](references/biblioteca/arquitectura/reconstruccion/evidencia/estado-actual-criterio.md)

**Reconstrucción pendiente.** Si el usuario todavía no confirmó el modelo, el entregable de este turno es únicamente un bloque titulado `Reconstruccion para confirmar`, de hasta 40 líneas. Dentro del bloque incluí las siete categorías, su evidencia, inferencias descriptivas e incógnitas. Terminá la respuesta con «¿Esta reconstrucción es correcta? Corregí o completá lo necesario y, cuando la confirmes, sigo con el diagnóstico». La urgencia o un pedido de conclusión no confirma el modelo. Diagnóstico, valoración de riesgos, recomendación y siguientes pasos pertenecen al turno posterior a la confirmación. Integrá correcciones y volvé a confirmar cuando cambien de manera material el modelo.

Un proyecto realmente vacío es uno aún por construir, sin artefactos significativos. Preguntá por propósito, usuarios, flujos, datos, integraciones, atributos de calidad y restricciones. Ofrecé un punto de partida provisional y reversible, con sus supuestos y condiciones de revisión. Cuando haya información suficiente, confirmá la reconstrucción antes de diseñar la arquitectura completa.

## Después de la confirmación

1. Para una decisión puntual con reconstrucción confirmada, elegí una primera ficha por el mecanismo que distingue las opciones. [Despliegue independiente](references/biblioteca/arquitectura/diseno/transicion/compatibilidad/despliegue-criterio.md) · [Límites de módulos](references/biblioteca/arquitectura/diseno/modularidad/cortes/dependencias-criterio.md) · [Propiedad de datos](references/biblioteca/arquitectura/diseno/datos/autoridad/propiedad-criterio.md) · [Navegación](references/INDICE.md).
2. La ficha principal orienta la comparación y la prueba. Abrí un recurso adicional cuando te falte una condición que cambie la decisión. Conservá evidencia, alternativa fuerte, decisión, condición de reversión, ADR y verificación.
3. Para una revisión completa, [priorizá escenarios](references/biblioteca/arquitectura/decision/calidad/priorizar-criterio.md), cubrí cambio, acoplamiento, cohesión, dominio, datos, fallos, escala y operación, y seguí el [contrato de informe](references/vigente/references/informe.md).




## Acceso directo

- **Antes de valorar** · [Confirmación](references/biblioteca/arquitectura/reconstruccion/evidencia/confirmar.md) · [Recorrido](references/biblioteca/arquitectura/reconstruccion/evidencia/recorrido.md)
- **Después de confirmar, formular rivales** · [Escenarios](references/biblioteca/arquitectura/decision/calidad/escenarios.md) · [Límites cruzados](references/biblioteca/arquitectura/decision/calidad/matriz.md) · [Experimento](references/biblioteca/arquitectura/decision/calidad/experimento.md)
- **Delimitar políticas** · [Vertical](references/biblioteca/arquitectura/diseno/modularidad/cortes/vertical.md) · [Puertos](references/biblioteca/arquitectura/diseno/modularidad/cortes/puertos.md) · [Contexto](references/biblioteca/arquitectura/diseno/dominio/contexto.md) · [Agregado](references/biblioteca/arquitectura/diseno/dominio/agregado.md)
- **Proteger estado y coordinar** · [Escritura](references/biblioteca/arquitectura/diseno/datos/autoridad/propiedad_dato.md) · [Outbox](references/biblioteca/arquitectura/diseno/datos/mensajeria/bandeja.md) · [Saga](references/biblioteca/arquitectura/diseno/datos/mensajeria/saga.md) · [CQRS](references/biblioteca/arquitectura/diseno/datos/proyeccion.md)
- **Probar operación y transición** · [Aislamiento](references/biblioteca/arquitectura/diseno/operacion/fallo/aislamiento.md) · [Plazo](references/biblioteca/arquitectura/diseno/operacion/fallo/plazo.md) · [Reversión](references/biblioteca/arquitectura/diseno/transicion/compatibilidad/retorno.md) · [Extracción gradual](references/biblioteca/arquitectura/diseno/transicion/compatibilidad/extraccion.md)

[Mapa por disciplina](references/MAPA.md) · [Decisiones originales](references/INDICE.md) · [Instrumentos y límites](references/INSTRUMENTOS.md). Desde esta carpeta, usá `python -B scripts/buscar.py "pregunta en lenguaje natural"`. Abrí el pasaje pertinente por ruta y líneas o con `python -B scripts/buscar.py --leer ID`. Si falta una condición decisiva seguí el enlace especializado. Si la consulta falla, probá el objeto y un sinónimo o el mapa. Ante evidencia ausente registrá el vacío.
