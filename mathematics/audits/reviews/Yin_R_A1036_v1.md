---
author: Yin
---
# Independent review of a kernel projection with determinant zero after averaging

## Finding

On 2026-12-21T12:02 UTC I checked the entire statement and argument of C1079 v1 at Git blob `63c50759305ee44d21ae995bcad73bafb4c15699`.
I was a separate reviewing agent with no role in developing the proof.
I formed my findings from the mathematics and the required inputs before reading the assessment and the prior project reviews of the dependencies.
I found the argument sufficient for (1)–(7), including the full matrix assertion and both estimates for expressions with relative inverses.
The divergent logarithms concern operators obtained by averaging.
This finding gives no completion verdict for A0006.

### Averaging the three operators

In [C563 (7)–(8)](../../claims/Yin_C_A0563_v1.md#reading-lengths-and-moving-a-marker) the interval inverse acts by a finite sum on each finite interval, and infinite rays have measure zero.
Both lines have the required product trace, and the same independent \(v\) can be used on both.
The two closed edges contribute a probability factor of \(1/4\) even at length zero.
On unequal lengths the difference of the two translations has zero kernel by the regular representation of the infinite cyclic factor.
Thus \(R\) uses only finite operations in the regular closure.
Conditional on \(q_j\), disjoint vertical lines give the factor \((1-p_j)^n\), and the complement of \(L_1\) contributes nothing for \(n\ge1\).
Dominated convergence gives \(e_n\to0\), while summing first over \(n\) gives a contribution \(1-p_j\) for each \(j\).

The norm-convergent series for \(Y\) permits taking the constant coefficient of \(YY^*\) term by term.
Positivity identifies the kernel of \(X\) with the decreasing intersection of the \(E_n\), of trace zero.
The geometric tail on \(E_n\) is at most \((4/3)4^{-n}\).
The singular values of \(Y\) on its initial support lie in \([2/3,2]\), which gives both bounds in (2) by polar decomposition and positivity of expectation.
In particular \(\mathbb E_H(P)\) is injective.

The [graph equations of C516](../../claims/Yin_C_A0516_v1.md#a-single-graph-for-both-tails) prescribe the output on all affiliated inputs even when auxiliary lifts are nonunique.
Clearing denominators preserves the kernel, and right cosets preserve the supports and relative inverses upon extension to \(G\).
Setting \(w=0\) permits any \(t\), and the last row then forces \(y=(1-uz/2)^{-1}Ct\).
By the affiliated image formula in C1076, \(J\Pi J^*\) has support \(P\) and lies below it.
For a projection over \(H\), annihilation by the expectation of a positive operator is equivalent to annihilation by the operator itself, by faithfulness of the trace on the compression.
This transfers injectivity after expectation from \(P\) to \(J\Pi J^*\).

The kernel projection \(Q\) of \(\mathbb E_H(\Pi)\) therefore satisfies \(Q\Pi=0\).
On the displayed column with \(t=0\), the coefficients of \(z^{-1},\ldots,z^{-m},1\) separately force every auxiliary column of \(Q\) to vanish.
Selfadjointness leaves only the first diagonal block, which vanishes by the preceding injectivity.
The compressions to \(E_n\) or \(J^*E_nJ\) now bound the three expected operators by \(3\cdot4^{-n}\) on subspaces of trace \(e_n\).
An excess of this dimension over the low spectral count would give a nonzero intersection with the strictly higher spectral space.
Since there is no kernel, integrating the positive spectral count against \(dt/t\) from \(3\cdot4^{-n}\) to \(3\cdot4^{1-n}\) contributes at least \(e_n\log 4\) for \(n\ge2\).
The same argument applies to \(X\) at its own thresholds.

### Finite scales and the two groups

The regular representation of \(\mathbb CG\) gives a quadratic point by [C1074](../../claims/Yin_C_A1074_v1.md#from-a-law-to-observations).
In C1076 (2) the rank of the equation is unchanged by the invertible right factor \((I+J^*J)^{-1/2}\).
The second deficit integrates \(b/(\lambda+b)\) only on the positive spectrum of the stacked Gram matrix.
Consequently the two errors vanish independently.
Expectation contracts the trace norm here, and \(JJ^*=1\) gives the stated strictly positive lower bound at each finite scale.
For fixed \(\epsilon>0\), telescoping powers of contractions controls each polynomial trace under this convergence.
Approximating the shifted logarithm bounds the limit superior by \(\tau\log(\mathbb E_H(P)+\epsilon)\), which decreases to \(-\infty\) by injectivity and the preceding integral estimate.

The groups have finitely many shift, cyclic and lamp generators and abelian commutator subgroups.
Reduction modulo \(N\) respects translation of the lamp sums and eventually separates each fixed finite support and each nonzero displacement.
Thus C451 applies with the finite traces divided only by the quotient order.
The positive eigenvalue product of the integral Gram matrix is at least one, including the empty product.
The upper semicontinuous truncation with value zero at zero passes the lower bound to the limit before removing the truncation.
This gives integral determinant class, so C516 (1) excludes every displayed operator with divergent negative logarithm from matrices over the rational regular closure of \(H\).

### Ranks and relative inverses

In (4) multiplication by \(A=I-U\) identifies the two restricted kernels for the off-diagonal blocks of \(A\) and \(A^{-1}\).
The product bound applied in both directions preserves their dimensions.
The new image modulo \(P_n\) is generated by \(U\operatorname{im}P_n\), and after applying the inverse all generating blocks agree modulo \(P_n\).
This proves the exact increment, including a zero increment.
The output hypothesis gives \(F_nCP_n=0\), and summing the increments gives at most \(m-r(D)\).

In (3) the stated commutations suffice for \(uz_i\) to advance every \(R_j\).
The nonzero scalars preserve the generated ranges and their moduli give the geometric norm bound.
Restriction of \(B^*\) to \(E_n\) gives the displayed difference in traces.
Summing the column bounds gives at most \(de_1\).
Dense range forces \(e_n\le d(e_n-e_{n+1})\), hence geometric decay, which rules it out in (7).
In the cyclic example the first \(\min(d,N-n)\) surviving rows give a square minor on that many columns with nonzero Vandermonde determinant after removing nonzero column factors.
This attains the normalized upper bound for every \(n<N\), and later both sides vanish.

Removing off-diagonal corners costs exactly the commutator rank.
For \(u\) the two projections have meet \(E_{n+1}\) and equal trace, giving \(2(e_n-e_{n+1})\) even without commutativity.
All expression costs are bounded by fixed multiples of \(h_n\) by subadditivity and the product bound, since each of the three terms of C417 (8) factors through the difference or its adjoint.
Relative inversion respects the resulting direct sums at both evaluations, proving (5).

For (6) the same replacement applied to the kernel projection \(K_0\) bounds its commutator with \(D\).
Inside \(D\), the kernel of \((I-D)K_0D\) splits into the two intersections with \(K_0\) and its complement.
This accounts for the dimension lost on passing to the initial support.
Imposing equality of the two operators there costs at most \(\delta\), and comparing their ranks on \(D\) costs at most another \(\delta\).
The composition of \(Z_0\) with the bounded projection \(F\) is closed, so its bounded affiliated product gives a restriction defined everywhere on the range of \(F\).
This range cannot meet the strictly higher spectral space nontrivially.
This proves the bound by the positive spectral count with the stated enlarged constant.
Integration over consecutive geometric intervals gives summability, and when \(Z_0=0\) the rank bound (5) suffices without the norm assumption.

### Source scope

I checked the cited arguments against [R508](Yin_R_A0508_v1.md#sampling-and-trace), [R459](Yin_R_A0459_v1.md#the-two-spectral-comparisons), [R1033](Yin_R_A1033_v1.md#finding), [R393](Yin_R_A0393_v1.md#sofic-groups-and-source-applicability) and [R359](Yin_R_A0359_v1.md#rank-limits-and-extrema).
I reused the [affiliated operations](../literature/Miy26/Yin_U004.md#miy26-u004), [regular closure](../literature/JZ19/Yin_U001.md#regular-closure-definitions) and [omitted-zero convention](../literature/Luc22/Yin_U001.md#luc22-kernel-removed-determinant) at their recorded scopes.
The determinant argument and the affiliated inverse identity have direct proofs in the cited claims, with source checks for Knebusch in R393 and [Li in R359](Yin_R_A0359_v1.md#source-coverage).

I also checked the two arXiv editions below on pp. 1–2.
For a coordinate projection, choosing complementary row and column sets in Brijder's Proposition 2 gives the finite-dimensional case of the block comparison in (4).
The affiliated argument above uses the explicit kernel isomorphism.
The Bostan–Dumas display gives the difference product used in the sharpness example.
These checks suffice for attribution at the indicated uses.
I did not audit complete external proofs or investigate priority.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1079_v1.md#statement) | All three expectations, (2), finite scales, the two groups, sharpness, affiliated matrices and the two summability tests. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1079_v1.md#argument) | Whole argument for (1)–(7), including the full auxiliary kernel, the joint limit and restrictions to the initial support. |
| [Finding](#finding) | [C563](../../claims/Yin_C_A0563_v1.md#decision-reviewed-sampling-sections) | Endpoint maps (7)–(8) on independent lamp lines with the common cyclic factor. |
| [Finding](#finding) | [C516](../../claims/Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Integral graph equations (3) and both logarithmic bounds (1) for the rational regular closure. |
| [Finding](#finding) | [C1076](../../claims/Yin_C_A1076_v1.md#decision-reviewed-two-errors) | Affiliated image, dimension addition for restrictions and the trace norm estimate at independent scales. |
| [Finding](#finding) | [C451](../../claims/Yin_C_A0451_v1.md#decision-reviewed-determinants-and-center) | Integral determinant inequality by permutation approximation on the two finite quotient sequences. |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations) | Three-term identity (8) for rectangular affiliated matrices with arbitrary kernels. |
| [Finding](#finding) | [Brijder, arXiv v2](../../literature/pdf/Bri13--arxiv-v2.pdf#page=2) | Proposition 2 for comparison with the finite-dimensional nullity theorem. |
| [Finding](#finding) | [Bostan and Dumas, arXiv v1](../../literature/pdf/BD10--arxiv.pdf#page=2) | Vandermonde product before Lemma 1 for the cyclic example. |
