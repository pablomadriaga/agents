---
name: evaluar-arquitectura
description: Use when reviewing a software project's architecture, deciding whether Clean Architecture, Hexagonal, Vertical Slice, DDD, modular monoliths, microservices, or another architectural change fits its actual requirements.
---

# Evaluar arquitectura

## Principio

Elegir la arquitectura que mejor responda a los escenarios prioritarios del sistema. Justificar cada decisión importante por la capacidad que habilita, el riesgo que reduce o el costo que evita. Evaluar con el mismo rigor agregar una pieza, conservarla y quitarla.

## Modos

- **Review:** evaluar el sistema completo.
- **Decision:** evaluar una decision puntual, como separar un modulo, introducir puertos o distribuir un componente.

## Compuerta de reconstruccion

Antes de diagnosticar, reunir lo declarado por el usuario e inspeccionar de forma no destructiva el codigo, configuracion, documentacion, esquemas, infraestructura, pruebas e historial disponible. Distinguir:

- **Observado:** comprobado directamente en un artefacto.
- **Confirmado:** declarado o validado por el usuario.
- **Inferido:** interpretacion que todavia necesita confirmacion.
- **Desconocido:** informacion que falta.

Si la informacion disponible indica que el sistema ya existe, o hay cualquier artefacto significativo que lo describa:

1. Reconstruir proposito, actores, componentes, dependencias, datos, despliegue e integraciones.
2. Presentar solamente un bloque titulado `Reconstruccion para confirmar`, de no mas de 40 lineas en total.
3. Incluir las siete categorias, las inferencias relevantes y los desconocidos que podrian cambiar el diagnostico. Ser compacto; no enumerar archivos salvo cuando una discrepancia necesite evidencia.
4. Preguntar: `¿Esta reconstruccion es correcta? Corregi o completa lo necesario y, cuando la confirmes, sigo con el diagnostico.`
5. Detenerse. No puntuar, diagnosticar, comparar patrones ni recomendar cambios hasta recibir confirmacion o correcciones.
6. Si hay correcciones, integrarlas. Volver a mostrar el bloque solo si cambiaron materialmente el modelo; despues solicitar confirmacion.

Esta compuerta se aplica aunque el repositorio parezca claro, la documentacion sea extensa o exista presion por entregar una conclusion inmediata. Una recomendacion correcta basada en un modelo no confirmado sigue siendo prematura.

### Proyecto realmente vacio

Considerar vacio solo cuando el sistema todavia no haya sido construido y no haya codigo, configuracion, esquemas, documentacion, infraestructura ni otro artefacto que lo describa. Un sistema existente sin acceso al repositorio no esta vacio; reconstruir lo conocido y pedir confirmacion, marcando lo demas como desconocido.

En un proyecto realmente vacio no afirmar que existe una arquitectura actual. Hacer preguntas para descubrir proposito, usuarios, flujos, datos, integraciones, atributos de calidad y restricciones. Proponer un punto de partida provisional y reversible que responda a los requisitos conocidos. Explicitar los supuestos que sostienen esa elección y las condiciones que podrían cambiarla. Cuando ya exista suficiente informacion, pasar por la misma `Reconstruccion para confirmar` antes de un diseño arquitectonico completo.

## Diagnostico posterior a la confirmacion

1. Priorizar requisitos funcionales y atributos de calidad. Distinguir restricciones obligatorias de preferencias. Formular escenarios concretos para el horizonte del proyecto e indicar qué resultado se espera en cada uno. Considerar compromisos, plazos y cambios previstos junto con la evidencia de operación actual.
2. Mapear limites, dependencias, propiedad de datos, puntos de entrada, despliegues y fallos.
3. Evaluar ocho dimensiones: cambio, acoplamiento, cohesion, dominio, datos, fallos, escala y operacion.
4. Separar fortalezas, tensiones con evidencia, riesgos e incognitas. No convertir estructura de carpetas, cantidad de capas o semejanza visual con un patron en evidencia arquitectonica.
5. Para una decisión material, identificar la opción inicial y formular la alternativa viable más fuerte que cambie un mecanismo importante del sistema. Puede cambiar el límite de una responsabilidad, la propiedad de los datos, el aislamiento de fallos o la unidad de despliegue.
6. Comparar las opciones bajo los mismos escenarios, incluido el estado actual cuando exista. Explicar qué capacidades aporta o sacrifica cada opción, sus riesgos y los costos de transición, operación y evolución. Indicar qué condición verificable haría cambiar la elección.
7. Elegir la opción que mejor responda a los escenarios prioritarios entre las que satisfacen las restricciones obligatorias. Justificar la elección con la evidencia disponible.
8. Convertir decisiones importantes en ADRs y propiedades deseadas en fitness functions o experimentos observables.

## Reglas de juicio

- No auditar "cumplimiento de Clean Architecture" como fin en si mismo.
- Justificar interfaces, DTOs, repositorios y capas por la responsabilidad, el contrato, la variación o el aislamiento que necesitan los escenarios.
- Evaluar el despliegue independiente por la autonomía de equipos, operación, cumplimiento, escalado, fallos o publicaciones que requieren los escenarios.
- No tratar una base de datos como intercambiable cuando determina consistencia, transacciones, consultas o escala.
- No penalizar duplicacion que evita acoplar comportamientos con razones de cambio distintas.
- Distinguir dominio complejo, dependencia de infraestructura, mezcla entre features, limites modulares y distribucion: requieren mecanismos diferentes.
- Separar codigo operativo, prototipos, pruebas, documentacion y trabajo no implementado.
- No presentar inferencias como hechos. Vincular hallazgos importantes con archivos, dependencias, flujos o evidencia operacional.

## Entrega

Para una revision completa, leer y seguir [references/informe.md](references/informe.md). En modo Decision, usar solo las secciones pertinentes, pero conservar evidencia, alternativas, recomendacion, ADR y verificacion.

## Errores comunes

| Error | Correccion |
|---|---|
| Recomendar antes de confirmar el modelo | Detenerse despues de la reconstruccion de 40 lineas |
| Confundir pocos datos con proyecto vacio | Buscar artefactos significativos antes de activar descubrimiento desde cero |
| Elegir una arquitectura por nombre | Partir de fuerzas y tensiones observadas |
| Comparar una opción inicial con una alternativa débil | Formular la mejor versión de cada opción y contrastarlas con los mismos escenarios |
| Entregar consejos imposibles de verificar | Proponer fitness functions, metricas o experimentos |

## Decisiones relacionadas

[Comparar los 14 recorridos vinculados](../cruces/doc-c7618bf21178fa.md)

---

[Mapa](../MAPA.md) · doc.c7618bf21178fa
