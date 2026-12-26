---
author: Yin
---

# Input domains for inverses over a free product

## Finding

At 2026-12-26T12:31 UTC I independently reviewed the whole statement and argument of [C1953 v1, initial decision of 2026-12-26T12:27 UTC](../../claims/Yin_C_A1953_v1.md#decision-initial) for Yin.
I was an isolated agent with no role in developing the proof.
I formed my mathematical judgment from the fixed text, the [A0003 v3 contract](../../tasks/Yin_T_A0003_v3.md#contract) and the pertinent mathematics of the direct inputs, without development discussions, drafts, defenses or prior verdicts on C1953.
I then checked the selected decisions and the scope and relationship declarations of their reviews.
Both versions of C131 used here have self-reviews and the other seven decisions select independent findings.
I checked the interfaces used below without auditing all earlier source proofs anew.
The comparison with C1950 in the introduction supplies no premise.

**The argument establishes the stated characterization, equivalences and bounds.**
In part 3 the conclusions from (5) onward, including the central support restriction, retain the radical hypothesis.
The conclusion for arbitrary \(b\in D\) is the displayed residual inequality preceding (5).

### Necessity

In C1703 the inverse image of the subgroup space under \(T\) is \(W\otimes\mathcal K\) for the kernel \(W\) of the row off the subgroup.
An orthonormal family in \(W\) gives independent columns of \(M\) because \(T\) is injective.
Polar decomposition bounds the family size by \(n\), and a basis therefore gives both the integer \(r\) and the exact range used in (6).
The leading Gram blocks have zero kernel and hence are affiliated units.
For affiliated columns the same kernel assertion follows from \(a^*a=0\Rightarrow a=0\) applied to their products with a kernel projection.
Successive scalar Schur pivots thus give \(M^\dagger\) over \(D\) by C131 v2.
When \(r=0\), the subgroup range is zero, \(C=\beta\) and \(Z=0\).
The input space is then \(\ker\beta\), on which \(Y\) vanishes by (1).

For \(r>0\), \(P\beta f=0\) is necessary for every actual input.
For sufficiency after closure, \(v=M^\dagger\beta E\) has right support under \(E=P_C\).
Thus the cuts \(E_i\) commute with \(E\), increase to \(E\) and satisfy \(MvE_i=MM^\dagger\beta E_i=\beta E_i\) as bounded operators.
Each cut consists of actual inputs.
This proves the claimed closure even if the range of \(M\) is not closed.

The lift on the identity columns gives \(TV_0=M\) and subgroup expectation \(X\) in \(L^2\).
Consequently \(YE_i=\alpha V_0 vE_i\) is square integrable, including in the subgroup by trace preservation.
The bounded subgroup factor \(vE_i\) permits the \(L^2\) bimodule identity of C1705, giving \(YE_i=\alpha XvE_i=ZE_i\).
The right support of \(Y-Z\) is orthogonal to the range of every \(E_i\), hence to the range of \(E\).
This proves agreement on \(E\) even for a subgroup affiliated output and requires no full-domain density or integrability of \(Y\).
For \(Y\) over \(R\), \(I-E=C^\dagger C\) yields \(Q=(Y-Z)C^\dagger\) over \(R\), and the reverse implication follows from \(CE=0\).
The right support is unchanged on replacing \(C\) by \(C^*C\).

For any rank in (3), a matrix and either support factor through each other by the relative inverse.
For complementary projections \(F,I-F\), their block sum and the identity are the two products of the row and column with entries \(F,I-F\).
The product bound therefore gives equality of these ranks, so the two projection ranks add to the full size.
Since \(M^\dagger M=I_r\), the complementary projection \(MM^\dagger\) has rank \(r\).
Hence the loss is the rank of \(C=P\beta\), at most the rank \(n-r\) of \(P\).
The product bound on \(QC\) also gives the lower bound on \(d(Y)\).

### Attainment and approximation

C1698 supplies one extension for every required size, including the coefficient \(Q\).
The scalar block constructions of C131 v2 followed by direct sums give the specified pencils with constant outside matrices.
The triangular system has invertible affiliated diagonal blocks and the added \(1-h\) equation leaves the output unchanged.
On actual inputs, right cosets reduce the subgroup pencils and injectivity kills all components off \(G\).
The two constant tails of a solution along each \(h\)-orbit must both vanish since the orbit meets \(G\) at most once.
This forces \(L_Cu=0\), hence \(Cf=0\) since the closed product extends the actual composition.
Conversely the common cut of the stack on \(P_C\) solves both subgroup equations with bounded operators and zero \(L_Cu\), so the remaining unknowns can be zero.
This proves exact realization after closure.

Taking \(C=0\) gives attainment for \(Y\) over \(D\), and faithfulness forces \(E=I\) at zero trace loss.
By C131 v1 the scalar solutions with the existential witnesses of A0003 are precisely \(R\).
This identifies the deletion test without deciding it for all torsion-free groups.

For (4), the scalar lower bound and \(D\subset R\) give one implication.
Conversely the graph equations for the entries can share input variables, with additional equations summing each output row.
Solvability on the coordinate columns gives \(LL^\dagger M_0=M_0\), so the selector gives \(Y=A_0L^\dagger M_0\).
With \(S=LL^*\), expanding \(L^*(S^\dagger)^2 C_0\) gives \(L^*S^\dagger-L^*SvS\) in that order.
Moreover
\[
 C_0 S^2=S^3\big((S^3)^\dagger-v\big)S^3,\qquad
 C_0 S^2(S^\dagger)^2=C_0 .
\]
Thus \(Y-A_0Z_0M_0=A_0L^*(S^\dagger)^2 C_0M_0\), and the rank of the rational matrix \(C_0M_0\) is bounded by the approximation error for \((S^3)^\dagger\).
Matrix regularity puts \((S^3)^\dagger\) over \(R\).
Entrywise errors sum to an upper bound for the matrix error, so equality of scalar rank closures suffices in every fixed size.
The resulting feasible factorization only asserts arbitrarily small loss.

### Radical and central cut

The identity \(B_0YB_0=B_0\) gives the residual inequality for all \(b\).
For \(b\in\operatorname{Jac}(D)\), every entry of \(B_0Z\) is radical.
The scalar unit test makes each diagonal pivot of \(I-B_0 Z\) a unit since the Schur correction remains in the ideal.
The residual \((I-B_0Z)B_0\) therefore has rank \(k\operatorname{rk} b\) in each stated rank.
Choosing \(Z=0,\ C=B_0^*\) gives agreement on the kernel of \(B_0^*\) and attains that bound simultaneously.
Indeed the left support of \(B_0\) equals the right support of \(B_0^*\), so the support comparison gives equal ranks even without assuming adjoint invariance.
The integer \(n-r\) dominates the ceiling of this bound.
If \(p\) is central, \(p I_k(I-B_0 Z)E=0\) and commutation with the inverse unit give \(p I_k E=0\).

At finite denominator failure of deletion means \(D\ne R\), so C775 supplies a positive radical element with both supports equal to a nonzero central \(p\).
The trace divided by \(\tau(p)\) on that summand gives \(b\) rank one and forces \(n-r\ge k\).
The lamplighter comparison in C788 has torsion and only limits the inference for general groups.
This review establishes no instance of failure in the torsion-free setting and no completion of A0003.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1953_v1.md#statement) | All quantifiers, (1)–(5), actual input closures, arbitrary ranks, the deletion criterion and finite denominator application. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1953_v1.md#argument) | Whole proof including (6), the two spectral cut constructions, triangular realization, (7), the radical and central projection arguments. |
| [Finding](#finding) | [C1698 v1](../../claims/Yin_C_A1698_v1.md#decision-reviewed-single-inverse) | One free extension for all rectangular rational representations and the graph system before rank adjustment. |
| [Finding](#finding) | [C131 v2](../../claims/Yin_C_A0131_v2.md#decision-division-closure-criterion) | Scalar linearizations, sums of realizations and Gram elimination for affiliated units. |
| [Finding](#finding) | [C158 v2](../../claims/Yin_C_A0158_v2.md#decision-reviewed-exact-subgroup-supports) | Rectangular relative inverses and graph equations with auxiliary variables for regular expressions. |
| [Finding](#finding) | [C1703 v1](../../claims/Yin_C_A1703_v1.md#decision-reviewed-factor-domain) | Exact subgroup range, integer dimension, lift, and zero-column case in (1) of that claim. |
| [Finding](#finding) | [C1705 v1](../../claims/Yin_C_A1705_v1.md#decision-reviewed-factor-expectation) | Bimodularity on bounded right cuts and subgroup square integrability in its proof of (5). |
| [Finding](#finding) | [C131 v1](../../claims/Yin_C_A0131_v1.md#decision-group-algebra-criterion) | The unrestricted equation with both fractions for the same affiliated input characterizes the regular closure. |
| [Finding](#finding) | [C417 v1](../../claims/Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations) | Summed matrix rank and passage from entrywise errors to matrix approximation. |
| [Finding](#finding) | [C788 v1](../../claims/Yin_C_A0788_v1.md#decision-reviewed-maximal-ideals) | Elementary radical unit test independent of nilpotence bounds and the limited comparison with the binary lamplighter. |
| [Finding](#finding) | [C775 v1](../../claims/Yin_C_A0775_v1.md#decision-reviewed-radical) | Part 1 at finite denominator gives the positive radical element and the nonzero complementary central support when the two rings differ. |
