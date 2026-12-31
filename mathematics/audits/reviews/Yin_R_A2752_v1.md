---
author: Yin
---

# Independent review of the single-site determinant formula

## Finding

At 2026-12-31T15:39 UTC an isolated agent who had no part in developing the proof checked the entire statement and argument of C2766 v1.
The reviewer received the fixed mathematical text, the comparison passages and contract identified below, and the applicable rules, with no development discussion, author defenses or prior findings.
The proof establishes (1)–(5) and the two series bounds using (6).
The replacement by (6) applies only to the series inequalities, as the distinction below illustrates.

**Matrix equation.**
The compression of \((X+T)^{-1}\) to the identity is strictly positive.
Its inverse gives the multiplier for the constraint \(\xi(e)=z\), and subtracting the fixed contribution \(z^*Tz\) gives (7).
For \(z\ne0\) the minimizing vector has strictly positive \(X\)-energy by injectivity, even if \(X\) has no spectral gap.
This proves strict positivity and gives the strict inequality under scaling by \(a>1\) by testing the same vector.
For small \(s>0\), spectral convergence on the finite-dimensional compression gives \(sE((X+sI)^{-1})\le bI\), hence \(\beta U(sI)\ge sI\).
This traps the decreasing iterates above \(sI/\beta\).
The least comparison factor between positive solutions is attained on a generalized eigenvector, so strict scaling excludes a factor greater than one in either direction.
Monotonicity of the iterates in \(b\) supplies a common lower bound on compact interior intervals, where uniqueness identifies every subsequential limit.

**Trace and endpoints.**
For Hermitian increments the resolvent derivative under the trace has two factors of the resolvent, which combine by cyclicity.
Locally one can use half the lower spectral bound of \(T\) for domination throughout the perturbation.
Equation (1) gives \(E((X+T_b)^{-1})=bT_b^{-1}\), so the linear term in the change of \(T\) vanishes.
On a compact interior interval the resolvent identity bounds the total quadratic error by a constant times the largest increment norm times \(\operatorname{Tr}_k(T_d-T_a)\).
This tends to zero because \(T_b\) is continuous and increasing in matrix order.
The argument needs neither commuting increments nor a differentiable solution path.

At one the lower bound \(T_b\ge\beta U_{1/2}\) for \(b\ge1/2\) makes the logarithmic trace difference tend to zero, while \(T_b\le\beta I\) gives the other side of the growth estimate.
At zero one can regularize the logarithm by \(\epsilon I\) before comparing \(X\), \(X+T_b\) and \(X+\beta I\).
This gives convergence of the middle trace even when the limit is \(-\infty\).
Near zero, (8) gives a one-sided limit for \(f\), bounded above by the loss when the loss is finite.
Any finite limit forces integrability of \(-\log\det T_b\) there, and monotonicity then forces \(-b\log\det T_b\to0\).
Thus infinite loss forces \(f(0+)=+\infty\) without subtracting two infinite limits.
The absolutely integrable term \(k\log\beta\) has integral zero, giving (2) in summed trace.

**Fixed root and finite supports.**
Reduced words exclude cycles in the incidence graph, with the factor labels keeping even trivial factors separate.
Right translation identifies each coset form with \(X\) based at its incoming site.
The weighted norm uses \(I_m\otimes V\), which commutes with \(P\otimes I_k\).
The projected coordinate vector divided by \(1-b\) therefore minimizes the full site cost for the prescribed value.
Subtracting the incoming cost gives the child contribution \(\beta V\), whereas the root retains the full factor \(1/(1-b)\).
Each finite-depth upper approximation requires only finitely many child branches after truncation with the incoming value fixed.
Errors can be divided among these disjoint branches, and every finite list belongs to some finite depth.
This justifies both directions of (3) even for infinite factors.

**Integral coefficients.**
The support of \(|A|\) contributes twice the omitted-zero loss and the kernel contributes zero to \(-\mathrm t\log X\).
The residual realizes the squared distance to \(\overline{\operatorname{ran}A_i^*}\) in the infimum, including when that range is not closed.
Testing all complex combinations proves the Gram inequality in matrix order.
With \(R=I\), separate real approximations of the \(k\) columns force the trace of the positive semidefinite error to zero, controlling every off-diagonal entry as well.
The root equations have a rational solution from \(Pe_1/(1-b)\) for each coordinate value, and the homogeneous spaces at all sites have rational bases.
Finite rational approximation therefore keeps the prescribed columns fixed before clearing denominators.
Common scaling multiplies \(\det G\) and \(|\det R|^2\) by the same factor, yielding (4).
For (6) one may instead approximate a real eigenvector of \(U_b\) for its least eigenvalue with the root free to vary.

**Limits and constants.**
Use \(h=-\tfrac12\log\det U_b\) on the full open interval, with the finite tests at the rational projections.
Assigning zero at one makes the dyadic right step functions increase under refinement and converge on the interior.
The Walsh recursion gives the required diagonal by summing \(r\) contributions \(1/m\) from the removed rows.
A strict threshold leaves a positive margin at some finite level, and the positive infima at its finitely many nodes can all be approximated within that margin after taking logarithms.
The intervals to the right and left of \(2^{-j}\) have lengths \(2^{-j}\) and \(2^{-j-1}\), respectively, giving the two constants in (5).
Writing \(g\) for (6), the eigenvalues in \((0,1]\) give \(g\le h\le kg\).
Thus the lower and upper series factors for \(g\) are \(1/2\) and \(k\).
The exact limit in (5) retains \(h\).
For instance \(A=I_2,\ c=2\) gives \(U_b=I_2/4\), \(g=\log 2\) and \(h=2\log 2\) throughout.

**Scope and sources.**
The [scalar inverse convention](../../claims/Yin_C_A1694_v1.md#statement) agrees since \(d_X(T_b)=1-b\) in size one.
The [scalar logarithm comparison](../../claims/Yin_C_A1695_v1.md#pivots-and-inverse-variables) uses the same inverse variable and supplies no premise for the matrix argument.
In [C2765 (2)](../../claims/Yin_C_A2765_v1.md#statement) distinct consecutive conjugate indices leave a nonzero intervening power of the free generator.
The [difference formula](../../claims/Yin_C_A2765_v1.md#the-interval-and-its-one-constraint) inverts by partial sums, with the final boundary value zero exactly under the zero-sum constraint.
These checks cover the cited interfaces only.
No further substantive external theorem was needed for the argument, and no separate literature or priority audit was undertaken.
Under the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), \(0\le\operatorname{rk}(A)\log c\le k\log c\) accounts for uniformity at fixed \(k,c\).
This review establishes the tests and leaves the individual and uniform lower-bound questions open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2766 v1 statement](../../claims/Yin_C_A2766_v1.md#statement) | All hypotheses and conclusions, with the single-list replacement confined to the two series bounds. |
| [Finding](#finding) | [C2766 v1 argument](../../claims/Yin_C_A2766_v1.md#argument) | Entire proof including the noncommuting path, both endpoints, root minimization, integral approximations, dyadic limits, constants and cited interfaces. |
