# Agents

**English** · [Español](README.es.md) · [Browse the nine libraries](https://pablomadriaga.github.io/agents/) · [Contribute](CONTRIBUTING.md)

Give a coding agent a problem and a library it can consult one method at a time. Each skill has an entry point, a map and procedures you can inspect. Six include a Python search tool. The eight packages here are written mainly in Spanish. The English guides include sample requests, search terms and ways to check the answer.

| Library | Try it on this question |
| --- | --- |
| [observatory-intelligence](agents-skills/observatory-intelligence/SKILL.md) | A record disappeared from an incomplete capture. Can we mark it as deleted? |
| [observatory-evolution](agents-skills/observatory-evolution/SKILL.md) | Two parsers return the same count but different records. Is the replacement safe? |
| [geo-cono](agents-skills/geo-cono/SKILL.md) | Which waterways are within five kilometres of a site in Neuquén? |
| [evaluar-arquitectura](agents-skills/evaluar-arquitectura/SKILL.md) | Should an importer deploy independently from the application? |
| [dirarte](agents-skills/dirarte/SKILL.md) | How can motion guide listeners through each scene of a sound archive and back to their recording? |
| [modern-dev-guidance](agents-skills/modern-dev-guidance/README.md) | What does a dependency upgrade actually require on Android? |
| [apren-do](agents-skills/apren-do/SKILL.md) | How can I learn while building my first project and check the agent’s work for myself? |
| [terri-mation](agents-skills/terri-mation/SKILL.md) | What do planners call checking a new rule for unintended effects on rural communities? |
| [producto-ux](agents-skills/producto-ux/SKILL.md) | Students think a receipt means they won a scholarship. What should the portal say? |

## Try one skill

With Node.js and npm, run this in a project you control. Select your agent and installation scope when prompted. Review the files before running tools.

~~~sh
npx skills@1.10.1 add pablomadriaga/agents --skill observatory-intelligence
~~~

Start a fresh chat. In Codex, try the request below. In Claude Code use `/observatory-intelligence`. Replace the name in the command to install any of the other seven local skills.

> $observatory-intelligence Yesterday we saw A, B and C. Today the last page failed and we saw A and B. Reconcile the snapshots. Answer in English and name the procedure you opened.

Look for a preserved baseline, a partial capture and an unresolved status for C. [Open the procedure yourself](agents-skills/observatory-intelligence/references/biblioteca/observacion/adquisicion/cobertura/cobertura-criterio.md).

**Modern Dev Guidance** ships from its [own repository](https://github.com/pablomadriaga/modern-dev-guidance). Install the [skill 1.0.1 ZIP](https://github.com/pablomadriaga/modern-dev-guidance/releases/download/skill-v1.0.1/modern-dev-guidance.zip). The skill reads the [online guides](https://github.com/pablomadriaga/modern-dev-guidance/blob/main/catalog/TREE.md), which update independently.

[Full catalog, manual installation and examples](agents-skills/CATALOG.md) · [Published tests and limits](agents-skills/CATALOG.md#evidence) · [Sources](agents-skills/FUENTES.md)

## Help improve a decision

Try one case in your language. Tell us which file the agent found and where its answer helped or failed. A small, anonymized example is useful even if you never write code.

[First tasks](https://github.com/pablomadriaga/agents/contribute) · [Report a case](https://github.com/pablomadriaga/agents/issues/new/choose) · [Discuss an idea](https://github.com/pablomadriaga/agents/discussions) · [Send a pull request](CONTRIBUTING.md) · [Credits](CONTRIBUTORS.md)

Original work by Pablo Madriaga and contributors is available under [Apache 2.0](LICENSE). See [scope and third-party notices](THIRD_PARTY_NOTICES.md).
