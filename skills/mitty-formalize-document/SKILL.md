---
name: mitty-formalize-document
description: Use for source-faithful Lean editions of existing mathematical texts in Mitty, including passage inventory, preservation of commentary, and review of a formalization against the author's derivation.
---

# Formalize a document in Mitty

Work from the requested edition and passage. When the request is for a specification, inventory, or review, deliver that artifact at the requested stage. For the Einsiedler–Wieser corpus, use the edition identity, evidence requirements, and pilot case in the [project specification](../../docs/DOCUMENT_FORMALIZATION.md).

## Read the passage

- Check the edition and locate the passage by PDF page and printed label. Read across page breaks far enough to identify inherited assumptions, referenced definitions and the end of each proof. Mark the boundaries of the assigned passage.
- Compare extracted text with the rendered pages wherever notation or layout carries meaning. Transcribe from the image when the text layer fails. Record the location of any unresolved symbol.
- Inventory the passage in reading order. Split compound claims into addressable subparts and preserve their common hypotheses. Inspect prose, exercise hints, footnotes, captions, figures and displays for additional claims. Attach explanatory text at its original position.

## Translate the argument

1. Record each item's source ID, kind, wording, and dependencies. Keep the original language in adjacent Lean comments. Attribute added interpretations or proofs explicitly.
2. For a definition or claim, write down the intended meaning and elaborate the declaration in the project's pinned environment. Compare the binders, domains, exceptional cases and conclusion with the source before selecting proof lemmas.
3. Reconstruct the printed argument one mathematical step at a time. Use a named intermediate claim or a calculation line where the reader needs to recognize a source step. Automation may discharge its algebra, coercions or bookkeeping. Record the role of any library lemma that supplies mathematical content.
4. If the source cites a later proof, link to its item and keep the exposition in source order even if Lean needs a different compilation order. If the source gives only a hint, retain it and distinguish the steps supplied to finish the proof. When a step fails, isolate the missing obligation at its source locator.

## Review or resume

Compare the Lean text and original pages side by side. Check that each comment is present in context and each mathematical assertion has a declaration or a local proof step. For each printed proof, trace its construction and dependencies through the Lean body.

Replay the complete declaration in the pinned project and inspect its transitive axioms. Apply the project's acceptance policy, including rejection of `sorryAx`. Cite the actual check and its result. If the module or checker is unavailable, record verification as pending.

Return the passage locators, artifact paths, separate results for coverage, statement meaning, proof fidelity and replay, and the next unresolved source item. On resumption, reuse unchanged records and revisit evidence affected by edits. A bounded passage review leaves the rest of the document open.
