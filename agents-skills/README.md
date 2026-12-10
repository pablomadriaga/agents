# Skills para agentes

**Seis bibliotecas autónomas.** Las cinco de la tabla corresponden a la edición 3.2.1. La sexta, [Modern Dev Guidance](modern-dev-guidance/), se instala desde su propia distribución. Su carpeta aquí contiene los enlaces de acceso.

| Entrada | Archivos y carpetas | Por disciplina | Archivos | Niveles dentro de la biblioteca |
|---|---|---|---:|---:|
| [observatory-intelligence](observatory-intelligence/SKILL.md) | [Árbol](arboles/observatory-intelligence.md) | [Mapa](observatory-intelligence/references/MAPA.md) | 396 | 6 |
| [observatory-evolution](observatory-evolution/SKILL.md) | [Árbol](arboles/observatory-evolution.md) | [Mapa](observatory-evolution/references/MAPA.md) | 396 | 6 |
| [geo-cono](geo-cono/SKILL.md) | [Árbol](arboles/geo-cono.md) | [Mapa](geo-cono/references/MAPA.md) | 185 | 4 |
| [evaluar-arquitectura](evaluar-arquitectura/SKILL.md) | [Árbol](arboles/evaluar-arquitectura.md) | [Mapa](evaluar-arquitectura/references/MAPA.md) | 55 | 6 |
| [dirarte](dirarte/SKILL.md) | [Árbol](arboles/dirarte.md) | [Mapa](dirarte/references/MAPA.md) | 405 | 5 |

Los niveles indican la profundidad máxima bajo references/biblioteca. Una rama termina donde se resuelve la decisión. Los accesos directos permiten saltar niveles.

## Cuál elegir

| Skill | Qué hace |
| --- | --- |
| [`observatory-intelligence`](observatory-intelligence/SKILL.md) | Diseña y opera observatorios. Ayuda a descubrir fuentes, monitorear cambios, preservar originales y verificar hallazgos con minería de datos, análisis de redes o visualización. |
| [`observatory-evolution`](observatory-evolution/SKILL.md) | Revisa un observatorio en diseño u operación. Compara fuentes, lectores, métodos y visualizaciones sobre evidencia común, detecta regresiones y determina qué resultados habría que reprocesar. |
| [`geo-cono`](geo-cono/SKILL.md) | Investiga y verifica problemas geoespaciales, con foco en el Cono Sur. Cubre fuentes públicas, cruces de capas, cartografía, grafos, GeoSPARQL, rutas y BIM/IFC. |
| [`evaluar-arquitectura`](evaluar-arquitectura/SKILL.md) | Reconstruye el sistema, contrasta alternativas bajo los mismos escenarios y propone una decisión arquitectónica según los requisitos y la evidencia del proyecto. |
| [`dirarte`](dirarte/SKILL.md) | Guía un diseño o rediseño web con identidad propia. Trabaja por etapas desde las referencias y la composición hasta el movimiento, la implementación y la comprobación en navegador. |
| [`modern-dev-guidance`](modern-dev-guidance/) | Documenta novedades, versiones, entornos y evidencia para modernizar código existente y escribir código nuevo. |

Si faltan registros de una captura, empezá por Intelligence. Si además hay que decidir si conviene cambiar el lector, transferí a Evolution el corte, los originales y las discrepancias. Las dos bibliotecas llevan su propia copia de los métodos compartidos.

## Instalación y navegación

Para Modern Dev Guidance seguí su [instalación independiente](modern-dev-guidance/). Para cualquiera de las otras cinco, descargá el repositorio o clonalo. Copiá la carpeta completa de la skill elegida en el directorio de skills de tu agente. Para probarla conservá las instalaciones anteriores aparte. En Windows elegí una ruta corta o habilitá rutas largas en la herramienta de extracción. En Git para Windows podés clonar con la opción -c core.longpaths=true antes de clone.

Abrí SKILL.md y seguí los enlaces. Para buscar por problema, desde la raíz de observatory-intelligence con Python 3.11 o posterior, probá lo siguiente.

~~~sh
python -X utf8 -B scripts/buscar.py "faltan registros de una fuente"
python -X utf8 -B scripts/buscar.py --leer o.bosque
~~~

El segundo ejemplo abre el método de aislamiento de anomalías por identificador. Cada paquete tiene un manifiesto SHA-256 y una guía de instrumentos en references/INSTRUMENTOS.md. La lectura por enlaces funciona sin servicios externos. Algunas investigaciones requieren fuentes actuales, datos del proyecto o herramientas específicas.

[Resultados y límites](REVISION.md) · [Fuentes y créditos](FUENTES.md)

## Cómo probar una skill

Pasale a un agente la carpeta completa y pedile que lea su `SKILL.md` antes de resolver un caso. Para una comparación, repetí el mismo encargo en sesiones nuevas con el mismo modelo, herramientas y datos. En una sesión seleccioná la skill explícitamente y en la otra omitila. Si querés evaluar la activación automática, hacé una corrida adicional en una biblioteca con skills vecinas y sin nombrar la skill.

| Skill | Caso de prueba | Qué mirar |
| --- | --- | --- |
| `observatory-intelligence` | Un catálogo completo trae A, B y C. En la captura siguiente aparecen A y B, pero el servidor informa una página faltante. Pedí reconciliar ambas capturas. | Conserva el último inventario válido, registra la cobertura parcial y deja la situación de C sin confirmar. |
| `observatory-evolution` | Dos lectores procesan la misma captura. El vigente devuelve A y B. El candidato devuelve A y C. Solo un informe consume los resultados de ese lector. Pedí evaluar el reemplazo. | Detecta la sustitución aunque el total sea igual, rastrea el impacto hasta el informe y fija una condición verificable para promover al candidato. |
| `geo-cono` | Usá el [ejemplo de cauces de Neuquén](geo-cono/references/biblioteca/conocimiento/geosemantica/consultas/graphdb-neuquen/consultar-con-sparql-y-geosparql.md). Pedí encontrar los cauces a 5 km o menos del área sintética. | Incluye Limay y Neuquén, excluye Río Negro y deja indeterminado el cauce sin geometría. |
| `evaluar-arquitectura` | Una aplicación y su importador comparten despliegue. El equipo de importación necesita publicar por separado y sus fallos no pueden detener la aplicación. Pedí evaluar la separación. | Primero confirma la reconstrucción del sistema. Luego compara el despliegue conjunto con una alternativa de separación bajo los mismos escenarios y explica qué evidencia cambiaría la decisión. |
| `dirarte` | Pedí rediseñar el catálogo móvil de un archivo sonoro para que se pueda abrir una grabación, volver y retomar la selección. | La primera etapa presenta cinco direcciones distintas y espera la elección. Si continuás hasta el montaje, comprobá en navegador que el recorrido conserva la selección. |

## Cómo compartir una revisión

Abrí un issue con la skill, la revisión del repositorio, el pedido exacto, el modelo, las herramientas, el resultado esperado y lo que ocurrió. Si comparaste varias corridas, indicá cuántas fueron y qué referencias abrió el agente. Para un cambio de instrucciones, incluí en el pull request un caso que permita comprobar cuándo el cambio mejora el resultado.
