---
author: Yin
---

# The second spectral argument for four labels per column part

## Finding

At 2026-12-16T19:45 UTC an independent agent for Yin found the whole statement and proof of [C828 v1](../../claims/Yin_C_A0828_v1.md#decision-initial) valid at Git blob `bfd51bfece60a96116c959023daaae0ad10d7270`.
The reviewer had no role in developing the proof and received the fixed mathematics and the review scope without development discussions or author defenses.
The reviewer formed and reported the initial findings before consulting the assessments and [R747](Yin_R_A0747_v1.md#finding) on the underlying spectral result.
The proof assumes pair fibers, spectral equality and a complete row graph.
The general [zero-divisor question](../../tasks/Yin_T_A0002_v2.md#contract) remains open.

### The first restriction

C827 supplies \(t\ge4\) and a repeated direction.
At \(t=4\), C818 gives \(2\le k\le5\).
For \(k=2\) the opposite edges in the four-row graph have equal weights by the degree equations.
Two zero eigenvalues would require two weights of four out of a total of eight, contradicting positivity of the third.
The nullity bound of C795 applies here without a global minimum on the support sizes.

For \(3\le k\le5\), the common maximum after deletion in C819 yields a direction present in every part.
The unit vectors in any repeated part sum to zero, so that part has two copies of each sign of this direction.
With \(0<b<k\) repeated parts, both \(k+b-2\) and \(k-b\) are strictly below \(k+b-1\), contradicting the common maximum.
Thus every part repeats and C819 (3) forces precisely the same two signs throughout.
The four zero sums give the stated degrees.
The identity label and a generator interchanging the signs give both types of row edges, and equal margins give all four incidences.
C826 (2) keeps exactly the meetings within each outer state.
Extension by zero preserves centering, so the two rescaled principal submatrices remain nonpositive there.

### The six potentials and equality

For each middle state, at least four rows share two possible first states.
Two labels with common endpoints force invariance of the middle potential under a nonidentity quotient, whose infinite orbits force that potential to vanish.
Incidence then kills the four outer potentials.
Using the same normalized Følner indicator at all six positions gives domain norm \(\sqrt6\) and images tending to zero.
Thus for the map \(L\) the spectral projection of \(L^*L\) on every \((0,\epsilon]\) is nonzero.
On that subspace \(\|L^*Lh\|^2\le\epsilon\|Lh\|^2\), giving the required adjoint estimate after normalization.

The components of the adjoint at a first, middle and last state \(x,s,d\) are respectively
\[
  \tfrac12\mathbb E[F\mid x],\qquad
  \tfrac12\big(\mathbb E[G\mid s]-\mathbb E[P'\mid s]\big),\qquad
  -\tfrac12\mathbb E[D'\mid d].
\]
The factor \(1/2\) comes from the uniform margins on states even though \(M\ne N\).
The range telescopes on retained mates since the outer states agree.
Finite positive list weights bound all entries, so countability gives a common Gram limit of their translates preserving the identities and norm one.

Given the middle state the cell law is a product, giving the cross term \(2W\) in \(S\).
For each outer state the pair law gives equal weight to its two endpoints, so \(TT^*=(I+R)/2\) and the squared norm bound on centered functions is \(1/2\).
The outer means have mean squared norm at most \(W\) by averaging isometric images of \(w_s\).
Adding the two estimates gives \(A+B+6W\le A+B+3W\).
Hence \(W=0\) and equality holds at every outer state, since the deficits are nonnegative and all states have positive weight.
The positive operator \(I/2-T^*T\) therefore kills the centered pair list there.
This gives both swaps in (3) and the two walk kernel equations.

### Symmetry and counting

Each last-state pair within a part has zero sum by subtracting its complement from the total.
For fixed \(j\) the other columns at that state outside its part occur once each as mates, so deletion carries this symmetry to \(P'\).
For \(F\), nonpositivity on the full centered space turns the vanishing quadratic form of the zero extension into a kernel equation.
The cross-state weights \(r_{hi}-1\) are nonnegative and sum to \(n-N-M=2\) at both ends.
Thus each equation pairs opposite vectors and each entry appears twice across the equations, proving symmetry with multiplicity even when one weight is two.

For nonzero \(P'_i\), choose its opposite at the same middle state and then an opposite \(F\) at that row's first state.
Completeness and the swaps put \(P'_i\) among the \(G\) values, hence repeat \(F_i\) at another row.
Zero has even multiplicity by symmetry and even length.
Consequently each \(U_i\) maps the entire middle value set of \(G\) onto the corresponding first value set, and all four sets have common size and agree on the presence of zero.
If zero occurs, each middle list of \(G\) is mixed since \(A>0\).
By (4) the two last counts must then be consecutive with the same lower value for both middle states.
The lower state contains only zeros and the upper only nonzeros, forcing consecutive counts \(0,k\), impossible.

The remaining even size is two or four.
Size four forces \(k=5\) and four pairs at each first state.
Each \(P'\) value accounts for at most two of the ten \(G\) entries by C818 and the unique other row of the same \(F\) value.
Thus in both cases \(P'\) uses just one opposite pair per middle state.
Any two parts survive some common deletion since \(k\ge3\), so all parts at a last state use the same opposite pair.
Each \(D'_j\) occurs in every other part at the same last state, forcing \(G_j\) into the corresponding \(P'\) list and ruling out size four.
By symmetry each sign occurs \(k-1\) times in the first and middle row lists and \(k\) times in the last column list.

### The second restriction

Rebasing in a row clique transports the two middle coordinates to \((P_h,P'_h)\) by the common refined first state, and rebasing in a column clique works by the common refined last state.
Every use of (3) concerns cells retained by the first restriction, where those identities hold.
Distinct columns with the same refined last state lie in different parts, so the row indices at a vertex correspond bijectively to the other vertices of each incident column clique.
Since each product occurs twice, the indicated intersection is unique away from the vertex.
Along an outward edge from radius \(r\), each incoming row index gives a distinct vertex in the common column clique at distance at most \(r\) by its row clique and at least \(r\) by adjacency to the upper endpoint.
Together with the lower endpoint these strictly increase the incoming count.
Bounded degree and bounded radius give finite components.
Equal transported colors in a component yield a left translation fixing both initial vectors and permuting the component, hence the identity by torsion-freeness.

Thus a loop is impossible and two row pairs giving one oriented edge would have the same quotient, repeating a column meeting.
The resulting simple graph on four colors has degree \((k-1)(k-2)\), forcing \(k=3\).
Each color then lies on a triangle from a refined last state and has degree two, which would partition four vertices into triangles.
This excludes \(t=4\), and C818 (1), (3) yield exactly the remaining bounds in C828 (1).

### Source scope

The reviewer checked and accepted the cited original statements and their applicability without auditing their proofs.
In the 2007 draft of BHV08, [Corollary G.3.4](../../literature/pdf/BHV08--draft-2007.pdf#page=463) applies to the closed discrete supporting subgroup and Theorem G.5.1 gives the left symmetric difference bound on its finite label set.
AP18, Section 2.2, applies to the bounded positive operator after complexification.
The spectral projections commute with conjugation by uniqueness of the spectral resolution, so a nonzero projection has nonzero real range.
For the underlying C795 nullity argument the reviewer reused R747's unchanged coverage and the [assembly](../literature/HK97/Yin_U001.md#amenable-assembly) and [trace](../literature/BCM04/Yin_U001.md#assembly-trace) checks at their countable torsion-free amenable scope.
No additional source obligation was found.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0828_v1.md#statement) | All hypotheses, exclusion of \(t=4\) without global support minimality and every bound in (1). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0828_v1.md#argument) | Entire proof including both restrictions, the six potentials, (2)–(4), symmetry, multiplicities, zero exclusion and the lift with two actions. |
| [Finding](#finding) | [C827](../../claims/Yin_C_A0827_v1.md#decision-reviewed-triple-quotients) | Forced repetition and \(t\ge4\) under the same hypotheses. |
| [Finding](#finding) | [C826](../../claims/Yin_C_A0826_v1.md#decision-reviewed-transported-direction) | Equivalence (2) before the distinctness assumption and the clique argument rechecked for refined states. |
| [Finding](#finding) | [C819](../../claims/Yin_C_A0819_v1.md#decision-reviewed-direction-deletions) | Generation, transitivity, part sums and deletion counts including their use for \(k=3\). |
| [Finding](#finding) | [C818](../../claims/Yin_C_A0818_v1.md#decision-reviewed-unequal-sides) | Column partition, row multiplicities for \(k\ge4\) and complete row bounds (1), (3). |
| [Finding](#finding) | [C795](../../claims/Yin_C_A0795_v1.md#decision-reviewed-spectral-tests) | Centered spectra and nullity in (4), translated Gram limits and conditional means at equality. |
| [Finding](#finding) | [BHV08](../../literature/pdf/BHV08--draft-2007.pdf#page=472) | Draft of 23 February 2007, Corollary G.3.4 and Theorem G.5.1, printed pp. 457 and 466, for subgroup amenability and the left Følner bound. |
| [Finding](#finding) | [AP18](../../literature/pdf/AP18.pdf#page=37) | Anantharaman and Popa, book draft, Section 2.2, printed pp. 31–32, for the bounded Borel calculus and spectral projections. |
