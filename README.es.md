# Agents

[English](README.md) · **Español** · [Explorar las nueve bibliotecas](https://pablomadriaga.github.io/agents/es/) · [Cómo colaborar](CONTRIBUTING.es.md)

Proyectos de Pablo Madriaga para agentes de inteligencia artificial.

## [Agents Skills](agents-skills/)

El [catálogo de las nueve skills](agents-skills/README.md) reúne los árboles completos, los mapas de conocimiento y un caso de prueba por biblioteca. Podés instalar cada una por separado.

| Biblioteca | Cuándo usarla |
|---|---|
| [observatory-intelligence](agents-skills/observatory-intelligence/SKILL.md) | Capturar, preservar y analizar datos de fuentes cambiantes. |
| [observatory-evolution](agents-skills/observatory-evolution/SKILL.md) | Comparar instrumentos del observatorio, detectar regresiones y evaluar reemplazos. |
| [geo-cono](agents-skills/geo-cono/SKILL.md) | Investigar fuentes territoriales, geometrías y grafos geoespaciales. |
| [evaluar-arquitectura](agents-skills/evaluar-arquitectura/SKILL.md) | Reconstruir una arquitectura de software y comparar alternativas. |
| [dirarte](agents-skills/dirarte/SKILL.md) | Dirigir la identidad visual y el movimiento de cada escena, desde la llegada hasta el regreso. |
| [modern-dev-guidance](agents-skills/modern-dev-guidance/README.md) | Consultar novedades tecnológicas, compatibilidad por versión y evidencia para código existente o nuevo. |
| [apren-do](agents-skills/apren-do/SKILL.md) | Aprender mientras construís un proyecto y desarrollar tu propio criterio para comprobar el trabajo del agente. |
| [terri-mation](agents-skills/terri-mation/SKILL.md) | Encontrar las palabras para explicar lo que pasa en un barrio o pueblo y estudiar cómo una decisión cambia la vida de sus habitantes. |
| [producto-ux](agents-skills/producto-ux/SKILL.md) | Descubrir qué necesitan las personas, elegir qué construir y comprobar cómo entienden, usan y disfrutan el producto. |

Dirarte 3.9.4, Producto UX, Terri-mation, apren-do y las cuatro bibliotecas de la edición 3.2.1 se distribuyen en este repositorio. Para Modern Dev Guidance, descargá el [ZIP de la skill 1.0.1](https://github.com/pablomadriaga/modern-dev-guidance/releases/download/skill-v1.0.1/modern-dev-guidance.zip) del [proyecto original](https://github.com/pablomadriaga/modern-dev-guidance). Las [guías en línea](https://github.com/pablomadriaga/modern-dev-guidance/blob/main/catalog/TREE.md) se actualizan por separado.

[Instalación](agents-skills/README.md#instalación-y-navegación) · [Pruebas y limitaciones](agents-skills/REVISION.md) · [Fuentes y créditos](agents-skills/FUENTES.md)

## Probá una biblioteca

Desde tu proyecto, con Node.js y npm, elegí agente y alcance de instalación. Revisá los archivos antes de ejecutar herramientas.

~~~sh
npx skills@1.10.1 add pablomadriaga/agents --skill observatory-intelligence
~~~

Abrí un chat nuevo en Codex. En Claude Code usá `/observatory-intelligence`. Podés cambiar el nombre del comando para instalar cualquiera de las otras siete bibliotecas locales.

> $observatory-intelligence Ayer vimos A, B y C. Hoy falló la última página y vimos A y B. Reconciliá las capturas e indicá qué procedimiento abriste.

Comprobá si conserva el último inventario válido, registra la captura parcial y deja C sin confirmar. [Leé el procedimiento](agents-skills/observatory-intelligence/references/biblioteca/observacion/adquisicion/cobertura/cobertura-criterio.md).

## Participá

Probá un caso en tu idioma y contanos qué encontró el agente y dónde acertó o falló. Podés aportar un ejemplo anonimizado sin escribir código.

[Primeras tareas](https://github.com/pablomadriaga/agents/contribute) · [Informar un caso](https://github.com/pablomadriaga/agents/issues/new/choose) · [Conversar](https://github.com/pablomadriaga/agents/discussions) · [Proponer cambios](CONTRIBUTING.es.md) · [Reconocimientos](CONTRIBUTORS.md)

El trabajo original de Pablo Madriaga y quienes contribuyen se distribuye bajo [Apache 2.0](LICENSE). Consultá el [alcance y los avisos de terceros](THIRD_PARTY_NOTICES.md).
