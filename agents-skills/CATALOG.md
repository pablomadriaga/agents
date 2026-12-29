# Agent skills

[Español](README.md) · [Home](../README.md) · [Contribute](../CONTRIBUTING.md) · [Credits and rights](../THIRD_PARTY_NOTICES.md)

Choose a question. Each walkthrough includes a request, a decision to check, and a direct link into the library. The eight packages in this repository are primarily in Spanish. Ask your agent to answer in your language. For lexical searches try the Spanish terms in the walkthrough if an English phrase misses a reference.

| Library | Scope | Explore | Walkthrough |
| --- | --- | --- | --- |
| [observatory-intelligence](observatory-intelligence/SKILL.md) | Track changing sources, preserve snapshots and test competing explanations for missing observations. | [396 files](arboles/observatory-intelligence.md) · [Map](observatory-intelligence/references/MAPA.md) | [Did the record disappear?](https://pablomadriaga.github.io/agents/observatory-intelligence.html) |
| [observatory-evolution](observatory-evolution/SKILL.md) | Compare instruments on identical inputs, trace downstream effects and rehearse a rollback. | [396 files](arboles/observatory-evolution.md) · [Map](observatory-evolution/references/MAPA.md) | [Can we replace the parser?](https://pablomadriaga.github.io/agents/observatory-evolution.html) |
| [geo-cono](geo-cono/SKILL.md) | Investigate Southern Cone data sources, coordinates, spatial joins, networks and knowledge graphs. | [185 files](arboles/geo-cono.md) · [Map](geo-cono/references/MAPA.md) | [Which rivers are nearby?](https://pablomadriaga.github.io/agents/geo-cono.html) |
| [evaluar-arquitectura](evaluar-arquitectura/SKILL.md) | Reconstruct the running system, confirm assumptions and compare alternatives against the same constraints. | [55 files](arboles/evaluar-arquitectura.md) · [Map](evaluar-arquitectura/references/MAPA.md) | [Does this need a service?](https://pablomadriaga.github.io/agents/evaluar-arquitectura.html) |
| [dirarte](dirarte/SKILL.md) | In 3.9.4, [compose motion in each scene](dirarte/references/biblioteca/motion/escenas/ejemplos/INDICE.md) and [test decisions before advancing](dirarte/references/biblioteca/motion/escenas/ejemplos/escena/contraste.md). | [429 files](arboles/dirarte.md) · [Map](dirarte/references/MAPA.md) | [Can a listener find their place?](https://pablomadriaga.github.io/agents/dirarte.html) |
| [modern-dev-guidance](modern-dev-guidance/README.md) | Check version requirements against online guides and official sources. Compare implementation options using evidence from your project. | [11 files](arboles/modern-dev-guidance.md) · [Online guides](https://github.com/pablomadriaga/modern-dev-guidance/blob/main/catalog/TREE.md) | [Will the Android manifests merge?](https://pablomadriaga.github.io/agents/modern-dev-guidance.html) |
| [apren-do](apren-do/SKILL.md) | Learn by building a project. Ask for hints, understand the effects of a change and test the agent’s conclusions. | [12 files](arboles/apren-do.md) · [Map](apren-do/pedagogia/README.md) | [Is the button broken?](https://pablomadriaga.github.io/agents/apren-do.html) |
| [terri-mation](terri-mation/SKILL.md) | Start with an everyday account of a place. Find the term for a practice or experience and check what the account supports. | [17 files](arboles/terri-mation.md) · [Map](terri-mation/SKILL.md#elegí-y-leé-la-rama-antes-de-responder) | [Could this rule affect rural families differently?](https://pablomadriaga.github.io/agents/terri-mation.html) |
| [producto-ux](producto-ux/SKILL.md) | Discover user needs, compare alternatives and test what people understand, do and enjoy. | [52 files](arboles/producto-ux.md) · [Map](producto-ux/references/INDICE.md) | [Did I get the scholarship?](https://pablomadriaga.github.io/agents/producto-ux.html) |

For missing observations, start with Intelligence. If the decision becomes whether to replace the reader, carry the original snapshots, coverage gaps and discrepancies into Evolution. Both libraries include the shared methods so you can install either independently.

## Install

1. For any of the eight local libraries, use npm in your project, substituting the exact name from the table. Choose the host and scope. Inspect scripts before use.

   ~~~sh
   npx skills@1.10.1 add pablomadriaga/agents --skill geo-cono
   ~~~

   Alternatively download or clone this repository and copy the entire chosen folder under `agents-skills/`. On Windows choose a short destination and use `git -c core.longpaths=true clone https://github.com/pablomadriaga/agents.git`.

2. For **Modern Dev Guidance**, download the [skill 1.0.1 ZIP](https://github.com/pablomadriaga/modern-dev-guidance/releases/download/skill-v1.0.1/modern-dev-guidance.zip), verify its [SHA-256](modern-dev-guidance/README.md) and extract the entire `modern-dev-guidance` folder. The folder in this repository contains installation instructions only.
3. For manual installation place the named folder containing `SKILL.md` under `~/.agents/skills/` for Codex, `~/.claude/skills/` for Claude Code, or the skill directory of another compatible agent. Back up earlier copies outside active directories. Start a new session. Try `$geo-cono` in Codex or `/geo-cono` in Claude Code.
4. Browse Markdown directly. Follow the eight apren-do guides through the bilingual map. Terri-mation links directly to 15 procedures from its entry point. For Producto UX, open the [guide index](producto-ux/references/INDICE.md) or use its Python 3.10+ search tool. The other five local search tools use Python 3.11+. All six use the standard library. Modern Dev Guidance reads the online catalog on GitHub. Guide updates do not require a new skill installation. Applying some methods needs current web sources, data, software or permission. Geo-cono’s IFC conversion uses IfcOpenShell and RDFLib. Flag unavailable checks explicitly.

For updates repeat installation after backing up the current folder. To roll back, move the new copy out and restore the backup. When redistributing, include the [license](../LICENSE), [notice](../NOTICE) and applicable [credits](../THIRD_PARTY_NOTICES.md).

## Evidence

The eight local installations contain 1,542 files, including 392 identical paths shared by the two Observatory libraries. The independent Modern Dev Guidance ZIP adds 11 files, bringing the total to 1,553. Counts include the copies needed for standalone installation and exclude the online guides.

- Earlier Windows checks covered 61 tool invocations and 14,937 local links in the five 3.2.1 libraries. A full Geo-cono run on a clean GraphDB server is still open.
- In a small isolated Codex comparison, the 3.2.1 collection selected and retrieved the expected procedures in six positive cases. Two answers met the entire rubric. Rollback and handoff details were missed. Two negative controls avoided activation. Other trials found higher input token counts and longer turns with the libraries. [Results and limitations in Spanish](REVISION.md).
- For [Modern Dev Guidance 1.0.1](https://github.com/pablomadriaga/modern-dev-guidance/releases/tag/skill-v1.0.1), check that the agent opens the [WorkManager guide](https://github.com/pablomadriaga/modern-dev-guidance/blob/main/catalog/android-jetpack/background-work/workmanager-min-sdk/guide.md) and its [test record](https://github.com/pablomadriaga/modern-dev-guidance/blob/main/catalog/android-jetpack/background-work/workmanager-min-sdk/workmanager-min-sdk-verification.md). The record covers manifest merging on Windows. Device behavior still needs testing.
- For Dirarte 3.9.4, use the [sound archive](https://pablomadriaga.github.io/agents/dirarte.html). Compare exploration with direct access and check the selection on return. In a copy, remove one stage record and confirm that the verifier blocks the next stage. The 3.2.1 results above describe the earlier edition.
- For apren-do 0.1.0, try the [workshop form](https://pablomadriaga.github.io/agents/apren-do.html). Check that the agent explains why a second test matters. Early trials with synthetic prompts did not measure learning in people.
- For Terri-mation 0.1.0, try the [rural policy example](https://pablomadriaga.github.io/agents/terri-mation.html). Check whether the agent names the practice, suggests a comparison and avoids assuming that anyone has already been harmed.
- For Producto UX 0.1.0, try the [scholarship portal](https://pablomadriaga.github.io/agents/producto-ux.html). Check whether the message distinguishes receipt from an award and only names a publication channel once it is confirmed.

To evaluate a change, repeat the same task in fresh sessions with the same model, tools and inputs. Compare disabled and explicitly selected runs. Test automatic selection separately with neighboring skills present and without naming a skill. Record the file actually opened, the decision and a way to check it. The walkthroughs show expected outcomes. [Share your own result](../CONTRIBUTING.md).
