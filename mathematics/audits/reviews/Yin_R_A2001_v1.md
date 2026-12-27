---
author: Yin
---

# Independent review of the exclusion of a zero Brown radius for sparse powers

## Finding

At 2026-12-27T06:15 UTC I reviewed the complete statement and argument of [C2034 v1](../../claims/Yin_C_A2034_v1.md#decision-initial) as a separate agent for Yin with no role in developing the proof.
I formed my initial findings from the fixed mathematics, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the applicable rules, without development discussions, drafts or prior findings on this claim.
I then checked the selected decisions of C2029 and C2033 and the scope of their reviews.
I find the exclusion valid for complex coefficients and the stated Brown measure and determinant conclusions valid for integral coefficients, for every discrete group.

### The relation over an abelian group

Invariance gives \(XP=PXP\), so the restriction \(S\) belongs to the finite corner with unit \(P\).
The initial support of \(S^m\) is \(P\) by injectivity, and its final support is at most \(P\) with the same trace by polar decomposition.
Faithfulness gives dense range for each \(S^m\), including the power needed to cancel the initial exponent in (5).

The labels in the coefficients of \(d+1\) identities in (4) generate a finitely generated abelian subgroup.
On each finite torsion character space the coefficient ring reduces to Laurent polynomials in the free generators.
The \(d+1\) coefficient rows have a nontrivial left relation over the fraction field, and clearing denominators preserves a nonzero earliest coefficient.
The character projection and these coefficients act on the output only, so neither the maps \(F_i\) nor \(P\) need commute with them.
On each right coset of the free subgroup, the earliest coefficient acts under Fourier transformation by a nonzero Laurent polynomial.
Its zero set is null by the induction on variables in the argument, with a nonzero constant in rank zero.

Normality and commutation of the Laurent multipliers justify the inverse on the spectral cut \(\pi_\delta\) and moving that cut next to \(W\).
For a word of length \(h\) in the iterated relation, the right exponent is the sum of \(h\) positive differences and hence at least \(h\).
For fixed \(\delta\), (2) bounds the sum of the norms by \(C_s(s\sum_l\|D_l\|)^h\|W_\delta\|\) with a single \(0<s<1\) making the base less than one.
An empty sum gives \(W_\delta=0\) directly.
Injectivity gives \(\pi_\delta\uparrow I\), and dense range removes \(S^{m_0}\) on the right.
Summing the character projections proves \(V=0\), also immediate by density for \(d=0\).

### The induction over actions

The two successive inverse permutations at a row \(p\) send it to \(y^{-1}x^{-1}p=(xy)^{-1}p\), matching the product of the convolution labels in that order.
Right multiplication therefore passes through the action, and (6) holds for powers.
If no position gives a recurrent preimage of \(p\), every one of the finitely many pairs of a position and a source row in \(F\) occurs only finitely often.
One sufficiently late power then kills the row on the right, and density on \(P\mathcal H\) proves (7).

There are finitely many extractions for the rows, equality patterns and pairs of positions.
Pairwise distinct preimages permit removal of all visits to \(F\).
A positive centralization test persists on subsets because the two groups shrink, and failure on all infinite subsets also persists.
The diagonal conjugation action on the tuple space is legitimate even for infinite tuples, since (9) uses only finitely many rows and tuples at each fixed \(j\).

For (10), summing (9) recovers \(BX^{n_j}\) even outside \(F\), where both entries are zero.
At any output row the left expansion uses \(t\) from a source \(B_q\), and the right expansion uses \(t\) from \(B_qX\) with \(x=1_G\).
Thus (8) covers collisions within either side and across the two sides, including outputs outside \(F\).
For two matching labels, the product of the label at \(h\) with the inverse label at \(j_0\) cancels \(t\) and yields the \(h\)-coordinate of the conjugated tuple.
Consequently splitting by tuple preserves every cancellation at this \(j\), without an assumption about the coefficient matrices at other indices.

For a nonretained \(i\in L_p\), its witness \(l\in L_p\) belongs to \(I(p,J)\).
Recurrence of the lifted preimage for \(l\) would make \(g_{l,j}^{-1}a_i g_{l,j}\) constant on an infinite \(K\).
Then \(g_{l,j}g_{l,h}^{-1}\) for \(j,h\in K\) commutes with every coordinate of \(a_i\), and these coordinates generate \(A_i(J')\) by taking pairwise quotients.
This contradicts failure of centralization on \(K\), including when \(l=i\).
Every recurrent position at the lifted row is recurrent at the old row by projection, so loss of \(l\) strictly decreases the induction parameter.
The induction applies separately to each fixed \(D^{(j)}\) using all exponents indexed by \(J'\).
It kills the whole entry for a nonretained tuple.
Coincident tuples generate the same group and have identical retention tests, so no separation of cancelling terms is required.

The self-pair tests and the tests between distinct retained positions make the generated subgroup abelian.
Expanding the ordinary matrices in matrix units gives the fixed maps \(g_{i,j_0}E_{uv}B_{q(i,p)}|_{P\mathcal H}\) with scalar multiples of \(g_{i,j}g_{i,j_0}^{-1}\) acting on the left.
The infinitely many exponents suffice for (4) even after all extractions, and the empty retained set is the case \(d=0\).
The one-point action with \(B=I\) now forces \(P=0\).

### Brown measure, sources and scope

[C2029](../../claims/Yin_C_A2029_v1.md#a-subsequence-of-powers) counts collected labels as in (1).
Its unconditional subsequence argument uses the finite-dimensional coefficient space and the [radial cuts](../../claims/Yin_C_A2029_v1.md#recovering-the-radial-cuts).
By (11) a gain in cut mass strictly decreases the coefficient subspace, starting from the full space whose common kernel is zero by injectivity.
This gives finite radial support even if the first point is zero.
In that case the first cut has positive trace and is invariant by [C1505 (1)–(4)](../../claims/Yin_C_A1505_v1.md#decision-reviewed-inverse-gram).
Subtracting a nearest coefficient vector in the first subspace annihilating the cut gives the restricted norm bound \(C_t t^{n_j}\) by (12) and the uniform norm bound of the coefficient maps.

For each \(s>0\) take \(0<t<s\) and one extracted \(n\) so large that \(C_t t^n\le s^n\).
Writing \(m=qn+r\) with \(0\le r<n\) gives
\[
  \|S^m\|\le s^m\max_{0\le u<n}s^{-u}\|S^u\|.
\]
This verifies the use of [C2033 (4)](../../claims/Yin_C_A2033_v1.md#comparing-the-growth-at-two-exponents) without the spacing or coset hypotheses of its other results.
The exclusion just proved rules out this nonzero cut.
The [Brown potential at zero](../literature/HS07/Yin_U002.md#affiliated-brown-probability) applies to bounded \(X\) with trace normalized by \(k\).
Multiplying the formula by \(k\) restores the summed trace and radial mass \(k\).
Injectivity removes the kernel term, so C2029 (10) identifies the omitted-zero logarithm with a finite sum of logarithms of positive radii.

I found the recorded sources adequate for these uses.
The independent findings [R1996](Yin_R_A1996_v1.md#finding) and [R2000](Yin_R_A2000_v1.md#finding) cover the invoked subsequence and growth estimates.
I used the recorded Brown measure inputs at their stated scope without a fresh audit of the original paper.
The result addresses individual finiteness for injective integral matrices satisfying (1).
It supplies neither a sign nor a uniform lower bound for the full Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2034 v1 statement](../../claims/Yin_C_A2034_v1.md#statement) | All hypotheses and conclusions (1)–(3), with the coefficient distinction, arbitrary torsion and the summed regular trace. |
| [Finding](#finding) | [C2034 v1 argument](../../claims/Yin_C_A2034_v1.md#argument) | Whole proof (4)–(11), including torsion characters, the tuple action, self-pairs, collisions, termination and scope limits. |
| [Finding](#finding) | [C2029 v1](../../claims/Yin_C_A2029_v1.md#decision-reviewed-sparse-powers) | Finite radial support under (5), the mass convention and potential (10), and the first cut and distance bound in (11)–(12) used by C2033. |
| [Finding](#finding) | [C2033 v1](../../claims/Yin_C_A2033_v1.md#decision-reviewed-spacing-and-cosets) | Estimate (4) for all powers on the first nonzero invariant cut when the least radius is zero, independently of spacing. |
