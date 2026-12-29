---
name: project-goals
description: Discover, define, prioritize or revise success criteria for a project or subsystem. Use to resolve unclear objectives, distinguish commitments from assumptions, and connect engineering metrics to user outcomes.
---

# Project goals

Find the outcome the project exists to deliver. Start with the user's request, then check relevant repository guidance, accepted decisions, product docs and existing goal records. Cite the source and scope of each commitment. Flag conflicts and superseded evidence.

Separate agreed goals, observed baselines and proposed targets. Current behavior, a benchmark, a TODO or a contributor's suggestion alone cannot establish project policy. If a missing priority changes the decision, ask the narrow question that resolves it or give conditional recommendations.

## Make success observable

For each material goal, capture what is known and mark gaps explicitly.

- Who benefits, what changes for them and which subsystem contributes?
- What observable check would demonstrate success? Specify workload, metric or pass condition, baseline, target and measurement method where relevant.
- What must remain true even if that measure improves? Record hard constraints, acceptable regressions, priorities and explicit non-goals when supported.
- How could the local metric improve while the project gets worse? Pair it with an end-to-end check.

For example, faster parsing can coexist with slower imports. Measure elapsed time to usable records on a representative file and verify record fidelity. Treat a suggested time budget as a proposal until the owner adopts it.

## Maintain the record

Return the smallest useful set of criteria and their sources. For an authorized documentation change, update the project's existing record in place. If none exists, use a repository-local GOALS.md unless project conventions specify another location. Keep subsystem criteria linked to their parent outcome and preserve unrelated decisions.

When evidence challenges a goal, propose the specific amendment, its rationale and affected tradeoffs for review. Keep proposals separate from adopted goals. For analysis alone, leave files unchanged.
