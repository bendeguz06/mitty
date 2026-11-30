# §1.1 Quadratur der Parabel

**Pilot result.** Two of 829 PDF pages inventoried. One complete source proof and one geometric step checked in Lean. Proposition 1.1 has an elaborated target and an open proof.

**Edition.** Manfred Einsiedler and Andreas Wieser, *Analysis I und II*, 7 September 2026. The primary copy and its digest are recorded in the [project specification](../../docs/DOCUMENT_FORMALIZATION.md). Printed pp. 2–3 are PDF pp. 17–18. For equation (1.1) only, PDF p. 16 rendered blank in the primary copy. The definition was read from PDF p. 16 in the same dated edition in `analysis_1_2.pdf`, SHA-256 `95048cd6b4696f53c0b52da1657e82c14a74c723ccf62409e7bbd688c032633d`. PDF p. 19 was inspected to identify where the proof continues. These two context pages are outside the inventory count.

## Passage inventory

IDs below belong to the September 2026 edition. The [Lean module](EinsiedlerWieser/Quadratur.lean) follows the printed order and retains German prose inline. Equation and fraction typography is normalized. Comments marked *Redaktion* identify added explanations.

| ID | Printed location | Source and corresponding Lean artifact | Review |
| --- | --- | --- | --- |
| 1.1/intro-area | p. 2, opening paragraphs | Comments on Riemann integration, the question about area, and the meaning of “Proposition” | Wording and placement reviewed. Integration is mentioned as motivation. |
| 1.1/prop-1.1 | p. 2, three bullets and conclusion | `closedRect`, `openRect`, `Area`, `proposition_1_1`. Depends on `parabolicRegion` from (1.1). | Statement reviewed and elaborated. Rectangle endpoints may coincide. The area function is partial. Disjoint regions with defined areas have a union with their summed area. The conclusion applies whenever the area's value on P exists. Proof open. |
| 1.1/applet-1.2 | p. 2, interpretation and applet | The comments retain uniqueness, the applet title, bounds from above and below, and the limit of 1000 rectangles **per visualization**. | Prose reviewed. Figure and applet references use their printed locators. The exact mathematical conclusion points to Proposition 1.1. The actual upper and lower estimates occur on p. 4 and remain open. |
| 1.1/lemma-1.3 | pp. 2–3, introduction, (1.2), proof and closing commentary | `lemma_1_3` sums `(i + 1)²` for natural indices `i` from 0 through `n − 1`, in ℝ. | Statement and proof reviewed. Induction starts at 1. The three displayed rearrangements are separate calculation lines. The last line substitutes the induction hypothesis and recovers the next square. Lean replay passed. |
| 1.1/prop-1.1/cover | p. 3, beginning of proof | The proof fixes the area value I and covers P for each positive n. `upperRect` defines the rectangles. `upper_cover` proves their union contains P. | Step reviewed and checked. The private helper `exists_cell` supplies the subdivision detail implicit in the figure. Each right endpoint bounds x and hence x². The cover itself needs no area assumption. |
| 1.1/fig-1.2 | p. 3, bottom | Original caption beside `upper_cover`. The illustrated case sets n to 10, with x-axis endpoints 0 and 1. The image is on PDF p. 18. | Caption and geometric interpretation reviewed. |

## Replay

Run from the directory containing this file with Lean 4.24.0. The Lake manifest pins Mathlib at `f897ebcf72cd16f89ab4577d0c826cd14afaafc7` and records its transitive dependencies.

```sh
lake build
lake env lean --stdin <<'LEAN'
import EinsiedlerWieser.Quadratur
#check EinsiedlerWieser.Quadratur.proposition_1_1
#print axioms EinsiedlerWieser.Quadratur.lemma_1_3
#print axioms EinsiedlerWieser.Quadratur.upper_cover
LEAN
```

The build succeeded. The fresh Lean process reported exactly `propext`, `Classical.choice`, and `Quot.sound` for each proof. The type of `proposition_1_1` is `Prop`. Its declaration defines the statement and supplies no proof of the area formula.

**Resume at printed p. 4, PDF p. 19.** The next obligation is the upper area bound from the rectangle cover. Adjacent closed rectangles share edges, while the stated additivity axiom requires disjoint sets. The authors explicitly ask why the shared segments can be ignored. Account for this step before combining rectangle areas.
