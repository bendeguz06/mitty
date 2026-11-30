import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Set.Lattice
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/-! Einsiedler–Wieser, Analysis I und II, 7. September 2026.
§1.1 Quadratur der Parabel, S. 2–3. Quellen und Bearbeitungsstand siehe PILOT.md. -/

namespace EinsiedlerWieser.Quadratur

abbrev Region := Set (ℝ × ℝ)

-- (1.1), S. 1. P = {(x,y) ∈ ℝ² | 0 ≤ x ≤ 1, 0 ≤ y ≤ x²}.
def parabolicRegion : Region :=
  {p | 0 ≤ p.1 ∧ p.1 ≤ 1 ∧ 0 ≤ p.2 ∧ p.2 ≤ p.1 ^ 2}

/- Natürlich ist die Berechnung des Flächeninhalts von P keine Herausforderung und innerhalb
von Sekunden möglich, wenn wir das bestimmte (Riemann-) Integral und die dazugehörigen
Rechenregeln verwenden. Wir wollen dies jedoch nicht als bekannt voraussetzen, da wir das
Integral erst in etwa einem Monat einführen und verstehen werden.

Genau genommen müssen wir uns vor der Berechnung folgende fundamentale Frage stellen:

Was ist eigentlich ein Flächeninhalt?

Wenn wir diese Frage nicht genau beantworten können, dann können wir eigentlich nicht wissen,
was es bedeutet, den Flächeninhalt von P zu berechnen. Deswegen relativieren wir unser Ziel in
folgender Weise – eine Proposition ist ein mathematischer Satz, also eine mathematische Aussage,
mittlerer Bedeutung:

Proposition 1.1 (Flächeninhalt unter der Parabel). Angenommen es gibt einen Begriff eines
Flächeninhalts für Bereiche in ℝ², der folgende Eigenschaften erfüllt:

• Der Flächeninhalt des sogenannten abgeschlossenen Rechtecks
  [a,b] × [c,d] = {(x,y) ∈ ℝ² | a ≤ x ≤ b, c ≤ y ≤ d}
  und des sogenannten offenen Rechtecks
  (a,b) × (c,d) = {(x,y) ∈ ℝ² | a < x < b, c < y < d}
  ist gleich (b − a)(d − c), wobei a,b,c,d reelle Zahlen sind mit a ≤ b, c ≤ d. -/

def closedRect (a b c d : ℝ) : Region := {p | a ≤ p.1 ∧ p.1 ≤ b ∧ c ≤ p.2 ∧ p.2 ≤ d}
def openRect (a b c d : ℝ) : Region := {p | a < p.1 ∧ p.1 < b ∧ c < p.2 ∧ p.2 < d}

-- Redaktion: "none" lässt den Flächeninhalt undefiniert.
structure Area where
  value : Region → Option ℝ
  closed_rect (a b c d : ℝ) : a ≤ b → c ≤ d →
    value (closedRect a b c d) = some ((b - a) * (d - c))
  open_rect (a b c d : ℝ) : a ≤ b → c ≤ d →
    value (openRect a b c d) = some ((b - a) * (d - c))
  /- Falls G ein Bereich in ℝ² ist und F ein in G enthaltener Bereich ist, dann ist der
  Flächeninhalt von F kleiner oder gleich dem Flächeninhalt von G. -/
  mono {F G : Region} {s t : ℝ} : F ⊆ G → value F = some s → value G = some t → s ≤ t
  /- Für Bereiche F,G in ℝ² ohne gemeinsame Punkte ist der Flächeninhalt des vereinigten
  Bereiches F ∪ G die Summe der Flächeninhalte von F und G. -/
  union_disjoint {F G : Region} {s t : ℝ} : Disjoint F G →
    value F = some s → value G = some t → value (F ∪ G) = some (s + t)

/- Dann ist der Flächeninhalt von P wie in Gleichung (1.1) (falls überhaupt definiert) gleich ⅓. -/

-- Redaktion: Aussage als Proposition. Der Beweis reicht über die Pilotseiten hinaus.
def proposition_1_1 : Prop :=
  ∀ (area : Area) (I : ℝ), area.value parabolicRegion = some I → I = 1 / 3

/- In anderen Worten: wir haben die Frage, ob es einen Begriff des Flächeninhalts gibt und für
welche Bereiche dieser definiert ist, offengelassen, wollen aber zeigen, dass ⅓ der einzige
“vernünftige” Wert für den Flächeninhalt von P darstellt. Die Idee unseres Beweises wird auch
im folgenden Applet dargestellt.

Applet 1.2 (Abschätzung eines Flächeninhaltes). Wir verwenden jeweils bis zu 1000 Rechtecke
um den Flächeninhalt von unten und von oben abzuschätzen. Im Beweis unten werden wir aber
unbegrenzt viele Rechtecke verwenden und können damit den Flächeninhalt ohne jegliche
Unschärfe genau bestimmen.

Für den Beweis von Proposition 1.1 benötigen wir ein Lemma (auch Hilfssatz genannt):

Lemma 1.3 (Summenformel mittels Induktion). Sei n ≥ 1 eine natürliche Zahl. Dann gilt

1² + 2² + ⋯ + (n − 1)² + n² = n³/3 + n²/2 + n/6.   (1.2) -/

theorem lemma_1_3 (n : ℕ) (hn : 1 ≤ n) :
    (∑ i ∈ Finset.range n, ((i : ℝ) + 1) ^ 2) =
      (n : ℝ) ^ 3 / 3 + (n : ℝ) ^ 2 / 2 + (n : ℝ) / 6 := by
  /- Beweis (mittels vollständiger Induktion). Für n = 1 ist die linke Seite von Gleichung
  (1.2) gleich 1 und die rechte Seite gleich ⅓ + ½ + ⅙ = 1. Also stimmt Gleichung (1.2)
  für n = 1. Dieser Beweisschritt wird Induktionsanfang genannt. -/
  induction n, hn using Nat.le_induction with
  | base => norm_num
  | succ n _ ih =>
    /- Angenommen wir wissen bereits, dass Gleichung (1.2) für die natürliche Zahl n gilt. Wir
    wollen nun zeigen, dass daraus folgt, dass Gleichung (1.2) auch für n + 1 gilt. Hierzu
    beginnen wir mit der rechten Seite von Gleichung (1.2) für n + 1 und erhalten -/
    rw [Finset.sum_range_succ, Nat.cast_succ]
    symm
    calc
      ((n : ℝ) + 1)^3 / 3 + (n + 1 : ℝ)^2 / 2 + (n + 1 : ℝ) / 6 =
          (n^3 + 3*n^2 + 3*n + 1 : ℝ) / 3 + (n^2 + 2*n + 1 : ℝ) / 2 +
            (n + 1 : ℝ) / 6 := by ring
      _ = (n : ℝ)^3 / 3 + n^2 + n + 1/3 + n^2/2 + n + 1/2 + n/6 + 1/6 := by ring
      _ = ((n : ℝ)^3 / 3 + n^2 / 2 + n/6) + (n^2 + 2*n + 1) := by ring
      /- durch geschicktes Umformen, Umordnen und Zusammenfassen gewisser Terme. Der erste
      Klammerausdruck in der letzten Zeile ist nun genau die rechte Seite der Gleichung (1.2)
      (die wir für n als bekannt angenommen haben). Der zweite Klammerausdruck ist genau
      (n + 1)², weswegen wir -/
      _ = (∑ i ∈ Finset.range n, ((i : ℝ) + 1)^2) + (n + 1 : ℝ)^2 := by rw [ih]; ring
      /- gezeigt haben. Dieser Beweisschritt wird Induktionsschritt genannt. -/

/- Es folgt, dass Gleichung (1.2) wegen dem Induktionsanfang für n = 1 stimmt und daher auch
für n = 2 wegen dem Induktionsschritt und weiter für n = 3 wieder wegen dem Induktionsschritt.
Fährt man so weiter, erhält man (1.2) für jede natürliche Zahl. Wir sagen, dass Gleichung (1.2)
mittels vollständiger Induktion für alle natürlichen Zahlen n ≥ 1 folgt. Des Weiteren deuten wir
das Ende des Beweises mit einem kleinen Quadrat an. □

Beweis von Proposition 1.1. Wir nehmen an, dass es einen Begriff des Flächeninhalts mit
den Eigenschaften in der Proposition gibt und dieser für P definiert ist. Angenommen I ist
der Flächeninhalt von P. Wir überdecken P für eine gegebene natürliche Zahl n ≥ 1 mit
Rechtecken wie in Figur 1.2. -/

def upperRect (n i : ℕ) : Region :=
  closedRect ((i : ℝ) / n) (((i : ℝ) + 1) / n) 0 ((((i : ℝ) + 1) / n)^2)

-- Redaktion: Hilfsschritt zur Figur. Die n abgeschlossenen Einheitsintervalle überdecken [0,n].
private theorem exists_cell (n : ℕ) (hn : 1 ≤ n) (t : ℝ) (ht : 0 ≤ t) (htn : t ≤ n) :
    ∃ i : ℕ, i < n ∧ (i : ℝ) ≤ t ∧ t ≤ (i : ℝ) + 1 := by
  induction n, hn using Nat.le_induction with
  | base => exact ⟨0, by decide, by simpa using ht, by simpa using htn⟩
  | succ n _ ih =>
    by_cases h : t ≤ n
    · obtain ⟨i, hi, hlo, hhi⟩ := ih h
      exact ⟨i, Nat.lt.step hi, hlo, hhi⟩
    · exact ⟨n, Nat.lt_succ_self _, le_of_not_ge h, by simpa using htn⟩

theorem upper_cover (n : ℕ) (hn : 1 ≤ n) :
    parabolicRegion ⊆ ⋃ i : Fin n, upperRect n i.val := by
  intro p hp
  obtain ⟨hx, hx1, hy, hy2⟩ := hp
  have hn' : (0 : ℝ) < n := by exact_mod_cast (show 0 < n from hn)
  obtain ⟨i, hi, hlo, hhi⟩ := exists_cell n hn (p.1 * n)
    (mul_nonneg hx hn'.le) (by simpa using mul_le_mul_of_nonneg_right hx1 hn'.le)
  have hr : p.1 ≤ ((i : ℝ) + 1) / n := (le_div_iff₀ hn').2 hhi
  apply Set.mem_iUnion.2
  exact ⟨⟨i, hi⟩, (div_le_iff₀ hn').2 hlo, hr, hy, hy2.trans (pow_le_pow_left₀ hx hr 2)⟩

/- Figur 1.2: Die Überdeckung von P mit Rechtecken für n = 10. -/

end EinsiedlerWieser.Quadratur
