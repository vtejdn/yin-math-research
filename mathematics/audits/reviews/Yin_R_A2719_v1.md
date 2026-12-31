---
author: Yin
---

# Independent review of the subgroup variance criterion in C2734 v1

## Finding

On 2026-12-31T11:43 UTC an isolated agent outside proof development reviewed the whole statement and argument of C2734 v1.
The reviewer read the claim and the A0006 v2 contract, then checked the relevant mathematical inputs in C2731 v1 and C377 v4 without prior findings, development discussion or author defenses.
The equivalence, the restricted unitary test and the conditional Fourier conclusions hold at the stated scope.
This review does not determine whether the single-coordinate bound holds or whether A0006 v2 is complete.

For finitely generated \(H\), identifying words for a finite generating set in the two presentations of \(U\) presents the double.
The single-edge normal form embeds both factors with intersection \(H\).
Cyclic reduction conjugates each element either into a factor or to an alternating word of length at least two whose first and last syllables belong to different factors.
Every positive power in the second case remains reduced and nonempty.
This proves torsion-freeness and allows an embedding of the double into \(U\), with no bound needed on the lengths of the identifying words.
Right cosets preserve the regular laws and inverse norms.
For \(g,h\) in the two factors, \(g^{-1}h\in H\) forces both to belong to \(H\) by the intersection property.
This yields (3) for polynomials, and the trace Cauchy–Schwarz inequality gives convergence of the products in trace norm under square-norm approximation.

The expression \(f=x_1-x_2\) has fixed syntax with two lists of labels, independent of \(H\) and of the embedding.
Under condition 1, C2731 supplies a common loss bound for this syntax and the original inverse bounds, even without a prescribed convergent sequence.
Block elimination in the integral square formed from C2731 (7) gives rank equal to the order of the invertible auxiliary block plus the scalar rank.
Integer ranks therefore make each nonzero \(f\) injective with the regular probability trace.
If \(V_H(x)\ne0\), (3) forces \(f\ne0\), and any kernel projection \(q\) of the variance satisfies \(\|fq\|_2^2=2\tau(qV_H(x))=0\).

For \(Y=f^*f/2\), the spectral projection of \(E_HY\) below \(u\) tests the trace of \(u-Y\) against a projection, giving at most the trace of its positive part.
The integral of \((u-t)_+/u^2\) from zero to one is \(-\log t+t-1\) for \(0<t<1\), vanishes for \(t\ge1\) and diverges at zero.
Adding \((1-t)_+\) and integrating nonnegative functions gives the extended logarithmic comparison.
The bound \(\log^-(s^2/2)\le 2\log^-s+\log 2\) gives (4) with total trace one.
For arbitrary \(H\), countability permits an increasing exhaustion, and the subgroup Fourier projections converge in trace square norm on each input.
Uniform operator bounds give the same convergence for the variances and convergence of every moment on a common compact interval.
If the final variance is nonzero, \(x\) belongs to none of the smaller subgroup algebras, so all approximating variances are injective.
The continuous truncations \(\min(M,\log^-t)\) with value \(M\) at zero pass the common bound to the limit and exclude kernel mass as \(M\) increases.
The identically zero variance separately costs zero under the omitted-zero convention.

The direct product with the infinite cyclic group is finitely presented and torsion-free, hence eligible for condition 2.
For (1), the gap bounds \(\|(KK^*)^{-1}\|\) by \(1/\lambda\), and the last compression \(D\) of the kernel projection is a positive contraction.
If \(D\xi=0\), the last-coordinate vector \((0,\xi)\) lies in the closed range of \(K^*\), so it equals \((T^*\eta,e^*\eta)\).
The square injective \(T\) has dense range by equality of the traces of its initial and final projections, forcing \(\eta=0\).
The commuting adjoint factors \(I+zt\) and \(I+z^{-1}t\) give a unitary quotient with denominator inverse norm at most two.
The constant term of the norm-convergent expansion is \(I-t^2\), giving variance \(D^2(1/2-D^2/16)\).
The factor ranges from \(7/16\) to \(1/2\), so the variance loss dominates twice the coordinate loss.
Bounded integral complexity gives only finitely many expression patterns up to label choices, and neither inverse estimate invokes a bound on \(T^{-1}\).
Thus the restricted tests recover the full quantifiers of condition 1.

For \(x\notin\mathcal N(H)\), injectivity and the loss bound give \(\log\tau(V_H(x))\ge\tau(\log V_H(x))\ge-C\).
Writing \(a=e^{-C/2}\), we obtain \(\operatorname{dist}_2(x,\mathcal N(H))=\sqrt{\tau(V_H(x))}\ge a\).
At each inversion the common Gram interval stays away from zero and has a finite upper bound by induction on the syntax.
Approximating the reciprocal there and multiplying by the adjoint gives uniform word polynomial approximation, with earlier approximations propagated through finitely many polynomial operations.
An error at most \(a/4\) in operator norm bounds the Fourier tail beyond its word radius by \(a/4\) in Euclidean norm.
The part within the ball outside \(H\) therefore has norm at least \(a/2\), giving (2) with the pre-evaluation word count as cardinality bound.
Taking \(H\) generated by the threshold positions forces the full support into \(H\), and each such position already belongs to the support.
Grouping equal words and testing their membership in \(H\) determines the polynomial's \(L^2\)-distance to \(\mathcal N(H)\), which is at most \(a/4\) in the membership case and at least \(3a/4\) otherwise.
This separates the two cases by finitely many tests for each fixed syntax and bound without requiring computable constants.

The direct source identifications suffice for these uses.
C377 records the general normal-form input from DW13 v3, Proposition 3.7, Corollary 3.9 and Remark 3.13(ii), independently of the extra hypotheses of its analytic construction.
C2731 supplies the conditional integer-rank and scalar estimates and the uniform approximation argument.
This review checks their application, without a fresh audit of their underlying sources or other conclusions.
The introductory comparison to C1127 supplies no proof step.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2734 v1 statement](../../claims/Yin_C_A2734_v1.md#statement) | All quantifiers, equivalences, restricted family and conditional support conclusions. |
| [Finding](#finding) | [C2734 v1 argument](../../claims/Yin_C_A2734_v1.md#argument) | Whole proof, including arbitrary subgroups, both inverse bounds and finite tests. |
| [Finding](#finding) | [C2731 v1 coordinate](../../claims/Yin_C_A2731_v1.md#single-coordinate) | Complexity, positive row gap and omitted-zero coordinate loss. |
| [Finding](#finding) | [C2731 v1 consequences](../../claims/Yin_C_A2731_v1.md#three-consequences-which-also-suffice) | Conditional rank integrality and uniform scalar loss as inputs. |
| [Finding](#finding) | [C2731 v1 bounded inverses](../../claims/Yin_C_A2731_v1.md#uniformly-bounded-inverses) | Bordered realization, fixed-pattern uniformity and norm approximation. |
| [Finding](#finding) | [C377 v4 normal form](../../claims/Yin_C_A0377_v4.md#tail-preservation-of-every-finite-reduced-loop) | Vertex embeddings and reduced words for the one-edge double. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace conventions and scope comparison only. |
