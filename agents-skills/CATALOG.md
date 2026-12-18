# Agent skills

[Español](README.md) · [Home](../README.md) · [Contribute](../CONTRIBUTING.md) · [Credits and rights](../THIRD_PARTY_NOTICES.md)

Choose a question. Each walkthrough includes a request, a decision to check, and a direct link into the library. The seven packages in this repository are primarily in Spanish. Ask your agent to answer in your language. For lexical searches try the Spanish terms in the walkthrough if an English phrase misses a reference.

| Library | Scope | Explore | Walkthrough |
| --- | --- | --- | --- |
| [observatory-intelligence](observatory-intelligence/SKILL.md) | Track changing sources, preserve snapshots and test competing explanations for missing observations. | [396 files](arboles/observatory-intelligence.md) · [Map](observatory-intelligence/references/MAPA.md) | [Did the record disappear?](https://pablomadriaga.github.io/agents/observatory-intelligence.html) |
| [observatory-evolution](observatory-evolution/SKILL.md) | Compare instruments on identical inputs, trace downstream effects and rehearse a rollback. | [396 files](arboles/observatory-evolution.md) · [Map](observatory-evolution/references/MAPA.md) | [Can we replace the parser?](https://pablomadriaga.github.io/agents/observatory-evolution.html) |
| [geo-cono](geo-cono/SKILL.md) | Investigate Southern Cone data sources, coordinates, spatial joins, networks and knowledge graphs. | [185 files](arboles/geo-cono.md) · [Map](geo-cono/references/MAPA.md) | [Which rivers are nearby?](https://pablomadriaga.github.io/agents/geo-cono.html) |
| [evaluar-arquitectura](evaluar-arquitectura/SKILL.md) | Reconstruct the running system, confirm assumptions and compare alternatives against the same constraints. | [55 files](arboles/evaluar-arquitectura.md) · [Map](evaluar-arquitectura/references/MAPA.md) | [Does this need a service?](https://pablomadriaga.github.io/agents/evaluar-arquitectura.html) |
| [dirarte](dirarte/SKILL.md) | In 3.7.0, direct visual identity and motion across [arrival, exploration, action, outcome and return](dirarte/references/biblioteca/motion/escenas/momentos-del-recorrido.md). | [409 files](arboles/dirarte.md) · [Map](dirarte/references/MAPA.md) | [Can a listener find their place?](https://pablomadriaga.github.io/agents/dirarte.html) |
| [modern-dev-guidance](modern-dev-guidance/README.md) | Look up changes by version, compare compatibility and check evidence for existing or new code in a separate offline catalog. | [578 files](arboles/modern-dev-guidance.md) · [Map](https://github.com/pablomadriaga/modern-dev-guidance/blob/v0.1.0-alpha.21/dist/skill/modern-dev-guidance/references/catalog/README.md) | [Will this upgrade build?](https://pablomadriaga.github.io/agents/modern-dev-guidance.html) |
| [apren-do](apren-do/SKILL.md) | Learn by building a project. Ask for hints, understand the effects of a change and test the agent’s conclusions. | [12 files](arboles/apren-do.md) · [Map](apren-do/pedagogia/README.md) | [Is the button broken?](https://pablomadriaga.github.io/agents/apren-do.html) |
| [terri-mation](terri-mation/SKILL.md) | Start with an everyday account of a place. Find the term for a practice or experience and check what the account supports. | [17 files](arboles/terri-mation.md) · [Map](terri-mation/SKILL.md#elegí-y-leé-la-rama-antes-de-responder) | [Could this rule affect rural families differently?](https://pablomadriaga.github.io/agents/terri-mation.html) |

For missing observations, start with Intelligence. If the decision becomes whether to replace the reader, carry the original snapshots, coverage gaps and discrepancies into Evolution. Both libraries include the shared methods so you can install either independently.

## Install

1. For any of the seven local libraries, use npm in your project, substituting the exact name from the table. Choose the host and scope. Inspect scripts before use.

   ~~~sh
   npx skills@1.10.1 add pablomadriaga/agents --skill geo-cono
   ~~~

   Alternatively download or clone this repository and copy the entire chosen folder under `agents-skills/`. On Windows choose a short destination and use `git -c core.longpaths=true clone https://github.com/pablomadriaga/agents.git`.

2. For **Modern Dev Guidance**, extract the [0.1.0-alpha.21 ZIP](https://github.com/pablomadriaga/modern-dev-guidance/releases/download/v0.1.0-alpha.21/modern-dev-guidance.zip). Verify its [SHA-256](modern-dev-guidance/README.md). Its local catalog entry only points upstream.
3. For manual installation place the named folder containing `SKILL.md` under `~/.agents/skills/` for Codex, `~/.claude/skills/` for Claude Code, or the skill directory of another compatible agent. Back up earlier copies outside active directories. Start a new session. Try `$geo-cono` in Codex or `/geo-cono` in Claude Code.
4. Browse Markdown directly. Follow the eight apren-do guides through the bilingual map. Terri-mation links directly to 15 procedures from its entry point. The five local search tools use Python 3.11+ and its standard library. The separate catalog uses Node.js 22+. Applying some methods needs current web sources, data, software or permission. Geo-cono’s IFC conversion uses IfcOpenShell and RDFLib. Flag unavailable checks explicitly.

For updates repeat installation after backing up the current folder. To roll back, move the new copy out and restore the backup. When redistributing, include the [license](../LICENSE), [notice](../NOTICE) and applicable [credits](../THIRD_PARTY_NOTICES.md).

## Evidence

The seven local installations contain 1,470 files, including 392 identical paths shared by the two Observatory libraries. Modern Dev Guidance contributes another 578 files in its independent release. All eight packages contain 2,048 files in total. Counts include the copies needed for standalone installation.

- Earlier Windows checks covered 61 tool invocations and 14,937 local links in the five 3.2.1 libraries. A full Geo-cono run on a clean GraphDB server is still open.
- In a small isolated Codex comparison, the 3.2.1 collection selected and retrieved the expected procedures in six positive cases. Two answers met the entire rubric. Rollback and handoff details were missed. Two negative controls avoided activation. Other trials found higher input token counts and longer turns with the libraries. [Results and limitations in Spanish](REVISION.md).
- Modern Dev Guidance passed 31 project tests for the linked edition. Its 69 guides have dated coverage. Check the version and evidence before applying a result. [Upstream tests](https://github.com/pablomadriaga/modern-dev-guidance/tree/v0.1.0-alpha.21/tests).
- For Dirarte 3.7.0, use the [sound archive](https://pablomadriaga.github.io/agents/dirarte.html). Compare the scene at rest with what you can reveal before pressing a button, then check the selection on return. The 3.2.1 results above describe the earlier edition.
- For apren-do 0.1.0, try the [workshop form](https://pablomadriaga.github.io/agents/apren-do.html). Check that the agent explains why a second test matters. Early trials with synthetic prompts did not measure learning in people.
- For Terri-mation 0.1.0, try the [rural policy example](https://pablomadriaga.github.io/agents/terri-mation.html). Check whether the agent names the practice, suggests a comparison and avoids assuming that anyone has already been harmed.

To evaluate a change, repeat the same task in fresh sessions with the same model, tools and inputs. Compare disabled and explicitly selected runs. Test automatic selection separately with neighboring skills present and without naming a skill. Record the file actually opened, the decision and a way to check it. The walkthroughs show expected outcomes. [Share your own result](../CONTRIBUTING.md).
