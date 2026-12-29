---
name: design-principles
description: Choose or review an engineering design, resolve competing principles, or justify a change or exception. Use for API and data modeling, state, side effects, component boundaries, complexity and scope decisions, including how to test real behavior and check attribution.
---

# Design principles

Start with the failure, user need or cost. Identify what the project must preserve and what improvement would justify the change. Use established project goals when available. If priorities are unclear, distinguish assumptions from requirements.

## Choose the relevant principles

Read only the references that could change this decision. A request naming a former principle goes directly to its reference.

| Decision | Reference |
|---|---|
| What does this change buy us over leaving things alone? | [Justify the change](references/justify-the-change.md) |
| Which concerns should vary independently? | [Simple, not easy](references/simple-not-easy.md) |
| Which details should callers have to understand? | [Hide incidental complexity](references/hide-incidental-complexity.md) |
| Which data is authoritative and what can be derived? | [One authoritative representation](references/one-authoritative-representation.md) |
| How should changing state and historical reads interact? | [Values, not places](references/values-not-places.md) |
| Which attributes belong in which contexts? | [Open information](references/open-information.md) |
| Where should computation meet I/O, time or randomness? | [Pure functions](references/pure-functions.md) |
| How should components exchange work and data? | [Flow and conveyance](references/flow-and-conveyance.md) |
| Which changes belong together? | [Keep changes bounded](references/keep-changes-bounded.md) |
| Which test or benchmark would verify the change? | [Test real behavior](references/test-real-behavior.md) |
| Who established a requirement or made a claim? | [Check attribution](references/check-attribution.md) |
| What justifies departing from a default? | [Pragmatic exceptions](references/pragmatic-exceptions.md) |

## Make the decision

Compare viable options, including the current behavior. For each relevant principle, identify what it protects here. When principles compete, apply pragmatic exceptions. Weigh concrete failure modes, affected users and cost against the project's priorities. Check whether a smaller design can protect both interests.

Explain the recommendation through the principle that changed it, the tradeoff accepted and what would reverse the choice. Scope any exception to its conditions. A performance claim that would decide the outcome calls for empirical research. A recurring exception may warrant a proposed revision for review. Keep existing policy intact until approved.

Keep the explanation proportional. A local choice can take one sentence. Respect the requested scope even if a wider change looks attractive.
