---
author: Yin
---

# Exact and regularized Brown limits for fixed Wigner realizations with affiliated denominators

<a id="statement"></a>
## Exact dimensions and tests

Use the [fixed-law finite-variance Wigner inputs](Yin_C_F0385_v17.md#statement), with arbitrary coupling of sizes.
Let \(s\) be the free standard semicircular tuple with faithful normal tracial state.
Take fixed affine blocks in the selfadjoint letters and write
\[
       R=D-CQ^{-1}B,\qquad L_w=\begin{pmatrix}D-wI&C\\B&Q\end{pmatrix},
             \qquad \dim D=m,\quad \dim Q=h .
\]
Assume \(Q(s)\) is injective.
For an affine denominator this is equivalent to positive Fuglede--Kadison determinant, and gives an inverse in the affiliated algebra.
Use normalized traces in the stipulated sizes.
Let \(\mu\) be the Brown probability measure of \(R(s)\) and \(U_\mu(w)=\int\log|y-w|\,d\mu(y)\).

Apply the [block obstruction test](Yin_C_F0385_v17.md#statement) to the coefficients of \(Q\).
Use all sizes if there is no obstruction, and all even sizes otherwise.
Almost surely under each coupling **all sufficiently large selected sizes are exact**, meaning \(Q(W^{(N)})\) is invertible.
In the obstructed case there is no exact evaluation on any odd size almost surely.
A bounded free inverse (R2) always gives the all-size case.
For an unbounded affiliated inverse (R3) both alternatives occur.

On the selected dimensions write \(\mu_N\) for the probability measure of the eigenvalues of \(R(W^{(N)})\) counted with their algebraic multiplicities, of weight \(1/(mN)\).
At any exceptional singular size allow any measurable finite matrix assignment.
On a single event of probability one, through the selected dimensions,
\[
 \begin{split}
   \int\varphi\,d\mu_N &\longrightarrow\int\varphi\,d\mu
       &&\text{for all continuous }\varphi
                    \text{ of growth }O((1+\log^+|y|)^p),\quad 0<p<\infty,\\
   \|U_{\mu_N}-U_\mu\|_{L^q(D_\rho)}&\longrightarrow0
       &&(1\le q<\infty,\ 0<\rho<\infty).
 \end{split}                                                            \tag{1}
\]
Here \(D_\rho=\{w:|w|<\rho\}\).
In particular the weak limit holds on that event, and the mean measures converge weakly.
The assertion concerns the specified realization, including any denominator restrictions it carries.

<a id="regularized"></a>
## A full-sequence choice in the presence of odd singularities

For \(t>0\) set
\[
       R_t=D-C(Q^*Q+tI)^{-1}Q^* B .
\]
This expression is everywhere defined at finite Hermitian tuples.
Let \(\mu_{N,t}\) and \(\mu_t\) denote its empirical probability and its free Brown measure.
As \(t\downarrow0\), (1) holds for \(\mu_t\) in place of \(\mu_N\).
There is a deterministic integer sequence \(J(N)\uparrow\infty\) depending on the realization and the laws such that for every deterministic integer sequence \(j(N)\rightarrow\infty\) with \(1\le j(N)\le J(N)\), \(t_N=1/j(N)\) gives (1) for \(\mu_{N,t_N}\) through **all** sizes.
The almost-sure event can be shared by all these choices.
For every such deterministic choice one also has
\[
       \mathbb E\|U_{\mu_{N,t_N}}-U_\mu\|_{L^q(D_\rho)}^r
             \longrightarrow0\quad(0<r<\infty)
\]
and convergence in mean absolute error for each indicated test function.
This result allows a sufficiently slow deterministic regularization.
It does not prescribe a rate universal over laws or identify the general Moore--Penrose evaluation.

<a id="limits"></a>
## Limitations for exact inverse tests

Without the regularization in the preceding paragraph there is no general expectation conclusion in R2 or R3 for **any** positive moment of any of the indicated disk norms, even with almost-sure invertibility at each size.
Likewise all positive powers of \(\log^+|y|\) can have infinite empirical expectations at every size and finite target moments.
The examples also preclude a universal positive power-growth range for mean spectral measures.
In each of R2 and R3 no positive power-growth exponent works uniformly over realizations of unrestricted degree even for the almost-sure assertion with compactly supported Brown target.
The stronger [universal-denominator conclusions](Yin_C_F0394_v2.md#universal) remain valid in R1.

<a id="proof"></a>
## From the exact determinant theorem to the plane

The [affiliated Schur calculation](Yin_C_F0394_v1.md#proof) gives the asserted denominator equivalence and the Brown measure with finite positive logarithmic moment.
In both the free and finite exact cases it gives, with normalized logarithms \(l\) in the respective corners,
\[
                   m U(w)=(m+h)l(L_w)-h\,l(Q).                           \tag{2}
\]
In particular \(L_w(s)\) has finite free log for almost every \(w\).
The [all-size theorem](Yin_C_F0385_v17.md#statement) proves the invertibility assertions by application to \(Q\).
The [bounded-inverse argument](Yin_C_F0394_v1.md#parity) excludes an obstructed block using the strong approximation by real symmetric and imaginary skew Gaussian matrices with exactly the required signs.
The signed Gaussian inputs serve only to test this coefficient condition.

At almost every fixed \(w\) the sizes selected for the denominator also work for \(L_w\).
Indeed all even sizes work whenever the free log is finite.
If the denominator is unobstructed, choose one odd dimension and a single allowed sample in it with invertible \(Q\).
At that sample the polynomial \(\det L_w\) has nonzero leading coefficient up to sign \(\det Q\).
Outside its finitely many roots an odd obstruction would contradict that sample.
Thus for almost every fixed \(w\), (2) and the two almost-sure determinant limits on the selected sizes give \(U_{\mu_N}(w)\rightarrow U_\mu(w)\) almost surely.
Fubini gives a single almost-sure event with convergence for almost every planar \(w\).
This step does not invoke simultaneous pointwise convergence at all levels.

We recall the [centered potential argument](Yin_C_F0393_v1.md#kernel).
For any sequence of probabilities \(\nu_i\) with finite positive log moments whose potentials converge in measure on each disk to \(U_\mu\), the constants \(\ell_i=\int\log^+|y|\,d\nu_i(y)\) are bounded.
Indeed \(U_{\nu_i}-\ell_i\) is uniformly bounded in every finite disk \(L^p,\ p\ge1\), by integration of the centered scalar kernel.
Unbounded constants would force divergence in measure on a subsequence.
A larger finite exponent now gives convergence in every local \(L^q\) by truncation.
The distributional Laplacian gives vague convergence and the probability target gives weak convergence.
The same reasoning applies along deterministic sequences used below.

For the test functions, the [logarithmic singular-value tails](Yin_C_F0187_v32.md#statement) for \(Q\) control the positive log powers of \(Q(W^{(N)})^{-1}\) on the selected dimensions.
The [sum and product inequalities](Yin_C_F0187_v32.md#triangular) transfer those bounds to \(R\), since all affine entries have the input positive-log bounds.
Use Weyl's product inequality as in the [exterior-power proof](Yin_C_F0393_v1.md#proof).
The product of the \(k\) largest eigenvalue moduli is the spectral radius of the \(k\)-th exterior power by triangularization.
Its operator norm is the product of the \(k\) largest singular values by singular-value decomposition.
Consequently the sums of the first \(k\) decreasing positive logs have the same inequality, by maximizing the partial sums up to \(k\).
For every \(p\ge1\) the sum of their \(p\)-th powers is bounded by the corresponding singular-value sum, for example by integrating the inequalities for sums above each threshold after subtracting that threshold.
Using larger integer powers gives uniform integrability of every finite power and the same finite integrals in the limit.
Truncation on the weak-convergence event proves (1) for all the stated continuous tests simultaneously.
The mean weak limit follows by bounded convergence.

<a id="tikhonov"></a>
## Passing down a deterministic regularization scale

Use the affine realization with
\[
       \widehat Q_t=\begin{pmatrix}tI&Q^*\\ Q&-I\end{pmatrix},\qquad
       \widehat B=\binom{0}{B},\qquad \widehat C=(C,0).
\]
The upper component of \(\widehat Q_t^{-1}\widehat B\) is \((Q^*Q+tI)^{-1}Q^*B\) for \(t>0\), and \(Q^{-1}B\) at the affiliated free evaluation for \(t=0\).
The denominator is universally invertible at each fixed \(t>0\).
At \(t=0\) it has no free kernel.
The corresponding numerator \(\widehat L_{w,t}\) has no free kernel at \(t=0\) for almost every \(w\), by (2) in this realization.
For each such fixed \(w\), both affine systems stay full on a small compact interval starting at zero.
Indeed each has an invertible finite matrix substitution at zero by [the affine matrix-substitution argument](Yin_C_F0385_v12.md#blowup), using absence of a shrunk subspace.
That same substitution stays regular for small \(t\).
The variable coefficients are fixed and the drift varies along a compact semialgebraic segment.
The [free uniform small-mass bound](Yin_C_F0195_v2.md#argument) gives continuity of both free logs as \(t\downarrow0\) by clipping and norm continuity of the pencils.
Only the free estimate is used.
Thus the potentials converge almost everywhere, proving the local and weak limits as above.

To pass all the log powers, take any sequence of positive parameters tending to zero.
For every exact finite evaluation the singular values of \((Q^*Q+tI)^{-1}Q^*\) are the values \(s/(s^2+t)\) on singular values of \(Q\), hence after sorting they are bounded above by those of \(Q^{-1}\).
Apply the preceding log-power estimates for the rational product on the even sizes, where the denominator is eventually exact.
This bounds all empirical log powers uniformly in \(t>0\) along those sizes on the same event.
Intersect with the probability-one events of weak convergence for each fixed parameter in the sequence.
Passing to each free target on one such path by lower semicontinuity gives uniform bounds on every integer log power for all those targets.
This proves the free test-function assertion along the chosen sequence, and hence as \(t\downarrow0\).

For the finite choice of scale, metrize weak convergence of probabilities by a bounded metric \(d_{\rm w}\).
For each integer \(j\ge1\), use parameter \(1/j\).
Take as errors the weak distance to \(\mu_{1/j}\), the potential norm errors relative to that target on integer disks with integer exponents from 1 to \(j\), and the absolute errors of the integrals of \((\log^+|y|)^p\) for integers \(1\le p\le j\).
Each tends to zero almost surely under every coupling by [R1](Yin_C_F0394_v2.md#universal).
For each fixed \(j\) the probability that their maximum exceeds \(1/j\) is therefore summable in \(N\) by the [independent-coupling criterion](Yin_C_F0190_v1.md#statement).
For those same finite lists the expectations of the weak and integral errors and of the norm errors to powers \(1,\ldots,j\) tend to zero, by R1 and boundedness of the weak metric.

Choose strictly increasing deterministic \(N_j\) so that the sum of the bad probabilities over \(N\ge N_j\) is below \(2^{-j}\) and the listed expectations are below \(1/j\) there.
For all large \(N\) take \(J(N)=\max\{j:N_j\le N\}\).
The double sum of probabilities is finite, so on one event the full lists meet their tolerances eventually for every permitted choice.
Combining with the free limits, using higher log powers for truncation, yields (1).
For a fixed deterministic choice, the mean estimates give the disk norm assertions by finite-area Hölder comparison and higher integer moments.
The bounded metric gives convergence in probability for bounded continuous tests and hence convergence in mean absolute error there.
The uniform bounds on expected higher log powers along the tail give the same mode by truncation for each indicated unbounded test.
This construction uses no restriction on the coupling.

<a id="examples"></a>
## Exact inverses with rare very large logarithms

Take \(R(x)=(x-a)^{-1}\), with \(a=3\) or \(a=0\).
The first case belongs to R2 outside R1 and the second to R3.
Both free targets are the pushforwards of the semicircle by \(x\mapsto(x-a)^{-1}\), with finite log moments of every order.
Choose real raw uppers equal to zero with probability \(1/2\) and to each of \(\pm\sqrt2\) with probability \(1/4\).
Independently on each diagonal take a random integer \(K\) with \(\mathbb P(K=k)=2^{-k}\) for \(k\ge1\), a fair sign \(\sigma\), and a uniform \(U\in(0,1)\), all independent.
Use the fixed raw diagonal law
\[
             \sigma\big(a\sqrt K+\exp(-V)\big),\qquad V=\exp(1/U).
\]
It is centered, has finite variance and is absolutely continuous.
Conditional on the strict uppers the determinant is a nonzero polynomial in the real diagonals because of the full diagonal monomial.
Thus the exact matrix is defined almost surely in every dimension.

At each fixed \(N\) there is a positive-probability event on which all strict uppers vanish and the first diagonal chooses \(K=N,\sigma=1\).
This event does not restrict its \(V\).
The first reciprocal has modulus \(\sqrt N\exp(V)\) there.
All its positive log powers have infinite expectation since \(\mathbb E V^p=\infty\) for every \(p>0\).
On each disk of positive radius the centered kernel bound gives
\[
   \|U_{\mu_N}-U_\mu\|_{L^q(D_\rho)}
        \ge |D_\rho|^{1/q}\ell(\mu_N)-C_{\rho,q,\mu},
        \qquad \ell(\mu_N)\ge V/N
\]
on the same event, where \(\ell(\mu_N)\) is the positive log moment.
This proves the stated failures for every positive power of the norm and of the positive logarithm.

For any given positive exponent \(r\), the R3 evaluation \(x^{-k}\) for an integer \(k\) with \(kr\ge1\) has infinite target \(r\)-moment by the positive semicircular density at zero.
A block triangular chain with diagonal \(x\) and consecutive off-diagonal entries \(-1\) realizes this power through the extreme entry of the inverse.
This excludes a common positive exponent across R3.

There is also failure with finite target integrals for every power.
For \(a=3\) or \(0\) and \(kr>1\), use
\[
                 \begin{pmatrix}x^k&(x-a)^{-1}\\0&x^k\end{pmatrix}.
\]
Combine the polynomial word chains with the scalar denominator \(x-a\) by direct sum of the auxiliary blocks.
The inverse entry puts this realization in R2 outside R1 or in R3, respectively.
The free Brown measure is that of \(s^k\).
Indeed at every nonreal level the shifted diagonal has a bounded inverse, so the triangular shear in the logarithmic class has determinant one and the potentials agree almost everywhere.
At exact finite sizes the eigenvalues are precisely those of the polynomial repeated twice.
Use the [fixed-law sharpness example](Yin_C_F0393_v1.md#sharp) for \(x^k\) with exponent \(r\).
The scalar denominator is eventually invertible by the real-axis block criterion.
Thus the statistic of \(|y|^r\) fails to converge to its compact target almost surely under the independent size coupling.
This tests uniformity over varying realizations, leaving open sharper exponents for a specified realization.

For the other parity in R3 take \(Q=x\) with purely imaginary upper law and zero diagonal.
Here the Moore--Penrose inverse itself has the reciprocal Brown limit even through odd dimensions.
Indeed for a bounded continuous test its pullback by \(x\mapsto 1/x\), assigning zero as the inverse value at zero, is bounded with only a possible discontinuity at zero.
The [ordinary Wigner weak limit](Yin_C_F0186_v4.md#row-concentration) gives convergence since the semicircle has no atom there.
This last argument is specific to a selfadjoint spectral function.

## Current assessment

[Selected decision](#decision-affiliated-reviewed)

## Assessment history

### Decision affiliated-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T12:40 |
| status | open |
| reason | The candidate uses the all-size fixed-law logarithms, treats the exceptional parity by a deterministic Tikhonov scale, and tests expectation failure on absolutely continuous diagonals. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Exact dimensions](#statement) | Free affiliated inverses, parity, almost-sure convergence and simultaneous log powers. |
| support | [Regularization](#regularized) | Free and finite limits on a sufficiently slow deterministic scale. |
| support | [Limits](#limits) | Sharp exclusion of unrestricted expectation estimates. |
| argument | [Schur comparison](#proof) | Entire proof including convergence modes. |
| support | [Scale selection](#tikhonov) | Free continuity, uniform moment control on even samples and deterministic diagonal choice. |
| support | [Examples](#examples) | Rare inverse spikes, power integrability and one Moore--Penrose example. |
| dependency | [All-size determinant theorem](Yin_C_F0385_v17.md#statement) | Fixed affine logs on eligible dimensions under all couplings. |
| dependency | [Affiliated Schur calculation](Yin_C_F0394_v1.md#proof) | Logarithmic class, Brown representation and normalized determinants. |
| dependency | [Bounded free inverse](Yin_C_F0394_v1.md#parity) | Gaussian test of an obstruction and level compatibility. |
| dependency | [Centered potentials](Yin_C_F0393_v1.md#kernel) | Uniform local norms after centering. |
| dependency | [Log-power tails](Yin_C_F0187_v32.md#statement) | Inverse singular values, sums and products. |
| dependency | [R1](Yin_C_F0394_v2.md#universal) | All fixed positive regularization parameters. |
| dependency | [Finite substitutions](Yin_C_F0385_v12.md#blowup) | Openness at a full denominator or numerator. |
| dependency | [Free uniform estimate](Yin_C_F0195_v2.md#argument) | Small singular mass along a compact segment. |
| dependency | [Marginal criterion](Yin_C_F0190_v1.md#statement) | Summability for every fixed tolerance. |
| dependency | [Wigner comparison](Yin_C_F0186_v4.md#row-concentration) | Weak limit in the selfadjoint example. |
| dependency | [Power counterexample](Yin_C_F0393_v1.md#sharp) | Failure at a prescribed positive exponent with compactly supported target. |

### Decision affiliated-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T12:46 |
| status | proved |
| reason | The fixed-level theorem applies at almost every planar level on the exact parity class. Independent inspection confirms the integer regularization schedule, all logarithmic powers, and the distinction between pathwise and mean behavior. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Exact dimensions](#statement) | Free affiliated inverses, parity, almost-sure convergence and simultaneous log powers. |
| support | [Regularization](#regularized) | Free and finite limits on a sufficiently slow deterministic scale. |
| support | [Limits](#limits) | Sharp exclusion of unrestricted expectation estimates. |
| argument | [Schur comparison](#proof) | Entire proof including convergence modes. |
| support | [Scale selection](#tikhonov) | Free continuity, uniform moment control on even samples and deterministic diagonal choice. |
| support | [Examples](#examples) | Rare inverse spikes, power integrability and one Moore--Penrose example. |
| dependency | [All-size determinant theorem](Yin_C_F0385_v17.md#statement) | Fixed affine logs on eligible dimensions under all couplings. |
| dependency | [Affiliated Schur calculation](Yin_C_F0394_v1.md#proof) | Logarithmic class, Brown representation and normalized determinants. |
| dependency | [Bounded free inverse](Yin_C_F0394_v1.md#parity) | Gaussian test of an obstruction and level compatibility. |
| dependency | [Centered potentials](Yin_C_F0393_v1.md#kernel) | Uniform local norms after centering. |
| dependency | [Log-power tails](Yin_C_F0187_v32.md#statement) | Inverse singular values, sums and products. |
| dependency | [R1](Yin_C_F0394_v2.md#universal) | All fixed positive regularization parameters. |
| dependency | [Finite substitutions](Yin_C_F0385_v12.md#blowup) | Openness at a full denominator or numerator. |
| dependency | [Free uniform estimate](Yin_C_F0195_v2.md#argument) | Small singular mass along a compact segment. |
| dependency | [Marginal criterion](Yin_C_F0190_v1.md#statement) | Summability for every fixed tolerance. |
| dependency | [Wigner comparison](Yin_C_F0186_v4.md#row-concentration) | Weak limit in the selfadjoint example. |
| dependency | [Power counterexample](Yin_C_F0393_v1.md#sharp) | Failure at a prescribed positive exponent with compactly supported target. |
| dependency | [Exterior powers](Yin_C_F0393_v1.md#proof) | Product inequalities and ordered positive-log powers. |
| dependency | [Input tails](Yin_C_F0393_v1.md#paths) | Fixed-law affine entries. |
| dependency | [Products and sums](Yin_C_F0187_v32.md#triangular) | Transfer to the output of the realization. |
| review | [Independent review](../audits/reviews/Yin_R_F0398_v3.md#finding) | Whole argument including the compact-target power counterexamples, the integer choice of scales and the selfadjoint Moore--Penrose example. |
