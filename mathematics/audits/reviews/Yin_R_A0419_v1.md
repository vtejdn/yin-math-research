---
author: Yin
---

# Independent review of rectangular factorizations over large prime fields

## Finding

I reviewed [C477 v1](../../claims/Yin_C_A0477_v1.md#decision-initial) for Yin at 2026-12-13T18:08 UTC in a separate agent context.
The unfiltered Git blob was `d3f1304a050438ceec304de1777b3f41735351e6`, with the open decision dated 2026-12-13T18:04 UTC.
I had no role in developing the argument.
I received the fixed input, scope and review instructions without development dialogue, defenses or prior verdicts.
I formed my findings from the candidate, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), the cited part of C464 and the original papers before comparing the source unit and consulting an unrelated review for format.
I rely on no previous project review.

**Verdict.** The proof establishes the full statement of C477 for every sufficiently large prime, with one absolute exponent for the order, dimension and support bounds.
I found no unresolved mathematical step.
This result supplies modular factorizations in groups with torsion.
It makes no decision on determinant bounds, the torsion-free case or Task completion.

### Parameters and sampling

I accept [Xylouris, Theorem 1.1](../../literature/pdf/Xyl11.pdf#page=1) after checking the definition on p. 65 and the theorem on p. 66 of the 2011 Acta Arithmetica paper.
I did not recheck its analytic proof.
The positive residue \(p^{100}-1\) is coprime to \(p^{100}\), so \(p^{100}-1\le\ell\le Cp^{518}\).
Thus \(\ell>p^{99}\), \(p\nmid\ell\), \(p^{100}\mid D\) and eventually \(D<p^{519}\).
In particular \(100\le s\le518\) and \(n\le5380\), uniformly in \(p=q\).

I checked the changes against the [23 September 2026 OpenAI preprint, pp. 15–22](../../literature/pdf/Ope26a.pdf#page=15).
Its Theorem 5.1 alone covers a different field and density.
There are more than \(D+D/q\) parameters in the extension field, and the first \(k\) coordinates give a nonsingular Vandermonde matrix for any \(k\le10\) distinct parameters.
Restricting to \(Q\)-subspaces of dimensions \(2\) and \(b-1\) preserves directness.
Even within one bundle, distinct \(d_j\) meet trivially and each differs from the reserved direction.
These facts give all the asserted intersections for \(U'_j\).

The simplex has density at least \(1/(3^n n!)\) for large \(q\), so \(\theta=O(q^5/D^2)<1\) uniformly.
Since \(M>q^{8s+203}\), the probability of missing the count interval is at most \(5/M\).
Counting sets of 100 distinct points already bounds the event of exceeding 100.
The exponent in the union bound is at most
\[
  2s+2+10(s+20)+100(5-2s+s+22)=2902-88s<0.
\]
For a plane collision the displacement has at most \(q^2\) choices per bundle.
For a rectangle the two bundle and edge choices cost at most \((D/q)^2q^2\), and each witness costs at most \(q^2\).
The probability of selecting four distinct witnesses is at most \(\theta^4\), with equality when all four lie in \(S\).
Dividing the expected number charged for deletion by \(M\) gives \(O(q^6/D+q^{23}/D^4)=o(1)\).
The three requirements therefore hold simultaneously with positive probability, and deletion leaves at least \(3M\) holes.
Opposite replacement sides have disjoint supporting planes, and adjacent planes meet only at the corner excluded as a witness.
This verifies the distinctness needed to rule out every rectangle formed by replacement lines alone.

### Short cycles and line trades

The uniform plane contains a prescribed nonzero vector with probability \(p_*\) by transitivity.
The hole-pair difference in a coset has nonzero \(E_j\)-component because \(d_j\subset W_{\rho(j)}\).
For any three to five steps at most ten spaces occur.
Closure in \(E_j\) and cyclic nonadjacency force each generic label to occur exactly twice.
With one generic label, independence of \(d_j\) and the distinct reserved directions forces paired opposite steps in an alternating rectangle.
With two generic labels their spaces have zero intersection, fixing the two remaining steps after one of each is chosen and any replacement step is specified.
A single replacement step needs both generic directions in its bundle to cancel it.
These are precisely the two rectangle types and the pentagon counted in C477.
In each case one arc between repeated generic steps has just one intervening step outside \(U'_j\), so the variables for those occurrences are distinct.

For a fixed variable the starting point and two generic vectors cost at most \(q^{3b}\), with at most \(D\) second labels for a rectangle or \(q\) second labels and \(q\) replacement vectors for a pentagon.
For a mixed rectangle the two endpoints have at most \(100q\) possibilities each in the same bundle and 100 each in any other bundle, giving \(O(q^3+D)\) including the replacement step.
Together with hole pairs the resulting five powers of \(q\) have exponents
\[
  -s-17,\quad -7,\quad -2s-31,\quad -s-33,\quad -s-6.
\]
I checked the conditional-probability proof of [Lemma 5.7, pp. 20–21](../../literature/pdf/Ope26a.pdf#page=20).
Each event uses one to four variables, so assigning weight \(2\Pr(A)\) to each event \(A\) bounds the sum over its neighbors by \(2\cdot4/16=1/2\) once the probability sum per variable is at most \(1/16\).
Joint independence from nonneighbors leaves the numerator bounded by the unconditional probability, and successive conditioning on avoidance of neighbors bounds the denominator below by the product of their complementary weights, at least \(1/2\).
The induction gives positive probability of simultaneous avoidance.

In a punctured slab, \(x,Jx\) form a basis for \(x\ne0\), so the two prescribed values of \(\gamma\) recover each point off the axis exactly once.
The lifted lines project in directions \(\ker\gamma\ne0\).
The removed axes are distinct, and the replacement lines are disjoint within each bundle and have directions distinct from every generic direction.
Thus local incidence changes add even across overlapping planes, giving degree zero at holes and \(D\) elsewhere.
Two distinct lines share at most one point.
A shorter incidence cycle would give a cyclically nonadjacent polygon already forbidden by slab avoidance, or solely paired replacement directions, necessarily an excluded rectangle.

### Local groups and the rectangular identity

I checked [Lemmas 2.1–2.2, pp. 4–5](../../literature/pdf/Ope26a.pdf#page=4) for \(d_0=(p-3)/2\).
The Newton diagonal is nonzero for every enumeration and \(2d_0=p-3\).
The constant sums to zero over the field, and scaling by a generator kills the remaining powers.
Subtracting the hole values therefore gives \(-I_m\).

I checked the full [§3.1 presentation and Lemma 3.2, pp. 7–9](../../literature/pdf/Ope26a.pdf#page=7).
The local tables reduce every signed local word to its sum and give a finite presentation.
A collapsed generator would give the planar diagram by contiguous relator insertions and deletions, with opposite weights along each ordinary token and a single unbalanced initial endpoint.
Summing parallel weights and contracting an empty-sector arc between consecutive equal labels preserve the balances, including the exceptional sum.
Minimality therefore forces black degrees at least three by distinct subgroup directions and ordinary white degrees at least two by nonzero weights.
Even with bridges, immediate reversal can occur only at the exceptional leaf, affecting at most one face.
Every other face projects to a nonbacktracking closed walk of length at least twelve.
With \(a\) edges, vertices plus faces are at most \(a/3+(a+1)/2+a/6+1<a+2\), contradicting Euler's formula.
This checks the embeddings independently of the coefficient field.

Set \(A_v=x_vx_v^{\mathsf T}\).
The common \(L_f\) at all points of each line allows the expansion
\[
 XY=-\sum_v A_v\kappa P_{K_v}
    =-\sum_v A_v-\sum_f\left(\sum_{v\in f}A_v\right)(\ell P_{L_f}-1).
\]
The first sum with its minus sign yields \(I_m\), and each line coefficient in the second sum vanishes.
Idempotence gives \(XP=X\) and \(PY=Y\).
The [C464 comparison](../../claims/Yin_C_A0464_v1.md#the-incidence-group-before-the-character-construction) identifies the antecedent of this calculation.
The new proof derives its own dimension bound and uses no determinant conclusion of C464.

### Packing and size

As in [Ope26a, (4.5), pp. 10–11](../../literature/pdf/Ope26a.pdf#page=10), both associated subgroups have order \(\ell^3\).
The inverse twist subtracts \(\alpha_v\) before transporting the first coordinate back.
Pairing regular orbits gives a conjugating permutation for each letter, independently since no relation couples the letters.
Thus the base embeds, the presentation stays finite, and \(z\) remains central of exact order \(\ell\).
The idempotent \(e\) is fixed by inversion and has nonzero coefficient \(-1/\ell\) at \(z\).
For distinct forms the graph subgroups intersect in order \(\ell\) and their product has order \(\ell^3\).
Every element has the same number of representations, so their product average is killed by \(e\).
In a shared row the off-diagonal entry of \(F^*F\) is exactly
\[
 h_v^{-1}eP_{B_{\alpha_v}}P_{B_{\alpha_w}}h_w=0.
\]
Columns assigned to different rows have disjoint supports, and the diagonal entry for \(v\) is \(eP_{K_v}\).
Thus \(XF^*FY=eXPY=eI_m\), with both factors fixed by \(e\) on the stated sides.
This avoids any hypothesis on roots of unity in the coefficient field.

Since \(m/N\le6q^5/D^2=o(1)\), both dimensions are positive for large \(q\).
The ceiling adds at most \(1/m\) to \(r/m\), and the main term is bounded by \((1+1/\ell)^2/(3q^5)\).
Hence \(r/m\le q^{-4}\), and \(r\ell^2\ge t\) provides enough distinct pairs.
Optional zero padding preserves the identities and support, with the stronger ratio applying to the original dimensions.
Each point contributes to only one row of \(F\), with at most \((\ell+1)\ell^4\) terms per product with a local average.
Consequently \(2mt(\ell+1)\ell^4\le2p^{13355}\), so even \(B=13356\) suffices for all sufficiently large primes.
Finite enumeration can check the hole count, full lines, degree and girth before writing the presentations and uncollected matrix expressions.
No word equality test is needed.
I checked termination mathematically and did not execute the search.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0477_v1.md#statement) | Every sufficiently large prime, common exponent, torsion, finite presentation, (1), support, optional padding and terminating search. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0477_v1.md#argument) | Whole proof from the least prime through changed sampling, avoidance, trades, interpolation, embeddings, packing and size. |
| [Finding](#finding) | [Initial decision](../../claims/Yin_C_A0477_v1.md#decision-initial) | Open input of 2026-12-13T18:04 UTC and its declared scope and evidence. |
| [Finding](#finding) | [Xyl11](../../literature/pdf/Xyl11.pdf#page=1) | Theorem 1.1, pp. 65–66, statement and applicability to the least prime only. |
| [Finding](#finding) | [Ope26a local groups](../../literature/pdf/Ope26a.pdf#page=7) | Section 3.1 and Lemma 3.2, pp. 7–9, full presentation and planar embedding proof. |
| [Finding](#finding) | [Ope26a avoidance](../../literature/pdf/Ope26a.pdf#page=20) | Lemma 5.7, pp. 20–21, proof and application to the modified event family. |
| [Finding](#finding) | [Ope26a construction](../literature/Ope26a/Yin_U001.md#finite-field-simplex-and-line-sums) | Source comparison for interpolation and line sums, verified against Lemmas 2.1–2.2. |
| [Finding](#finding) | [Ope26a geometry](../literature/Ope26a/Yin_U001.md#girth-twelve-line-geometry-and-linnik-input) | Section 5 proof mechanisms checked in the original and at the new density and characteristic. |
| [Finding](#finding) | [Ope26a packing](../literature/Ope26a/Yin_U001.md#local-to-global-group-construction-and-packing) | Sections 3.1 and 4.1–4.3 through the HNN embedding and packing mechanism, with the graph averages checked separately. |
| [Finding](#finding) | [C464](../../claims/Yin_C_A0464_v1.md#the-incidence-group-before-the-character-construction) | Provenance of the local average identity and dimension comparison. |
