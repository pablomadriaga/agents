# Reconstruir el sistema con evidencia

Usá esta ficha ante una revisión completa o una decisión donde exista un sistema, incluso cuando tengas acceso parcial. Buscá un recorrido representativo desde un actor y su punto de entrada hasta una respuesta o efecto persistente. Si hay una operación asíncrona, seguí también cómo termina o se recupera. Inspeccioná sin modificar los artefactos disponibles.

| Categoría | Qué reconstruir | Dónde contrastarlo |
| --- | --- | --- |
| Propósito | Capacidad que ofrece y efecto esperado | Pedido del usuario, producto, documentación y pruebas de aceptación |
| Actores | Quién inicia, consume, administra y opera cada recorrido | Casos de uso, participantes externos y configuración de acceso |
| Componentes | Entradas y unidades que realizan trabajo | Entrypoints, manifiestos de build y llamadas durante ejecución |
| Dependencias | Quién conoce o llama a quién y en qué dirección | Imports, configuración, contratos y trazas |
| Datos | Quién escribe, lee y conserva el estado | Esquemas, migraciones, consultas y flujos de persistencia |
| Despliegue | Qué se publica, reinicia y escala como unidad | Pipelines, manifiestos, procesos e infraestructura activa |
| Integraciones | Qué sistemas externos participan y bajo qué contrato | Clientes, API, eventos, tareas programadas y registros de operación |

Marcá cada afirmación material como **observada** si se comprobó en un artefacto, **confirmada** si la declaró o validó el usuario, **inferida** si la dedujiste y falta validación, o **desconocida** si no hay evidencia. Cuando dos fuentes difieran, registrá la discrepancia con ubicación y fecha de ambas. Identificá si cada pieza corresponde a operación, pruebas, prototipo, documentación o una intención futura. Una carpeta ayuda a localizar el código. La prueba del límite está en el flujo, la dependencia o el contrato.

La entrega previa al diagnóstico es el único bloque `Reconstruccion para confirmar`, hasta 40 líneas incluyendo título y pregunta. Usá una línea por categoría como base y agregá solo discrepancias e incógnitas que puedan cambiar una decisión. Pedí confirmación. Una corrección que cambie alcance, dependencias, datos o despliegue obliga a ajustar el modelo y confirmarlo antes de diagnosticar. Si el usuario describe una arquitectura existente sin acceso a sus archivos, reconstruí lo confirmado y señalá los desconocidos.

Si el proyecto aún no existe y carece de artefactos significativos, averiguá quién usa el producto, qué flujo tiene que completar, qué datos persisten, qué sistemas intervienen y qué restricciones son reales. El punto de partida provisional debe exponer una decisión reversible, su supuesto y el hecho que la haría cambiar. Confirmá ese modelo cuando el sistema a diseñar ya esté suficientemente caracterizado.

## Fuentes y rutas relacionadas

[procedimiento-previo.md](../../../../vigente/procedimiento-previo.md) · Complementa [arq.diagnostico.escenarios](../../decision/calidad/priorizar-criterio.md)

## Decisiones relacionadas

- [Qué se sabe cuando solo se ve una parte del sistema](confirmar.md)
- [Seguir una operación de extremo a extremo](recorrido.md)

---

[Mapa](../../../../MAPA.md) · arq.reconstruccion.evidencia
