---
author: Yin
---
# Independent review of logarithmic limits on sums of cyclic modules

## Finding

At 2026-12-22T06:46 UTC I found that the [argument of C1247 v1](../../claims/Yin_C_A1247_v1.md#argument) establishes its full [statement](../../claims/Yin_C_A1247_v1.md#statement) at Git blob `47c4f2a9c3cb6b2bd3edbf600d23de9f5cce5a22`.
I reviewed the claim for Yin in a separate agent context and took no part in developing or repairing the proof.
I received the scope, human requirements, applicable rules and access to the mathematical inputs without proposer discussion or defense.
I formed initial findings from the statement, argument and relevant input mathematics before consulting assessments or prior reviews.
This finding concerns varying unitary representations and gives no Task completion verdict.

### The first branching layer

Modulo \(J\), the action reduces to scalars, and lifts of a spanning set of the top generate by iteration until \(J^aB=0\).
Thus each nonzero cyclic summand is indecomposable.
Adjoints preserve the nonzero singular value counts, and squaring the singular values halves the observation scale.
This gives both symmetries in (1) on individual limits and hence on the closed convex hull by linearity and pointwise continuity.
The rank of a rectangular matrix on the conjugate dual is the rank of its adjoint on \(M\).
Since the generators and their inverses generate the algebra, C990 applies to all these indecomposables, and equal total dimensions turn equal weights into equal multiplicities.

In C1213's coordinates \(h_i=\sin X_i\), with linear coefficient one.
At finite order the length-\(k\) prefixes span the image \(J^kB\), and the reversed words in the adjoint column test all suffixes, so its kernel is the annihilator of \(J^k\).
For \(a\ge2k\) the first \(k\) layers of \(B\) and its dual each have total dimension \(k\).
The column therefore loses at most \(k\) dimensions on the row image of dimension \(n-k\).
The first \(2k\) layers have total dimension at least \(2k\), strictly more if layer \(k\) branches, whereas \(XX^*\) has image in \(J^{2k}B\).
For \(a<2k\), \(XX^*=0\) and \(J^kB\) embeds in the conjugate dual of \(B'/J^kB'\), where \(B'\) is the conjugate dual summand.
That quotient has a chain of submodules by generation from each nonzero layer class.
Duality reverses the chain, so its submodule \(J^k B\) cannot have a top of dimension greater than one.
Thus any first branching would give a strict total rank inequality.
Once all layers have dimension one, a real combination avoiding the finitely many kernels of the successive nonzero arrow families gives the common regular block on each summand, including the zero block in dimension one.

### Adjacent lengths and scalar images

Distinct dimensions force each summand to be self-dual.
The phase argument in C1244 only needs an invertible intertwiner, so it supplies an invariant nonsingular Hermitian form on each.
Duality exchanges an adjacent surjection with an injection in reverse.
Their composite on the longer summand has image its radical and hence takes each power of \(J\) onto the next.
Its commutant consists of polynomials by evaluation at a cyclic vector.
Thus the \(h_i\) commute with \(T\) and are polynomials in \(T\), also on the quotient.
Selfadjointness and independence of the powers below the block length force real coefficients, and nilpotence forces constant term zero.

The finite convex reduction and product rank of C1244 precede any equality assumption on the layers.
All the spectral projections and bounded multipliers used in (3) belong to the family algebra.
Taking subnets for the laws on the compact interval preserves the ranks, and the functions \((1-f)_+\) are continuous.
Splitting on \(f\le g\) gives nested images on each part, with the smaller image obtained by a multiplier of norm at most one.
Clipping an exponent at one changes the coefficient by a bounded multiple of \(e^{-L}\), including the correction at the kernel of \(T\).
In (4) the proposed kernel image is killed by \(T^j\) and has dimension \(\int\min(1,jx)\,d\mu\), complementary to the image dimension.
These calculations also give \(K_0=0\) in dimension.

For \(0\le f\le g\le1\), adding \(V_g\) to \(s_c V_f\) and subtracting \(d(V_g)\) gives \(\int(g-f-c)_+\,d\mu\).
Taking \(f=a_j,\ g=a_{j-1}\) gives (5).
On tops, a nonzero induced map onto a one-dimensional top implies surjectivity by nilpotence.
Hence the missing adjacent surjection makes the two successive tops split over \(E=\operatorname{End}_A M\), also when one is absent.
C1244 represents invariant spaces by projected equations, including the inverse image of the graph of any \(E\)-isomorphism of subquotients.
Both graph projections have zero kernel and full image in dimension on the quotients, and central scalars commute with projection.
This verifies the transfer and direct sum rule of C1245 here.

The difference between the two integrands for the split pair is nonnegative and equals \(c\) when both widths exceed \(c>0\).
The countable union over positive rational \(c\) covers their common positivity set \((1/(j+1),1/j)\).
With both adjacent surjections absent, only \(1/n\) can contribute to \(w_n\) up to null sets.
Its width \(1/n\) and the top dimension \(1/N\) give mass \(n/N\).

### The first two layers and realization

Truncation bounds the difference of the exponents for \(Y_{n-1},Y_n\) by \(w_n\).
At \(1/n\) the intersection in (7) has exponent \(1/n\), and adding \(Y_{n-1}\) leaves that exponent unchanged.
Since \(Y_{n-1}\) has exponent \(2/n\) there, the dimension gain is \((n/N)(2/n-1/n)=1/N\), including \(n=2\).
For invariance of \(Q\), maps from shorter lengths have image of dimension at most \(n-2\), using the excluded injection at length \(n-1\).
Maps from length \(n+1\) take the radical into the second power because their full images are proper.
The remaining components already lie in second powers.
Thus \(Q\) is invariant and its intersection with \(Y_n\) is exactly \(Y_{n-1}\) on \(M\), hence also in dimension after transfer.
If there were no endomorphism onto \(JB_n\), subtracting the top scalar would always leave image in \(J^2B_n\).
Then \(P/Q\) would consist of two copies of the length-\(n\) top as an \(E\)-module.
The width bound kills that top in dimension under \(s_{1/n}\), contradicting (7).
The resulting endomorphism gives the same polynomial conclusion as the adjacent composite.

The positive square root germ gives unitary generators with the prescribed \(h_i\) and constant term one, so the truncated action agrees by C1213.
The analytic pivots after (15) of C1221 work at every length \(n\).
Each pivot of order \(b\) contributes \((n-b)_+/n\), since the invertible changes and their inverses stay bounded near zero.
Taking \(n\) copies gives weight \(n/N\) under normalized trace, with one family valid for every fixed rectangle.

### Modules with at most two generators

A decomposable module with top dimension two splits into two cyclic summands.
Equal uniserial lengths \(n>1\) give \(N=2n,\ q=n\), where C1245 excludes any need for doubling in the decomposable case.
For \(n=1\) the identity tuple suffices.

I checked the [argument of C1246](../../claims/Yin_C_A1246_v1.md#argument) for the indecomposable case at Git blob `9ecf873919253f410e2ac36fd154b3f507ddf158`.
Here \(q\ge2\) since a module killed by \(J\) with top dimension two decomposes.
C1244 gives \(N\le2q\), and C1245 handles equality.
For \(N<2q\) the last layer is a line.
An earlier line would give two consecutive equal kernel dimensions in C1246 (2), forcing equal kernel and image for \(y=z^{1/2}\) on that layer and hence on both simple top factors.
The estimate \(\max(\Delta,zK)\ge z^{3/2}\) holds on both sides of \(\Delta=z^{3/2}\), so \(C=zV/U_1\) is killed by \(y\).
In the notation there \(B_0\) inherits equal image and kernel from \(F\) and \(H\), while \(C\subset yW\) implies \(d(B_0/yB_0)=d(W/yW)\).
This forces \(d(C)=0\), contrary to \(2/N-1/q>0\).
The remaining dimensions give \(N=2q-1\).
In the self-dual flag the step paired to \(a\) is \(N-2-a\), so the nonzero even steps of the selfadjoint endomorphism give every odd step as well.
This proves the single block condition and the real polynomial model, whose sufficiency follows from the same analytic pivots.

### Source scope

After forming my findings I compared the relevant coverage of [R948](Yin_R_A0948_v1.md#finding), [R1163](Yin_R_A1163_v1.md#finding), [R1164](Yin_R_A1164_v1.md#finding), [R1171](Yin_R_A1171_v1.md#finding), [R1195](Yin_R_A1195_v1.md#finding) and [R1196](Yin_R_A1196_v1.md#finding).
For the last five, restoring the initial selectors and omitting the later decisions in memory reproduced the reviewed blobs.
At 2026-12-22T06:48 UTC I also checked the [decision for C1246](../../claims/Yin_C_A1246_v1.md#decision-reviewed-top-two) and [R1197](Yin_R_A1197_v1.md#finding).
The same comparison reproduced the exact input inspected above.
I checked the [projection formulas](../../claims/Yin_C_A0982_v1.md#dimension-calculus-on-all-modules) and reused the source evidence for [rectangular ranks](../literature/JZLA20/Yin_U001.md#rank-and-closures) and [bounded determinant multiplicativity](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) without re-auditing the original papers.
I found no unresolved source issue at the inspected uses.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1247_v1.md#statement) | Uniseriality, the common block, distinct dimensions, the classification for at most two generators and the arcs. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1247_v1.md#argument) | Whole proof including the branching comparison, adjacent widths, the two-layer quotient, realization and case division. |
| [Finding](#finding) | [C1212](../../claims/Yin_C_A1212_v1.md#decision-reviewed-zero-cost-comparison) | Adjoint and Gram symmetries, halving the scale and passage to the closed convex hull. |
| [Finding](#finding) | [C990](../../claims/Yin_C_A0990_v1.md#decision-reviewed-finite-weights) | Finite presentations and recovery of conjugate dual multiplicities from normalized ranks and dimension. |
| [Finding](#finding) | [C1213](../../claims/Yin_C_A1213_v1.md#decision-reviewed-free-group-jets) | Selfadjoint coordinates through every finite order and their inverse at augmentation. |
| [Finding](#finding) | [C1244](../../claims/Yin_C_A1244_v1.md#decision-reviewed-positive-layer) | Dual forms, finite convex reduction, product rank, scalar quotient, formula dimensions and invariant subspaces. |
| [Finding](#finding) | [C1245](../../claims/Yin_C_A1245_v1.md#decision-reviewed-doubled-order) | Transfer through subquotients and direct sums, classification at equal layers of size two and the decomposable case. |
| [Finding](#finding) | [C1246](../../claims/Yin_C_A1246_v1.md#statement) | Both alternatives and analytic realizations for indecomposables with two-dimensional top. |
| [Finding](#finding) | [C1221](../../claims/Yin_C_A1221_v1.md#decision-reviewed-three-layers) | Analytic pivots after (15) at arbitrary length and normalization of the limiting rank. |
