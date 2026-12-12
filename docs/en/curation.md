# Scope, reading routes & curation

[← Home](../../README.md) · [简体中文](../zh-CN/curation.md)

## What this collection is about

An agent's **harness** is its execution system around the model: instructions, tools, skills, memory, workflow code, context construction, recovery logic, and runtime policy. This collection asks how those components can be improved—not simply which agent products exist.

Three kinds of resources belong here:

- **Automated evolution:** a system proposes, tests, selects, or retains changes to its own or another agent's harness.
- **Engineering practice:** a human-applied method for improving a harness component or its operating discipline.
- **Enabling methods and tools:** evaluation, trace inspection, experiment infrastructure, and precursor feedback methods that make improvement possible. Their inclusion does not imply that they autonomously evolve agents.

**Recursive self-improvement (RSI)** is narrower than ordinary optimization: the system's changes also improve its ability to make future improvements. Optimizing a prompt once, retrieving a memory, or retrying an answer does not establish this property. A self-modifying system is not evidence of unlimited improvement.

## Choose a reading route

| Your question | Start with | Then compare |
|---|---|---|
| Can I evolve a whole execution system? | [Harness²](https://arxiv.org/abs/2610.14224), [Meta-Harness](https://arxiv.org/abs/2603.28052) | [AHE](https://arxiv.org/abs/2604.25850), [VERSE](https://arxiv.org/abs/2610.02616) |
| What can I learn from existing runs? | [Reflexion](https://arxiv.org/abs/2303.11366), [ReasoningBank](https://arxiv.org/abs/2509.25140) | [ACE](https://arxiv.org/abs/2510.04618), [RHO](https://arxiv.org/abs/2606.05922) |
| Can I begin with a smaller optimization target? | [GEPA](https://arxiv.org/abs/2507.19457), [DSPy](https://arxiv.org/abs/2310.03714) | [MIPRO](https://arxiv.org/abs/2406.11695), [SkillSmith](https://arxiv.org/abs/2606.01314) |
| Should I search program structure? | [ADAS](https://arxiv.org/abs/2408.08435), [AFlow](https://arxiv.org/abs/2410.10762) | [Darwin Gödel Machine](https://arxiv.org/abs/2505.22954) |
| How do I keep adaptation from hiding regressions? | [VeRO](https://arxiv.org/abs/2602.22480), [agent evaluation guide](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) | [evaluation resources](validation-governance.md), [observability tools](production.md) |

These are editorial routes, not performance rankings. The [method comparison](comparison.md) separates optimization targets, feedback sources, timing, and validation.

## Find an implementation

| What you want to try | Resources to inspect |
|---|---|
| An integrated evolution workbench | [PenguinHarness](https://github.com/Prism-Shadow/penguin-harness) |
| An optimizer attached to an existing agent | [Harness Evolver](https://github.com/raphaelchristi/harness-evolver), [EvoSkill](https://github.com/sentient-agi/EvoSkill) |
| A workflow construction and optimization framework | [EvoAgentX](https://arxiv.org/abs/2507.03616) |
| Adaptation during a continuing run | [Continual Harness](https://arxiv.org/abs/2605.09998), [dsh-auto-evolve](https://github.com/lispking/dsh-auto-evolve) |
| Reversible runtime composition | [DeepSeek Harness](https://github.com/deepseek-ai/deepseek-harness) |
| Skill optimization with a limited implemented surface | [Hermes Agent Self-Evolution](https://github.com/NousResearch/hermes-agent-self-evolution) |
| Explicit evaluation and promotion boundaries | [harness-evolve](https://github.com/oyekamal/harness-evolve), [Harbor Self-Evolving](https://github.com/istarwyh/harbor-self-evolving) |

These are source-reviewed starting points, not tested installation recommendations. See category summaries for feature status and evidence limits. Compare [matched-budget evaluation](https://arxiv.org/abs/2607.12227) and [update quality versus actual benefit](https://arxiv.org/abs/2605.30621) before interpreting an optimization score.

## Important distinctions

**Offline search vs runtime adaptation.** An optimizer may search on development tasks and freeze the result, change the harness within a task, or update it across a task stream. These have different budgets, leakage risks, and deployment implications; they should not be ranked using an isolated score.

**Self-preference vs external validation.** Self-consistency, proxy rewards, and model judgments can guide unlabeled adaptation. They are not equivalent to independent ground truth. Read the source's actual selection protocol before transferring a method to your setting.

**Memory vs executable change.** A new lesson in a playbook and a rewritten tool implementation are both external to model weights, but have different activation costs, failure modes, and rollback mechanisms.

**Output refinement vs harness evolution.** Self-Refine appears as a precursor feedback pattern, not as evidence of persistent harness modification. Frameworks such as DSPy may support training as well as prompt/program optimization; this collection covers their relevant external-system capabilities.

## Selection policy

We prioritize direct relevance, a clearly explained mechanism, an identifiable primary source, and distinct value relative to existing entries. Papers are paired with official implementations when those links have been checked; a paper and its code are not counted as two discoveries. Engineering articles and tools must explain their connection to improvement, not merely mention agents.

General agent applications, generic model-training papers, duplicated links, unverified project identities, and unsupported performance claims are outside scope. Mature precursors are retained where they explain the lineage of a method. A recently posted paper is not assumed better than an earlier one, and repository stars are not a research-quality score.

The homepage is deliberately selective. Category pages contain the complete selected set; the underlying [entries](../../data/entries.json) hold source locators and check dates. The list is a curated map, not a systematic or exhaustive literature review.

Coverage maintenance includes related-work and implementation discovery rather than waiting for individual nominations. The [dated coverage review](../coverage.md) records the current expansion and limitations; the [discovery ledger](../../data/discovery.json) keeps accepted decisions separate from unresolved leads. A new example should trigger a mechanism-family review, using the process in [contributing](../../CONTRIBUTING.md).

## What source checking means

A record marked `verified` means its primary source was read to check identity and the limited summary at the stated locator and date. For most papers here, that source is the abstract: this supports a mechanism-level introduction, not implementation-level guarantees or an independent reproduction. Official README descriptions are treated as the project's own feature claims.

No performance ranking is implied. Source dates are maintenance evidence, not publication dates. Local validation checks data shape, duplicate identities, and public URL syntax; it does not establish DNS safety, network availability, scientific validity, or security. See [contributing](../../CONTRIBUTING.md) for maintenance commands and field definitions.

## Before adopting an optimizer

Freeze task splits, baseline, quality metrics, token/time budgets, and stopping rules. Isolate hidden answers and evaluators from proposal generation. Record candidate versions and actual loading evidence. Test on unseen tasks and regression cases before promotion, and keep rollback possible. These are editorial evaluation recommendations, not claims that every listed method implements every safeguard.
