---
author: Yin
---

# Joint ranks and conditional moments that miss the logarithm at a central power

On 1 January 2027 UTC along [S49](../strategies/Yin_S_A0049.md#route) for Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) I tested the information needed in [C2918 (4)](Yin_C_A2918_v1.md#what-survives-on-the-bounded-input).
An integral reference matrix has all the moment and rank data below.
In the same regular algebra a normal operator with those data can have infinite loss.
Finite dyadic matrices of fixed size can approach the example while preserving its absolute value.
A second construction tests how many terms one can allow in the sparse phase estimate.
The first construction changes the operator while keeping the regular trace.
[C855](Yin_C_A0855_v1.md#statement) concerns changes of the tracial state.
For other moment tests compare [C2689](Yin_C_A2689_v1.md#simultaneous-arithmetic-properties).

## Statement

### A fixed integral reference

Use the torsion-free group
\[
           W=\mathbb F(a,b)\times\langle g\rangle\times\langle c\rangle ,
\]
where the last two factors are infinite cyclic.
With left convolution and the group trace summed on matrix diagonals let
\[
           P=17-4(a+a^{-1}+b+b^{-1}),\qquad B=\operatorname{diag}(g,gP).
\]
This normal integral matrix has augmentation \(I_2\) and \(3I<P<33I\) with uniform gaps.
For any normal matrix \(Y\) over the group von Neumann algebra let \(\mu_{Y,z}\) be its joint spectral law with \(c\) conditional on \(c=z\), with total mass equal to the matrix size and Haar probability \(dz\).
Use \(\mathcal P\) for the integral of the logarithm of strictly positive singular values omitting the kernel.
The full logarithm \(\ell\) counts a kernel as \(-\infty\).

### Preserving entire families of moments

For every integer \(D\ge2\) and \(N\ge0\), there is a bounded normal \(T\in M_2(\mathcal N(W))\) with the following simultaneous properties.

* The absolute values agree as operators, \(|T|=|B|\), and the unconditional spectral laws agree.
  The joint spectral laws with \(c\) are mutually absolutely continuous.
  In particular every rectangular matrix of joint polynomial expressions in the matrix variable, its adjoint and \(c,c^{-1}\) has the same regular rank in the two evaluations.
* For almost every \(z\),
  \[
       \int \lambda^p\bar\lambda^q\,d\mu_{T,z}
         =\int \lambda^p\bar\lambda^q\,d\mu_{B,z}
       \quad\text{if}\quad
       \min(p,q)\le N,\quad\text{or}\quad p=q,\quad\text{or}\quad
                   D\nmid(p-q),                                      \tag{1}
  \]
  with arbitrary nonnegative integer exponents.
  In particular all analytic moments are kept, of every order.
* Both \(T^D-cI_2\) and \(B^D-cI_2\) are injective, and
  \[
        \mathcal P(T^D-cI_2)=-\infty,\qquad
        \mathcal P(B^D-cI_2)=D\,\tau_W(\log P)>0.                     \tag{2}
  \]
  One can instead require a finite logarithm below any prescribed negative number for the first matrix.

The first diagonal entry in our \(T\) prevents it from being an integral group-ring matrix.

### Finite dyadic approximations

Adjoin a further independent infinite cyclic central factor \(\langle h\rangle\), so \(J=W\times\langle h\rangle\).
Set \(l=64\).
There is a sequence \(A_i\in M_l(\mathbb Z[1/2]J)\) with
\[
             |A_i|=|B|^{\oplus l/2},\qquad
            -\infty<\ell_J(A_i^D-cI_l)\longrightarrow-\infty .         \tag{3}
\]
The sequence converges in trace square norm to a direct sum of \(l/4\) copies each of \(T\) and \(T^*\) from (2).
That normal limit has the same stated data as \(B^{\oplus l/2}\) in (1) and the first bullet above.
Consequently the corresponding mixed traces of the finite matrices, including tests against bounded functions of \(c\), converge to the reference values in (1).
The assertions about equality of all ranks and normality concern the limit.
We claim no bound on the denominators or coefficient sums of the finite presentations.

### Size of the sparse phase test

For all sufficiently large odd \(D\) and all odd \(3\le s<D\), there is also a bounded normal \(Y\) of size two in the same regular algebra as \(B\), with \(|Y|=|B|\) and all analytic moments agreeing conditionally.
Near \(|\lambda^D-z|<1/2\) the phases \(u=\lambda/|\lambda|\) obey a single Laurent equation with \(s+1\) nonzero terms, with distinct exponent pairs and first exponents in \((-D/2,D/2)\).
For this example the integral
\[
 E_D(Y)=\frac1D\int\!\!\int \log^-\!|\lambda^D-z|\,d\mu_{Y,z}(\lambda)\,dz
                                      \asymp \frac{s\log D}{D},         \tag{4}
\]
where \(\log^-x=\max(0,-\log x)\) with infinite value at zero.
The implicit constants are absolute.
In particular \(Y^D-cI_2\) is injective.
This tests the order in [C2918 (5)](Yin_C_A2918_v1.md#what-survives-on-the-bounded-input) using the specified phase relation and analytic moments.
The stronger marginal and rank conditions on \(T\) are not imposed on this second construction.
All examples other than the reference loosen integrality, so neither torsion-free question of A0006 is settled.

## Argument

### Matching the moments with a change of angles

By the [tree estimate of C1222](Yin_C_A1222_v1.md#an-invertible-output-with-a-small-pivot-cost), the spectrum of \(P\) lies in \([17-8\sqrt3,17+8\sqrt3]\).
Its probability law \(\rho\) has infinite support.
Otherwise a nonzero polynomial in \(P\) would vanish by spectral calculus, which is impossible since \(a^j\) has coefficient \((-4)^j\) in \(P^j\) and cannot occur in earlier powers.
The spectral variables of \(g,c,P\) have joint law the product of two Haar probabilities and \(\rho\), by the direct product and the group trace.
Thus the conditional reference law consists of a uniform circle of radius one and uniform circles of radii \(r\) integrated against \(d\rho(r)\).
The circle formula as in [C2426](Yin_C_A2426_v1.md#logarithms-on-the-translates) gives the second logarithm in (2), and the possible zeros have zero measure.

For any \(N\ge0\), choose a real polynomial \(H\) in \(r^2\) of degree at most \(N\) in that variable such that
\[
                        \int H(r)r^{2j}\,d\rho(r)=1
                               \qquad(0\le j\le N).
\]
The coefficient matrix is the positive definite moment Gram matrix, by infinite support.
For \(N=0\) use \(H=1\).

Write \(m\) for Haar probability on the circle and \(\omega_z\) for any Borel family of circle probabilities.
Use the [Poisson density of CF835](Yin_C_F0835_v1.md#sweeping) for \(r>3\),
\[
                  K_{u/r}(v)=\frac{1-r^{-2}}{|v-u/r|^2}
                   \qquad(|u|=|v|=1).
\]
For \(0<t\le1\) prescribe respectively the following angular probabilities at the first coordinate and at the second conditional on \(r\).
\[
   \begin{split}
         & (1-t)m+t\omega_z,\\
         &\left(1+tH(r)\left(1-\int K_{u/r}(v)\,d\omega_z(u)\right)\right)dm(v).
   \end{split}                                                       \tag{5}
\]
The second expression has mass one, and its density lies between \(1/2\) and \(3/2\) for all sufficiently small \(t>0\), uniformly in \(\omega_z\), since \(H\) is bounded on the spectral interval and \(0<K_{u/r}\le(r+1)/(r-1)<2\).
When \(H=1,t=1\) it is still positive, using the strict lower endpoint bound on \(r\).

These prescriptions can be realized by measurable functions of \(g,c,P\) with the first independent of \(P\).
Indeed the angle of \(g\) in \([0,2\pi)\) divided by \(2\pi\) is uniform, and one can use the least angle whose cumulative probability reaches that uniform value in each prescription.
The inverses are measurable by comparison with rational cutoffs, and using the same uniform variable for both does not affect either law.
Multiply the second phase by \(P\) and use the two outputs diagonally.
The resulting matrix is normal with the stated absolute value.
When \(\omega_{\bar z}\) is the conjugate of \(\omega_z\), we can take the matrix real under coefficient conjugation.
Use the construction on the upper semicircle of \(z\) and on the lower semicircle take the conjugate of the values at the conjugate \(g,z\), with \(r\) unchanged.
This realizes (5) there by symmetry, and the two real values of \(z\) are null.

For \(p>q\) put \(j=p-q\) and \(m_j(z)=\int u^j\,d\omega_z\).
Since \(K_{u/r}\) has \(j\)-th moment \((u/r)^j\), the changes from the two coordinates in (1) sum to
\[
                  t\,m_j(z)\left(1-\int H(r)r^{2q}\,d\rho(r)\right).
\]
This vanishes whenever \(q\le N\) or \(m_j(z)=0\).
Use conjugation for \(q>p\), while \(p=q\) uses only radii.
If \(\int\omega_z\,dz=m\), then both angular laws average to Haar, the second for each \(r\).
For \(t<1\) sufficiently small and \(\omega_z\ll m\), both angular laws are equivalent to Haar at almost every parameter.
This proves the assertion on mutual absolute continuity, and rank equality follows by integrating the pointwise rank.
Indeed joint functional calculus represents a matrix polynomial in the indicated commuting normal variables by a field of ordinary matrices, and the trace of its initial support integrates their ranks against the joint law.

### Producing the singularity

Take a symmetric independent angle \(\theta\) supported on \(0<|\theta|<e^{-1}\), with density proportional to
\[
                   \frac1{|\theta|(\log(1/|\theta|))^2}
\]
in radians.
This is integrable but \(\mathbb E\log^-|e^{i\theta}-1|=\infty\), by substituting \(\log(1/|\theta|)\).
Given \(z\), take all \(D\)-th roots of \(z e^{i\theta}\) with equal probabilities to obtain \(\omega_z\).
It is absolutely continuous, has the conjugation symmetry above, and \(m_j(z)=0\) when \(D\nmid j\).
Its average over \(z\) is Haar by the characters, and its \(D\)-th moment is \(z\,\mathbb E\cos\theta\ne0\).

Use any sufficiently small fixed \(t>0\) in (5), less than one.
The first coordinate puts positive weight \(t\) on this law, so its contribution to (2) is \(-\infty\).
The second coordinate is bounded away from the zero set by \(r>3\).
Mutual absolute continuity gives injectivity.
For finite prescribed loss instead take a symmetric uniform probability on \(\epsilon<|\theta|<2\epsilon\) for sufficiently small \(\epsilon>0\).
The other terms remain bounded because the second radius is in a fixed compact interval away from one and the first uniform part has mean logarithm zero.

An integral scalar unitary in the group algebra has exactly one term with coefficient \(1\) or \(-1\), by its trace square norm.
For such a unitary the conditional phase over \(c\) is either a point mass or Haar.
Indeed any group element outside \(\langle c\rangle\) stays outside under every positive power by torsion-freeness of the quotient, so every conditional moment of positive order vanishes.
The first coordinate in (5) is diffuse but has nonzero \(D\)-th moment for our \(T\).
Thus the integral support hypothesis fails.

### Keeping the absolute value in finite approximations

Use the real choice of \(T\) giving the infinite value in (2).
Put \(U=T|T|^{-1}\), a real unitary commuting with \(|T|\), and take \(U'=U\oplus U\).
There are dyadic orthogonal words \(Q_i\) of size eight over \(W\) converging in trace square norm to \(\operatorname{diag}(U',U'^*)\).
To see this use
\[
  \begin{pmatrix}0&U'\\-U'^*&0\end{pmatrix}
  \begin{pmatrix}0&-I\\I&0\end{pmatrix}
             =\operatorname{diag}(U',U'^*).
\]
Each factor is the exponential of itself times \(\pi/2\), since its square is \(-I\).
Use the [zero-diagonal approximation in C2870 v2](Yin_C_A2870_v2.md#approximation-up-to-a-diagonal-orthogonal-matrix).
This step works in the actual group \(W\).
It only uses approximation above the diagonal by real finite coefficient lists, shifted plane rotations and their exponential products.
The norm estimate for exponentials of skew-adjoint generators passes to the limit in trace square norm.
No factor or projection comparison is needed.
Thus \(V_i=Q_i |B|^{\oplus4}\) has the prescribed absolute value for four copies and converges to \(T\oplus T\oplus T^*\oplus T^*\).

An additional independent variable ensures finite full logarithms at the approximants.
Choose real dyadic orthogonal words \(R_i\) of size eight with scalar entries tending to the identity, with both off-diagonal blocks of size four invertible.
Indeed rotations by arbitrarily small nonzero angles between the corresponding coordinates of the two blocks give this open condition, and the [ordinary rotation argument of C2870 v2](Yin_C_A2870_v2.md#realizing-plane-rotations-with-the-fixed-four-coordinate-operation) gives arbitrary approximation.
Put
\[
          D(w)=\operatorname{diag}(wI_4,I_4),\qquad
          L_i(w)=R_iD(w)R_i^*D(w)^{-1},\qquad
          A_i=L_i(h)\otimes V_i .
\]
This Kronecker product uses independent group factors.
As \(L_i\) is unitary on the circle and tends uniformly to \(I\), the absolute value and the trace square convergence asserted in (3) follow.
The limiting copies of \(T^*\) have the same comparisons with \(B\) as those of \(T\) for the stated data.
Conjugating the first spectral variable exchanges \(p,q\), and the reference law on every fiber is unchanged under that conjugation.

For any complex \(x\) the Laurent polynomial
\[
                        f_{i,x}(w)=\det(x L_i(w)^D-I_8)
\]
is nonzero.
For \(x\ne1\) use \(w=1\).
For \(x=1\), \(L_i(w)-I\) is invertible when \(w\ne1\) on the circle, since it is \((R_iD(w)-D(w)R_i)R_i^*D(w)^{-1}\) and both off-diagonal blocks of the commutator are invertible.
Near one no other \(D\)-th root of unity can be an eigenvalue, by continuity and \(L_i(1)=I\).
Hence on \(|x|\le33^D\) the largest coefficient modulus has a strictly positive minimum for fixed \(i,D\), by compactness and the fixed finite support bound on the exponents.
The [coefficient estimate of C1614 (5)](Yin_C_A1614_v1.md#argument) now gives a uniform finite lower bound in \(x\) for \(\int\log|f_{i,x}(w)|\,dm(w)\).

To apply this estimate multiply \(A_i^D-cI_l\) by the unitary \(c^{-1}\).
Over \(h=w\) use the ordinary Brown law of \(c^{-1}V_i^D\), of mass eight and supported on \(|x|\le33^D\).
By [C1511 (1)](Yin_C_A1511_v1.md#statement) for the matrix polynomial \(x L_i(w)^D-I_8\), the full logarithm on this fiber is the integral of \(\log|f_{i,x}(w)|\) against that law.
The full logarithm on \(J\) is the Haar integral over \(w\), first for continuous cutoffs of the singular logarithm by Fourier transformation on \(\langle h\rangle\), then by decreasing convergence.
All logarithms are bounded above for fixed \(D\), so the coefficient estimate proves finiteness by integration in the other order.
In particular the approximating differences are injective.

Finally uniform norm bounds and trace square convergence imply weak convergence of the singular laws of the power differences, by telescoping in Gram moments and polynomial approximation.
Every continuous lower truncation of the full logarithm passes to the limit on the common compact spectral interval, giving an upper bound on the limit superior of the full logarithms.
The limit contains a \(T\) summand as in (2).
Decreasing the truncation to \(-\infty\) proves (3).
In particular these approximants can be taken from actual finite group-ring matrices over the dyadic rationals.
Clearing a denominator \(q\) on a difference of size \(l\) adds \(l\log q\) to its logarithm, so (3) does not give the integral assertion.

### Testing the term count

For \(D,s\) as in (4), set \(m_0=(s-1)/2\) and \(p_j=(D-s)/2+j\).
Consider
\[
             F(u,z)=\sum_{j=0}^{m_0}(-1)^j\binom{s}{j}
                                     (u^{p_j}-z u^{-p_j}).
\]
There are \(s+1\) terms with the stated exponents.
Pairing the two halves of the binomial expansion gives
\[
                        F(w,w^D)=w^{(D-s)/2}(1-w)^s.                  \tag{6}
\]
Write \(z=e^{iD\theta}\), \(|\theta|\le\pi/D\), choosing one endpoint at the cut.
For \(u=e^{ix}\), the real function
\[
        f_\theta(x)=\frac{F(e^{ix},z)}{2i e^{iD\theta/2}}
           =\sum_{j=0}^{m_0}(-1)^j\binom{s}{j}\sin(p_j x-D\theta/2)
\]
has \(|f_\theta(\theta)|\le(\pi/D)^s/2\) by (6).
Its derivative at \(\theta\) is an alternating sum of increasing positive magnitudes
\(\binom{s}{j}p_j\cos((s/2-j)\theta)\).
Indeed the angles in absolute value decrease from below \(\pi/2\) to at most \(\pi/(2D)\).
The last magnitude is at least \(c_1 D\binom{s}{m_0}\) and the preceding one is at most \(m_0/(m_0+2)\) times the last.
Pairing from the last term gives
\[
       |f_\theta'(\theta)|\ge c_2 D\binom{s}{m_0}/s=:K,\qquad
       \sup_x|f_\theta''(x)|\le D^2 2^s
\]
for absolute positive \(c_1,c_2\).
On \(|x-\theta|\le 2(\pi/D)^s/K\) the derivative retains its sign and at least half the lower bound for all sufficiently large \(D\), uniformly in \(s\).
Indeed the relative change is at most \(C s^2(2\pi/D)^s\) even after dropping the binomial denominator, which tends uniformly to zero for \(s\ge3\).
Thus the interval contains a unique root.
It is measurable, for instance by bisection with the endpoint values, and at its phase \(u(z)\)
\[
                 |u(z)^D-z|\le 2D(\pi/D)^s/K .
\]

Use (5) with \(N=0,\ H=1,\ t=1,\ \omega_z=\delta_{u(z)}\).
This gives the asserted analytic moments, while the second coordinate with radius \(r>3\) never contributes to (4).
The first gives a lower bound of order \(s\log D/D\) by the last estimate.
The phase equation holds near the target, so the measure estimate in the [proof of C2918 (5)](Yin_C_A2918_v1.md#estimates-for-a-growing-number-of-terms) gives the upper bound.
It uses only the Haar central marginal and that equation, and \(s<D\) gives \(\log(2(s+1)D)=O(\log D)\).
Thus the logarithms are finite here, also proving injectivity by normal spectral calculus.
The example shows where the phase condition alone loses a uniform bound when \(s\log D/D\) is unbounded.

## Current assessment

[Selected decision](#decision-reviewed-phase-models)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T14:26 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A fixed integral reference, matching conditional moments and ranks with divergent loss, finite dyadic approximation at fixed absolute value, and sharp order for the sparse phase test. |
| argument | [Argument](#argument) | Poisson correction, measurable rotations in the regular algebra, real word approximations and a second central variable, full logarithms and the sparse polynomial construction. |
| dependency | [C2918](Yin_C_A2918_v1.md#decision-reviewed-cycle-costs) | Quantitative sparse phase estimate using only the Haar central marginal and the relation. |
| dependency | [C1222](Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | Tree norm bound for the fixed positive group-ring coefficient. |
| dependency | [C2426](Yin_C_A2426_v1.md#decision-reviewed-torus-laws) | Circle logarithm for the integral reference. |
| dependency | [CF835](Yin_C_F0835_v1.md#decision-sweeping-reviewed) | Analytic moments of the disk Poisson density. |
| dependency | [C2870 v2](Yin_C_A2870_v2.md#decision-reviewed-dyadic-transfer) | Approximation of rotations and of skew exponentials with zero diagonal by dyadic orthogonal words. |
| dependency | [C1614](Yin_C_A1614_v1.md#decision-reviewed-sparse-minors) | Control of a univariate Laurent coefficient by the Mahler measure with bounded term count. |
| dependency | [C1511](Yin_C_A1511_v1.md#decision-reviewed-matrix-substitution) | The Brown determinant formula for a matrix polynomial in one bounded operator. |
| support | [C855](Yin_C_A0855_v1.md#decision-reviewed-all-radial-limits) | Comparison with a change of tracial state. |
| support | [C2689](Yin_C_A2689_v1.md#decision-reviewed-delay) | Comparison with moment tests for dyadic unitaries. |

### Decision reviewed-phase-models

| Field | Value |
| --- | --- |
| date | 2027-01-01T14:32 |
| status | proved |
| reason | I accept the proof with the rank calculation detailed in R2911. For each fixed first spectral coordinate the minors are Laurent polynomials in the central variable, so the rank is constant off a finite set there. Absolute continuity transfers this fact and the common first marginal gives equal integrated ranks. The examples with large losses relax integrality. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A fixed integral reference, matching conditional moments and ranks with divergent loss, finite dyadic approximation at fixed absolute value, and sharp order for the sparse phase test. |
| argument | [Argument](#argument) | Poisson correction, measurable rotations in the regular algebra, real word approximations and a second central variable, full logarithms and the sparse polynomial construction. |
| dependency | [C2918](Yin_C_A2918_v1.md#decision-reviewed-cycle-costs) | Quantitative sparse phase estimate using only the Haar central marginal and the relation. |
| dependency | [C1222](Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | Tree norm bound for the fixed positive group-ring coefficient. |
| dependency | [C2426](Yin_C_A2426_v1.md#decision-reviewed-torus-laws) | Circle logarithm for the integral reference. |
| dependency | [CF835](Yin_C_F0835_v1.md#decision-sweeping-reviewed) | Analytic moments of the disk Poisson density. |
| dependency | [C2870 v2](Yin_C_A2870_v2.md#decision-reviewed-dyadic-transfer) | Approximation of rotations and of skew exponentials with zero diagonal by dyadic orthogonal words. |
| dependency | [C1614](Yin_C_A1614_v1.md#decision-reviewed-sparse-minors) | Control of a univariate Laurent coefficient by the Mahler measure with bounded term count. |
| dependency | [C1511](Yin_C_A1511_v1.md#decision-reviewed-matrix-substitution) | The Brown determinant formula for a matrix polynomial in one bounded operator. |
| support | [C855](Yin_C_A0855_v1.md#decision-reviewed-all-radial-limits) | Comparison with a change of tracial state. |
| support | [C2689](Yin_C_A2689_v1.md#decision-reviewed-delay) | Comparison with moment tests for dyadic unitaries. |
| review | [R2911](../audits/reviews/Yin_R_A2911_v1.md#finding) | Independent review of the entire statement and argument, including the rank integration, dyadic approximation, sparse phase comparison and cited interfaces. |
