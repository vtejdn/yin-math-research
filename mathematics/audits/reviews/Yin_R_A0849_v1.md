---
author: Yin
---

# Minimal fractional ranks and the first Brownian coefficient

## Finding

At 2026-12-20T07:21 UTC an isolated agent for Yin independently checked the full statement and argument of C892 v1 in the working revision identified by its 2026-12-20T07:17 initial decision.
The reviewer had no part in proof development and received the fixed claim, the applicable rules and instructions, the named mathematical inputs and the two Tasks for scope.
The reviewer inspected the argument of C891 directly and consulted no prior review of either claim or proposer discussion.
The argument establishes C892 as stated.

### Minimality and the two restrictions

Fix the representation throughout and write the rank as \(k+\theta\), \(0<\theta<1\).
Each deletion has integral rank in \([k+\theta-1,k+\theta]\), hence rank \(k\).
Along the first \(n-1\) columns every prefix has integer rank and each increment is at most one.
The closed range projections are nested, so faithfulness allows each zero increment to be discarded without changing the closed span.
If \(n>k+1\), the retained \(k\) columns and the last column are a proper subset with the full fractional rank, a contradiction even when \(k=0\).
The adjoint has the same rank and total size and belongs to the same matrix class, giving \(m=n=k+1\) and \(a=1-\theta\) on both sides.

For every allowed \(Y\) put \(E=\pi_{\overline{\operatorname{im}Y}}\).
Boundedness gives \(\overline{\operatorname{im}BY}=\overline{\operatorname{im}BE}\), so polar decomposition on \(E\) gives
\[
  \mathrm t(E\wedge P)=\operatorname{rk}Y-\operatorname{rk}(BY).
\]
Both matrices have total size below \(2n\).
The difference is integral in \([0,a]\), forcing the intersection to vanish by faithfulness.
The identical calculation with \(B^*Y\) gives the assertion for \(Q\).
Constant isometries cover all proper complex subspaces, including the zero space by the empty image.
This proves injectivity on the indicated closed images without assuming closed operator ranges or a bounded inverse.

### Free orders and the covariance hypothesis

In C883 the scalar coefficient algebra gives an integer maximum of \(\dim p-\dim F(p)\), attained as the free Haar nullity and bounded by \(a<1\).
Thus \(\beta=0\) and \(F(I_n)\) is the whole output.
This test includes \(A_0\).
The original group support provides at least one mark and the free perturbations permit arbitrary relations among the initial unitaries.
C889 (4) is nonpositive on every proper \(p\) by (1) of C892, and at \(I_n\) it gives \(a-\mathrm t(Q)=0\).
Thus \(d_2=0\) and the decreasing nonnegative increments give \(J=d_1=a\) for both paths.

The scalar supports of \(P,Q\) are full since neither nonzero projection can be contained in a proper constant subspace.
For proper \(p,q\) the sum of the two intersection traces in C891 (2) is zero.
If \(q=I_n\) and the marked coefficients kill \(p\ne0\), then \(Bp=A_0p\).
A nonzero scalar range here forces \(Q\) into its proper orthogonal complement.
A zero range gives \(p\le P\), impossible since \(\mathrm t(p)\ge1>a\).
For \(p=I_n\) the adjoint gives the same exclusions, covering also the case of two full sides.
This verifies strictness using exactly \(i>0\).

### Scaling and time

In C891 the conjugations by the marks disappear under the entrywise trace in one covariance and cancel around scalar matrices in the other.
The alternating noncrossing pairings always join opposite parities, so the two scaled unit identities give Catalan moments in the trace \(\mathrm t/a\).
For the minimizing sequence, if its numerator \(m\) tends to zero, pairs of limiting exponents with \(x_i+y_j<1\) force zero coefficient entries.
For almost every threshold the spectral cut estimate leading to (6) bounds the upper limit of the high spectral mass by the corresponding intersection trace, since every weak-star cluster point is a positive contraction supported there.
Integrating the two complementary cuts gives a lower bound strictly greater than \(a\) for the combined negative trace logarithms divided by \(-\log m\).
This makes the capacity ratios unbounded.
With \(m\) bounded below, Jensen and the bounded ratios bound each normalized determinant below.
A new scalar kernel would then force a fixed positive mass at arbitrarily small spectral thresholds, contradicting that bound.
The two inverse replacements consequently converge in norm along a subsequence and attain the infimum.
Equality in the first minimization and numerator \(a\) give the first scaling equation as well as the second.

The scaled law has full support projections and bounded density, so the multiplier comparison transfers the linear tail estimate.
The polar isometry identifies the two corners for bounded determinant multiplicativity.
The scaled trace logarithm is \(-a/2\), and \(\mathcal C=(\Delta_Q(U)\Delta_P(V))^{-1}\) at the minimizing pair, giving exactly \(\mathcal P(D)=a(\log\mathcal C-1)/2\).
For \(n=1\), each trace divided by its corner determinant is at least \(a\), attained at the corner unit, leaving \(a\sum_{i>0}|A_i|^2\) in (4) of C891.

C887 uses left increments of mean \(e^{-t/2}\) and \(U_i'(0)=iS_i\) in the analytic parameter.
Thus the compressed derivative is \(iD\), with the same singular values as \(D\).
C888 gives the ratio independently of finiteness of the constant.
In C890 the equality \(d_2=\beta\) permits the first scale, giving \(\mathcal P(B)+\mathcal P(D)\) even for a divergent initial logarithm.
The real substitution \(z=\sqrt t\) halves the logarithmic coefficient and leaves the constant unchanged.
Only the single-time joint laws with the marks enter.

### Scope and sources

In [A0004](../../tasks/Yin_T_A0004_v2.md#contract) rank and nullity sum to the integer input width, so failure would give such a minimal witness at a canonical trace.
For C834 the free normal subgroup and virtually abelian quotient satisfy [Linnell's Theorem 1.3](../literature/Lin93/Yin_U001.md#group-class-and-exact-theorems) on the indicated torsion-free group, giving integral canonical ranks.
The [free pair substitution](../../claims/Yin_C_A0833_v1.md#a-small-change-in-the-original-von-neumann-algebra) respects simultaneous inversion and extends injectively by orthogonality of the group components.
Haar marginals give both vertex laws, and elements outside the free subgroup are Haar by torsion-freeness of the quotient, while the substituted nonidentity free words are diffuse.
The Schur border preserves the substituted nullity \(1/4\).
This supplies existence before minimizing at that trace, with no assertion that the border itself minimizes size or that the minimum has nullity \(1/4\).
The comparison leaves the canonical question and the broader [A0009 criteria](../../tasks/Yin_T_A0009_v1.md#completion-criteria) open.

I found no missing source input at these uses.
I checked [AP18, Theorem 9.1.2](../../literature/pdf/AP18.pdf#page=146) for the tracial inclusion, and used the recorded source inspections for [mixed pairings](../literature/NS06/Yin_U004.md#inspected-mathematical-input), [bounded determinants](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation), [triangular corners](../literature/HS07/Yin_U001.md#bounded-triangular-factorization) and [Brownian normalization](../literature/Voi99/Yin_U002.md#unitary-free-brownian-motion).
External theorems are accepted at the indicated statements and hypotheses without a new audit of their original proofs.
This finding covers C892 and its actual interfaces only.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C892 statement](../../claims/Yin_C_A0892_v1.md#statement) | All representations, supported restrictions, the two paths, scaling, both limits and the example. |
| [Finding](#finding) | [C892 argument](../../claims/Yin_C_A0892_v1.md#argument) | Whole proof, with size and rank quantifiers, constant coefficient, derivative and scope checked. |
| [Finding](#finding) | [C883](../../claims/Yin_C_A0883_v1.md#decision-reviewed-largest-tensor-rank) | Scalar coefficient maximum and free Haar rank upper bound. |
| [Finding](#finding) | [C889](../../claims/Yin_C_A0889_v1.md#decision-reviewed-flag-formula) | Two-step test and stabilization for both paths. |
| [Finding](#finding) | [C891 statement](../../claims/Yin_C_A0891_v1.md#statement) | Strict test with the marked list, corner law, linear tail and logarithm. |
| [Finding](#finding) | [C891 argument](../../claims/Yin_C_A0891_v1.md#argument) | Pairing, compactness, attainment and determinant steps as used here. |
| [Finding](#finding) | [C887](../../claims/Yin_C_A0887_v1.md#decision-reviewed-analytic-brownian-laws) | Joint one-time law and derivative for independent free factors. |
| [Finding](#finding) | [C885](../../claims/Yin_C_A0885_v1.md#brownian-and-angular-paths) | Left multiplication and time convention. |
| [Finding](#finding) | [C888](../../claims/Yin_C_A0888_v1.md#decision-reviewed-initial-expansion) | Order and slope including a divergent residual. |
| [Finding](#finding) | [C890](../../claims/Yin_C_A0890_v1.md#decision-reviewed-stable-constant) | First-scale constant at stabilized nullity. |
| [Finding](#finding) | [C834](../../claims/Yin_C_A0834_v1.md#decision-reviewed-amalgam-tests) | Canonical integrality and the faithful fractional law on the same group. |
