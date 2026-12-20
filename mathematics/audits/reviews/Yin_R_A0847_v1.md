---
author: Yin
---

# Stabilization of the logarithmic constant and the first compressed derivative

## Finding

At 2026-12-20T07:12 UTC I completed the initial independent review for Yin of the full statement and argument of [C890 v1 registered at 2026-12-20T07:09 UTC](../../claims/Yin_C_A0890_v1.md#decision-initial).
I worked in a separate agent context outside proof development.
I formed my findings from the fixed claim, the cited mathematical inputs, the applicable rules and the [A0009 contract](../../tasks/Yin_T_A0009_v1.md#contract) for scope, then checked the existing reviews of the supporting claims.
I received no proposer discussion, author defense or prior finding on C890.

The argument proves (1)–(4) with the summed matrix trace, including the value \(-\infty\).
The conclusion concerns the constant for the specified perturbations and leaves the broader Task open.

### The two projections

The [division argument](../../claims/Yin_C_A0886_v1.md#right-division-of-the-regularized-column) gives \(T(I-p)=B_{j-1}(0)\) and \(\ker T=qH^n\).
Here \(H\) denotes the tracial Hilbert space.
The map \(p\) on \(qH^n\) is injective since its kernel there lies in \((I-p)H^n\), where \(T\) is injective.
Applying successive projections from right to left shows that \(G=G_{j-1}p\) is injective on each of \(pH^n,qH^n\) and vanishes on \((I-p)H^n\).
This gives injectivity of the original column and of both norm limits.
The half-integer formula of C886 uses the restricted input trace on the initial support of \(G_jp_j\), which is precisely \(P(G_jp_j)\) in the omitted-zero convention.
At order zero \(G_0p_0=p_0\) contributes zero.

For an injective rectangular column \(X=V|X|\) we have \(V^*V=I_n\), so \(|XS|=\big||X|S\big|\) for an input multiplier \(S\).
With \(S=I-e+\lambda^{-1}e\), bounded multiplicativity in the input algebra with state \(\mathrm t/n\) gives the subtraction \(\mathrm t(e)\log\lambda\) after rescaling by \(n\).
The determinant of \(S\) is strictly positive and finite, even when the determinant of \(|X|\) is zero.

For \(e=p\) the scaled column has bottom block \(G\).
Projecting the top onto the closed range of \(T(I-p)\) leaves diagonal blocks \(T(I-p),Gp\) on \((I-p)H^n,pH^n\), with just the upper off-diagonal block possible.
For \(e=q\) the top block is \(T\).
Projecting the bottom onto the closed range of \(Gq\) leaves diagonal blocks \(T(I-q),Gq\) on \((I-q)H^n,qH^n\), with just the lower off-diagonal block possible.
Both triangular columns are injective by the two diagonal restrictions.
The adjoints of the polar isometries of the diagonal blocks preserve the Gram matrix and identify those ranges with the respective input summands.
In HS07 the invariant projection is \(I-p\) in the first case and \(q\) in the second.
The weights \(\mathrm t(e')/n\) of each nonempty diagonal corner \(e'\) cancel its trace normalization after multiplication by \(n\).
Thus the two projected logarithms equal \(c_{j-1}\) and \(c_j\) respectively, also for zero determinants.
With one summand empty only the other restriction remains, so no trace on an empty corner is needed.

An output projection contracts every vector, hence decreases the singular quantiles by the [threshold comparison](../../claims/Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold).
The projected logarithms are therefore lower bounds.
The full logarithm of an injective column is the infimum of the continuous regularized logarithms, giving the upper bounds at the norm limits even when the infimum is \(-\infty\).
This proves (1).
The closed ranges of \(T(I-p)\) and \(T\) are nested with traces \(n-\mathrm t(p)\) and \(n-\mathrm t(q)\).
Those of \(Gq\) and \(G\) are nested with traces \(\mathrm t(q)\) and \(\mathrm t(p)\).
Equality of the two kernel traces gives equality of each range pair by faithfulness, so both projections preserve the corresponding scaled column for every \(\lambda>0\).
This proves (2) without requiring \(p=q\).

### The first scale

On affiliated columns the second equation \(Bx_1=-L'(0)x_0\) for \(P_0x_0=x_0\) is solvable precisely when \(Dx_0=0\), since \(BB^\dagger=I-Q_0\).
Consequently the initial-coordinate image has dimension \(\nu(B)-\operatorname{rk}D\), while the kernel has dimension \(\nu(B)\).
C837 identifies these module dimensions with the support traces even when the Hilbert space image of \(B\) is not closed.
Subtracting \(b_1=\nu(B)\) gives \(d_2\).

In C832 (1) the base matrix is \(B\), the direction is \(L'(0)/\lambda\) and \(\epsilon=\lambda h\).
For a Taylor remainder of norm at most \(Mh^2\), the change in \(F_{\lambda h}\) is at most \(nMh/(2\lambda)\).
At fixed \(\lambda>0\) the regularized difference thus has the finite limit in the proof.
Before passing to that limit, write
\[
 F_{\lambda h}(L(h))-\nu(B)\log h
 =\big(F_{\lambda h}(L(h))-F_{\lambda h}(B)\big)
   +\big(F_{\lambda h}(B)-\nu(B)\log h\big).
\]
C886 at order one gives \(P(C_{1,\lambda})\) on the left.
The last bracket tends to \(P(B)+\nu(B)\log\lambda\) by separating the zero atom and decreasing the cutoff on the positive spectrum.
This addition remains valid if \(P(B)=-\infty\).
Only now subtract \(d_2\log\lambda\).
The leftover \(\operatorname{rk}(D)\log\lambda\) combines with the finite difference limit to give
\(\int_{(0,\infty)}\tfrac12\log(s^2+\lambda^2)\,d\mu_D(s)\).
For \(\lambda\downarrow0\) this decreases to \(P(D)\) by monotone convergence from a bounded upper majorant, including \(D=0\) and a divergent negative integral.
The second limit of (1) gives (3).

### Stabilization and time

In [C888](../../claims/Yin_C_A0888_v1.md#comparing-two-regularizations) the error at \(\alpha=N+1/2\) is \(O(|z|^{1/(2N)})\) and \(b(\alpha)=J+\alpha\beta\).
Thus the residual tends to \(c_N\) through all directions.
Both \(d_{N+1}\) and \(d_{k+1}\) equal the eventual minimum \(\beta\).
Every increment from index \(\min(k,N)+1\) onwards therefore equals \(\beta\), so (2) identifies \(c_k=c_N\) even for \(k=0\) or \(k>N\).

For the affine list \(A_0+\sum_i A_i x_i\) the [flag bound](../../claims/Yin_C_A0889_v1.md#bounding-the-number-of-strict-steps) gives \(d_{R+1}=\beta\) with \(R=n-\beta\) the free Haar rank.
Indeed an excess at length \(l\) forces strict growth in a maximizing flag and first dimension at least \(\beta+1\) by deletion of a repeated or first step, hence \(l\le R\).
This includes the zero pencil with \(R=0\).
C886 uses only coefficients through \(R\) for \(c_R\).
The argument keeps the singular tail estimate at its original order \(N\).

Since \(J=\sum_{j\ge1}(d_j-\beta)\) is a finite sum of nonnegative excesses, \(J=\nu(B)-\beta\) forces \(d_2=\beta\).
By (4) at \(k=1\) and (3), the residual is \(P(B)+P(D)\), necessarily \(-\infty\) if \(P(B)=-\infty\).
The joint law in C887 at each real \(h=\sqrt t\) transfers the singular measure and gives \(J\log t/2\), with the derivative still taken in \(z\).
No law across different times is required.

### Source scope

I accept the bounded product formula from the inspected FK52 passages, including the finite tracial adaptation, and the bounded specialization of HS07 Proposition 2.24, equation (2.60), at the scopes below.
The [ordinary determinant convention](../literature/MS24/Yin_U001.md#determinant-convention) agrees with \(P\) on the injective restrictions used here.
I checked the cited arguments against [R843](Yin_R_A0843_v1.md#finding), [R791](Yin_R_A0791_v1.md#finding), [R786](Yin_R_A0786_v1.md#finding), [R845](Yin_R_A0845_v1.md#finding), [R846](Yin_R_A0846_v1.md#finding) and [R844](Yin_R_A0844_v1.md#finding) at their unchanged uses.
The [relative inverse](../literature/JZ19/Yin_U001.md#regular-closure-definitions) and [Brownian time normalization](../literature/Voi99/Yin_U002.md#unitary-free-brownian-motion) match these uses.
I found no missing source input and did not re-audit the original external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0890_v1.md#statement) | All four formulas, extended values, both free models, affine rank bound and first-order case. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0890_v1.md#argument) | Whole proof, including both triangular projections, the order of the two limits and stabilization of the residual. |
| [Finding](#finding) | [C886](../../claims/Yin_C_A0886_v1.md#decision-reviewed-jet-constant) | Truncated dimensions, ordered products, injectivity, single-scale limits, quantiles and Taylor remainder. |
| [Finding](#finding) | [FK52](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Published pp. 522–524 and 528–529, bounded products on the square input algebra, including zero determinant. |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Author edition pp. 22–23, invariant corners, inherited weights and vanishing determinants. |
| [Finding](#finding) | [C837](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Range on affiliated columns and the initial-coordinate projection of the two-step kernel. |
| [Finding](#finding) | [C832](../../claims/Yin_C_A0832_v1.md#a-perturbation-at-the-regularization-scale) | Formula (1) for the rectangular first derivative at fixed positive scale ratio. |
| [Finding](#finding) | [C888](../../claims/Yin_C_A0888_v1.md#decision-reviewed-initial-expansion) | Equations (1) and (2) for the two analytic paths, arbitrary initial unitaries and Laurent matrices. |
| [Finding](#finding) | [C889](../../claims/Yin_C_A0889_v1.md#the-order-and-its-first-step) | Formula (3) for stabilization of increments beyond the free rank of an affine pencil. |
| [Finding](#finding) | [C887](../../claims/Yin_C_A0887_v1.md#decision-reviewed-analytic-brownian-laws) | Joint law at a single time with the initial marks and analytic parameter convention. |
