---
name: empirical-research
description: Evaluate an engineering idea, disputed claim, benchmark, test strategy or proposed fix using project goals, design principles and reproducible evidence. Use when deciding whether a change works or merits adoption.
---

# Empirical research

Frame the decision and the competing explanations. Identify the relevant project outcome, constraints and design tradeoff. Use project-goals or design-principles when available and the criteria or tradeoffs need clarification. State any provisional assumptions.

When design-principles is available, consult its check-attribution reference for disputed sources and test-real-behavior for verification design.

1. **Predict.** Specify what should change relative to the current behavior and what observation would falsify the claim. Choose a decision rule before interpreting results. Include correctness and costs that could overturn a local win.
2. **Check the evidence.** Trace disputed requirements to the governing source. A sample can demonstrate a choice without requiring it. Distinguish direct evidence, reports and inference. Check applicability to the actual version and workload.
3. **Compare.** Test observable behavior. For a fix, reproduce the failure and retain a regression check when implementing it. Use the smallest representative check that distinguishes the alternatives. Hold inputs, environment and measurement conditions constant. Repeat noisy measurements and report variation. Investigate confounders before attributing cause.
4. **Decide.** Compare baseline and candidate against each deciding criterion. Recommend adoption, revision, rejection or keeping current behavior. If evidence cannot distinguish the options, say what remains unknown and give the smallest check that could change the decision.

Use existing evidence when sufficient. Run feasible checks within the requested scope. A review alone grants no permission to change a system or run a live experiment. Label supplied results, measurements you ran and proposed checks separately. Give enough detail to reproduce consequential findings, including commands or inputs, conditions and observed outputs.

If a result challenges an established principle or goal, explain the scope of the counterexample and propose a reviewable amendment. One experiment cannot silently change policy.
