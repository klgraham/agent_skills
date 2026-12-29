---
name: empirical-research
description: Evaluate an engineering idea, diagnosis, disputed claim, benchmark, test strategy or proposed fix. Use when deciding whether a change works, what explains a result, or whether the evidence warrants adoption.
---

# Empirical research

Frame the decision. Identify the project outcome, constraints and design tradeoff. Choose a decision rule before interpreting results, including correctness and costs that could overturn a local win. Mark provisional assumptions. Use project-goals or design-principles when available if the criteria or tradeoffs need clarification.

Apply these checks in proportion to the uncertainty. Read the linked guidance when the corresponding issue matters. Give one concise recommendation with its basis and limits. Separate reports are unnecessary.

1. **Observe.** Separate measurements you made, supplied results, source claims and missing observations. Check version, workload and coverage before generalizing. For incomplete records or disputed sources, see [Observation](references/observation.md).
2. **Infer.** Tie each consequential conclusion to specific evidence. Identify a plausible alternative that could change the decision and what would distinguish it. For competing explanations or contradictory results, see [Inference](references/inference.md).
3. **Predict.** For a causal claim, trace how the change should affect an observable outcome. Name the invariant it must preserve and predict a signal that could falsify the proposed mechanism. For design hypotheses, see [First principles](references/first-principles.md).
4. **Compare.** Use existing evidence when sufficient. Otherwise run the smallest feasible, representative check within scope. Hold inputs and conditions constant except for the factor under test. Repeat noisy measurements and report variation. For a fix, reproduce the failure and retain a regression check when implementing it.
5. **Verify and decide.** Compare baseline and candidate against each criterion. Challenge the strongest claim against contrary evidence. A measured effect may justify adoption even when its cause remains unknown. Narrow or withdraw unsupported conclusions. Recommend adoption, revision, rejection or keeping current behavior. If still undecided, name the smallest check that could change the decision. See [Verification](references/verification.md) when a caveat might change the verdict.

When design-principles is available, consult its check-attribution reference for disputed sources and test-real-behavior for verification design. A review alone grants no permission to change a system or run a live experiment. Clearly label proposed checks. Give enough detail to reproduce consequential findings, including commands or inputs, conditions and observed outputs.

If a result challenges an established principle or goal, explain the scope of the counterexample and propose a reviewable amendment. One experiment cannot silently change policy.
