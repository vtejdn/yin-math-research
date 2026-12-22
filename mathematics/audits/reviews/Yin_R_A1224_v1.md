---
author: Yin
---

# Independent review of the modulus and denominator bounds in C1273

## Finding

At 2026-12-22T13:42 UTC I completed the initial independent mathematical check for Yin of the statement and full argument of C1273 v1 as [registered at 13:40 UTC](../../claims/Yin_C_A1273_v1.md#decision-initial) on the same day.
I worked as a separate reviewing agent with no role in proof development.
I read the claim first, then checked its cited comparisons and sources and the scope of the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract).
I received no prior review conclusions, development dialogue or author defenses.

I find the proof complete for the stated row hypotheses, including the computability of the exponent and the common denominator within each row.
The conclusion controls the loss \(\log q\) per factor \(1/q\) when the rank increases.
It gives no estimate for an unbounded number of such factors together and no general determinant bound or Task completion verdict.

### Mathematical checks

Group cancellation makes each product a matching of left and right terms, even for incidences whose coefficients vanish modulo \(q\).
Thus the sum in (2) uses each right term at most once.
Deleting active variables preserves the two pair bounds and the chosen six-cycle bound.
Classes with \(t_j=0\) can be discarded before (8) and filled with zeros afterward.
Coordinates supported only in \(Y\) remain equations with zero left side.

In the regularity argument one fixes a witnessing pair of subsets per irregular ordered pair and refines by all those chosen subsets.
This gives at most \(2k\) cuts on each part, including both witnesses from a diagonal pair.
The witness has relative area at least \(\epsilon^2\) and squared density deviation greater than \(\epsilon^2\), giving the claimed weighted increment.
Small parts, irregular pairs and sparse pairs cost at most \(\epsilon n^2,\epsilon n^2,3\epsilon n^2\) edges respectively.
Their sum is below the disjoint triangle count.
For the surviving parts the two low-degree exceptions each occupy less than an \(\epsilon\) fraction of \(A\).
Regularity applies also to overlapping neighbor sets when \(B=C\), since the counts use ordered pairs and include the zero diagonal.
Every counted triple is injective and contributes to one triangle with at most six orderings.

Repeated classes preserve both pair estimates because distinct slots at a product use distinct terms on each side.
The two pair products multiply to at most \(D^2\).
Their lower bounds therefore give the upper bounds used to control all three slot sizes.
Greedy selection removes at most \(3K\) listed triples per retained triangle.
At a fixed product the triples are vertex-disjoint on the chosen side, so a triangle using two intersecting edges from that product is already retained.
Every other triangle yields a simple six-cycle whose term vertices recover it.
The bound \((1+K)bD\) follows even without dividing the count of cycle incidences by six.
Since \(n^2\ge\gamma D/(3K)\), comparison with \(c(\theta)n^3\) gives a computable threshold by squaring the resulting bound on \(\sqrt D\).

In (5) the two contributions sum to \(\rho D/4\), sufficient for the stated contraction.
Ordering the right pair by the counted incidence distinguishes the two directions even when \(j=k\).
For (6), discarding incidences with any small partner costs at most \(Kbt_j/C_0=t_j/4\) per survivor.
The remaining right-pair count forces some \(t_jt_k\ge D'/(2Kb)\), while \(m_k\ge t_j/C_0\) gives the upper bound.
Two rounds later the upper bound is at most \(C_0\rho D'=D'/(2C_0)\).
The \(t_j\) never change, so the parity argument allows at most \(2b^2+1\) removal rounds including a possible last round with \(D'=0\).

The squared neighbor counts in (7) sum the set sizes and ordered pairwise intersections.
This gives the stated list bound, and maximality gives the shared witnesses.
Eliminating \(X_u\) uses only the two equations before removal, even when \(u\) is selected in the same round.
For each prime one may choose the variable attaining the largest gcd valuation separately.
For a singleton selection at least \(t/4\) different right positions contribute.
For an assignment to \(r\), different common neighbors give distinct right positions at \(x\) and distinct positions in the fixed list indexed by neighbors of \(r\), even when coefficient values coincide.
Thus at least \(\beta t\) multiplier valuations are charged to the two lists without repetition within either list.
The logarithmic sums yield \(H^4\) and \(H^{2/\beta}\) respectively, uniformly in the number of assigned variables.

The shortest residue path has at most \(d_1-1\) steps and the correction costs at most \(W+1\) copies of the first entry.
The combination and the common multiple thus give coefficient sum at most \(9H^{c+4+C_1}\le H^{c+8+C_1}\).
No cancellation modulo \(q\) is involved.
The parameter count is bounded by \(bD_0+(2b^2+1)b\lceil 2B/\sigma^2\rceil\).
Modulo \(q\), multilinearity expands each augmented minor of size \(\operatorname{rank}_{\mathbb Q}L+1\) into a combination of zero minors of \(L\), even over a ring with zero divisors.
Bound (11) then forces consistency, also with zero rank or no parameters.
The selected independent columns and rows give one Cramer denominator.
Substituting the affine forms and dividing by \(E\) over \(\mathbb Q\) multiplies the height bound by at most \(H^c\).
The factorial can be absorbed since \(H\ge2\).
The resulting rows respect the prescribed supports and preserve the kernel of \(V\) on stacking, hence its regular rank by equality of the traces of the initial and final projections.

### Source checks

I verified the graph conventions and the dependence on the multiplier support in [C564 v1, statement and (7)](../../claims/Yin_C_A0564_v1.md#statement).
The two cycle hypotheses differ between the claims.
C1273 uses no proof from C564.
I checked the [edition note](../literature/CF13b/readme.md#yin) against [Conlon and Fox, arXiv:1211.3487v1](../../literature/pdf/CF13b.pdf#page=1), pp. 1–2 and 6–7.
The opening attribution to Ruzsa and Szemerédi, the triangle case of Theorem 1.1 and the mean-square refinement method agree with the uses here.
The survey distinguishes the original formulation from the full removal statement.
The weighted argument including diagonal pairs is proved locally.
I found no missing source input at this scope and did not audit the survey's proofs or establish priority.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1273_v1.md#statement) | Both row graphs, (1)–(3), common denominator and numerator bounds per row, regular rank and the single-factor logarithmic consequence. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1273_v1.md#argument) | Entire proof from (4) through (11) and reconstruction, including triangle removal, repeated classes, scale count, simultaneous elimination, arbitrary moduli, computability and source uses. |
