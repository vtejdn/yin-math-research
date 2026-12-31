---
author: Yin
---

# An obstruction to removing the modulus by changing coordinates over the cyclic subgroup

On 30 December 2026 UTC a delegate for Yin tested the single modulus in [D192](Yin_D_A0192.md#one-diagonal-modulus) on [S49](../strategies/Yin_S_A0049.md#route) for [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract).
The test concerns a specific allowed linearization of the interval bit in D192.
It excludes exact lifts to injective group matrices by bounded measurable changes of coordinates over the cyclic subgroup with a bounded left inverse, including a sign applied to only some coordinates.
For two isometric embeddings it also gives a uniform positive lower bound on the error in intertwining the operator and its adjoint at bounded coefficient sum.
Neither argument requires a determinant bound for the ambient group.

Use left convolution, regular trace summed on matrix diagonals, and the associated unnormalized \(2\)-norm.
Write \(U=\langle u\rangle\cong\mathbb Z\), \(g=u+u^{-1}\), \(D=|g|\), \(p=\mathbf1_{(0,\infty)}(g)\), and \(S=2p-1\).
A cyclic matrix has entries in \(\mathcal N(U)=L^\infty(\mathbb T)\).
Use the affiliated algebra for inverses of injective square matrices and unbounded measurable functions, with products taken in that algebra.
An overgroup preserves injectivity and the spectral distribution by [subgroup inclusion](../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients).

## A single occurrence of the interval bit

In the [interval construction](Yin_D_A0192.md#all-scales) let \(rur^{-1}\) be the origin lamp in the separate wreath factor.
Here \(r\) is the added HNN letter.
Before this extension the two cyclic groups are in separate direct factors.
The base embeds by [HNN normal form](../claims/Yin_C_A0377_v3.md#matching-both-possible-britton-pinches), so \(U\cap rUr^{-1}=\{e\}\), also in every overgroup.
Only this trivial intersection and the displayed equations below will be used.

For one occurrence of the bit in [C448 (6)](../claims/Yin_C_A0448_v1.md#the-interval-operator-with-no-free-boundary-variables), compute \(r p r^{-1}b\) using fresh coordinates \(x,a,c,w\), with \(b\) the previously computed input.
Write the four equations after the row multiplication of D192 as
\[
 R_x=x-b,\qquad R_a=a-r^{-1}x,\qquad
 R_c=2gc-(g+D)a,\qquad R_w=w-rc.                                    \tag{1}
\]
Only \(w\) is passed on to the old equations.
Before the row multiplication these are triangular equations with \(R_c=c-pa\).
Substitution recovers the original bit, and lifting the input keeps its original coordinate, with the added outputs zero.
Thus the extra equations preserve injectivity and the small singular spaces of the original system, by [the dimension comparison in C448](../claims/Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold).
Multiplication of the third row by the bounded injective \(2g\) preserves these conclusions.
Integral clearing in other rows leaves (1) unchanged.

Let \(B\) denote the injective square system with (1).
The injectivity and tail of the underlying system are premises from D192 here.
Use \(e_x,e_a,e_c,e_w\) for its input columns and \(d_x,d_a,d_c,d_w\) for its output coordinates at (1).
Let \(X\) be the final selfadjoint matrix of D192 with this choice of \(B\).
In its upper space, ordered as outputs and inputs of \(B\), put \(i v=(0,v)\) and \(j q=(q,0)\).
The off-diagonal dilation of \(B\) is \(A_0+DJ\), with \(K^*K=I-J\) as in D192.
Then
\[
 X=\begin{pmatrix} A_0+D I&K^*g\\ gK&D I\end{pmatrix},
 \qquad
 L v=\binom{i v}{-S K i v},\qquad M q=\binom{j q}{0},
 \qquad XL=MB.                                                     \tag{2}
\]
Indeed \(DS=g\) cancels the lower row and \(gS=D\) gives the correction \(-DK^*K\) in the upper row.
Both \(L,M\) are cyclic, and the input coordinate of the upper space is a left inverse of \(L\).

## Exact lift

Let \(Y\) be a square matrix of any finite size over the complex group ring of any overgroup.
There are no cyclic matrices \(F,G,H\) with
\[
                YF=GX,\qquad HF=I,\qquad H\pi_{\ker Y}=0.           \tag{3}
\]
Here \(\pi_{\ker Y}\) is the orthogonal kernel projection.
The last condition is automatic for injective \(Y\).
For a reducing embedding of the singular system by isometries, \(YF=GX\) and \(Y^*G=FX\), one can take \(H=F^*\) since \(X\) is injective.
Indeed \(XF^*=G^*Y\) annihilates the kernel of \(Y\).
The kernel condition matters because A0006 omits zero singular values.

Suppose (3) holds.
By (2) we have
\[
 YF_0=G_0 B,\qquad H_0F_0=I,\qquad H_0\pi_{\ker Y}=0
\]
with \(F_0=FL,\ G_0=GM\), and \(H_0\) the input coordinate of the upper space applied to \(H\).
For any cyclic column \(v\), the Fourier support of \(Yv\) is contained in the finitely many cosets \(hU\) with \(h\) a group label in \(Y\).
Apply this observation to
\[
 YF_0e_x=G_0d_x-(G_0d_a)r^{-1},\qquad
 YF_0e_c=(G_0d_c)2g-(G_0d_w)r.
\]
Distinct powers \(u^m\) give distinct cosets \(u^m r U\), since coincidence would put a nonidentity power in \(U\cap rUr^{-1}\).
The same holds for \(r^{-1}\) by conjugating the intersection.
Consequently \(G_0d_a\) and \(G_0d_w\) are Laurent polynomial columns.

Set \(q=d_a-d_w r\).
By (1), \(B(e_a+e_c)p=q p\).
In particular \(YF_0(e_a+e_c)p=(G_0q)p\), where \(G_0q\) has finite group support.
This forces a column \(f\) of rational functions of \(u\) with
\[
                              Yf=G_0q.                              \tag{4}
\]
In fact write \(Y=\sum_h h Y_h(u)\) and \(G_0q=\sum_h h b_h(u)\) over the same finite list of distinct cosets \(hU\), with Laurent polynomial coefficients.
The simultaneous system \(Y_h(z)f(z)=b_h(z)\) is consistent almost everywhere on the positive cosine arc by the preceding identity and orthogonality of the cosets.
The ranks of the stacked coefficient matrix and its augmentation each equal their ranks over \(\mathbb C(z)\) off finitely many points, by the minors.
Thus these two ranks coincide over \(\mathbb C(z)\).
A rational solution gives (4) in the affiliated algebra.

Now \(Y(f-F_0 B^{-1}q)=0\).
For the polar decomposition \(Y=V|Y|\), let \(|Y|^\dagger\) be the affiliated inverse on the support of \(|Y|\), extended by zero on its kernel.
Multiplication on the left by \(H_0|Y|^\dagger V^*\) gives \(H_0 f=B^{-1}q\), since \(|Y|^\dagger V^*Y=I-\pi_{\ker Y}\) and \(H_0\pi_{\ker Y}=0\).
Hence \(v=B^{-1}q\) has entries in the measurable functions of \(u\), possibly unbounded.
The last two equations of (1) give
\[
                     v_c=pv_a,\qquad v_w-r v_c=-r .
\]
The two disjoint cosets \(U,rU\) force \(v_w=0\) and \(v_c=1\).
For unbounded entries first multiply on the right by common increasing cyclic cutoffs and then let them increase to the identity.
This contradicts \(v_c=pv_a\) on the negative cosine arc.

## Error at bounded coefficient sum

Let \(Y\) now be integral with total absolute coefficient sum at most an integer \(m\ge1\).
For any cyclic isometries \(F,G\) of compatible sizes, set
\[
 \epsilon=\max\{\|YF-GX\|_2,\ \|Y^*G-FX\|_2\}.
\]
Then
\[
 \big(1+m(1+\sqrt m)\big)\epsilon
     \ \ge\ \frac{4}{\pi\big(4(m^3+1)^2-1\big)}.                   \tag{5}
\]
This test does not require injectivity of \(Y\).

In the upper space of (2) let \(e=(i e_c,0)\), \(d=M d_w\).
The only term outside \(U\) in \(Xe\) is \(-d r\), and \(d^*Xd=D\).
Thus the cosets \(u^l r U\) missed by the support of \(Y\) carry at most \(\epsilon^2\) of the squared Fourier norm of \(Gd\) at the corresponding powers \(u^l\).
Indeed the other part of \(GXe\) lies on \(U\), and \(YFe\) is supported on the cosets meeting the support of \(Y\).
Keeping the remaining at most \(m\) modes gives a Laurent column \(Q\) with \(\|Q-Gd\|_2\le\epsilon\) and \(\|Q\|\le\sqrt m\) by Cauchy–Schwarz.
Using \(Y^*G-FX\) on the same column gives a Laurent column \(R\) with at most \(m\) modes and \(\|R-Fd\|_2\le\epsilon\).

Since \(G^*G=I\), we have \(\|(Gd)^*YFd-D\|_2\le\epsilon\).
Replacing \(Gd\) by \(Q\) costs at most \(m\epsilon\) and then replacing \(Fd\) by \(R\) costs at most \(m\sqrt m\,\epsilon\), since \(\|Y\|\le m\).
Orthogonal projection onto the Fourier coordinates of \(U\) contracts the \(2\)-norm and takes \(Q^*Y R\) to a Laurent polynomial with at most \(m^3\) modes.
However, for \(1\le l\le m^3+1\) the coefficient of \(D\) at \(u^{2l}\) is
\[
 \frac4\pi\int_0^{\pi/2}\cos(t)\cos(2lt)\,dt
       =\frac{4(-1)^{l-1}}{\pi(4l^2-1)} .
\]
At least one such mode is missing, proving (5).

## Scope

The obstruction uses the input and output labels around one genuinely used interval bit.
The test allows arbitrary finite enlargement of the target matrix and group, while the coordinate maps themselves use only the cyclic subgroup.
It does not exclude noncyclic coordinate maps, an approximation required only on shrinking small singular spaces, or a different realization eliminating the intermediate coordinates in (1).
A one-sided approximate lift has no error bound here.
The torsion-free determinant questions remain open in this calculation.

I used the [measured systems of C2570](../claims/Yin_C_A2570_v1.md#statement) only through the specified D192 premise.
The coset calculation uses left convolution and the sets \(hU\).
For the corresponding right module convention see [Nuc18](../audits/literature/Nuc18/Yin_U001.md#nuc18-u001).
I checked the local claims, strategies, computations, ledger and literature for cyclic sign conjugation, spectral bits and double coset arguments, and reused the same-day public discovery in [C2516 v1](../claims/Yin_C_A2516_v1.md#argument).
A bounded search for group von Neumann algebra bimodules, rational realizations of the sign and singular Schur complements gave no input covering this lift.
The proof above uses only the individual cosets, finite linear systems and the stated local inputs.

## One-sided approximation with a kernel test

I continued the test for Yin on 30 December 2026 UTC, replacing the adjoint condition by control on the kernel.
Use the equations in [C2571](../claims/Yin_C_A2571_v1.md#one-scalar-on-the-diagonal), with (1) here.
Require every ordinary literal used in the intermediate system \(B\) either to commute with \(u\) or to satisfy \(U\cap y U y^{-1}=\{e\}\).
In fact this holds using the letters in C2571 with separate gates for group multiplications.
The shift in (6) there commutes with \(u\).
The letter \(a\) of its amalgam belongs to the free group side and is outside the amalgamating subgroup by its exponent.
The base \(u\) has no nontrivial power in that subgroup since the stable letters remain free after killing the base.
Normal form proves the intersection property for that \(a\).
Each \(b_i=t_{0i}\) conjugates \(U\) into the complementary free factor of the original base.
The last HNN letter has the property by the two direct factors.
Inverses do also.
Use copying gates for all intermediate coordinates so only individual group letters or their inverses occur outside the cyclic part.

At bounded total coefficient sum of integral \(Y\) and fixed upper bounds on \(\|F\|_2,\|G\|_2,\|H\|_2\) for cyclic matrices, the three errors
\[
             \|YF-GX\|_2,\qquad
             \|HF-I\|_2,\qquad
             \|H\pi_{\ker Y}\|_2                                  \tag{6}
\]
cannot all tend to zero.
Allow rectangular targets with arbitrarily many zero rows or columns and arbitrary overgroups.
Suppose otherwise.
First discard the zero rows and columns, restricting \(G\) to the active rows and \(F,H\) to the active columns.
The second error now tends to zero in measure, since its additional term has trace norm bounded by \(\|H\pi_{\ker Y}\|_2\|F\|_2\).
The other bounds persist, and both sizes are bounded by the coefficient sum.
Use (2) to pass to \(YF_0-G_0 B\to0\) in \(2\)-norm, \(H_0F_0\to I\) in measure and \(H_0\pi_{\ker Y}\to0\) in \(2\)-norm.
Here \(F_0,G_0,H_0\) use the formulas after (3), with uniformly bounded \(2\)-norms.

### Writing the equations on two arcs

Write \(B\) by fixed double cosets \(U y U\).
Except for the cyclic part involving \(D\), entries are group polynomials.
If \(y\) commutes with \(u\), then \(G_0\) commutes entrywise with \(y\), so this part of \(G_0B\) lies on \(yU\) with coefficients linear in the entries of \(G_0\) over Laurent polynomials, taken separately on the two open arcs where \(D=\pm g\).
Otherwise take a representative \(y\) with trivial intersection.
The coordinates \(u^i y u^j\) in that double coset are unique.
Write its contribution as
\[
                 \sum_j G_0 B_{yj}(u) \,y u^j
\]
with finitely many fixed integral Laurent matrices \(B_{yj}\).
The modes of each \(G_0 B_{yj}(u)\) outside the at most \(m\) indices \(i\) with \(u^i y U\) meeting the target support have \(2\)-norm tending to zero.
This follows by comparing \(YF_0\), supported on the cosets met by \(Y\), since distinct pairs \(i,j\) give orthogonal group coordinates.
Here \(m\) denotes a fixed bound on the total absolute coefficient sum.
Introduce a Laurent polynomial \(P_{yj}\) on these indices by truncation, collecting the coefficients as a bounded finite vector \(\gamma\).
In particular, record also the approximations of \(G_0 d_a\) and \(G_0d_w\) by sparse Laurent columns obtained from the columns \(e_x,e_c\) of (1) just as in the exact proof.
Include their coefficients in \(\gamma\).

Impose the systems \(G_0 B_{yj}=P_{yj}\), the two extra column equations and \(YF_0=G_0B\) written with the \(P_{yj}\) in those places, comparing coefficients of each left coset \(hU\).
Choose one representative for each of the boundedly many cosets needed, expressing every term as \(h\) times a right Laurent polynomial or measurable cyclic function.
These are finite linear systems in the entries of \(F_0,G_0\)
\[
                 L_\pm(z)\xi(z)=N_\pm(z)\gamma                      \tag{7}
\]
on the respective open arcs.
Dimensions, numbers of modes and absolute coefficients in the integral Laurent matrices are uniformly bounded, though exponents need not be.
The residuals tend to zero in \(L^2\) by construction.

### Correcting the equations

Here are two uniform observations for systems with boundedly many terms and bounded dimensions.
On either fixed arc the \(L^2\) norm of a Laurent polynomial with at most \(s\) modes is at least a constant \(c_s>0\) times the Euclidean coefficient norm.
Otherwise take a sequence of counterexamples with coefficient norm one and a fixed number of distinct modes, passing to limits of the coefficients.
After passage to a subsequence every difference of two exponents is either constant or tends to infinity in modulus.
Group modes by bounded difference.
The cross integrals between different groups tend to zero by direct integration.
Within each group remove a common phase and take limits of the coefficients.
A nonzero limiting polynomial has strictly positive square integral on the arc, and at least one group has a nonzero coefficient.
This contradiction proves the assertion.

Also reciprocals of nonzero integral Laurent polynomials of bounded coefficient sum are uniformly bounded in measure on the circle.
Indeed if the sum is at most \(M\), the mean positive logarithm is at most \(\log M\), and the mean logarithm is nonnegative by the leading coefficient and the circle formula for each root.
Thus the measure where the absolute value falls below \(1/T\) is at most \(\log M/\log T\) for \(T>1\).

Use either sign in (7).
Let \(d\) be the rank of \(L\) over the rational function field in \(z\).
Every minor of order \(d+1\) of the augmentation by \(N\gamma\) tends to zero in \(L^2\) on this arc.
In the last column subtract \(L\xi\), then use the residual estimate and the uniform cofactor bounds.
These minors are linear in \(\gamma\), given by Laurent polynomials with uniformly bounded numbers of modes and bounded integral coefficients for each variable.
By the first observation all their individual coefficients tend to zero.
Requiring them to vanish exactly gives a linear system in \(\gamma\) with bounded dimensions and bounded integer entries, taking both signs together and ignoring zero equations.
Only finitely many matrices are possible, so orthogonal projection onto their kernels gives \(\gamma'\) with \(\|\gamma'-\gamma\|\to0\) satisfying both systems exactly.

Now both systems with \(\gamma'\) are consistent almost everywhere on their respective arcs.
Correct \(\xi\) by solving for the negative residual on a nonzero \(d\)-square minor and keeping the remaining unknowns unchanged.
The selected columns span the image almost everywhere and their restriction to the selected rows is invertible there, so all rows are corrected.
At rank zero there is nothing to correct.
Cofactors are bounded and the second observation bounds the inverses of these minors in measure uniformly.
Thus the corrections tend to zero in measure.
Write \(F'_0,G'_0\) for the corrected cyclic matrices.
They may be unbounded, but give
\[
               YF'_0=G'_0B,\qquad
               F'_0-F_0\to0,\quad G'_0-G_0\to0
               \quad\text{in measure}.                             \tag{8}
\]
To see the equality for the actual group operators, all double coset terms in \(G'_0B\) involving noncommuting letters have their exact Laurent coefficients by the additional equations, and the remaining identities on \(hU\) reassemble by multiplication and addition in the affiliated algebra.

### Using the true kernel

For \(q=d_a-d_w r\), the column \(G'_0q\) is a group polynomial by the two extra column equations.
Its expression by cosets has bounded coefficients and boundedly many modes since \(\gamma'\) has bounded norm.
The positive-arc argument of (4) gives \(Yf=G'_0q\) with \(f\) a rational cyclic column **bounded in measure uniformly along the sequence**.
Indeed the stacked coefficient matrix for this system uses only \(Y\), with boundedly many nonzero entries and bounded integer coefficients.
Choose a rational full rank minor, meaning a nonzero maximal minor of that polynomial matrix, and solve with all unused variables zero by Cramer's rule.
The numerators are uniformly bounded on the circle, and the second observation applies to the denominator.
At rank zero use \(f=0\).

Put \(v=B^{-1}q\), a fixed column with the same singular law in every overgroup.
Then \(f-F'_0v\) is in the kernel of \(Y\) by (8), and it is bounded in measure.
It follows that
\[
           H_0 f - v=
              (H_0\pi_{\ker Y})(f-F'_0 v)+(H_0F'_0-I)v
                          \ \longrightarrow\ 0
                          \quad\text{in measure}.                   \tag{9}
\]
We use the following elementary estimates in summed dimensions.
For \(d_T(s)=\mathrm t\mathbf1_{(s,\infty)}(|T|)\), the sum satisfies \(d_{T+W}(s+t)\le d_T(s)+d_W(t)\), by intersecting the two small spectral spaces.
For the product \(d_{TW}(st)\le d_T(s)+d_W(t)\), restrict the small space of \(W\) further to the kernel of \(\mathbf1_{(s,\infty)}(|T|)W\) there.
These estimates justify products with bounded-in-measure factors and convergence of all the indicated differences, using Chebyshev for the initial trace and square norm bounds.

The cyclic columns \(H_0 f\) lie in the same affiliated cyclic algebra in every overgroup.
All differences from \(v\) already lie in the original group algebra of affiliated operators, and convergence in measure is intrinsic to it by subgroup inclusion.
Thus \(v\) is cyclic.
Indeed the sequence is Cauchy in measure on the circle by (9), so it converges there in measure to a measurable column, and uniqueness of the ambient limit identifies it with \(v\).
The last two equations of (1) now give exactly the contradiction in the proof of (4).
This rules out one-sided approximation with (6), without a uniform lower spectral bound on the target.
It still requires control on the full domain, unlike an estimate on a shrinking small singular subspace.
