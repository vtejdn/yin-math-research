---
author: Yin
---

# Restriction of Sylvester ranks to polynomials over the center

## Finding

At 2026-12-20T19:44 UTC I found the full [statement](../../claims/Yin_C_A1015_v1.md#statement) proved by the [argument](../../claims/Yin_C_A1015_v1.md#argument) in the revision registered at 2026-12-20T19:41 UTC.
I reviewed it as a separate agent in an isolated initial review, with no role in proof development.
I received the fixed claim, the applicable rules and the scope of the assignment, then followed the mathematical inputs and checked the source uses.
I received no development discussion, author defense or prior finding on this claim.
The [Task contract](../../tasks/Yin_T_A0009_v1.md#contract) gives the scope of this contribution to rank extension for a central variable.
The review covers both the polynomial and Laurent assertions, leaving the other extension problems and Task completion outside its scope.

### Formula dimensions and comparison

In C982 the witnesses lifted in the free left module modulo the first equations give a column shear and row eliminations over the original ring.
This proves invariance and monotonicity for inclusions valid on all left modules.
The coordinate projection identity then gives additivity for a matrix on a positive primitive subgroup by applying it to the graph.
Thus a matrix bijection between such subgroups preserves dimension, and an injection gives the corresponding inequality.
This applies without representing the rank on any particular module.

The equation on \(eN\) has domain dimension \(\tau(e)\) and image dimension \(\sigma(e f(t)^j)\).
The central coefficients and \(t\) commute with the comparison matrices, so projective splittings over \(E\) restrict to splittings on the kernel columns.
In the comparison argument the unmatched \(q'\) kills every \(Xp'\), since a nonzero product \(q'Xp'\) would match two new supports via its relative inverse.
The join of those ranges commutes with the whole matrix ring by invariance under the ring and its adjoints, hence is a diagonal repetition from \(Z(E)\).
This proves the part of C991 needed here even without its generating algebra hypothesis.
The rank sums converge by finite total trace and rank completeness.
The partitions in (5) depend only on the two comparison objects.
They work simultaneously for both ranks, and their upper and lower sums differ by at most \(\tau(c)/m\), including the extreme choices \(i_e=0,mh\).
For \(0\ne e\le c\), the restriction \(ef\) is again pure irreducible, so (2) tests every summand of those bounds.

### The two limits and the chains

Clearing Laurent powers multiplies by a unit, and the added power coordinates form a graph over the original kernel.
I checked the C993 recursions using the [support identities](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) and [rank continuity](../../claims/Yin_C_A0417_v1.md#operations-and-limits).
On a left module the finite image and preimage identities persist by the two support inverse equations.
The induction gives \(FP_k=Q_k\) since \(tAP_k\subseteq Q_{k-1}\).
Hence \(Q_k\subseteq FP\subseteq \operatorname{im} F\cap Q\subseteq Q\) determines the two intermediate dimensions by normality of the base trace.
Projection by \(K\) consequently gives \(\sigma(F)=\dim Q+\sigma(KFH)\).
Subtracting from the input width yields the stated sign of the constant term.

On \(H\), the identity \((A')^\dagger A'=H\) and the residual equation \(Cx=0\) give both directions of the quotient calculation.
For the resulting solution formula \(V\), commutation gives \(V\subseteq L_kN^b\) for each finite \(k\), with \(b\) the pencil width.
On \(V\), the matrix \(L_k-L\) has kernel \(V\cap LN^b\) and image dimension at most \(\dim L_k-\dim L\), tending to zero.
The intersection is the desired kernel since \(T_0 L=LT_0L\) and \(CL=0\).
Neither limit requires continuity of module solutions under infinite joins or meets.

I checked the C1014 splitting used here, including the passage from a length \(j\) summand in \(\ker f(T)^{2j}\) to its injection into the quotient by \(\operatorname{im} f(T)^j\).
The equivariant retraction there supplies a commuting idempotent on the whole module.
The [rank completion](../../claims/Yin_C_A0999_v1.md#rank-completion-and-uniqueness) leaves, after separating the transcendental summand and finitely many chains, a complementary idempotent of rank bounded by the sum of omitted dimensions.
This bounds the omitted formula dimension even for nonorthogonal splittings.
The transcendental action meets C1013 (6) for every degree bound, giving zero kernel dimension.

For \(d=\deg f\), the C1014 intertwining comparison applies to the \(d\) copies of the root action and the companion on \(H_\alpha^d\), with equal dimensions after every central cut.
The triangular change of basis is invertible since \(f'\) is a unit modulo \(f\).
On the resulting companion for \(f^j\), projection to the last coordinate is bijective onto \(pK_{f,j}^h\) by the descending row equations, also in size one.
The kernel dimension in (3) therefore counts \(d\) copies of the original chain.
This verifies the divisor in (4), and the reversal from ranks to nullities on both sides gives the claimed order and injectivity.

### Interpolation and compactness

Here the substitution matrices are in \(M_n(cZ)\), commuting with the diagonal copy of \(cE\).
They need not belong to the center of the amplified ring.
Each nonzero pivot remainder lowers the degree after finitely many support cuts, and a cleared row and column reduce the smaller size.
C1014 supplies simultaneous factorization by pasting monic factors of fixed degree and applying finite Euclidean division on further cuts.
Including \(s\) ensures invertible constant coefficients for the other factors.

On \(cN\) the Bézout splittings give the bound \(\sum_f b_{f,m}\le\tau(c)\).
Writing \(V_k=\ker f(t)^k\) there, the image of \(V_{k+1}\) under \(f(t)\) has dimension \(b_{f,k+1}-b_{f,1}\).
Its intersection with \(V_{k-1}\) is the image of \(V_k\), of dimension \(b_{f,k}-b_{f,1}\).
Addition into \(V_k\) gives \(u_{f,k+1}\le u_{f,k}\).
This uses only finite formulas.
The truncated weights sum to \(b_{f,m}\) for each factor.
The \(j\deg f\) basis positions lose \(\deg f\min(j,k)\) positions under multiplication by \(f^k\).
After division by the amplification size, weighting by \(w_{f,j}/\tau(c)\) and summing gives exactly \(b_{f,k}\).
The other factors act invertibly.
For Laurent polynomials the \(s\) weights vanish, and every companion used is invertible.

Rational Vandermonde determinants are units on each nonzero cut, so the avoiding scalar fills the residual weight even when no single rational works globally.
The cut masses sum to one and the mutual factorizations through the cut matrices recover every requested rank.
The closed rank axioms and fixed restrictions give compactness in the bounded product.
Finite matching gives surjectivity, and the affine continuous bijection has continuous inverse.
The same finite intersection argument with avoiding scalars gives simultaneous full ranks on the scalar tests, hence greatestness by (2).

### Source scope

I verified the cited Sylvester axioms and the statements of JL20 Proposition 5.9 and JZ19 Proposition 7.7 against the source records and the corresponding local texts.
JL20 concerns the simple Artinian polynomial case and supplies historical comparison.
In the Laurent case \(E\) is a regular algebra over the rationals with faithful tracial rank.
The greatest rank dominates every evaluation at a nonzero rational, and C973 gives lower limit at least \(n\) for \(\operatorname{rk}(I_n+qA)\) as \(q\to0\) in these evaluations.
This verifies the full pencil test in JZ19 for every matrix size.
I found no missing source input in the claim.
I used the [finite trace measure topology](../literature/FK86/Yin_U001.md#measure-topology-interface) at its recorded scope and did not re-audit the original external proofs.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1015_v1.md#statement) | Both rings, fixed tracial base ranks, pointwise order, restriction, finite matching, formula (4) and greatestness. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1015_v1.md#argument) | Whole proof including comparison, the two limits, chains, simultaneous interpolation, compactness and the Laurent pencil test. |
| [Finding](#finding) | [C1013](../../claims/Yin_C_A1013_v1.md#testing-an-abstract-extension) | Star-regular subrings, invariant joins and (6) on the transcendental summand. |
| [Finding](#finding) | [C1014](../../claims/Yin_C_A1014_v1.md#the-summands) | Central factorization, completed splitting and companion isomorphism after taking copies. |
| [Finding](#finding) | [C982](../../claims/Yin_C_A0982_v1.md#dimension-calculus-on-all-modules) | Finite formulas, images, inclusions, projection kernels and dimensions on both rings. |
| [Finding](#finding) | [C991](../../claims/Yin_C_A0991_v1.md#central-projections-and-comparison-inside-the-closure) | Comparison on central cuts by maximal matching. |
| [Finding](#finding) | [C993](../../claims/Yin_C_A0993_v1.md#the-increasing-sequence) | Projection recursions, limits over the coefficients and quotient endomorphism. |
| [Finding](#finding) | [JZLA20](../literature/JZLA20/Yin_U001.md#rank-and-closures) | Section 2.4 of arXiv:1810.12135v4, axioms for rectangular matrices. |
| [Finding](#finding) | [C973](../../claims/Yin_C_A0973_v1.md#the-rank-closure-as-a-borel-set) | Lower semicontinuity under convergence in measure at the identity. |
| [Finding](#finding) | [JL20](../literature/JL20/readme.md#yin) | Proposition 5.9 on page 26 of arXiv:2012.15844v1 for comparison. |
| [Finding](#finding) | [JZ19](../literature/JZ19/Yin_U001.md#natural-rank-extensions) | Proposition 7.7 on journal page 499, criterion for identifying the Laurent extension. |
