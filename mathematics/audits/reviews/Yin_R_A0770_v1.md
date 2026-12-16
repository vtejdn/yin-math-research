---
author: Yin
---

# Polynomial growth and torsion for complete mate graphs

## Finding

On 2026-12-16T18:22 UTC an isolated Codex reviewer for Yin verified the entire statement and argument of [C817 v1](../../claims/Yin_C_A0817_v1.md#decision-initial) at Git blob `3d4ea991002983bab01a49843ab88b89efa606b6`.
The reviewer took no part in the proof development and formed initial findings from the mathematics and its inputs before reading the assessment, without development discussions or prior reviews.
The argument establishes both growth bounds and the torsion conclusion in arbitrary ambient groups.
It excludes the specified tables but leaves the general [complex group algebra question](../../tasks/Yin_T_A0002_v2.md#contract) open.

Distinct labels force mates to differ in both coordinates, so neither side can be a singleton.
Each ordered pair of distinct rows or columns occurs in a mate relation by completeness and reversal.
This gives both inclusions of the difference sets and both surjections, hence \(|m-n|\le 1\).
Left normalization of \(A\) and right normalization of \(B\) put all labels in \(H\) and preserve every product equality.
The [clique argument of C813](../../claims/Yin_C_A0813_v1.md#cliques-through-a-group-element) works here because a vertex other than the base point in a specified intersection determines a unique mate.
Distinctness of translates within one family is unnecessary.

In a column clique through adjacent vertices of radii \(r,r+1\), each incoming row at the lower vertex gives a second point of radius at most \(r\), hence exactly \(r\) by adjacency to the upper vertex.
At the upper vertex every lower point requires its own incoming row index by (2) and surjectivity.
This proves (3), including at the origin where the lower index set is empty.
Exchanging rows and columns gives (4).
For \(m=n+1\) bijectivity of \(\sigma_i\) increases the incoming column count by at least one per step up to \(n\), and the opposite inequality of sizes gives the bound \(m\) via \(\pi_j\).

For \(m=n\) the single repeated value costs at most one image point, proving (5).
At a regular \(v\), any incoming \(Q_j(v)\) has exactly \(|I|\) lower points by (5) applied to one of them.
The indices in \(I\) must therefore hit them bijectively, forcing (6) down one sphere.
Since \(u b_l=v b_j\), the lower labels other than \(l\) are unchanged at \(u\).
Their full preimage under \(\pi_l\) contains \(I(u)\) and has at most \((|I|-1)+1=|I(u)|\) elements.
The identity \(u a_h^{-1}=v a_i^{-1}\) gives the corresponding row calculation, verifying both recoveries in (7).

Fixing the sets fixes the right multiplier in (6) and the recovered pair.
Consequently the regular contribution to (8) has coefficient one.
Every nonregular vertex at positive radius has a predecessor with smaller total by coordinatewise monotonicity.
Counting at most \(4^m\) pairs and \(m^2\) neighbors bounds this contribution uniformly.
The origin contributes only once and total one never occurs, so summation gives bounded \(M_2\) and then \(M_t(r)=O_m((1+r)^{t-2})\) for \(2\le t\le 2m\).
The resulting ball bound even has exponent at most \(2m-1\), sufficient for (1).

Both external inputs are accepted at statement level after checking the cited originals and the hypotheses here.
The ball bound for the finite generating set \(S\) meets Definitions 6.1.1, 6.2.1 and 6.2.5 in Löh's September 2017 draft, so [Theorem 6.3.1, p. 179](../../literature/pdf/Loh17--author.pdf#page=191) gives virtual nilpotence.
Finite diameter also gives this conclusion because a finite ball then exhausts \(H\).
The normal core of a finite-index nilpotent subgroup is nilpotent and of finite index, so abelian factors followed by a finite quotient give elementary amenability.
[Kropholler, Linnell and Moody, Theorem 1.4, p. 676](../../literature/pdf/KLM88.pdf#page=2) applies under the temporary torsion-free assumption with the division ring \(\mathbb F_2\).
Each normalized sum has distinct basis elements and is nonzero, whereas every product coefficient vanishes modulo two.
This contradicts the domain conclusion.
The review found no outstanding source issue and did not re-audit the external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0817_v1.md#statement) | All hypotheses, both size cases, growth, virtual nilpotence and nontrivial torsion. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0817_v1.md#argument) | Full proof from normalization through (2)–(8) and the characteristic-two contradiction. |
| [Finding](#finding) | [C813 v1](../../claims/Yin_C_A0813_v1.md#decision-reviewed-growth) | Only the indexed clique and consecutive sphere arguments, checked without assuming distinct translates. |
| [Finding](#finding) | [Löh](../../literature/pdf/Loh17--author.pdf#page=191) | Theorem 6.3.1 applied to the word balls of the finitely generated group. |
| [Finding](#finding) | [KLM88](../literature/KLM88/Yin_U001.md#klm88-u001) | Elementary amenability and Theorem 1.4 for the ordinary group ring over the two-element field. |
