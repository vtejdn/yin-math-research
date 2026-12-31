---
author: Yin
---
# Independent review of the single-coordinate criterion and the two-dimensional obstruction

## Finding

At 2026-12-31T11:26 UTC an isolated agent for Yin independently checked the full statement and argument of C2731 v1.
The reviewer had no role in developing the proof and received the fixed mathematical text, the specified direct inputs and the A0006 v2 contract without prior findings or development discussion.
I find the two qualitative equivalences, the scalar logarithm bound and all the stated properties of the conditional witness valid.

### The single coordinate and the three assertions

In summed trace C1699 gives equal nullities for the square part and the last diagonal block.
At fixed \(h\) the occupied positions bound the number of nonzero rows, and every row is nonzero.
Conversely identity padding preserves the last coordinate and leaves a common positive lower bound.
Taking a smaller rational bound permits one common \(h\) in C1700 for the whole family, for each allowed choice of the parameters in C1702.

For (5), padding \(Y/l\) contributes no low mass at \(s_0\le1/2\).
In dyadic size the column of C1699 clears denominators after multiplying the system by \(ml\), with bounded coefficient sum.
The embedding of \(U*\mathbb F_2\) in \(U\) preserves the trace and the gap.
For injective operators the integral of \(N_X(t)\,dt/t\) from zero to one equals \(L_-(X)\).
The lower comparison in C1699 below \(\gamma\) therefore costs \(L_-(D)/2\), and the rest costs at most \(m\log(1/\gamma)\).
Scaling down by \(l\) can only increase the loss.

Individual finiteness now excludes the finitely presented rank failure by C1397.
For failure on any torsion-free group, C1603 in the unrestricted row at \(n=1,\lambda=1\) gives a finitely generated example with nullity \(\theta^2\in(0,1)\).
For each finite pattern its torsion-free quotient on the prescribed equalities maps onto the marked group and hence retains the inequalities.
The recursively presented quotient embeds in a finitely presented torsion-free group by C413 and thus in the chosen \(U\).
At one positive continuity point the approximants eventually have count uniformly below one, forcing injectivity by the already established integrality on \(U\).
At arbitrarily small continuity points \(u\) their losses have lower limit at least \(\theta^2\log(1/u)\), contradicting (6).
This establishes integrality for complex rectangular matrices on all torsion-free groups.
For an injective limit the small count instead gives (6) directly, with individual finiteness covering the initial exceptions.

### Scalar expressions and the converse

The moments of a fixed word Gram matrix converge, and its spectra lie in a common compact interval.
At each inversion the common Gram gap passes to the limit by faithfulness, and polynomial approximation of the reciprocal followed by multiplication by the adjoint approximates the inverse uniformly.
In a finite von Neumann algebra the polar isometry of a square bounded below is unitary, giving invertibility.
In (7) the rows \([a,-b]\) and \([-c,d]\) have Schur complement \(d-ca^{-1}b\), so adjoining the input variable at inversion preserves the uniform auxiliary inverse bound.
Triangular composition, adjoints and integer denominators preserve the integral realization.
Eliminating the auxiliary block thus gives integer rank for rectangular expressions as well.

The displayed right inverse of \(K\) gives a common gap independently of the size of \(f\).
The kernel formula gives \(D_\infty=0\) when \(f_\infty=0\).
Every nonzero \(f_i\) has rank one, forcing injectivity of \(T_i,D_i\), so \(L_-(D_i)\ge-\log\tau(D_i)\) excludes infinitely many such indices.
For a nonzero limit, the positive limiting second moment gives eventual injectivity.
The two inverse norms in triangular elimination bound the dilation of singular cutoffs by a common \(C\), costing at most \(\operatorname{size}(T)\log C\) in the loss.
Zero values contribute zero under the omitted-zero convention.
Bounded expression complexity gives finitely many patterns upon naming label occurrences separately.
From losses tending to infinity one could therefore select a single pattern and a convergent subsequence of markings retaining the inverse bounds, contradicting the preceding estimate.

Conversely, an injective limit of the square parts gives \(L_-(D_i)\le2L_-(T_i)+m\log b_0\) by integrating the upper comparison in C1699.
A singular limit has nullity at least one, exhausting the one-dimensional kernel of the surjective limiting system.
Its last projection entry is therefore zero, and assertion 3 applies since only the uniformly gapped output Gram matrix is inverted.
Both cases exclude a divergent sequence.

### Reduction to order two and arbitrary columns

At bounded complexity the positive logarithmic part is bounded by size times the positive logarithm of the norm bound.
Uniform determinant bounds therefore control the loss of the integral realization of every injective finite \(B_i\), excluding any limiting kernel by the continuity-point argument.
Conversely C1397 transfers uniform failure to injective squares on \(U\), and assertion 2 forces a singular limit after selection of a common pattern.
An order-one singular limit would vanish by integrality, which finite word tests would detect eventually.
At minimal order \(k\ge2\) the Gram matrix of the first \(k-1\) columns stays injective at the limit by minimality, forcing limiting rank exactly \(k-1\).

The new free letters preserve marked convergence by reduced words.
After dyadic padding and the rational conjugation in C1693 the high spectral projection is free from the coordinate projection.
Their normalized traces differ by at least \(1-3/(2m)-(m-2)/m=1/(2m)\), giving precisely the stated lower bound by C1694.
Elimination removes \(m-2\) units of summed rank, with no inversion needed for \(m=2\).
The remaining ranks are two and one, so weak convergence forces \(L_-(B_i)\to\infty\).
Positivity gives injective finite diagonal entries, and assertion 3 excludes a zero limiting entry.
Integrality and the scalar bound then give injectivity and bounded losses for both diagonals.

In any convergent enlargement the old limit embeds by the unchanged word tests, so right cosets preserve these ranks.
If the spectral infimum in (4) failed to tend to zero, a subsequence would give a common positive lower bound, also at the limit.
The column has rank one, and at least one standard column increases it since the closed range cannot contain both coordinate spaces.
Integrality gives rank two for the resulting square, with a fixed choice on a further subsequence.
Its congruence with \(B\) is injective there and has limiting rank at most one.
The uniformly invertible first pivot leaves a scalar Schur complement violating assertion 3.
This proves (4) for each allowed column, including after subselection and enlargement.
Finally the affiliated triangular factors eliminating \(a\) are units, so they preserve rank by the product rank inequality in both directions.
Subtracting the unit rank of \(a\) leaves scalar ranks one and zero, while (4) for the first standard column rules out a common bounded inverse even on a subsequence.

### Scope and sources

The direct mathematical inputs below supply the stated hypotheses and constants at their cited locations.
I found no missing substantive source at these interfaces and did not re-audit the underlying literature or the full proofs of the input Claims.
The conclusion concerns qualitative uniform bounds over torsion-free groups.
It leaves the single-coordinate bound and the remaining injectivity test open and supplies neither an effective bound nor a completion review for A0006 v2.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2731 statement](../../claims/Yin_C_A2731_v1.md#statement) | Both equivalences, quantifiers, scalar bounds and simultaneous witness properties. |
| [Finding](#finding) | [C2731 argument](../../claims/Yin_C_A2731_v1.md#argument) | Full proof including the free compression, arbitrary columns and affiliated elimination. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Omitted-zero convention and qualitative torsion-free uniform question only. |
| [Finding](#finding) | [C413](../../claims/Yin_C_A0413_v1.md#two-elements-of-a-finitely-presented-group) | Universal embedding scope for finitely presented and recursively presented groups. |
| [Finding](#finding) | [C1397](../../claims/Yin_C_A1397_v1.md#statement) | Part 3 on finitely presented rank failure and transfer of uniform failure. |
| [Finding](#finding) | [C1398](../../claims/Yin_C_A1398_v1.md#an-injective-sequence-on-the-universal-group) | Realizing successively longer finite word tests in the chosen group. |
| [Finding](#finding) | [C1603](../../claims/Yin_C_A1603_v1.md#two-scopes) | Unrestricted case of (2) at the first power with phase one. |
| [Finding](#finding) | [C1693](../../claims/Yin_C_A1693_v1.md#statement) | Normalized freeness and rational dyadic change of basis. |
| [Finding](#finding) | [C1694](../../claims/Yin_C_A1694_v1.md#bounded-inverses-in-the-required-corners) | Estimate (4) for the first \(m-2\) coordinates. |
| [Finding](#finding) | [C1699](../../claims/Yin_C_A1699_v1.md#statement) | Equal nullities, both spectral comparisons and the one-column gap. |
| [Finding](#finding) | [C1700](../../claims/Yin_C_A1700_v1.md#statement) | Coefficient bounds and common row normalization with unchanged projection. |
| [Finding](#finding) | [C1702](../../claims/Yin_C_A1702_v1.md#statement) | Exact one-coordinate test and its parameter range. |
