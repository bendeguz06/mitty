# Mitty document formalization

**Draft specification.** This environment has one job. Given an existing mathematical document, produce a Lean edition that a reader can follow alongside the original. Its first corpus is *Analysis I und II*, the 2026/2027 lecture script by Manfred Einsiedler and Andreas Wieser. The unit of work is a source passage. The completion target is the entire document, including unnumbered mathematics and commentary.

## Source and reading order

| Corpus field | Initial choice |
| --- | --- |
| Edition | 7 September 2026, German, 829 PDF pages |
| Local source | `analysis12.pdf`, SHA-256 `99c66464992ffe1f56337f8029a9a97678e186dbe79d7499de4d9ec366514d90` |
| Source coordinates | One-based PDF page, printed page label where present, section, and item or paragraph within that section |
| Formal language | Lean 4, with the toolchain and resolved Mathlib revision recorded for replay |

The inspected PDF renders the mathematics but has no usable text layer on the sampled pages. The rendered page is authoritative for this copy. A transcription may normalize line wraps and typographic hyphenation. Check symbols, superscripts, subscripts, figure labels, and footnotes against the image. Record illegible material at its location and leave it open. Keep other editions under their own identity because pagination, numbering, and arguments can change.

## What a passage produces

Maintain an ordered inventory that accounts for every page, including front matter and appendices. Give each source block a stable identifier within its edition. A block may span pages. A paragraph may contain several mathematical obligations. Retain their reading order and attach each to the phrase or display that supplies it.

| Source content | Lean edition |
| --- | --- |
| Definitions, conventions, notation, and stated axioms | Give the Lean representation and its scope. Represent the script's assumptions as explicit hypotheses or structure fields. Document any identification with a library definition. |
| Theorems, examples, exercises and inline assertions | Record every claim and subpart, including mathematical assertions in remarks, captions and footnotes. Link each to a named declaration or a specific step inside one. Preserve domains, quantifiers, side conditions and existence or uniqueness requirements. |
| Proofs and calculations | Pair the authors' steps with the corresponding Lean expressions, intermediate claims or calculation lines. Link each cited result to its source item, including forward references. |
| Explanations, asides, figure captions and applets | Retain original German wording adjoining the corresponding formal content as Lean comments. Keep diagrams and interactive material addressable by source locator. Capture any mathematical claims they carry. Label editorial clarifications separately. |

The original wording travels with the item, including qualifications such as “falls überhaupt definiert.” A reference to the PDF supplies provenance. The reader should also find the authors' comments at the point where they explain a definition or proof. If the source leaves a proof to the reader, record that fact. A supplied solution is an editorial contribution and carries its own proof provenance.

## Proof fidelity

For each claim, first elaborate the target under the source assumptions and check its meaning against the passage. Then reconstruct the given argument. Preserve the witnesses, case splits, direction of inequalities, induction variable and base case, intermediate estimates, and order of substantive inferences. Lean may require casts, binder changes, or a lemma for a step the authors leave implicit. Make such additions identifiable whenever they introduce mathematical content.

Use Mathlib for the objects the source assumes and for individual operations it performs. For example, a normalization tactic can justify one printed polynomial rearrangement. A library theorem that proves the entire result in one application cannot certify fidelity to a printed induction. When the argument appears to have a gap, record the exact step and missing premise. Keep a proposed repair identifiable and version any resulting change to the target.

## Records and acceptance

A passage record carries its edition and coordinates, source kind, transcription or reference into the preserved text, associated Lean declaration or step, source dependencies, proof provenance, and review evidence. Keep the following judgments independently reportable.

| Judgment | Evidence required |
| --- | --- |
| Coverage | An ordered comparison with the pages accounts for prose, displays, mathematical subparts, and visual material. Unread pages remain visible in the denominator. |
| Statement fidelity | A comparison of the elaborated declaration with the passage accounts for all binders, hypotheses, conclusions and qualifications. |
| Derivation fidelity | For a source proof, the review maps every substantive inference to a Lean step and explains any added mathematics. For an exercise or cited result without a local proof, record its source treatment explicitly. |
| Lean verification | Replay the declaration from the pinned project and audit its transitive axioms under Mitty policy. An open target can have an elaborated statement. Proof acceptance requires replay without admissions or extra axioms. |

Resume by source ID. A changed passage, header, proof, or dependency reopens the affected judgments for that item and its dependents. Keep previous evidence tied to its inputs. A coverage report lists pages inventoried out of total pages, mathematical items identified and verified, source proofs reviewed, commentary accounted for, and outstanding locators. Counts of mathematical items are provisional until page inventory is complete.

A complete edition accounts for all source pages and comments, has a verified Lean representation for each mathematical obligation, and passes fidelity review for each derivation the authors provide. For obligations the authors leave open as exercises, a completed Lean solution must be identified as supplied. Pure commentary is complete when its text and placement have been reviewed.

## Pilot acceptance case

Use §1.1, printed pp. 2–3 (PDF pp. 17–18), to test the design before scaling.

- **Proposition 1.1.** Preserve the conditional assumption that area is defined for the parabolic region and the three stated properties of area. The proposition refers to the region in equation (1.1) on the preceding page. Its proof continues beyond this sample, so the proof record stays open at the page boundary.
- **Applet 1.2.** Preserve the authors' explanation of the finite rectangle visualization and its relation to the unbounded number of rectangles available in the proof. A theorem-only inventory would miss this item.
- **Lemma 1.3.** The proof starts at `n = 1`. In the successor step the authors expand the right side at `n + 1`, regroup to recover the previous right side plus `(n + 1)²`, then use the induction hypothesis. Acceptance requires those steps and the adjacent induction commentary to be traceable. Replacing the induction with a library formula would fail the derivation review even if the statement and proof passed Lean.

The current Mitty CLI stores a sheet and can replay propositional certificates. Implementing this design will require persistent passage records and replay of complete Lean modules. A propositional trace from a lab run cannot establish verification of an analysis theorem.

[Mitty proof policy](POLICY.md) · [Existing verifier specification](SPEC.md) · [Document formalization skill](../skills/mitty-formalize-document/SKILL.md)
