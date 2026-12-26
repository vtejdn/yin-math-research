---
author: Yin
---

# A first logarithmic failure at any number of commuting labels after changing the trace

Can the simultaneous factorizations for all one-column omissions in [C1920](Yin_C_A1920_v1.md#independent-choices-on-the-two-sides) and the quotient relations of [C1927](Yin_C_A1927_v1.md#comparing-two-omitted-positions) control the divergent scalar?
A delegated researcher for Yin found a three-column example with a modified trace, using a curved surface of zeros, estimates valid for every pair of characters and a correction by commuting averages for finitely many prescribed subgroups.
The researcher also found the explicit formulas for all the omissions.
I extend the construction to every length, preserving the trace outside an arbitrarily narrow double cone of frequencies.
This gives examples with a prescribed bound on each nonconstant Fourier coefficient down to the summability threshold.

This is a test of the torsion-free part of [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#route) for Yin on 26 December 2026 UTC.
The trace is **not the regular trace**.
In particular the argument does not supply a counterexample to either question in that contract.

## Statement

### Trace and Fourier coefficients

Fix any integer \(d\ge2\).
Use the coordinate characters \(g_i=e^{\mathrm i\theta_i}\) of \(\mathbb T^d\), generating a copy of \(\mathbb Z^d\).
In its group von Neumann algebra \(L^\infty(\mathbb T^d,m)\), with \(m\) Haar probability, replace the trace by integration against a probability \(\mu\) equivalent to \(m\).
Use the **sum** of the diagonal traces and the [notation \(J,L\) of C1920](Yin_C_A1920_v1.md#statement).
Thus \(J(Z)\) integrates \(\log^+\) of the singular values and \(L(Z,Z')\) integrates the absolute difference of the two tail masses above \(e^s\) over \(s>0\).
A controlled matrix has finite \(J\), uniformly in a sequence assertion.
A controlled unit and its inverse are both controlled.

Prescribe a finite collection of subgroups of \(\mathbb Z^d\) of rank less than \(d\), a number \(\kappa>0\) and a nonincreasing sequence \(a_j\) with
\[
           1=a_0\ge a_1\ge\cdots\longrightarrow0,\qquad
                              \sum_{j\ge0}a_j=\infty .
\]
The integral \(d\)-column pencil \(X\) below depends only on \(d\).
One can choose \(\mu\) with all the following properties for that pencil.

* The density is at least \(1/2\) and its distance from one in \(L^1(m)\) is at most \(\kappa\).
  The trace is regular on each prescribed subgroup.
  All nonconstant Fourier coefficients vanish outside a pair of opposite circular cones of arbitrarily small angular radius, avoiding the nonzero real directions of each prescribed subgroup.
  With \(|k|=\|k\|_\infty\), they satisfy
  \[
        |\widehat\mu(k)|\le \kappa |k|^{-(d-1)/2}
                           a_{\lfloor\log_2 |k|\rfloor}
                                  \quad(k\ne0).                      \tag{1}
  \]
* Every matrix over \(\mathbb C[\mathbb Z^d]\) has integral rank for this trace.
  Matrices supported in any rank less than \(d\) have a uniform power bound at zero on the positive singular values, at fixed sizes and bounded integral coefficient sum.
  This bound is independent of the subgroup, the prescribed list, the cone and \(\kappa\).
  It also holds with complex coefficients from any fixed pattern, allowing arbitrary labels in such a subgroup.
* The pencil \(X\) is an affiliated unit with \(J(X^{-1})=\infty\), as is its rational complementary pencil \(Y\).
  In particular \(d\) is exactly the first failing length in the individual test of C1920 with this trace.
  The bound (1) is sharp in its summability requirement, as proved at the end.
  Every replacement by a fixed nonzero constant column in either matrix is a controlled unit.
  There is no partition of the remaining endpoints into two nonempty parts with disjoint spans after projecting past any proper sublist of columns.
  The two independent omissions in C1920 and all the normalized rows of C1927 have the simultaneous formulas below, with the same scalar accounting for the divergent part.

There is also a sequence with each density a strictly positive trigonometric polynomial, the same \(X\), all the uniform short bounds and \(J(X^{-1})\) finite at each step but tending to infinity.
The traces may agree with the regular trace on increasing finite lists exhausting all lower-rank subgroups, and \(\kappa\) may tend to zero.
This is a sequence **of different traces**.
At one fixed bounded density all fixed-size tests with bounded total integral coefficient sum have uniform finite logarithmic bounds by C1614.

### The pencil

Extend the [exceptional three-column case in C1935](Yin_C_A1935_v1.md#the-exceptional-real-three-column-case).
In \(\mathbb C^d\) take
\[
 v_i=e_i\ (i<d),\qquad v_d=-\sum_{i<d} e_i,\qquad l=e_d,\qquad
 s_i=1\ (i<d),\qquad s_d=2d+4 .
\]
Let \(A_i=v_i+s_i l,\ B_i=v_i-s_i l\) be the columns of \(A,B\), and put \(S=\operatorname{diag}(s_i)\).
Write \(M=[A,-B]\), \(N=[AS^{-1},BS^{-1}]\).
Each has rank \(d\), and \(MN^*=0\) since the cross terms sum to zero by \(\sum_i v_i=0\).
With \(D=\operatorname{diag}(g_i)\), \(V=\binom I D,\ W=\binom{-D^*}I\), we have
\[
 X=MV,\qquad X_i=A_i-B_i g_i,\qquad
 Y=NW=-X D^* S^{-1}.
\]
The two endpoints in each slot have equal Euclidean norm for both pencils.
Put
\[
 y_i=s_i(1+g_i)/(1-g_i)=\mathrm i s_i\cot(\theta_i/2),
 \qquad R=\sum_i y_i=\mathrm i F(\theta).
\]
Then \(X_i=(v_i+l y_i)(1-g_i)\) and
\[
                   \det X=R\prod_i(1-g_i)
\]
by adding the first \(d-1\) columns to the last after removing the factors.
This is a nonzero Laurent polynomial.
Its zero set is Haar null by successive one-variable evaluation.
A trace concentrating near a curved piece of \(F=0\) will make \(\log^-|R|\) nonintegrable.

## Argument

### A convex patch avoiding the prescribed directions

Work inside \((0,2\pi)^d\).
At the point where \(\cot(\theta_i/2)=1\) for \(i<d\) and \(\cot(\theta_d/2)=-(d-1)/s_d\), put \(b=(s_d+(d-1)^2/s_d)/2\).
Then
\[
 F=0,\quad \nabla F=(-1,\ldots,-1,-b),\qquad
 \nabla^2 F=\operatorname{diag}(1,\ldots,1,-b(d-1)/s_d).
\]
On a tangent vector \(w\) the quadratic form is
\[
             \sum_{i<d} w_i^2-\frac{d-1}{s_d b}
                                          \Big(\sum_{i<d}w_i\Big)^2 ,
\]
positive away from zero since \(s_d>d-1\).
Thus nearby the surface is a graph \((x,\psi(x))\) over a ball in \(d-1\) variables, with Hessian bounded below by a positive multiple of the identity.
Indeed the graph Hessian is the restricted Hessian of \(F\) divided by \(-\partial_d F>0\).
Its unit normal map \(\nu\) is one-to-one with Jacobian bounded below on a sufficiently small closed ball.
This follows from strict convexity and the smooth inverse taking the upward normal to the bounded gradient.
The normal map has open image on the interior.

Include the coordinate hyperplanes in the prescribed list.
Choose an interior normal outside the real spans of the finitely many subgroups.
Choose opposite open cones about this normal and its negative, with closures avoiding those spans on the unit sphere, as narrow as desired.
Restrict to a smaller open ball \(U\) with compact closure in the original ball, so that the graph normals lie strictly inside the first cone.
Let \(\sigma\) be the probability on that graph obtained from a smooth nonnegative density of integral one supported in a compact subset of \(U\).

### Projections of the patch

For every integer matrix \(P\) of size \((d-1)\) by \(d\) and rank \(d-1\), and every Borel set \(B_0\subseteq\mathbb T^{d-1}\), we have
\[
   \sigma\{\theta:P\theta\bmod 2\pi\in B_0\}
                     \le C_U m_{d-1}(B_0)^{1/2},                    \tag{2}
\]
where \(m_{d-1}\) is Haar probability and the constant is independent of \(P\).
Take a unit vector \(n\) spanning \(\ker P\).
The portion where \(|n\cdot\nu|<\delta\) has measure at most \(C_U\delta\) for \(0<\delta\le1\), by the normal map bound and the area of a spherical band.
For the latter bound, at heights of absolute value at most \(1/2\) the latitude coordinates have bounded surface density, including on the circle, and larger \(\delta\) use the total area.
On the rest, orthogonal projection to \(n^\perp\) has area Jacobian at least \(\delta\) and multiplicity at most two.
A vertical line meets the graph at most once, and on any other line the graph height minus the line height is strictly convex in the line parameter.

The \((d-1)\)-volume of the projected set is at most \(C_d m_{d-1}(B_0)\), uniformly in the integer coefficients.
Indeed it lies in a fixed radius ball in \(n^\perp\), and from each projected point the entire segment of length two centered there parallel to \(n\) belongs to the periodic preimage of \(B_0\).
One can use the measurable set of all points in that ball mapping to \(B_0\).
The segments lie in a fixed ball covered by finitely many period cubes.
In each cube the preimage has volume \((2\pi)^d m_{d-1}(B_0)\), since \(P\) induces a surjective torus homomorphism, taking Haar to Haar.
Integration along \(n\) gives the volume bound.
On the graph region of positive Jacobian use ordinary change of variables, partitioning countably many local inverse charts into disjoint pieces and using the multiplicity bound.
This gives \(C_U(\delta+m_{d-1}(B_0)/\delta)\) in total and proves (2) by optimization, taking a limit at zero.
It remains valid after translating \(\sigma\) or convolving with a probability since the image Haar probability is translation invariant.

### Fourier decay with rapid decay away from the cones

Write \(h=d-1,\ k=(k',k_d)\) and \(\varphi\) for the base density of the patch.
We prove
\[
 |\widehat\sigma(k)|\le C_U (1+|k|)^{-h/2},\qquad
 |\widehat\sigma(k)|\le C_{U,j}(1+|k|)^{-j}
            \text{ outside the two cones for every }j\ge1 .        \tag{3}
\]
For \(k\ne0\) outside the cones, the gradient of \(k'\cdot x+k_d\psi(x)\) on the support is bounded below in length by \(c|k|\), by compactness and separation from the normals.
Integrating by parts \(j\) times proves the second estimate.
In detail, for phase \(\Phi\) the field \(\nabla\Phi/|\nabla\Phi|^2\) differentiates \(\Phi\) to one, and that field and each of its fixed-order derivatives are bounded by \(C_j/|k|\) on a neighborhood of the support by scaling the phase.
Taking a divergence of the amplitude times the field at each step costs one such factor, with no boundary terms.

We may take the cones so small that \(|k_d|\ge c |k|\) there.
For the first bound, square the modulus of the Fourier integral and use the difference \(v\) of two base points.
At fixed \(v\) integrate in \(x\) with amplitude \(\varphi(x+v)\varphi(x)\) and phase
\[
                   k'\cdot v+k_d(\psi(x+v)-\psi(x)).
\]
For \(v\ne0\), its derivative in the unit direction of \(v\) has magnitude at least \(c|k|\,\|v\|\), by the Hessian bound along the segment.
Every positive-order derivative in \(x\) is bounded by the same quantity up to a constant by smoothness.
The preceding integration by parts in \(x\), together with the trivial estimate, bounds the integral by \(C_j(1+|k|\,\|v\|)^{-j}\).
Integrating in \(v\) for \(j>h\) gives \(O(|k|^{-h})\) for the square, proving (3).

### Positive densities concentrated at the prescribed scales

Let \(K_j\) be the product of the one-dimensional Fejér kernels of order \(2^j\), with density in each coordinate given by
\[
                        2^{-j}\left|\sum_{l=0}^{2^j-1}e^{\mathrm i l x}\right|^2
\]
relative to Haar probability.
It integrates to one, is nonnegative, has Fourier support \(|k|<2^j\), and gives mass at least \(c_d>0\) to the box \(\|\theta\|_\infty\le 2^{-j}\) about zero.
The last assertion follows by taking real parts of the summands in that box.

Take weights \(w_j=a_j-a_{j+1}\) and put
\[
                      f=\sum_{j\ge0} w_j\,(\sigma*K_j).
\]
Here convolution gives a probability density, and convergence holds in \(L^1(m)\).
We may also truncate the mixture at \(j=L_0\) by using \(a_{L_0}\) at that last index and zero thereafter.
In both cases
\[
       |\widehat f(k)|\le|\widehat\sigma(k)|\,
                              a_{\lfloor\log_2 |k|\rfloor}\qquad(k\ne0)
\]
by the frequency cut and telescoping.
Let \(b_0\) be the negative of the Fourier series of \(f\) restricted to the complement of the two cones, including the origin.
It is real by symmetry, and the rapid bound in (3) makes it absolutely convergent with a uniform bound \(C_U\), also for every truncation.
With a sufficiently small fixed \(\epsilon>0\) set
\[
                         d\mu=(1+\epsilon b_0+\epsilon f)\,dm .
\]
This is a probability since \(\int b_0\,dm=-1\).
We can ensure \(|\epsilon b_0|\le1/2\), the stated \(L^1\) proximity and (1) by (3), simultaneously for all truncations.
The Fourier coefficients on nonzero frequencies of each prescribed subgroup vanish.
This gives the regular trace there by Fourier uniqueness on the dual of the subgroup.
With \(\epsilon\) also chosen so \(\epsilon C_U\le1\) in (2), we have for **all** the matrices \(P\) of (2)
\[
                 \mu\{P\theta\in B_0\}\le 3m_{d-1}(B_0)^{1/2}         \tag{4}
\]
by the bound on the other two density terms.

The density is at least \(1/2+\epsilon f\).
On displacing the support of \(\sigma\) by at most \(2^{-j}\) in each angle for large \(j\), one has \(|R|\le C_U 2^{-j}\) by smoothness away from the coordinate poles and vanishing on the patch.
Consequently
\[
       J(R^{-1})\ge \epsilon c_d \sum_j w_j(j\log2-C'_U)_+ .
\]
The sum diverges because \(\sum_j j w_j=\sum_{j\ge1}a_j\) by nonnegative summation.
For the truncated probabilities the same first moment is \(\sum_{j=1}^{L_0}a_j\).
Hence for any prescribed list and arbitrarily small \(\epsilon>0\) allowed above, sufficiently large \(L_0\) makes the integral as large as desired.
The bounded densities at each such stage are trigonometric polynomials.

On the same displaced points,
\[
       \sum_{i=1}^d\log^-\sigma_i(X)\ge -\log|\det X|
                                  \ge -\log|R|-d\log 2 ,
\]
where \(\sigma_i(X)\) are the singular values.
Thus \(J(X^{-1})\) diverges in the individual case, and the same estimates permit any desired lower bound in the sequence.
The determinant of \(Y\) has absolute value \(|\det X|/\prod_i s_i\), giving the same conclusions.
Choose the lists increasing to include all lower-rank subgroups, possible since each subgroup is finitely generated.
Choose \(\kappa\) tending to zero, then choose the truncation at each stage as above.
The full-rank matrix tests at any one of these stages have finite logarithms by bounded density and the minor argument below with Haar measure on the full torus.

For comparison, one can correct a density just on the finite list of subgroups by averaging.
For each subgroup let \(E_i\) be convolution with Haar probability on the common kernel of its characters.
These averages commute by Fubini, and \(E_i f\) is bounded by the rapid Fourier bound on that subgroup.
Thus \(\prod_i(I-E_i)f=f+b_1\) with \(b_1\) bounded uniformly in the truncation, by expansion and contractivity on bounded functions.
The density \(1+\epsilon(f+b_1)\) works for the prescribed subgroups with small \(\epsilon\), since applying any \(E_i\) gives one.
The cone correction above keeps all the other directions outside the cones as well.

### All lower ranks and all endpoints

Every complex group-ring matrix has almost everywhere the rank of its largest nonzero Laurent minor because the trace is equivalent to Haar.
This proves integral rank in every size.
For matrices supported on any subgroup of rank less than \(d\), take a basis of an enclosing rank \(d-1\) subgroup as the rows of \(P\).
The matrix becomes a Laurent matrix on \(\mathbb T^{d-1}\).
For fixed coefficient patterns, collection and expansion of all its minors leave a fixed bound on the term count and a fixed positive lower bound on every nonzero coefficient modulus.
Indeed each coefficient is a sum of a subset of a fixed finite list.
For bounded integral coefficient sum and bounded sizes the same bounds follow immediately from integrality and the determinant expansion.

If the rank is \(r>0\), take a nonzero minor of size \(r\).
Wherever the least positive singular value is at most \(h\) and the rank is \(r\), the modulus of that minor is at most \(h\max(1,\|X'\|)^{r-1}\), with \(X'\) the matrix under test and the norm bounded by the coefficient pattern.
The minor is bounded by the norm of the \(r\)-th exterior power.
Apply [C1614 (6)](Yin_C_A1614_v1.md#a-power-bound-independent-of-the-exponents) to this minor under Haar measure and then (4).
This gives a positive power bound in \(h\), independent of the subgroup and all exponents, also for the positive spectral mass by multiplication by \(r\).
Integration at \(h=e^{-s}\) gives the uniform bound on \(J((X')^\dagger)\).
Rank zero contributes nothing.
Thus all shorter lists than \(d\) are controlled, since their labels generate subgroups of rank less than \(d\).

Write \(L^0\) for measurable functions modulo equality almost everywhere and \(\pi_I\) for the quotient of the affiliated column space by the span of the \(X_i\) with \(i\in I\), the same quotient as for \(Y\).
For \(I\) proper, let \(k=d-|I|\).
The vectors \(l\) and any \(k-1\) remaining \(v_i\) give a basis after projection.
In fact the eliminated vectors \(v_i\) equal \(-l y_i\) in this quotient, and the remaining vectors satisfy the single relation with \(l\)
\[
                    \sum_{i\notin I}\pi_I v_i=\pi_I l\sum_{i\in I}y_i .
\]
For \(k\ge2\) each endpoint pair spans a plane containing \(\pi_I l\).
Any choice of one endpoint from each pair spans the quotient, since
\[
                     \sum_{i\in I} y_i+\sum_{i\notin I}\pm s_i
\]
is an affiliated unit.
For nonempty \(I\) the first sum is atomless by conditioning on any one participating angle under Haar and using equivalence of measures.
For empty \(I\) use \(s_d>d-1\).
Signs and nonzero rescalings of the endpoints are immaterial.
This argument works also for \(k=1\), where each endpoint spans the quotient.

If two nonempty parts had disjoint spans, each pair would have to split.
Indeed an entire pair in one part puts the line of \(\pi_I l\) there.
Then no other pair can be in the other part, and a split pair would put its other endpoint in both spans by subtraction after rescaling.
But when every pair splits, each part spans everything by the preceding calculation.
This proves the exclusion.
For \(k=2\) the four endpoint lines are already distinct in the sense that any two generate the quotient.
For \(d=3\) before projection any three endpoints are independent, since two from one pair span \(v_i,l\), and the selection from three pairs was checked above.

### Simultaneous identities for all omissions

Define rows \(F_i\) by
\[
             F_i l=1,\qquad F_i v_k=-y_k+\delta_{ik}R .
\]
This respects \(\sum_k v_k=0\) and uses only the labels off \(i\).
Then \(F_i X_k=\delta_{ik}R(1-g_k)\).
The rows \(F_i\) annihilate the same other columns of \(Y\).
Any nonzero constant \(c\) has an expansion in \(l\) and the \(v_k\) for \(k\ne i\).
Thus \(F_i c\) is a nonzero affine polynomial in the \(y_k\) for \(k\ne i\).
It and its inverse are controlled by clearing the factors \(1-g_k\) and using the short bounds.
Indeed the \(y_k\) vary independently over the imaginary axes in the underlying coordinates, so the resulting numerator is a nonzero Laurent polynomial.
For \(Z=X,Y\) write \(Z_i(c)\) for replacement of column \(i\) by \(c\).
The remaining \(d-1\) columns span the kernel of \(F_i\) since \(Z\) is invertible almost everywhere.
Consequently \(Z_i(c)\) is invertible almost everywhere and is a controlled unit by the short bounds.
The normalized row in [C1927](Yin_C_A1927_v1.md#comparing-two-omitted-positions) is
\[
                f_i^c=e_i^* Z_i(c)^{-1}=F_i/(F_i c).
\]

Write \(D_{ij}l=0,\ D_{ij}v_k=\delta_{ik}-\delta_{jk}\) for the corresponding constant row, including \(D_{ii}=0\).
For any constant column \(a\),
\[
 F_i-F_j=R D_{ij},\qquad
 (f_i^c-f_j^c)a
       =R\,\frac{(D_{ij}a)(F_j c)-(D_{ij}c)(F_j a)}
                     {(F_i c)(F_j c)} .                             \tag{5}
\]
For \(i\ne j\), \(D_{ij}\) and \(F_j\) both descend to the quotient by the columns in \(I=\{1,\ldots,d\}\setminus\{i,j\}\).
They give a basis of its dual since their values on \(v_i,l\) form a triangular matrix with unit diagonal.
Since \(F_j c\) is a unit, the numerator after removing \(R\) in (5) vanishes exactly when \(\pi_I a\in(\pi_I c)L^0\).
In that case the multiplier is \(F_j a/(F_j c)\).
When the numerator is nonzero, it is a controlled unit by the same argument omitting the label at \(j\).
Consequently every nonzero difference has inverse equal to \(R^{-1}\) times a controlled unit.
For any fixed finite set of these tests the denominators are simultaneously nonzero \(\sigma\)-almost everywhere on the patch by (2) for the coordinate projections.
Approaching such a point makes all the differences small at once.

For the two sides let \(T=VX^{-1}M\), \(\mathbf j=(1,\ldots,1)^{\mathsf T}\), and put
\[
 u=V(I-D)^{-1}\mathbf j,\qquad
 H_i=s_i^{-1}\binom{e_i}{e_i},\qquad
 h_i=N^*F_i^*=2u-R H_i .
\]
The last formula follows from \(\overline{y_k}=-y_k\), \(\overline R=-R\) and
\((1+g_k)/(1-g_k)\pm1=2/(1-g_k),\,2g_k/(1-g_k)\), respectively.
In particular \(h_i\) omits \(g_i\).
Let \(D_{[j]}\) be the matrix with rows \(D_{kj}\) indexed by \(k\).
The row formula for \(X^{-1}\) and (5) give, for every \(i,j\),
\[
 \begin{aligned}
 T&=u F_jM/R+V(I-D)^{-1}D_{[j]}M\\
  &=h_i F_j M/(2R)+K_{ij},\\
 K_{ij}&=V(I-D)^{-1}D_{[j]}M+\tfrac12 H_i F_j M .
 \end{aligned}                                                    \tag{6}
\]
Every \(K_{ij}\) is controlled, by the short bounds for the individual factors and closure under sums and products.
These closure estimates and the comparison of logarithmic tails in [C1312 (4)–(5)](Yin_C_A1312_v1.md#comparing-without-a-change-of-scale) use only the finite trace.

For fixed \(b,z\) with \(Mb\ne0,\ Nz\ne0\), put \(t=z^*Tb\).
Both \(z^*h_i=\overline{F_i Nz}\) and \(F_j Mb\) are controlled units.
Thus with
\[
          \ell_i=h_i/(z^*h_i),\qquad r_j=F_j M/(F_j Mb)
\]
we have the exact identities
\[
 t=\frac{(z^*h_i)(F_j Mb)}{2R}+z^*K_{ij}b,\qquad
 T=\ell_i t r_j+K_{ij}-\ell_i(z^*K_{ij}b)r_j .                       \tag{7}
\]
These are the prescribed independent omissions and normalizations.
Values on other constant directions are ratios of the controlled units whenever the directions survive \(N\) and \(M\), respectively.
The additive errors are controlled.
Applying the directed comparison in both directions in the first identity bounds \(L(t,R^{-1})\).
The second identity and \(X^{-1}=V^*T M^*(MM^*)^{-1}/2\), together with the definition of \(t\), give the bound on \(L(t,X^{-1})\).

The coefficient of \(R^{-1}\) in (6) changes by a multiple of \(R\) when either omission changes.
Thus subtracting the formulas eliminates the divergent part while preserving every constant relation in the quotient.
Control of the inverse of a nonzero difference in (5) would already require control of \(R^{-1}\).
This is the failed inference.
For the full regular trace one has further information, in particular Haar measure on the entire \(d\)-dimensional torus in this example.
The model supplies no divergence for a regular group trace.

### Sharpness of the Fourier condition

For a probability on \(\mathbb T^d\), suppose (1) holds instead with \(\sum a_j<\infty\).
Each shell \(2^j\le |k|<2^{j+1}\) has at most \(C_d2^{jd}\) points.
In the [sum of C1951](Yin_C_A1951_v1.md#statement) with \(p_d=2d/(d-1)\) the contribution of that shell is at most
\[
           C_d\kappa\,2^{-j(d-1)/2} a_j (2^{jd})^{1/p_d}
                       =C_d\kappa\, a_j .
\]
Indeed assigning the largest possible weights to the terms in that shell bounds its contribution from above.
Thus (1) with a summable envelope gives the uniform bound of C1951 for any \(d\) commuting labels on this torus.
The examples show sharpness for every nonsummable envelope of the indicated form.

In particular take \(a_j=1/(1+j)\).
Writing \(A_0(i)\) for the decreasing rearrangement of the nonconstant absolute Fourier coefficients, the shell counts give
\[
                 A_0(i)\le C_d\kappa\,
                       i^{-1/p_d}/(1+\log i).
\]
To see this, discard a box with fewer than \(i\) nonzero frequencies and radius comparable to \(i^{1/d}\), and use the envelope outside it.
Consequently \(\sum_{i\ge1}(i^{1/p_d}A_0(i))^q/i\) is finite for every \(q>1\), with its \(q\)-th root at most \(C_{d,q}\kappa\).
None of these weaker Lorentz conditions suffices, even together with all the stated deletion and subgroup tests.

## Current assessment

[Selected decision](#decision-reviewed-first-loss)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T12:08 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A fixed integral pencil at every length, the individual and varying measures, cone and envelope restrictions, uniform control of all lower ranks, all replacements, simultaneous omissions and sharpness. |
| argument | [Argument](#argument) | Convexity, projection estimates, Fourier cancellation and smoothing, logarithmic divergence, lower-rank minors, quotient spans, exact row and two-sided formulas, and the summability threshold. |
| dependency | [C1614](Yin_C_A1614_v1.md#decision-reviewed-sparse-minors) | Estimate (6) on each lower-rank torus and on the full torus at a bounded density, including the arbitrary exponent uniformity. |
| dependency | [C1312](Yin_C_A1312_v1.md#decision-reviewed-minimal-tails) | Directed comparison under products and sums for rectangular matrices using just the finite tracial argument. |
| dependency | [C1951](Yin_C_A1951_v1.md#decision-reviewed-character-bounds) | Sufficiency of the Lorentz sum for the logarithmic bound for fixed expressions in arbitrary commuting labels in the sharpness comparison. |
| support | [C1920](Yin_C_A1920_v1.md#independent-choices-on-the-two-sides) | The tests and normalizations to be realized with a different trace. |
| support | [C1927](Yin_C_A1927_v1.md#comparing-two-omitted-positions) | Omission rows and quotient conditions being tested. |
| support | [C1935](Yin_C_A1935_v1.md#the-exceptional-real-three-column-case) | The exceptional three-column pattern motivating the general pencil. |

### Decision reviewed-first-loss

| Field | Value |
| --- | --- |
| date | 2026-12-26T12:18 |
| status | proved |
| reason | I accept the proof. The patch controls every lower-rank projection and the cone correction retains the divergent logarithm even with arbitrarily small changes of density in integral. R1919 located the attribution for (3). The proof of the required uniform bounds is independent of the leading constants discussed in the source note. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A fixed integral pencil at every length, the individual and varying measures, cone and envelope restrictions, uniform control of all lower ranks, all replacements, simultaneous omissions and sharpness. |
| argument | [Argument](#argument) | Convexity, projection estimates, Fourier cancellation and smoothing, logarithmic divergence, lower-rank minors, quotient spans, exact row and two-sided formulas, and the summability threshold. |
| dependency | [C1614](Yin_C_A1614_v1.md#decision-reviewed-sparse-minors) | Estimate (6) on each lower-rank torus and on the full torus at a bounded density, including the arbitrary exponent uniformity. |
| dependency | [C1312](Yin_C_A1312_v1.md#decision-reviewed-minimal-tails) | Directed comparison under products and sums for rectangular matrices using just the finite tracial argument. |
| dependency | [C1951](Yin_C_A1951_v1.md#decision-reviewed-character-bounds) | Sufficiency of the Lorentz sum for the logarithmic bound for fixed expressions in arbitrary commuting labels in the sharpness comparison. |
| support | [C1920](Yin_C_A1920_v1.md#independent-choices-on-the-two-sides) | The tests and normalizations to be realized with a different trace. |
| support | [C1927](Yin_C_A1927_v1.md#comparing-two-omitted-positions) | Omission rows and quotient conditions being tested. |
| support | [C1935](Yin_C_A1935_v1.md#the-exceptional-real-three-column-case) | The exceptional three-column pattern motivating the general pencil. |
| support | [Tao07](../audits/literature/Tao07/Yin_U001.md#tao07-u001) | Attribution for the two classical decay orders in (3) to the nonstationary and stationary phase estimates of Lemmas 3.1 and 3.3. No leading constant is used. |
| review | [R1919](../audits/reviews/Yin_R_A1919_v1.md#finding) | Independent review of every length and both constructions, the omissions, the lower-rank uniform bounds, the Fourier threshold and the attribution of the decay orders only. |
