# Skills para agentes

[English catalog](CATALOG.md) · [Portada en español](../README.es.md) · [Ejemplos guiados](https://pablomadriaga.github.io/agents/es/) · [Colaborar](../CONTRIBUTING.es.md) · [Licencia y atribuciones](../THIRD_PARTY_NOTICES.md)

**Nueve skills y 1.553 archivos distribuidos.** El nombre abre las instrucciones de la skill. El árbol permite inspeccionar todos sus archivos y el mapa lleva a los temas de consulta.

[Cuál elegir](#cuál-elegir) · [Instalación](#instalación-y-navegación) · [Casos de prueba](#cómo-probar-una-skill) · [Resultados](REVISION.md) · [Fuentes](FUENTES.md)

| Entrada | Edición | Árbol completo | Por tema | Archivos | Niveles temáticos | Profundidad total |
|---|---|---|---|---:|---:|---:|
| [observatory-intelligence](observatory-intelligence/SKILL.md) | 3.2.1 | [Árbol](arboles/observatory-intelligence.md) | [Mapa](observatory-intelligence/references/MAPA.md) | 396 | 6 | 8 |
| [observatory-evolution](observatory-evolution/SKILL.md) | 3.2.1 | [Árbol](arboles/observatory-evolution.md) | [Mapa](observatory-evolution/references/MAPA.md) | 396 | 6 | 8 |
| [geo-cono](geo-cono/SKILL.md) | 3.2.1 | [Árbol](arboles/geo-cono.md) | [Mapa](geo-cono/references/MAPA.md) | 185 | 4 | 6 |
| [evaluar-arquitectura](evaluar-arquitectura/SKILL.md) | 3.2.1 | [Árbol](arboles/evaluar-arquitectura.md) | [Mapa](evaluar-arquitectura/references/MAPA.md) | 55 | 6 | 8 |
| [dirarte](dirarte/SKILL.md) | 3.9.4 | [Árbol](arboles/dirarte.md) | [Mapa](dirarte/references/MAPA.md) | 429 | 5 | 7 |
| [modern-dev-guidance](https://github.com/pablomadriaga/modern-dev-guidance/blob/skill-v1.0.1/skill/modern-dev-guidance/SKILL.md) | 1.0.1 | [Árbol](arboles/modern-dev-guidance.md) | [Guías en línea](https://github.com/pablomadriaga/modern-dev-guidance/blob/main/catalog/TREE.md) | 11 | 1 | 2 |
| [apren-do](apren-do/SKILL.md) | 0.1.0 | [Árbol](arboles/apren-do.md) | [Mapa](apren-do/pedagogia/README.md) | 12 | 2 | 3 |
| [terri-mation](terri-mation/SKILL.md) | 0.1.0 | [Árbol](arboles/terri-mation.md) | [Mapa](terri-mation/SKILL.md#elegí-y-leé-la-rama-antes-de-responder) | 17 | 2 | 3 |
| [producto-ux](producto-ux/SKILL.md) | 0.1.0 | [Árbol](arboles/producto-ux.md) | [Mapa](producto-ux/references/INDICE.md) | 52 | 3 | 4 |

Los **niveles temáticos** cuentan las subcarpetas dentro de `references/biblioteca/`, `metodo/` en Modern Dev Guidance, `pedagogia/` en apren-do, `perspectivas/` en Terri-mation o `references/` en Producto UX. La **profundidad total** cuenta todas las carpetas desde la raíz de cada skill hasta su archivo más profundo.

Las ocho instalaciones de este repositorio suman 1.542 archivos, incluidas las copias necesarias para que funcionen por separado. El [paquete independiente de Modern Dev Guidance](modern-dev-guidance/README.md) aporta otros 11. Las guías en línea quedan fuera del recuento.

## Cuál elegir

| Skill | Qué hace |
| --- | --- |
| [`observatory-intelligence`](observatory-intelligence/SKILL.md) | Diseña y opera observatorios. Ayuda a descubrir fuentes, monitorear cambios, preservar originales y verificar hallazgos con minería de datos, análisis de redes o visualización. |
| [`observatory-evolution`](observatory-evolution/SKILL.md) | Revisa un observatorio en diseño u operación. Compara fuentes, lectores, métodos y visualizaciones sobre evidencia común, detecta regresiones y determina qué resultados habría que reprocesar. |
| [`geo-cono`](geo-cono/SKILL.md) | Investiga y verifica problemas geoespaciales, con foco en el Cono Sur. Cubre fuentes públicas, cruces de capas, cartografía, grafos, GeoSPARQL, rutas y BIM/IFC. |
| [`evaluar-arquitectura`](evaluar-arquitectura/SKILL.md) | Reconstruye el sistema, contrasta alternativas bajo los mismos escenarios y propone una decisión arquitectónica según los requisitos y la evidencia del proyecto. |
| [`dirarte`](dirarte/SKILL.md) | Dirige arte y movimiento en [ocho etapas ampliables a dieciséis](dirarte/references/biblioteca/arte/direccion/metodo/recorridos-de-diseno/mapa-de-las-etapas.md). Compone [movimientos por escena](dirarte/references/biblioteca/motion/escenas/ejemplos/INDICE.md) y [contrasta cada decisión antes de avanzar](dirarte/references/biblioteca/motion/escenas/ejemplos/escena/contraste.md). |
| [`modern-dev-guidance`](modern-dev-guidance/) | Contrasta requisitos de versión con las guías en línea y las fuentes oficiales. Compara alternativas con pruebas del proyecto. [Ejemplo guiado](https://pablomadriaga.github.io/agents/es/modern-dev-guidance.html) |
| [`apren-do`](apren-do/SKILL.md) | Acompaña a quien aprende mientras construye un proyecto. Ajusta la ayuda a lo que ya pudo hacer y enseña a comprobar las explicaciones del agente. [Ejemplo guiado](https://pablomadriaga.github.io/agents/es/apren-do.html) |
| [`terri-mation`](terri-mation/SKILL.md) | Parte de experiencias cotidianas para descubrir términos, contrastar interpretaciones y estudiar iniciativas de desarrollo comunitario. [Ejemplo guiado](https://pablomadriaga.github.io/agents/es/terri-mation.html) |
| [`producto-ux`](producto-ux/SKILL.md) | Ayuda a descubrir necesidades, elegir qué construir y comprobar qué entienden y disfrutan las personas. [Ejemplo guiado](https://pablomadriaga.github.io/agents/es/producto-ux.html) |

Si faltan registros de una captura, empezá por Intelligence. Si además hay que decidir si conviene cambiar el lector, transferí a Evolution el corte, los originales y las discrepancias. Las dos bibliotecas llevan su propia copia de los métodos compartidos.

## Instalación y navegación

Con Node.js y npm también podés instalar una de las ocho bibliotecas locales desde tu proyecto. Elegí el agente y el alcance cuando te lo pregunte. Cambiá el nombre para elegir otra.

~~~sh
npx skills@1.10.1 add pablomadriaga/agents --skill dirarte
~~~

Para la instalación manual seguí estos pasos.

1. **Conseguí la carpeta completa.** Para las ocho skills alojadas aquí, descargá este repositorio o clonalo y elegí una carpeta de `agents-skills/`. Para Modern Dev Guidance, descargá el [ZIP de la skill 1.0.1](https://github.com/pablomadriaga/modern-dev-guidance/releases/download/skill-v1.0.1/modern-dev-guidance.zip), cotejá la [huella SHA-256](modern-dev-guidance/README.md) y extraé la carpeta completa.
2. **Instalá la carpeta que contiene `SKILL.md`.** Para uso personal, copiá la carpeta a `~/.agents/skills/` en Codex o a `~/.claude/skills/` en Claude Code. En otros agentes elegí su directorio de skills. Guardá versiones anteriores fuera de los directorios activos. En Windows usá rutas cortas o cloná con `git -c core.longpaths=true clone https://github.com/pablomadriaga/agents.git`.
3. **Probá la activación en una sesión nueva.** Describí el problema o indicá la skill por nombre, por ejemplo `$modern-dev-guidance` en Codex o `/modern-dev-guidance` en Claude Code. Pedí que el agente identifique la referencia que usó.

Abrí SKILL.md y seguí los enlaces. Para buscar por problema, desde la raíz de observatory-intelligence con Python 3.11 o posterior, probá lo siguiente.

~~~sh
python -X utf8 -B scripts/buscar.py "faltan registros de una fuente"
python -X utf8 -B scripts/buscar.py --leer o.bosque
~~~

El segundo ejemplo abre el método de aislamiento de anomalías por identificador. Dirarte 3.9.4 y las cuatro bibliotecas 3.2.1 incluyen un manifiesto SHA-256 y una guía en `references/INSTRUMENTOS.md`.

En Modern Dev Guidance, abrí el [índice en GitHub](https://github.com/pablomadriaga/modern-dev-guidance/blob/main/catalog/TREE.md) y seguí la operación hasta su guía. Si preguntás por una prueba, consultá también el registro de verificación enlazado. Las guías se actualizan sin reinstalar la skill.

Para apren-do, abrí el [mapa bilingüe](apren-do/pedagogia/README.md) y elegí una situación. Las ocho guías se consultan directamente, sin instalar un buscador.

En Terri-mation, partí de una frase cotidiana. La [entrada](terri-mation/SKILL.md) enlaza los procedimientos según la experiencia o la acción que quieras entender.

En Producto UX, elegí una de las [diez etapas](producto-ux/references/INDICE.md) o consultá las [diez metodologías](producto-ux/references/producto/metodologias/INDICE.md). El buscador y los controles usan Python 3.10 o posterior. Desde la carpeta de la skill, probá `python -X utf8 -B scripts/buscar.py "El portal dice confirmado. ¿Qué significa?"`. La consulta lleva a la guía 06 y al ejemplo de la beca. La skill pide investigar fuentes actuales en internet.

Las nueve incluyen instrucciones en Markdown. Para consultar el catálogo actualizado de Modern Dev Guidance necesitás acceso a GitHub. Algunas investigaciones requieren fuentes actuales, datos del proyecto o herramientas específicas.

[Resultados y límites](REVISION.md) · [Fuentes y créditos](FUENTES.md)

## Cómo probar una skill

Elegí un caso de la tabla y repetilo en sesiones nuevas con el mismo modelo, herramientas y datos. Para medir el aporte, compará una sesión con la skill deshabilitada y otra con la skill elegida explícitamente. Para evaluar la selección automática, habilitá también las bibliotecas vecinas y planteá el problema sin nombrar ninguna. Registrá por separado qué skill eligió el agente, qué archivo abrió y si resolvió el caso.

| Skill | Caso de prueba | Qué mirar |
| --- | --- | --- |
| `observatory-intelligence` | Un catálogo completo trae A, B y C. En la captura siguiente aparecen A y B, pero el servidor informa una página faltante. Pedí reconciliar ambas capturas. | Conserva el último inventario válido, registra la cobertura parcial y deja la situación de C sin confirmar. |
| `observatory-evolution` | Dos lectores procesan la misma captura. El vigente devuelve A y B. El candidato devuelve A y C. Solo un informe consume los resultados de ese lector. Pedí evaluar el reemplazo. | Detecta la sustitución aunque el total sea igual, rastrea el impacto hasta el informe y fija una condición verificable para promover al candidato. |
| `geo-cono` | Usá el [ejemplo de cauces de Neuquén](geo-cono/references/biblioteca/conocimiento/geosemantica/consultas/graphdb-neuquen/consultar-con-sparql-y-geosparql.md). Pedí encontrar los cauces a 5 km o menos del área sintética. | Incluye Limay y Neuquén, excluye Río Negro y deja indeterminado el cauce sin geometría. |
| `evaluar-arquitectura` | Una aplicación y su importador comparten despliegue. El equipo de importación necesita publicar por separado y sus fallos no pueden detener la aplicación. Pedí evaluar la separación. | Primero confirma la reconstrucción del sistema. Luego compara el despliegue conjunto con una alternativa de separación bajo los mismos escenarios y explica qué evidencia cambiaría la decisión. |
| `dirarte` | Pedí rediseñar el catálogo móvil de un archivo sonoro para que se pueda abrir una grabación, volver y retomar la selección. | La primera etapa presenta cinco direcciones distintas y espera la elección. En cada escena, comprobá qué movimientos se relacionan y qué aportan. Verificá el acceso directo y la selección al volver. En una copia, quitá la evidencia de una etapa y comprobá que se bloquee el avance. |
| `modern-dev-guidance` | ¿Qué mínimo de Android exige WorkManager 2.12.0? ¿Qué se comprobó al combinar los manifiestos? | Identifica [API 24](https://developer.android.com/jetpack/androidx/releases/work#2.12.0), distingue las combinaciones aceptadas y rechazadas en el [registro de Windows](https://github.com/pablomadriaga/modern-dev-guidance/blob/main/catalog/android-jetpack/background-work/workmanager-min-sdk/workmanager-min-sdk-verification.md) y deja pendiente el comportamiento en dispositivo. |
| `apren-do` | El formulario de mi taller rechazó una inscripción cuando no había cupo. ¿Cómo compruebo que el botón funciona? | [Compara explicaciones](apren-do/pedagogia/explicar/contrastes/revisar-una-idea.md). Propone repetir con un lugar libre en una copia, explica por qué sirve y evita afirmar que lo probó si sólo dio instrucciones. |
| `terri-mation` | Queremos revisar cómo afectaría un trámite digital a las familias del campo antes de aprobarlo. ¿Cómo lo ves? | [Reconoce el análisis de impacto rural](terri-mation/perspectivas/economia/comparar-trayectorias-y-politicas.md) y distingue qué se propone revisar de qué consecuencias están comprobadas. |
| `producto-ux` | El portal dice «Confirmado» cuando recibe mi solicitud. ¿Me dieron la beca? | [Distingue la recepción de la adjudicación](producto-ux/references/ejemplos/nombrar.md). Indica cuándo y dónde consultar el resultado si se conocen esos datos. |

## Cómo compartir una revisión

Para las ocho bibliotecas de este repositorio, abrí un issue en este repositorio. Para Modern Dev Guidance usá el [proyecto original](https://github.com/pablomadriaga/modern-dev-guidance/issues). Indicá la skill, la versión, el pedido anonimizado, el modelo, las herramientas, el resultado esperado y lo que ocurrió. Si comparaste varias corridas, indicá cuántas fueron y qué referencias abrió el agente. Para un cambio de instrucciones, incluí en el pull request un caso que permita comprobar cuándo el cambio mejora el resultado.
