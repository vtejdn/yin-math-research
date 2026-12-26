---
author: Yin
---

# Common prescriptions for two response frames

## Finding

At 2026-12-26T09:04 UTC an isolated agent who took no part in proof development independently reviewed the full statement and argument of the [fixed candidate](../../claims/Yin_C_F0576_v1.md#decision-common-candidate) for Yin.
The reviewer received the candidate, its listed mathematical inputs and the relevant Task scope, with no development discussion, author defense or prior review findings.

**The deterministic assertions hold** under the stated tests, using the Euclidean projection onto the orthogonal complement in the last recovery estimate.
There is no remaining proof gap at this scope.
The positive-sign argument for small \(\theta\) requires a bounded projection, as detailed below.
The result supplies pointwise tests for Axis A and leaves their realization and analytic normalization across a disk open.

### Relative determinant

Let \(b\) be the maximal difference rank after any prescribed restriction and \(m\) the remaining width.
The restriction preserves (1) by zero extension, and \(m\ge 2c\) leaves room for \(c\) additional columns even when \(b=c\).
In the expansion at \(w_*+zw_0\) all \(c\) factors of \(z\) must come from the \(F\) rows.
The remaining determinant has modulus \(\Lambda\), giving the claimed coefficient lower bound since both evaluating vectors have controlled norm.
When \(|p(w)|\gtrsim1\) the selected difference rows are independent, and their full volume is at most \(\binom{m}{b}^{1/2}\|w\|^b\Lambda\) by summing squared minors.
The joint volume is this volume times the product of the \(c\) row singular values of \(F|_{\ker(F-G)}\).
This follows by projecting the \(F\) functionals off the span of the difference functionals in the dual space.
The joint volume dominates the modulus of the selected mixed minor, which is \(\gtrsim\Lambda\).
The upper bounds on the other singular values therefore give the required right inverse even for arbitrarily small \(\Lambda\).
The same calculation uses the empty volume for \(b=0\).
Choosing the largest coefficient norm among the mixed minors at rank \(b\), with a fixed tie rule, retains the lower bound and is Borel on each rank stratum.
The test can depend on the restriction.

### Uniform observation

The coefficient columns span a space of dimension at most \(2R(p_1+1)\).
Restriction and norm-preserving extension of each row give the same supremum \(\Gamma\), which is at least \(\epsilon^s\).
Fix a unit \(P\) and use the maximizing \(w_*\) and projection error \(e\) from the candidate when \(\delta<1/2\).
The bottom coordinates give \(\epsilon\|c\|\le\delta\).
Holding this \(c\) fixed, differentiation gives
\[
 L(w_*)\wedge(T(w)c,0)
 =-D(L\wedge P_0)(w_*)[w]+DL(w_*)[w]\wedge e .
\]
For \(\|w\|\le1\) the two derivatives are bounded by \(C_s\delta\Gamma\) and \(C_s\Gamma\), respectively.
Indeed, restricting a polynomial to complex radii and bounding each coefficient on the unit circle controls its supremum on the doubled ball, which contains the unit directional disk at \(w_*\).
The wedge norm on the left equals \(\Gamma\) times the distance in (6).
This avoids multiplying the derivative bound by \(\|c\|\).

Corner norm equivalence and (4) now give (7).
For \(\beta>0\), differences on supports of size at most \(D\) detect the chosen scalar component up to fixed factors.
On each fresh block of \(D+1\) axes the alternating sum vanishes, so some nonempty translate retains at least \(1/(2^{D+1}-1)\) of the detected modulus.
The size hypothesis on \(p_1\) supplies \(s+1\) disjoint blocks, also for \(D=0\).
By (3) the \(s+1\) products in the proof use the same \(c\) and individually bounded directions.
Their diagonal evaluation matrix gives minimum stretch \(\gtrsim\beta\).
Projecting these vectors onto the \(s\)-dimensional range at \(w_*\) kills some unit combination, whose norm is then \(\lesssim\delta\) by homogeneity in (6).
Thus (7) gives \(\delta\gtrsim\epsilon/(\epsilon+\eta)\), including the case \(\beta=0\) directly.
For \(\delta\ge1/2\) the bound follows from \(\epsilon/(\epsilon+\eta)\le1\).

A minor using \(q\) bottom rows has formal degree \(s-q\) in the functional variables, counting its \(P\) column separately.
One of these scalar polynomials on the given \(P\) has coefficient norm \(\gtrsim\delta\Gamma\).
By (3) the two tag coordinates admit bounded lifts of the two coordinate units.
Projecting these lifts off \(\ker(f_1,f_2)\) gives a bounded inverse on its orthogonal complement, so both substitutions on fixed-degree coefficients cost at most \(C K^C\).
In these coordinates padding by \(f_2^q\) preserves the coefficient norm.
The powers of \(f_1\) in position \(j\) lie in \([(s+1)j,(s+1)j+s]\).
The intervals are disjoint, and the total degree \(s+(s+1)J\) uses all positions including zero minors.
Thus one fixed formula works for every \(P\).
The bounded multipliers preserve both upper bounds, the error bound following by subtracting \(\widehat T(w)c\) inside the wedge.
Only the proof uses the coordinate change.

### The ordered change

I checked the Boolean derivative argument through its completion of the highest degree and induction.
The interpolation controls every residual pair outside the common deletion even when the differentiating monomial meets that pair.
The disjoint bases then control repeated indices, and the diagonal correction forms kill the added linear term in the next induction step.
In particular the further deletion depends on the quadratic array and linear list and works for all polynomials of weighted degree at most \(d\).

Here use \(h=R^2,\ l=(p_1+1)R^2+8rR,\ k=0,\ d=2a_0\) in that estimate.
Take the square-free auxiliary quadratic part of \(S_{t'}\) and keep \(\Delta=S_{t'}-S_s\) unreduced in the linear response forms.
The expression for \(P_x(S_{t'}-\Delta)\) agrees with (8) on corners and has weighted degree at most \(2a_0\).
Its linear coefficient in the allowed directions is \(-\operatorname{Tr}(A\,D_y\Delta(x,0)[y])\).
The common list includes all coefficients in \(x\) of the linear part of \(S_{t'}\), so neither the deletion nor a choice in (9) needs to vary with \(x\).
There are at most \((p_1+2a_0)R^2\) excluded forms, giving the asserted sufficient width after allowing for the deletion and \(2rR\) free dimensions.

Use the two orders of the inverse difference for the row and column derivatives respectively.
For \(W_0=e_a e_b^{\mathsf T}\), write \(V=V_{t'}^+(y)\) and \(U=U_{t'}^+(y)\).
The trace of the four terms in the stated order, with the gradient inserted, is
\[
 (u_0 X A)_{ab}
 +\sum_{i=1}^r(\pi X A)_{i,\cdot} V e_i
 +\sum_{i=1}^r(\pi Y A^{\mathsf T})_{i,\cdot} U^{\mathsf T} e_i
 +\sigma (u_0 Y A^{\mathsf T})_{ab}.
\]
Its modulus is \(\lesssim\epsilon\) at every corner.
Consequently choose \(c_i=(-Ve_i,-U^{\mathsf T}e_i)\), bounded by the response bounds and (9).
The remaining error lies in \(V_{D+1}\) and has coefficient norm \(\lesssim\epsilon\) by corner norm equivalence.
This proves (10) with the actual restricted rows of \(\pi\), with no relation between \(U\) and \(V\).

### Cofactors and rates

For the cofactor choice of \(P_x\), the maximum in (8) is at most \(2\epsilon\).
The differential of \(P_x\) at \(S_x\) equals \(a^{-2}p^2\,d(q/p)\) off the singular pivot.
The trace convention puts the \(j\) factor on the left in (11), and clearing denominators gives the identity everywhere.
Each factor has degree at most \(2k\) on the cube, including degree zero at \(k=0\).
The lower bound for \(|p|/a\) is used only in the subsequent normalized estimates.

For \(j\ne l\) the two factors divided by \(p\) have distinct unit coordinates outside \(I\), giving (4) with \(\eta=0\) and the separate columns claimed.
For \(j=l\) the common coordinate and subtraction give
\[
 |\lambda+\mu|+\theta(|\lambda|+|\mu|)
 \lesssim\|\lambda h+\mu h'\|.
\]
Under (12) the lift costs only an additional \(\sqrt\epsilon|\mu|\), absorbed if \(\theta\ge\sqrt\epsilon\) throughout.
In (5) the lower bound relative to \(\Gamma\) is thus of order at least one for \(\eta=0\) and at least \(\sqrt\epsilon/(1+\sqrt\epsilon)\) for \(\eta=\sqrt\epsilon\), up to the allowed costs.
The error in (10) stays at \(\epsilon\Gamma\) in both cases.

At a separated corner the same inequality gives a right inverse of cost \(\lesssim1/\theta\) for the two signed rows, so a projected error \(\lesssim\epsilon\) yields \(\lesssim\sqrt\epsilon\) for each lift.
At a close corner with positive sign the \(j\)-th column controls the projected sum and (12) controls the projected difference since \(\|P_0\|\le1\) for the orthogonal projection.
This step extends to \(\|P_0\|\lesssim1\).
Arbitrary oblique projections would invalidate this inference even at the level of the two vectors.
For example, with \(t=\sqrt\epsilon\), \(h=h'=1\), \(u=e_1+t e_2\), \(v=e_1-t e_2\), the idempotent \(e_3(e_3^{\mathsf T}+t^{-1}e_2^{\mathsf T})\) kills the sum but sends \(u\) to \(e_3\).
For negative sign even an orthogonal projection can retain the common nonzero vector when \(u=v\) and \(h=h'\), although \(Z=0\).

### Source scope

The cited fixed arguments supply the derivative estimate, rectangular identities and disjoint powers used here.
I found no missing substantive external input to the deterministic proof.
I checked the two site estimates at their conditional interfaces only.
They require a qualifying isometry of the combined span, and their exceptional sites may depend on the normalized polynomial and frame.
Their threshold \(e^{-(\log n)^3}\) must be charged to the permitted costs when used as a lower bound.
The tests alone give neither a uniform set of sites for arbitrary varying choices nor the planar convergence conclusion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0576_v1.md#statement) | Both deterministic prescriptions, norms, dimensions and uniform bounds (1)–(5). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0576_v1.md#argument) | Whole argument beginning with the mixed minor, its measurable selection and restrictions. |
| [Finding](#finding) | [Volume](../../claims/Yin_C_F0576_v1.md#volume) | Common coefficients in (6), Boolean dimension test and (7). |
| [Finding](#finding) | [Row](../../claims/Yin_C_F0576_v1.md#row) | Polynomial formula, fixed degree and all three bounds. |
| [Finding](#finding) | [Change](../../claims/Yin_C_F0576_v1.md#change) | Statement and proof of (8)–(10), width and conditional site tests. |
| [Finding](#finding) | [Columns](../../claims/Yin_C_F0576_v1.md#columns) | Statement and proof of (11), comparison under (12), both rates and complementary orthogonal projections. |
| [Finding](#finding) | [Axis A](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scope of the motivating planar problem only. |
| [Finding](#finding) | [Boolean derivative](../../claims/Yin_C_F0570_v1.md#statement) | Estimate and proof with common deletions and arbitrary polynomial coefficients. |
| [Finding](#finding) | [Cofactor responses](../../claims/Yin_C_F0570_v1.md#response) | Unreduced difference, two orders and excluded forms. |
| [Finding](#finding) | [Rectangular responses](../../claims/Yin_C_F0574_v1.md#change) | Rectangular sizes and derivative before any symmetry specialization. |
| [Finding](#finding) | [Single direction](../../claims/Yin_C_F0566_v1.md#directions) | Separation of powers only. |
| [Finding](#finding) | [Ordinary sites](../../claims/Yin_C_F0539_v1.md#statement) | Conditional fixed-width, fixed-degree interface and exceptional sets. |
| [Finding](#finding) | [Enlarged sites](../../claims/Yin_C_F0545_v1.md#visibility) | Conditional combined-frame interface with extra output directions. |
