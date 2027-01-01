# dotagents

Portable, prompt-only skills for a personal agent workspace. Copy all
`skills/engflow-*` directories into your host's skill directory; `engflow-common`
contains shared resources, not an invocable Skill. Using them requires no Python
runtime, evaluation framework or specific agent host.

## Available skills

| Skill | Purpose |
| --- | --- |
| [diagram-aesthetics](skills/diagram-aesthetics/README.md) | Shared visual identity for diagrams and scientific charts, independent of drawing tools and domain notation |
| [eli5](skills/eli5/README.md) | Explain a topic to a beginner with ASCII diagrams in Markdown or an optional offline HTML page |
| [in-your-own-words](skills/in-your-own-words/README.md) | Ask the agent to restate your goals and the problem you want to solve |
| [sys-exec-model](skills/sys-exec-model/README.md) | Visualize the context behind a technical decision or walk through a system mechanism in detail |
| [semver-bump](skills/semver-bump/README.md) | SemVer recommendations and confirmed version updates |
| [handoff](skills/handoff/README.md) | Save context for a fresh session to resume by reading one file |
| [engflow-init](skills/engflow-init/README.md) | Optionally record project documentation paths and formats |
| [engflow-plan](skills/engflow-plan/README.md) | Turn a goal and available requirements into practical delivery milestones and dependencies |
| [engflow-implement](skills/engflow-implement/README.md) | Implement, test, review and verify code |
| [engflow-converge](skills/engflow-converge/README.md) | Read-only assessment of requirement, design, plan, implementation and evidence consistency |
| [engflow-design](skills/engflow-design/README.md) | Technical design with routine agent choices and user participation in consequential questions |
| [engflow-feasibility](skills/engflow-feasibility/README.md) | Judge whether a feature can meet its constraints and recommend whether to invest further |
| [engflow-poc](skills/engflow-poc/README.md) | Minimal authorized experiments that test technical premises and return reproducible, qualified evidence |
| [engflow-research](skills/engflow-research/README.md) | Source-driven investigation of concrete technical questions, with evidence-backed explanations and judgments; no experiment execution |
| [engflow-specify](skills/engflow-specify/README.md) | Intent-driven specification engineering: understand, explain, explore, refine and validate new or existing Specs |
| [engflow-refactor-assess](skills/engflow-refactor-assess/README.md) | Standalone read-only assessment of existing code and actionable refactoring recommendations |

## Installation

Install all `skills/engflow-*` folders together, preserving sibling names and
references. Each entrypoint is independently usable on an explicit request;
installation dependencies do not impose workflow stages. Compose
**Spec → Design → Plan → Implement** when the work benefits from all four.
A simple request or Spec can go directly to Implement without Design/Plan files.
Design can examine one technical question in depth at any point; this does not
restart the entire feature. Task decomposition is optional and handled within
Plan or Implement, not as a separate stage. See the
[Engflow guide](docs/engflow/README.md) for responsibilities and composition.

`diagram-aesthetics`, `eli5`, `handoff`, `in-your-own-words`, `sys-exec-model` and `semver-bump`
install individually.
Preserve local customizations when updating. This repository's `AGENTS.md` governs its own
development; do not inject it as a global policy into target projects.

## Layout

- `skills/<name>/SKILL.md`: authoritative agent instructions.
- `skills/<name>/README.md`: short human-facing usage guide.
- Skill-local `references/`, `assets/` and `agents/`: methods, optional templates
  and host invocation metadata. Keep these with their owning skill.
- `skills/engflow-common/`: shared Engflow foundations; a resource directory,
  not an invocable Skill. Install it alongside all Engflow Skills.
- `docs/engflow/README.md`: group installation, composition and validation guidance.
- `scripts/validate_skills.py`, `tests/test_validate_skills.py` and
  `tests/test_engflow_contracts.py`: optional repository structural checks,
  not Skill runtime dependencies or proof of agent behavior.

Keep credentials, caches, machine configuration, temporary handoffs and session
transcripts outside Git. Reusable handoff instructions belong in their Skill;
individual task handoffs do not belong in this library.

## Maintenance checks

With Python 3.10+ and no third-party packages:

```sh
python3 scripts/validate_skills.py
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v
git diff --check
git status --short
```

The checker validates skill metadata, Engflow's explicit-only settings, README
contract links and local Markdown links/anchors. It supports this repository's
small metadata subset; it is not a general YAML or Markdown parser. External
URLs are not fetched. Review prose and unusual syntax manually.

CI runs these deterministic checks on Python 3.13. Static checks do not establish
agent behavior. For material contract changes, use a few relevant isolated tasks
on your chosen host and inspect actual actions; see the guide's
[validation guidance](docs/engflow/validation.md). No model request is
part of CI.

## Contributing and versions

Keep changes focused and add reusable skills under `skills/<name>/` with a
`SKILL.md`, a short README linking it, and only necessary supporting resources.
See [CONTRIBUTING.md](CONTRIBUTING.md) for commit, PR and release conventions.
Integrate authorized changes through PRs to `main` using Squash and merge.

`main` holds reviewed content, including changes under `[Unreleased]` in
[CHANGELOG.md](CHANGELOG.md). `VERSION` records the last declared release;
update it only for an authorized release. A tag, GitHub Release or bundle is
optional. Pin a commit SHA when an exact content revision is needed.

## License

MIT License. See [LICENSE](LICENSE).
