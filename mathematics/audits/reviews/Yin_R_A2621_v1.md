---
author: Yin
---

# Minimum graph rank for different point spectra after abelianization

## Finding

At 2026-12-31T00:39 UTC an isolated agent who had no part in developing the proof independently checked the full statement and argument of C2639 v1 for Yin.
The reviewer received the fixed mathematics, the indicated direct inputs, the Task contract and selected pages of BLT26, without earlier findings, development discussions or author defenses.
The argument establishes all three parts, including the minimum under the simultaneous degree and girth restrictions and both estimates in (2).

### Necessity and choice of generators

With tree path products \(p_v\) from a root, the new label of \(u\to v\) is \(p_u g p_v^{-1}\).
The tree labels become trivial and the other \(r\) labels are realized by closed walks, so connectedness requires them to generate \(\Gamma\).
At \(r=b\) their images give a basis of the free abelian quotient.
A closed walk with trivial product in either group thus has vanishing signed counts off the tree, and the remaining divergence-free counts vanish by leaf removal.
This also covers \(r=b=0\).
The group traces therefore satisfy C2634 (2) with unit weights and zero potential on the same base, including both terms of each loop.
At each real energy C2634 gives the same summed nullity \(|V(G)|-\rho\) in both lifts, and faithfulness detects all eigenvalues.

For \(d>b\) the integer kernel in the proof is saturated, so division by the coordinate gcd yields a primitive vector.
Elementary column operations realize a basis with this last column by changes of the generating tuple, since each multiplication by another generator can be undone.
Minimality excludes the identity as last generator, and torsion-freeness makes its order infinite even when its abelianized order \(h\) exceeds one.
For \(d=b\) the extra nontrivial commutator suffices in the nonabelian torsion-free case.
More generally an infinite-order member of the commutator subgroup gives \(h=1\) and may be appended to any minimal tuple, or used alone if the lifts need not be connected.
Padding by identities preserves these conclusions.

### Adjacency and singular values

The period-four vector on one \(4h\)-cycle vanishes at all attachment points and has cancelling neighbor values there, including across the closing edge.
On the original lift inversion of the fiber index gives left convolution, and block multiplication in (3) recovers the column-permuted adjacency with no commutation of \(D\) and \(M\).
The two indicated shears reduce \(M\) to \(\operatorname{diag}(1,1-q)\).
All nonzero integer powers of \(q\) have trace zero, giving the uniform circle law.
On \([-\pi,\pi]\), \(2|\sin(t/2)|\ge 2|t|/\pi\) gives both the linear small-mass bound and the integrable logarithmic majorant for the radial limit in the proof.
The resulting logarithm is zero.
Polar decomposition gives the same singular law for \(M^*\), including zero mass at the origin.
All factors in (3) are injective, so C513 applies to the ordinary determinant with the summed trace and gives the asserted omitted-zero logarithm.

Let \(P\) project onto the subspace where the lower bound for \(Y\) holds.
The codimension of \(Z^{-1}(\operatorname{ran}P)\) is the trace rank of \((I-P)Z\), at most the trace of \(I-P\).
Intersecting with the subspace where the lower bound for \(Z\) holds gives the claimed sum of losses, using only the dimension argument of C2423.
For (3) take \(m\) to be the reciprocal inverse norm of the middle factor and choose \(m C_2^2>1\).
The product is bounded below by \(m C_2^2 u>u\) on the resulting intersection, which therefore meets its singular spectral subspace for \([0,u]\) only at zero.
The two losses are \(O(\sqrt u)\), with total trace sufficient when a cutoff exceeds one.
Bounded invertible factors alone rescale thresholds by fixed constants.

### Simple graphs and subdivision

Separate incidences use distinct terminals four sites apart or farther, so even loops give ordinary edges distinct from the path edges.
The paths preserve the cycle rank and the closed walk products and give degree at most three.
The alternating even vector has terminal values one, and deleting the first even column of the adjacent-sum map leaves a triangular matrix with diagonal one.
In (4) the lower block sends \((x,y)\) to \((Bx+J^*y,Jx)\), so its inverse has zero upper left block and the Schur complement is precisely \(A\).
The column swap leaves triangular diagonal blocks \(J^*,J\) of logarithm zero.
For a subdivided edge one can eliminate successive pairs starting at the labelled end, keeping the label and accumulated sign at that end.
Each internal pivot is then the unlabelled swap and gives no diagonal correction.
The \(2k\) sign changes cancel, while cycle lengths increase by the factor \(4k+1\).
These finite invertible changes and gapped pivots preserve both kernel tests and the small-mass order, and preserve the logarithm on the injective side.

### Sources and limits

I checked BLT26, arXiv:2609.36341v1, pp. 1–6 and 30–31.
The [overview](../../literature/pdf/BLT26--arxiv-v1.pdf#page=4) specifies two connected lifts, whereas [Proposition 7.1](../../literature/pdf/BLT26--arxiv-v1.pdf#page=30) explicitly requires a connected base and the [voltage convention](../../literature/pdf/BLT26--arxiv-v1.pdf#page=6) allows disconnected lifts.
The source construction has rank one plus the length of the generating list.
Each Klein bottle factor is torsion-free since both the kernel and quotient are infinite cyclic, and has abelianization \(\mathbb Z\oplus\mathbb Z/2\).
For their product the dimension modulo two is four and the free rank is two, ruling out connectedness at rank three.
This confirms the scope of the source comparison and leaves the factorization hypothesis of [Theorem 1.1](../../literature/pdf/BLT26--arxiv-v1.pdf#page=2) intact.
The four-cycle construction is credited and the argument proves the needed separation directly.
I found no missing source for the uses checked here.
The review takes the specified project results at their stated scopes and does not re-audit their transitive sources or assess completion of A0006 v2.
The computed zero logarithm gives no divergence or negative lower-bound example.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2639 statement](../../claims/Yin_C_A2639_v1.md#statement) | All quantifiers, connectedness alternatives, sharp rank, graph restrictions and estimates. |
| [Finding](#finding) | [C2639 argument](../../claims/Yin_C_A2639_v1.md#argument) | Whole proof, source comparison and application at zero. |
| [Finding](#finding) | [C2634 statement](../../claims/Yin_C_A2634_v1.md#statement) | Closed walk condition and equality of trace rank with generic scalar rank. |
| [Finding](#finding) | [C2634 cover argument](../../claims/Yin_C_A2634_v1.md#phase-comparison-equal-rank-and-covers) | Fiber inversion, rank and trace normalization. |
| [Finding](#finding) | [C513 logarithms](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) | Ordinary multiplicativity and shears for bounded injective square factors. |
| [Finding](#finding) | [C2423 singular counts](../../claims/Yin_C_A2423_v1.md#singular-counts) | Polar decomposition and intersection argument only, independent of the determinant sign hypothesis. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Summed omitted-zero convention and limits of the example. |
