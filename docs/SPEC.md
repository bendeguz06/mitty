# Mitty — an automated theorem proving agent for mathematics and physics

This document records the earlier sheet-lab design. [ROADMAP.md](ROADMAP.md) governs current research milestones.

Mitty is an automated theorem proving (ATP) agent. Its core task is to translate exercises into faithful Lean 4 goals, discover proofs, and verify them. Its input is a physics or mathematics problem sheet from an ETH Zürich bachelor's course. It reads the sheet, works through each exercise, and returns numbered solutions in the sheet's notation. It chooses the model or proof method, carries out calculations, and uses Mathlib and Physlib to formalize theorems and check derivations. The student can ask how a step follows, correct an assumption, or ask for another method.

The research question is how much time and computation Mitty needs to deliver a correct, worked solution. A strategy that finds proofs quickly but formalizes the wrong question has failed the exercise.

## Logical steps and proof search

All proving agents work against the same frozen Lean goal. Define their shared inference vocabulary before assigning agent roles. The first supported fragment is classical, many-sorted first-order logic with equality. Each recorded inference identifies its rule, parent steps, local context, substitutions, and conclusion. The final proof must replay against the original Lean target.

| Rule family | Permitted step |
| --- | --- |
| Assumption, truth, conversion | Use a hypothesis in scope, introduce `True`, or change a term to a definitionally equal one. |
| Implication | Introduce `P → Q` by deriving `Q` under a temporary assumption `P`. Eliminate it by modus ponens: given `h : P → Q` and `p : P`, the Lean term `h p` proves `Q`. |
| Conjunction and disjunction | To prove a conjunction, prove both components; either component can then be projected. To prove a disjunction, prove either alternative. To use it by cases, derive the same conclusion in both branches. |
| Biconditional | Prove both directions to introduce `P ↔ Q`. Use either direction to transport a proof. |
| Negation and contradiction | Interpret `¬P` as `P → False`. A contradiction closes a branch. Classical refutation of `G` discharges the assumption `¬G` after deriving `False`. |
| Quantifiers | Prove a universal claim for an arbitrary fresh variable, or instantiate it with a well-typed term. Introduce an existential with a witness and its proof. Eliminate it using a fresh witness whose identity cannot escape into the conclusion. |
| Equality | Use reflexivity, symmetry, transitivity, congruence, and substitution of equals. Log the position and direction of each rewrite. |
| Binary resolution | From clauses `C ∨ L` and `D ∨ ¬K`, infer `(C ∨ D)σ` when `σ` unifies the atoms `L` and `K`. Rename parent variables apart first and respect their sorts. The empty clause represents contradiction. |
| Factoring | Within one clause, unify two literals of the same polarity, apply the substitution to the entire clause, and merge the duplicates. |
| Equality in clause search | For equality-heavy goals, add ordered superposition (replace a unifiable subterm using an equality), equality resolution, and equality factoring. Record term order, selected literals, positions, and substitutions so the step can be checked. |

Named patterns such as modus tollens and chaining implications can expand into these steps. Induction, extensionality, and arithmetic normalization can enter through Lean recursors, library lemmas, or tactics that produce checked proofs. [Lean logical connectives](https://lean-lang.org/doc/reference/latest/Basic-Propositions/Logical-Connectives/) · [Lean superposition prover design](https://lean-lang.org/papers/tactic.pdf)

### Resolution as the first proof-search hypothesis

The leading hypothesis is that indexed resolution will help when a proof needs to combine several quantified premises. Once the planner identifies a first-order subgoal, select relevant premises, add the negated goal, and convert to clauses. Track the Lean origin of every clause and justify preprocessing, including fresh witnesses introduced during Skolemization. Use a literal index to find possible resolution partners and unification to test them. This index serves a different query from the equivalent-formulation index, which retrieves alternative statements of the whole target.

For example, suppose the premises are `∀ x, P x → Q x` and `P a`, and the goal is `Q a`. The clauses are `¬P(x) ∨ Q(x)`, `P(a)`, and the negated goal `¬Q(a)`. Resolve the first two with `x := a` to obtain `Q(a)`. Resolving with the third gives the empty clause. In Lean the same argument has the direct proof term `h a hp`, where `h` and `hp` are the two premises. Use this case to check reconstruction and to measure the overhead of clause search on an easy goal.

Start with cheap direct application, then try bounded resolution where appropriate. Preserve a checked route back from any refutation to the original goal. For the proof-search experiment, give direct Lean search and resolution the same frozen targets, premises, hardware, and budgets. Compare verified solves, elapsed time through replay, and CPU per verified solve including failures. Break out implication chains, equality-heavy goals, and arithmetic or induction controls. Use the results to decide which goals should invoke resolution. The 20-exercise text-to-statement milestone below can be evaluated independently.

## First milestone — from problem text to a Lean statement

Given free-form text about a problem, identify exactly what the author asks and express it as a well-typed Lean 4 proposition. The deliverable is the statement paired with its interpretation in ordinary mathematical language. A second deliverable is a searchable index linking each target to equivalent formulations in the pinned libraries. General proof search begins in a later milestone.

1. **Extract the task.** Keep the source passage for each requested conclusion. Distinguish supplied facts, definitions, and notation from what must be shown or found. Resolve references such as “this map” from the surrounding text. Preserve shared assumptions and the order of dependent subparts.
2. **Recover the mathematical structure.** Identify the objects, their types and domains, the order of quantifiers, hypotheses, and conclusion. Preserve distinctions such as existence versus uniqueness and strict versus weak bounds. For “find” questions, record the requested unknown and the condition a proposed answer must satisfy. For example, “find all roots” calls for a characterization in both directions.
3. **Build the Lean target.** Choose library representations that match the source and name the imports they require. Construct the proposition from the source using the required library types and definitions. Freeze this target before searching for equivalent theorem statements. Record method constraints such as “by induction” alongside the target for the later solver.
4. **Validate the translation.** Elaborate the complete proposition in the pinned environment. Render the elaborated binders, hypotheses, and conclusion back into mathematical language and compare them with the source. Successful elaboration establishes well-typedness. Fidelity requires a separate check against what the exercise actually asks.
5. **Handle incomplete inputs.** If a missing domain or referent changes the meaning, report the unresolved detail and ask a focused question. If the text contains no identifiable task, report that outcome. Keep any unambiguous subparts.

**Example.** “Let `f` map the real numbers to themselves. Show that if `f` is injective and `f (f x) = f x` for every real `x`, then `f` fixes every real number.” The source gives injectivity and idempotence as hypotheses. The requested conclusion is that every point is fixed. The proposed Lean artifact is a named proposition whose body contains the complete statement.

```lean
import Mathlib

def injectiveIdempotentFixesPoints : Prop :=
  ∀ f : ℝ → ℝ, Function.Injective f →
    (∀ x : ℝ, f (f x) = f x) → ∀ x : ℝ, f x = x
```

**Acceptance.** Starting from text alone, return the source span, extracted task, imports, Lean proposition, and elaboration status for each part. Evaluate against reviewed examples that include paraphrases, irrelevant context, and small changes in meaning. In the example above, replacing “every” in the conclusion with “at least one” must change the final universal quantifier to an existential one. Accept equivalent Lean expressions. Count type correctness, semantic fidelity, and correct handling of ambiguity separately.

### Index of equivalent formulations

Indexing equivalent formulations is a core part of the first milestone. Given a frozen target, Mitty should find the same mathematical claim expressed in different notation and let a later exercise reuse the verified correspondence. Index Mathlib and Physlib declarations by qualified name, elaborated type, structural features (binders, hypotheses, conclusion, and head symbols), and library revision. Preserve the original declaration alongside its search representation.

Query the index with the frozen target and return ranked candidates. For each candidate, record the substitution, any required side conditions, and the evidence for the match. Accept a definitional match after Lean checks it under the source assumptions. For a reformulation, require a checked correspondence that maps the hypotheses and conclusions in both directions under the stated interpretation. Review the correspondence for mathematical meaning: two independently provable closed propositions can have a trivial proof of logical equivalence. A ranking score or such a proof alone cannot establish that they express the same exercise.

Store verified links against both target and declaration so either can be used for lookup. Keep one-way implications as related lemmas. A bound on speed, for instance, helps with a maximum-speed problem but omits attainment. If retrieval finds no verified equivalent, retain the target and record that outcome. Recheck links when the target or library revision changes.

### First experiment — 20 exercises from course sheets

Select 20 exercises from the student's actual mathematics and physics sheets and record their source locations. Before running Mitty, manually write and review a reference Lean statement for each part. Annotate known equivalent declarations where available and include examples with plausible partial matches. Add paired variants that change one mathematical requirement, such as “every” to “some,” and score those variants separately from the original 20. Keep the references and annotations out of the search index.

Give Mitty only the source text and its shared sheet context. Score elaboration and semantic fidelity separately. For targets with known equivalents, report how often a reviewed equivalent appears among the first five results. Inspect newly discovered matches and count false equivalences, including missing side conditions. Report elapsed time and total CPU per faithful statement, including failed attempts, plus index build cost and per-query latency. Use the same frozen targets to compare retrieval methods so a translation change cannot masquerade as a retrieval gain.

## What the student receives

Accept a PDF, image, pasted text, or LaTeX sheet, including German and English prompts. Preserve numbering, diagrams, definitions, and shared hypotheses across subparts. Respect instructions such as “derive from Newton's law,” “prove by induction,” or “give the result to three significant figures.”

For each part, return the requested answer and enough intermediate reasoning to reproduce it. A proof exercise gets a proof. A calculation gets its formula, substitution, units where applicable, and final value. A qualitative question gets a physical explanation tied to the model. Link formalized claims to replayable Lean declarations. Identify which results rely on a physical assumption, numerical approximation, or reading of a figure. Show outstanding work beside the affected part so the student can still use completed parts.

## How the agent solves a sheet

1. **Interpret.** Extract each question, its requested deliverable, known quantities, constraints, and dependencies on earlier parts. Use captions, axis labels, and the original notation. If an unreadable value matters, solve symbolically where possible and ask for the missing value only when it changes the requested answer.
2. **Plan and act.** Choose a strategy for each part. For a physics exercise this can mean drawing a free-body diagram, choosing coordinates, applying a physical law, and solving the resulting equations. For a mathematics exercise it can mean constructing an example, finding a counterexample, or decomposing a proof into lemmas. Retrieve relevant library declarations and use symbolic or numerical computation when it advances the solution.
3. **Formalize and check.** Translate theorem statements and exact derivations into Lean with the original domains, hypotheses, and conclusions. Express model laws explicitly. Use Mathlib for mathematics and Physlib for physical models and results. Check that each formal statement answers the corresponding part, including any required method. For a rounded answer, check the exact expression or an error bound and record the rounding step.
4. **Revise.** Use Lean diagnostics, dimensional consistency, initial or boundary conditions, and limiting cases to locate errors. Try another derivation or prove a missing lemma within the run budget. Keep partial progress when a part remains unresolved and continue independent parts.
5. **Explain and follow up.** Assemble the solution under the original exercise numbers. Retain the links between source, assumptions, intermediate results, answer, and proof. When the student corrects a premise, recompute the affected parts and identify conclusions that change. Routine proof search proceeds without requiring the student to author or approve each Lean statement.

## Representative exercises

| Sheet prompt | Expected solution |
| --- | --- |
| Prove that the kernel of a linear map is a subspace. | Identify the scalar field and spaces, show closure under zero, addition, and scalar multiplication, and check those obligations in Lean. |
| A block of mass 2 kg is released from rest 0.10 m from equilibrium on an ideal horizontal spring of stiffness 50 N/m. Find its maximum speed. | With no dissipation, equate the initial spring energy to the kinetic energy at equilibrium. Derive the speed, substitute the data, and give the result in m/s. |
| Prove that the energy of a solution to the oscillator equation is constant. | State regularity and parameter assumptions, differentiate the energy, use the equation of motion, and infer constancy on the time interval. Tie the derivation to the corresponding Physlib model. |

**Worked physics target.** For the block, conservation gives `m v² / 2 + k x² / 2 = k A² / 2`. Positive mass and stiffness give the bound `|v| ≤ |A| √(k/m)`. To establish a *maximum*, Mitty must also show that the motion reaches equilibrium. For release from rest, `x(t) = A cos(√(k/m) t)` reaches zero at the first quarter-period. Thus the maximum speed is `0.10 × √(50/2) = 0.50 m/s`. The answer should distinguish the ideal-spring assumption, the bound, and its attainment. Physlib supplies oscillator definitions and energy results that the prover can reuse. [Physlib harmonic oscillator](https://github.com/leanprover-community/physlib/blob/master/Physlib/ClassicalMechanics/HarmonicOscillator/Basic.lean)

## Goal-level proving profiles

Maintain one agent on the main branch. Each proof goal carries a profile that controls premise retrieval and tactic selection. The planner, local hypotheses, accepted intermediate lemmas, verifier, and resource accounting are shared across profiles.

| Profile | When and how to use it |
| --- | --- |
| `mathlib` | Retrieve Mathlib definitions and lemmas for mathematical goals, including algebraic or analytic steps inside a physics derivation. |
| `physlib` | Retrieve from Physlib and Mathlib when a step needs a physical model, its governing equations, or a theorem about that model. Record the modeling assumptions with the goal. |

By default, select the profile for each goal from its statement and context. In the spring exercise, the agent can use the Physlib profile to establish energy conservation and pass that equality to a Mathlib arithmetic goal. A user can force either profile with `--profile mathlib` or `--profile physlib`. Record the chosen profile for every attempt. For a controlled comparison of premise retrieval, hold the Lean target, imports, tactics, seeds, and total budget fixed and vary only the libraries searched. Report verified solves, elapsed time, and CPU cost for each profile. Use short-lived Git branches for individual experiments.

## Lean environment and proof acceptance

Use one Lake project with a pinned Physlib revision, its compatible Mathlib revision, and a matching Lean toolchain. Commit the resolved manifest. Make both libraries available from the first release and import the modules each problem needs. Physlib incorporates PhysLean, formerly HepLean, and Lean-QuantumInfo. [Physlib project history](https://github.com/leanprover-community/physlib#citing-the-project) · [Physlib dependency configuration](https://github.com/leanprover-community/physlib/blob/master/lakefile.toml) · [Mathlib](https://github.com/leanprover-community/mathlib4)

Store each target's source part, interpretation, hypotheses, Lean declaration header, and allowed imports. Search strategies produce proof bodies against that header. The verifier reconstructs the declaration, checks it in a fresh Lean process, and audits its transitive axioms against `propext`, `Classical.choice`, and `Quot.sound`. A proof that changes the target, depends on `sorryAx`, or introduces an unapproved axiom fails verification. A corrected interpretation creates a new target version. Replay an accepted proof from the pinned environment with model and search services disabled. [Lean reference on axioms](https://lean-lang.org/doc/reference/latest/Axioms/)

## Experiments in time and compute

Measure two tasks. **End-to-end solving** starts with the original sheet and ends with the delivered worked solutions. **Proof search** starts with a fixed Lean target and ends with verified replay or a recorded failure. Both use the same verifier. Recording both makes it possible to tell whether a faster prover improves the student's total wait.

- **Pilot corpus.** Aim for 24 subparts from physics, mathematics, and exercises combining both. Include proofs, derivations, numerical answers, and physical interpretation. Keep related sheets and variants of an exercise in the same development or held-out split. Keep reference solutions, grading rubrics, and held-out proofs outside the agent's search environment.
- **Baseline and first experiment.** Hold the sheet parser, planner, model, and checker fixed. Compare a bounded tactic schedule using direct application, simplification, arithmetic, and general search against the same schedule preceded by ranked retrieval from Mathlib and Physlib. Tune retrieval depth on development sheets. Later experiments can change the planner, symbolic tools, or allocation of time across subparts through the same evaluation.
- **Fair comparison.** Pin toolchain, libraries, model, hardware, cache state, and seeds. Set the sheet-level wall-time and compute limits before running either strategy. For isolated proof search, start with one CPU core, 30 seconds elapsed including replay, and 4 GiB RAM per target. Pair runs on identical inputs. Count parsing, model calls, tool execution, retries, failed branches, and verification in end-to-end totals. Record index construction separately and include it in cold-start totals.
- **Scoring.** Grade each original subpart against a rubric covering the requested answer, reasoning, assumptions, units or precision, and method where specified. Record complete sheets, correct subparts, faithful formalizations, and kernel-verified targets. For computations report elapsed time, process-tree CPU-seconds, peak memory, and model tokens or accelerator time when used. Report resource cost per correct subpart including failed attempts, paired timings on commonly solved parts, and gains or regressions by subject.
- **Decision.** Prefer a method that solves more correctly at the same resource budget, or preserves solution quality while reducing time or compute. Report trade-offs directly when a faster method spends more compute or loses solutions.

## User interface and release checks

The primary interaction is “solve this sheet.” A local command offers the same workflow and writes a readable solution plus its Lean sources. The following examples specify the intended interface.

```sh
mitty solve sheet.pdf --out solutions/
mitty replay solutions/
mitty bench sheets-pilot --strategies baseline,ranked
```

The first release is ready when a student can submit ordinary physics and mathematics sheets, receive worked answers without preparing Lean inputs, and replay the formalized theorems from a clean checkout. Demonstrate a multipart sheet where a later part uses an earlier result, a request to explain one step, and a correction that changes a downstream answer. Demonstrate automatic profile selection across two steps of a physics derivation and replay both results. Repeat a fixed target under each forced profile and inspect its recorded costs. Test that the checker rejects an admitted proof and that an exhausted proof budget yields a clearly identified open claim. Deliver paired baseline and experimental results with their run configurations, including failures.
