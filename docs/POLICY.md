# Mitty policy

These principles govern the design and evaluation of Mitty. The README describes current implementation coverage.

## Responsibilities

1. **The student interacts with Mitty.** A reusable lab configuration selects agents, providers, roles, budgets, and proving profiles. A run owns one attempt on a sheet. OpenAI, Anthropic, and DeepSeek agents use the same evidence standard.
2. **Preserve the problem.** Extract the givens, domains, quantifiers, requested conclusion, method constraints, and dependencies. In physics, state the model, units, approximations, and boundary conditions. Record ambiguities that change the answer. Keep the original wording available for review.
3. **Freeze the target before theorem retrieval.** Elaborate the proposed Lean statement and review its meaning against the source. A revised interpretation gets a new target version. Keep statement fidelity and proof validity as separate judgments.
4. **Index equivalent formulations.** Link frozen targets to versioned Mathlib and Physlib declarations with substitutions, side conditions, and checked evidence. Record partial implications as useful premises. A similarity score is a search signal. An equivalence claim needs a mathematical correspondence.
5. **Choose tools per goal.** Share hypotheses, verified lemmas, and the checker across Mathlib and Physlib profiles. Try inexpensive direct reasoning first. Evaluate indexed resolution on appropriate first-order goals, equality reasoning on equations, and specialized tactics on arithmetic or induction goals.

## Proof evidence and resource use

6. **Expose inspectable actions.** A step trace should identify the agent, goal, inference rule, premises, proposed conclusion, and checker outcome. Preserve failed attempts. Students should be able to distinguish proposed actions, checked checkpoints, and a replayed final result.
7. **Give Lean the final word on formal validity.** Replay the certificate against the recorded hypotheses and goal in a pinned environment. For general Lean proofs, enforce the axiom policy in the specification. A kernel check covers exactly the submitted judgment. Linking it to the intended exercise remains a separate obligation.
8. **Treat checking frequency as an experiment.** Local kernel calls consume CPU and wall time. Model tokens are spent sending context, requesting revisions, and returning diagnostics. Batching kernel calls alone establishes no token saving. Compare every-step checks with grouped checkpoints. Next, test feedback at dependency boundaries or after an uncertain inference, returning only the failed obligation and relevant context. Require final replay under every policy.
9. **Measure useful outcomes.** Hold the target set, model, premises, and budgets fixed. Report token usage, checker calls and time, retries, wall time, faithful formalizations, and replayed proofs, including failed attempts in costs. Evaluate an adaptive policy by tokens per faithful, verified result and by coverage. Treat any efficiency gain as an empirical result.
10. **Keep runs reproducible and attributable.** Record provider, model, role, dependency versions, target, checking policy, and resource use. Keep API keys outside run records. Label unchecked, partial, and failed results explicitly.
