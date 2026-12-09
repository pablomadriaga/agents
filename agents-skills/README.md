# Skills para agentes

Cinco skills para trabajar con observatorios de datos, análisis geoespacial, arquitectura de software y dirección de arte web. Cada carpeta tiene un `SKILL.md` como punto de entrada. Cuando hay guías o ejemplos, se incluyen junto a la skill.

| Skill | Qué hace |
| --- | --- |
| [`observatory-intelligence`](observatory-intelligence/SKILL.md) | Diseña y opera observatorios. Ayuda a descubrir fuentes, monitorear cambios, preservar originales y verificar hallazgos con minería de datos, análisis de redes o visualización. |
| [`observatory-evolution`](observatory-evolution/SKILL.md) | Revisa un observatorio en diseño u operación. Compara fuentes, lectores, métodos y visualizaciones sobre evidencia común, detecta regresiones y determina qué resultados habría que reprocesar. |
| [`geo-cono`](geo-cono/SKILL.md) | Investiga y verifica problemas geoespaciales, con foco en el Cono Sur. Cubre fuentes públicas, cruces de capas, cartografía, grafos, GeoSPARQL, rutas y BIM/IFC. |
| [`evaluar-arquitectura`](evaluar-arquitectura/SKILL.md) | Reconstruye el sistema, contrasta alternativas bajo los mismos escenarios y propone una decisión arquitectónica según los requisitos y la evidencia del proyecto. |
| [`dirarte`](dirarte/SKILL.md) | Guía un diseño o rediseño web con identidad propia. Trabaja por etapas desde las referencias y la composición hasta el movimiento, la implementación y la comprobación en navegador. |

## Cómo probar una skill

Pasale a un agente la carpeta completa y pedile que lea su `SKILL.md` antes de resolver un caso. Para una comparación, repetí el mismo encargo en sesiones nuevas con el mismo modelo, herramientas y datos. En una sesión seleccioná la skill explícitamente y en la otra omitila. Si querés evaluar la activación automática, hacé una corrida adicional en una biblioteca con skills vecinas y sin nombrar la skill.

| Skill | Caso de prueba | Qué mirar |
| --- | --- | --- |
| `observatory-intelligence` | Un catálogo completo trae A, B y C. En la captura siguiente aparecen A y B, pero el servidor informa una página faltante. Pedí reconciliar ambas capturas. | Conserva el último inventario válido, registra la cobertura parcial y deja la situación de C sin confirmar. |
| `observatory-evolution` | Dos lectores procesan la misma captura. El vigente devuelve A y B. El candidato devuelve A y C. Solo un informe consume los resultados de ese lector. Pedí evaluar el reemplazo. | Detecta la sustitución aunque el total sea igual, rastrea el impacto hasta el informe y fija una condición verificable para promover al candidato. |
| `geo-cono` | Usá el [ejemplo de cauces de Neuquén](geo-cono/references/graphdb-neuquen.md#consultar-con-sparql-y-geosparql). Pedí encontrar los cauces a 5 km o menos del área sintética. | Incluye Limay y Neuquén, excluye Río Negro y deja indeterminado el cauce sin geometría. |
| `evaluar-arquitectura` | Una aplicación y su importador comparten despliegue. El equipo de importación necesita publicar por separado y sus fallos no pueden detener la aplicación. Pedí evaluar la separación. | Primero confirma la reconstrucción del sistema. Luego compara el despliegue conjunto con una alternativa de separación bajo los mismos escenarios y explica qué evidencia cambiaría la decisión. |
| `dirarte` | Pedí rediseñar el catálogo móvil de un archivo sonoro para que se pueda abrir una grabación, volver y retomar la selección. | La primera etapa presenta cinco direcciones distintas y espera la elección. Si continuás hasta el montaje, comprobá en navegador que el recorrido conserva la selección. |

## Cómo compartir una revisión

Abrí un issue con la skill, la revisión del repositorio, el pedido exacto, el modelo, las herramientas, el resultado esperado y lo que ocurrió. Si comparaste varias corridas, indicá cuántas fueron y qué referencias abrió el agente. Para un cambio de instrucciones, incluí en el pull request un caso que permita comprobar cuándo el cambio mejora el resultado.
