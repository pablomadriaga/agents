# Contributing to Agents

[Español](CONTRIBUTING.es.md) · [First tasks](https://github.com/pablomadriaga/agents/contribute) · [Examples](https://pablomadriaga.github.io/agents/)

English and Spanish are welcome. If another language exposes a search problem, include the original phrase and a short explanation. Anyone can report a case. For **Modern Dev Guidance**, send package changes and reports [upstream](https://github.com/pablomadriaga/modern-dev-guidance/issues). Corrections to this catalog belong here.

## Choose a way to help

- **Try a skill.** Pick a [case](agents-skills/CATALOG.md), use a fresh chat and [report what happened](https://github.com/pablomadriaga/agents/issues/new/choose). Include the version, agent, model if known, language, request, expected result and actual decision. Say whether you named the skill, which file it opened and how you checked the answer. Mark anything you could not observe.
- **Review a method.** Link the exact passage, give a counterexample or an authoritative source with its version, and explain which decision changes. Mention exceptions. For a search miss, give the query and the reference you expected.
- **Discuss a larger idea** in [Discussions](https://github.com/pablomadriaga/agents/discussions). Small corrections can go straight to a pull request.

Use synthetic or anonymized inputs. Keep credentials, full chats, identifying details, unpublished research and private logs out of issues, forks and commits. Follow our [conduct guidelines](CODE_OF_CONDUCT.md) and [security reporting instructions](SECURITY.md).

## Send a pull request

1. Fork the repository, create a branch from current `main` and make one reviewable change. GitHub’s file editor works for small edits.
2. Explain the problem and show the before/after result or the corrected source. A public example belongs in documentation with its inputs and expected outcome. Keep the two entry guides aligned. For site changes edit [the generator](tools/site.py) and run `python tools/site.py`.
3. Run `python tools/check.py` with Python 3.11+ from the repository root. Report what you ran, any failures and what remains untested. This checks distribution integrity. For behavior changes, also try the original problem and a nearby case that should behave differently. Compare with the same model, tools and inputs. Separate automatic selection, document retrieval and final correctness. Report repetitions, cost and time if measured. Stage new files with Git so the checker can see them. In a trusted checkout, add `--search` to run the six local search examples.
4. Open a pull request against `main`, link any issue and describe the evidence. Drafts are welcome. A maintainer reviews the change, resolves packaging work and checks the affected cases before merging. See [recognition](CONTRIBUTORS.md).

### Working on the eight packaged libraries

For **apren-do**, start with the [guide map](agents-skills/apren-do/pedagogia/README.md). Check both a request for a hint and one for a complete solution. Use fictional projects and keep learners’ questions private.

For **Terri-mation**, start with an everyday account of a fictional place. Leave out the specialist term. Then change one fact and check whether the [procedure](agents-skills/terri-mation/SKILL.md) still applies. Protect the identities of residents.

For **Producto UX**, try the [scholarship example](agents-skills/producto-ux/references/ejemplos/nombrar.md) with and without a confirmed time and channel for results. Include the proposed wording and the facts that support each promise. Distinguish simulated tasks from observations with participants.

Each folder is independently installable. Link directly to the narrowest useful reference, keep stable identifiers and cite sources, versions and limits. Preserve the current Spanish procedures. Suggest translations alongside them. Keep shared Observatory documents consistent in both copies. Explain any deliberate difference.

These folders are published snapshots. Changes to source text can invalidate generated search data, maps, trees and hashes. Submit the focused edit or a proposed patch in an issue. Flag stale outputs in a draft. Maintainers rebuild affected resources from the editorial sources, synchronize both copies where needed, check clean installs and rerun verification before release. Never silence a failure by updating just a checksum. Avoid editing sealed historical instruments in place.

## Rights and review

Submit only work you have authority to contribute. Intentional contributions for inclusion follow section 5 of [Apache 2.0](LICENSE). Identify external material, its exact source, license, attribution and changes. Link to restricted material instead of copying it. Preserve applicable notices and mark modified files when redistributing. See [scope](THIRD_PARTY_NOTICES.md). A report can describe an observation without donating private data.
