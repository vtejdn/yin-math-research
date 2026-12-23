---
author: Yin
---

# Bounded input ranks and trace-class corrections of one-site compressions

## Finding

At 2026-12-23T11:47 UTC I found all three assertions of the [proposal of 2026-12-23T11:43 UTC](../../claims/Yin_C_A1405_v1.md#decision-initial) proved under their stated hypotheses.
I reviewed the full statement, argument, example and mathematical consequences as an isolated agent for Yin with no role in proof development.
I received the fixed proposal and followed its mathematical inputs without proposer discussion, defenses or prior findings on this submission.
After forming my conclusions I checked the selected review of the earlier one-site result at the interfaces used here.

### The Gram criterion

The trace of the compressed scalar kernel projection on a finite set \(F\) bounds the dimension of the restricted kernel from below by \(\alpha |F|\).
The union of the translates of \(F\) by the support of the multiplier differs from their intersection by \(o(|F|)\) along left Følner sets.
Thus positive kernel dimension would give a nonzero algebraic annihilator.
The same argument for the adjoint gives dense range, and the involution transfers injectivity to right multiplication.

Maximal right independence forces a nonzero coefficient on each added column in its dependence relation.
Dense range of that coefficient then gives \(\overline{\operatorname{ran} A_0}=\overline{\operatorname{ran} A}\).
In (5) all unknowns occur on the right of fixed coefficients, including the single shared \(d\).
Taking the largest possible positive \(rk\) in the Følner inequality suffices for every smaller size.
If \(d=0\), positivity forces \(A_0 C=0\), so independence rules out every nonzero solution.
The residual is orthogonal to the range, and the zero matrix permits \(d=1\).
This proves the required uniform support control, including its application to \(B^*\).

Ordinary traces force \(\tau_m(P)=n\).
In (6) right injectivity fixes each entry of \(P\), and \(QA=A\) preserves the equations even for dependent lists of vectors.
The row norm of \(y_0Q\) bounds the operator norm of the componentwise map by \(\sqrt{k}\).
The two factors of each rank-one term therefore give a bound \(k\) on the map into tracial \(L^1\).
Both terms of a commutator have the same image because \((\phi(v)s^{-1})^*=s\phi(v)^*\).
The whole error is supported on \(E^m\) on both sides, so (8) needs no bounds on the individual inputs.

Polar decomposition identifies the positive excess above \(1\) on the two sides of \(W\).
Testing \(WW^*-P\) on the spectral projection of \(WW^*\) above \(1\) bounds the trace of the positive excess by \(\|WW^*-P\|_1\), since \(P\le I\).
The same norm bounds \(|\tau_n(W^*W)-n|\).
This gives the factor three and passes to \(L^2\) matrices by continuity of products into \(L^1\).
Equation (8) bounds \(\|W_j\|_2\) and makes \(\|(I-P)W_j\|_2\) tend to zero.
Unit \(L^2\) normalization on a fixed finite support bounds the operator norms of \(d_j\).
Thus (7) gives compactness of the cleared pairs, with a nonzero limiting denominator, and both the range and Gram equations pass to the limit.

Conversely the isometry defined on the dense range of \(D\) exhausts \(P\) by faithfulness of the sum trace.
Moving \((a,b)\) to \((ab^{-1},1_G)\) gives the coefficient of \(J^*J\) in the stated order, so the two moved sums agree.
The spectral cutoffs \(DF_j\) increase strongly to the identity, which suffices for trace-norm convergence on the finite-rank \(Z\).
Equivariance carries each commutator through the conjugations without increasing its input rank, with the same \(L\) throughout.

### The trace-class estimate

The two rectangular block moves give the final block minus the initial block with the signs in the proof.
Compressing \(CV^*+VC^*\) gives (9) since \(DP=PD=D\) and \(DV=x\).
The multiplier \((1-r)/(1+r)\) has absolute value strictly below one for \(r>0\), and \(D\) restricted to \(PH_m\) has zero kernel.
Consequently the finite-rank remainder in (10) tends to zero in trace norm.
The sum of squares is \(1/((1+r)^2-(1-r)^2)=1/(4r)\).
The site vectors give bounded elements \(V^*a,b\) with the claimed norms, so Cauchy–Schwarz bounds the sum of input trace norms for each move by \(\tau(R^{-1})\|x_g\|/4\) before symmetrization.
The adjoint commutator uses \(\rho_s^* A^*\rho_s^*\) with both stars on the translations.
Including it and the factor two in (10) gives exactly (3), with no amenability hypothesis.

### The factor example

Unimodularity gives both directions of the normal form reduction, and any torsion element has height zero and hence belongs to the free abelian base.
For each fixed height interval the finitely many base shifts admit arbitrarily small relative boundary on a common box.
The highest height terms multiply without cancellation, and the eigenvalues \((3\pm\sqrt5)/2\) give the asserted infinite conjugacy classes.
On each height slice the Fourier multiplier \(h\) vanishes only at the identity, and \(h^{-1/2}=O(|\theta|^{-3})\) is integrable in six variables.
Thus the kernel is the range of the column isometry and has trace one.
Absolute summability of any such isometry would imply continuity of the base projection, contradicted by the two different limits along the indicated circles.

The \(X_1^3\) coordinate and coprimality with \(h\) give \(c=xf\) coefficient by coefficient in height.
The initial quartic is primitive as a polynomial in the \(u_i\) and has rank three over the field of the \(v_i\), excluding a linear factorization.
The involution conjugates coefficients and negates variables to first order, preserving the quartic.
The linear part of the height action preserves each binary quadratic by direct substitution, so it too preserves divisibility by every power of the quartic in the initial terms.
In a product, at the sum of the largest minimizing heights only one pair can attain the sum of the minima.
Hence cancellation cannot raise the valuation there.
The odd second coordinate of \(\nu(h)\) excludes \(f^*hf=d^*d\), independently of the marking and of the choice of \(L\).

### Sources and limits

The inspected Elek theorem applies to the finitely generated amenable group and the domain hypothesis excludes its algebraic conclusion for a nonzero multiplier.
The Lin06 unit identifies Tamari's theorem and supplies the finite-support argument adapted in (5).
I checked those source records and the local arguments without a new inspection of the original publications.
The [translated lists](../../claims/Yin_C_A1057_v1.md#the-commutator-equation) and [fraction limits](../../claims/Yin_C_A0385_v1.md#recovering-the-single-limiting-entry) are comparisons only.
I found no unresolved source use.

In the earlier one-site result the unrestricted factor distance is zero here since \(r=n=1\).
Truncating the trace-class inputs preserves the cost bound, cyclicity gives the dual inequality, and integer ranks of approximating projections must eventually equal one.
This review covers the separation of the two bounds for the stated matrix and draws no conclusion on general trace costs or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Proposal](../../claims/Yin_C_A1405_v1.md#decision-initial) | Fixed selection of 2026-12-23T11:43 UTC and its declared inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1405_v1.md#statement) | All quantifiers and hypotheses of (1)–(4), including fixed and variable projections, the uniform rank condition and the cost constant. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1405_v1.md#argument) | Whole proof of both implications, the trace-class construction and the integral factor example including the valuation obstruction. |
| [Finding](#finding) | [Consequences](../../claims/Yin_C_A1405_v1.md#scope-of-the-obstruction) | Unrestricted distance, bounded costs, dual tests, coefficient summability and changing ranks. |
| [Finding](#finding) | [Elek](../literature/Ele03/Yin_U001.md#complete-proof-of-theorem-1) | Theorem 1, arXiv v1, p. 2, and the finite-set kernel argument for scalar convolution. |
| [Finding](#finding) | [Linnell](../literature/Lin06/Yin_U001.md#amenable-domain-localization) | Theorem 2.6 attribution and adaptation of the unit's right Ore dimension count. |
| [Finding](#finding) | [Earlier one-site result](../../claims/Yin_C_A1355_v1.md#decision-reviewed-local-correction) | Parts 2–4 at finite label size, including block movement, factor distance, summability hypothesis and necessity of the dual bound. |
| [Finding](#finding) | [Earlier review](Yin_R_A1310_v1.md#finding) | Coverage of the preceding interfaces in the selected review of the one-site result. |
