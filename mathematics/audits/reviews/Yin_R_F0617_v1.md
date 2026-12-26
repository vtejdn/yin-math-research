---
author: Yin
---

# Independent review of spectral growth for nested Moore–Penrose expressions

## Finding

At 2026-12-26T14:03 UTC an isolated review agent for Yin checked the full statement and argument of the [fixed candidate](../../claims/Yin_C_F0615_v1.md#decision-compression-candidate) dated 2026-12-26T13:59 UTC.
The reviewer had no role in proof development and received the candidate, its scoped dependencies and the indicated Task context without development discussions, defenses or prior review findings.

**I found no mathematical gap requiring repair.**
The argument establishes both finite tests, the bounded comparison (9) for a common commuting background and the tail bound (3) for the original norm.
The tests can have different outcomes.
For \(T(X)=X_1\) the ordinary supremum is \(\max(1,t)\), while \(\mathcal A=\mathbb R^g\) allows an infinite supremum even with zero perturbation.
The result concerns the fixed evaluation syntax and gives no conclusion about invariance under rational rewrites at singularities or Brown measure convergence.

### Rectangular actions and the two size bounds

For \(L\) with \(p\) input and \(q\) output channels, \(v,r,b_0\) in (5) have \(q\) channels and \(w\) has \(p\).
The first two equations determine \(Lw\) as the projection of \(v\) onto \(\operatorname{ran}L\).
The third places \(w\) in \(\operatorname{ran}L^*=(\ker L)^\perp\), where \(L\) is injective.
Conversely the minimum norm solution supplies the residual and belongs to that range, so a witness \(b_0\) exists.
For \(L=0\) this forces \(w=0\) even if \(v\ne0\).
The adjoint action uses \((L^*)^\dagger=(L^\dagger)^*\) by singular value decomposition and reverses the channel roles.

Thus all three child equations can be imposed on the same new evaluation of \(L\), whatever its new rank.
Their lists already contain every auxiliary vector and cost at most \(3d(L)\) in total.
Sums preserve the separate results, products preserve the intermediate vector with order reversed for adjoints, and each parent adds at most its two channel counts.
At a letter both endpoints lie in the retained space, so projection preserves its equation.
For transport, the common isometry intertwines the Hermitian letters on the span of the lists, including every leaf input, and constant channel maps commute with site transport.
This verifies the induction through repeated inverse symbols without requiring the inverse of a compression to equal the compression of the inverse.

A nonzero eigenvector remains nonzero, giving the original size bound \(d\).
In a joint eigenbasis of the commuting part, weighted row selection preserves the Gram matrix on \(E\) of dimension at most \((2g+1)d\).
Indeed the row outer products live in real dimension \((\dim E)^2\) and a dependence eliminates a positive weight while keeping all weights nonnegative.
The resulting isometry intertwines the diagonal actions on \(U\) because \(A_jU\subset E\).
The transported compressions of \(Y_j\) agree there as well and cannot increase the norms.
Selection keeps admissible joint values even for unbounded or nonclosed \(\mathcal A\).
Both reductions preserve the strict input bound, and an infinite supremum over finitely many sizes is infinite at some fixed size.

### Growth and finite tests

Recursive expansion of (4) and (5) yields polynomial equations with auxiliary real coordinates, including the real and imaginary parts of the eigenpair with the nonzero vector condition.
The strict norm bound is equivalent to positive definiteness of both signed shifts \(tI\pm X_j\), or \(tI\pm Y_j\).
Upper bounds and the least upper bound are first-order conditions, so the graph requires no maximizer.
After coefficient specialization and removal of zero polynomials, at each graph point some remaining sign polynomial vanishes because a graph has empty interior.
The two largest monomials in modulus in that polynomial are comparable.
For large \(t\) their powers of the graph ordinate must differ, giving a finite list of rational exponents.
A finite semialgebraic cover of a ray contains a member covering a final interval.
The lower bound one rules out negative powers, and monotonicity and finiteness extend the comparison back to \(t=1\).
Substitution of one plus the tested norm gives the endpoint estimate, and any smaller nonnegative exponent would contradict the lower comparison.
Each candidate exponent can be tested by clearing rational powers of positive variables and eliminating quantifiers, including branches where coefficients vanish.

### Rank changes and determinant comparison

In (7), \(Q^*(I-QQ^\dagger)=0\) and \((I-P^\dagger P)P^*=0\).
The remaining products use \((P^\dagger)^*P^*=PP^\dagger\) and \(Q^*(Q^\dagger)^*=Q^\dagger Q\).
Consequently the last two terms reduce as claimed, canceling the extra terms from the first even when one matrix vanishes.
After expanding the child differences, each adjointed letter difference is again the same Hermitian difference.
The exterior factors in (6) thus act between the output channels and a single site channel, with a fixed number of summands.

Retain \(H\), the action lists for \(L_i\) and \(R_i^*\) on its basis, and the \(T_Y\) lists for the \(bk\) columns of \(W\).
Their combined size is at most \(ck\) for \(c=1+\sum_i(d(L_i)+d(R_i))+b d(T)\).
The common compression preserves the coefficients \(Z_j\) and hence both \(U_0\) and \(V_0^*\).
For the commuting variant the extra images under \(A,D,E_0\) multiply the dimension by at most \(1+3g\) before row selection.
The difference after transport is \((JJ_H)Z_j(JJ_H)^*\) with \(J_H\) viewed as the inclusion into that enlarged space.
Thus \(c'=((1+3g)c)^2\) suffices.
In either reduction the transported columns solve the new system and are unique when \(f_{Y'}(z)\ne0\).
Their pairings with the columns of \(V_0^*\) give the unchanged matrix \(V_0W\).
Factoring \(I-zT_Y\) and exchanging the two rectangular factors in the determinant gives (8), allowing \(f_X(z)=0\).

For (9), orthogonality of the spectral projections bounds each partial letter difference by \(2t\).
At each of the \(\ell\) steps the original and reduced perturbations have norm at most \(3t\).
The commuting estimate (2) therefore puts every determinant factor in modulus between \(1/2\) and \(3/2\) throughout the stated disk.
With \(k=1\) the reduced log difference costs at most \(mc'\log 3\) per step independently of the diagonal values and all intermediate ranks.

### Tail iteration

For the ordinary test the deleted subspaces may overlap, but \(1\le k\le k_X(u)\) whenever the base case fails.
The truncated input and all its compressions have norm at most \(u\), so (2) bounds the output radii by \(Au^\gamma/2\), also proving the base case.
At each point of the circle the denominator in (8) is admissible and its reduced log modulus is at least \(-mck\log 2\).
The numerator estimate uses the scale \(2u\), where the induction index drops by at least one.
Compressing a best rank approximation gives \(s_l(X'_j)\le s_l(X_j)\), hence the bound by \(C_4H_X(2u)\) holds independently of the subspace chosen at each point.
Only the original log ratio needs integration.

The mean of \(\log|1-r e^{i\theta}|\) is zero for \(0\le r<1\) by the power series and equals \(\log r\) for \(r>1\) by factoring out \(r\).
At \(r=1\) the logarithmic singularity is integrable.
Writing \(h(\theta)=\log|1-e^{i\theta}|\), the identity \(h(2\theta)=h(\theta)+h(\theta+\pi)\) almost everywhere shows that its circular mean equals twice itself.
This gives the stated averages with algebraic multiplicities including repeated roots on the circle.
Each singular value greater than \(u\) contributes exactly \(\log 2\) to \(H_X(u)-H_X(2u)\), absorbing the rank cost with the indicated \(C_4\).
The final substitution yields \(C_1=2^\gamma A\) and \(C_2=C_4\), including \(\gamma=0\).
The quadratic size bound for commuting transport is used only at rank one in (9).

### Source scope

I checked Coste's October 2002 text, Theorem 1.9 and the following remark on printed pp. 11–12 and Theorem 2.6 on p. 28.
I accept elimination and preservation of rational coefficients with real parameters treated as free variables, without re-auditing the underlying root-counting proof.
I checked Bayer and Teichmann's Corollary 2 on p. 3 for the finite counting measure and the real coordinates of the row outer products, where first moments are finite.
The finite dependence argument also proves that selection directly.
The supplied candidate proves the three-term pseudoinverse perturbation identity (7) directly.
I recognize it from the perturbation literature but found no checked external attribution for it in the assigned inputs.
A source check for attribution should match arbitrary rectangular shapes and unequal ranks.
This bibliographic follow-up leaves the mathematical verdict unchanged.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0615_v1.md#statement) | Both tests and exponents, comparison and ordinary spectral tails for the fixed expression. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0615_v1.md#argument) | Whole proof including recursive rectangular actions, size reductions, elimination and all subsequent estimates. |
| [Finding](#finding) | [Difference](../../claims/Yin_C_F0615_v1.md#difference) | Equations (6)–(8) on independent rank strata and both compression dimensions. |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_F0615_v1.md#comparison) | Rank-one replacements about one common commuting tuple and the disk in (9). |
| [Finding](#finding) | [Iteration](../../claims/Yin_C_F0615_v1.md#iteration) | Ordinary norm induction, circular average and constants in (3). |
| [Finding](#finding) | [Rational spectra](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Fixed pseudoinverse evaluation as motivation only. |
| [Finding](#finding) | [Weighted selection](../../claims/Yin_C_F0611_v1.md#weighted) | Gram preservation, selected joint values and simultaneous transport of perturbations. |
| [Finding](#finding) | [Real formulas](../literature/Cos00/readme.md#ordered-real-field) | Semialgebraicity of finiteness and the supremum graph. |
| [Finding](#finding) | [Growth](../../claims/Yin_C_F0591_v2.md#growth) | Leading monomials, final interval and optimal rational exponent. |
| [Finding](#finding) | [Parameters](../literature/Cos00/readme.md#elimination-with-rational-coefficients) | Finite polynomial tests with coefficient specialization. |
| [Finding](#finding) | [Determinants](../../claims/Yin_C_F0591_v2.md#ratio) | Rectangular determinant identity only. |
| [Finding](#finding) | [Iteration method](../../claims/Yin_C_F0591_v2.md#iteration) | One-level comparison and induction with no completion error. |
| [Finding](#finding) | [Circular average](../../claims/Yin_C_F0588_v1.md#interpolation) | Logarithmic mean of each characteristic factor including the boundary. |
