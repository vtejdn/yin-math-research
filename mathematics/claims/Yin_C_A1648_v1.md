---
author: Yin
---
# Typical integer minors at a prescribed dimension and a bound on their common divisor

Suppose finite integral matrices converge locally to a convolution matrix.
At any prescribed fraction of sites strictly below the trace rank, sampling a minor of this size with probability proportional to the squared determinant gives a deterministic exponential rate for its absolute determinant.
The rate is half the difference between the optimized logarithmic expression and the entropy of its optimizer.
At the rank itself the entropy still converges, and the same difference bounds the exponential rate of the greatest common divisor of maximal minors.
If the difference at the endpoint vanishes, logarithmic determinants converge along every such integral approximation.

I developed this argument for Yin on 24 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [S3](../strategies/Yin_S_A0003.md#route) for [A0004](../tasks/Yin_T_A0004_v2.md#contract).
For entropy limits of finite determinantal laws compare [Mészáros, Theorems 2.4 and 2.5](../audits/literature/Mes20b/readme.md#unaudited-discovery-overview).
Here I prove the entropy limit by the pattern determinant and treat the exact size constraint using [C1647](Yin_C_A1647_v1.md#a-prescribed-size).

## Statement

### Local models and the limiting functions

Take an integral \(m\) by \(n\) group-ring matrix \(T\) on a countable group \(G\).
Its bipartite graph has one vertex per site, labeled by side and type, with each nonzero entry recorded as the integer weight of an edge.
Suppose ordinary integral matrices \(T_N\) of dimensions \(mN\) by \(nN\), along a sequence \(N\to\infty\), have \(N\) sites per type with uniformly bounded degrees and absolute entries.
Assume that for every fixed radius and type, all but \(o(N)\) of the corresponding vertices have the same rooted weighted and typed ball as the root of that type for \(T\).
In particular one can use finite permutation models for which all the fixed lists of products and equalities of the group labels involved in a ball are correct at all but \(o(N)\) positions.
Indeed tracing the edges in the finitely many walks out to one more than that radius determines the ball, including addition of coefficients at coincident sites.

Use the [summed group trace, trace rank \(r\), logarithm \(\mathcal P\) omitting zero and functions of C1633](Yin_C_A1633_v1.md#a-prescribed-dimension),
\[
         \Psi(x)=\mathrm t\log(I+e^xT^*T),\quad d(x)=\Psi'(x),
     \qquad L(u)=\inf_{x\in\mathbb R}(\Psi(x)-ux)
                             \quad (0\le u\le r).
\]
Write \((E_u,F_u)\) for the corresponding [optimal selection of C1642](Yin_C_A1642_v1.md#statement).
For \(u=d(x)\) in the interior, \(E_u^c\sqcup F_u\) has determinantal kernel the projection onto the graph of \(e^{x/2}T\).
Use the empty pair at zero and independent support samples at \(r\).
Write \(h(u)\) for their joint entropy with independent uniform priorities and trivial original background.
Set
\[
           J(u)=\tfrac12(L(u)-h(u))=\mathcal P(F_u T E_u).
\]
The logarithm on the right uses the summed trace with expectation.

### Exact sizes

Put \(R_N=\operatorname{rank} T_N\).
For \(0\le k\le R_N\) use the sum \(Z_{N,k}\) of squares of all order \(k\) minors, the associated probability law \(\nu_{N,k}\) proportional to their squares and their positive greatest common divisor \(D_{N,k}\).
Write \(V_{N,k}\) for the absolute determinant under this law, with all scalar quantities one at size zero.
Then \(R_N/N\to r\).
For every sequence \(k=k_N\) as above with \(k/N\to u\), the sampled subsets converge locally in probability to \((E_u,F_u)\).
This means convergence of the fractions of each type with each prescribed marked ball to the corresponding root probabilities, marking the vertices by the two selections.
With Shannon entropy \(H\), one has
\[
 \begin{split}
       \frac1N H(\nu_{N,k}) &\longrightarrow h(u),\\
       \frac{\log V_{N,k}}N-
       \frac{\log Z_{N,k}}{2N}&\longrightarrow -\frac{h(u)}2
                                                  \quad\text{in }L^1. \tag{1}
 \end{split}
\]
If \(u<r\), then
\[
             \frac1N\log Z_{N,k}\longrightarrow L(u),
       \qquad \frac1N\log V_{N,k}\longrightarrow J(u)
                                                  \quad\text{in }L^1. \tag{2}
\]
At every dimension including \(r\),
\[
 \begin{split}
     \limsup_N\frac1N\log Z_{N,k}&\le L(u),\\
          0\le\limsup_N\frac1N\log D_{N,k}&\le J(u).                 \tag{3}
 \end{split}
\]
There always exist sizes with \(k/N\to r\) attaining both limits in (2) at \(r\), possibly with \(k<R_N\).

### Arithmetic at the endpoint

In particular
\[
  \boxed{\quad \mathcal P(T)\ge
       \frac{h(r)}2+\limsup_N\frac1N\log D_{N,R_N},\qquad
                  h(r)=h(P)+h(Q),\quad}                             \tag{4}
\]
where \(P,Q\) are the two support projections and \(h(P),h(Q)\) denote their separate determinantal entropies.
For a torsion-free group, \(h(r)/2\ge-a\log a+10^{-6}a\) with \(a=\operatorname{dist}(r,\mathbb Z)\) and zero value at \(a=0\).
If \(J(r)=0\), (2) holds for **all** sizes tending to this dimension, so in particular the ordinary logarithms omitting zero divided by \(N\) converge to \(\mathcal P(T)\).
Moreover \(J(r)=0\) holds exactly when every sequence of sizes with \(k/N\to r\) has \(\mathbb E\log V_{N,k}=o(N)\).
It suffices that one such local approximation have its largest absolute minor over all sizes bounded by \(\exp(o(N))\), since \(J\) depends only on \(T\).
In that case the conclusion about convergence holds also for any other local approximation satisfying the original boundedness and integrality assumptions.

## Argument

### Spectra and the graph laws at fixed tilt

All the norms have a common bound \(C>1\) by the row and column sums.
Every moment of the Gram matrix in trace divided by \(N\) converges to the corresponding group trace, by summing closed walks of fixed length.
Polynomial approximation gives weak convergence of the singular measures and, for each finite \(x\), convergence of
\[
     \Psi_N(x)=N^{-1}\log\det(I+e^x T_N^*T_N),\qquad
                       d_N(x)=\Psi_N'(x)
\]
to \(\Psi(x),d(x)\) respectively.
The nonzero product of singular values is at least one, since its square is \(Z_{N,R_N}\) by [C1647 (5) and the coefficient identity](Yin_C_A1647_v1.md#tilting-the-minor-size).
Consequently the positive mass at or below \(t<1\), in trace divided by \(N\), is at most \(n\log C/\log(1/t)\).
Testing at continuity points decreasing to zero proves \(R_N/N\to r\).

At each fixed finite \(x\) the graph kernels for \(T_N,T\) can be uniformly approximated in operator norm by the same block polynomials in the matrices and their adjoints.
Indeed the graph of \(A=e^{x/2}T\) uses the column matrix obtained by stacking \(I,A\), with the inverse of \(I+A^*A\) between this column and its adjoint.
Approximate the inverse uniformly by polynomials on the common compact spectral interval, and likewise for the finite matrices.
For any fixed ball, all joint pattern probabilities on that ball therefore converge at all but a vanishing fraction of roots in the following sense.
For each tolerance first fix the polynomial accuracy, using that these probabilities are continuous polynomials in a bounded number of kernel entries by [C1631](Yin_C_A1631_v1.md#finite-probabilities).
Use the local agreement on the enlarged balls needed to compute all the polynomial entries to obtain the desired tolerance.
This proves convergence of the expected marked fractions for the unconditioned graph sample.

For the entropy, let \(K\) be the graph kernel and \(D\) the projection onto the sampled sites before complementing the input, with analogous notation for the models.
The pattern matrix is \(Z=KD+(1-K)(1-D)\).
Expected moments of \(Z^*Z\) in the normalized traces converge by the same reasoning.
Indeed replace \(K\) by the polynomial approximants inside the matrix products first, with uniformly small norm error by telescoping.
Each resulting root diagonal depends on marks in a fixed ball, so the convergence of its expectation after averaging follows from the preceding paragraph.
By [C1631 (1)–(2)](Yin_C_A1631_v1.md#entropy-and-singular-values), in each case the negative trace logarithm of \(|Z|\) gives the entropy in its trace convention.
On a finite matrix take the trivial group with all sites as types, use the finite chain rule, and divide by \(N\).
Complementing the input bits does not affect the entropy.
The error on replacing \(\log t\) by \(\tfrac12\log(t^2+s^2)\) is at most \((m+n)\operatorname{arsinh}s\) uniformly.
Polynomial approximation at fixed \(s>0\) followed by \(s\downarrow0\) proves
\[
             \frac1N H(\mu_{N,x})\longrightarrow h(d(x)),           \tag{5}
\]
where \(\mu_{N,x}\) denotes the unconditioned finite graph law in [C1647](Yin_C_A1647_v1.md#a-prescribed-size).

### Varying the tilt and conditioning

For \(R_N>0\) choose a tilt \(x_N\) making \(k\) a mode as in [C1647 (4)](Yin_C_A1647_v1.md#a-prescribed-size).
For a zero matrix take \(x_N=0\) and empty pairs.
Use the endpoint values \(0,R_N/N\) for \(d_N\) at infinite tilts.
The expected size divided by \(N\) equals \(d_N(x_N)\) by the probability formula in C1647.
Thus \(d_N(x_N)\to u\).

The preceding fixed tilt conclusions persist for \(x_N\), with limiting dimension \(u\).
Indeed compare with a fixed \(x\) by [C1642 (1)–(2)](Yin_C_A1642_v1.md#statement) on the trivial group.
There is a coupling of the two finite laws with expected number of disagreements divided by \(N\) equal to \(2|d_N(x_N)-d_N(x)|\).
The entropy difference divided by \(N\) is bounded by
\[
           (m+n)H_{\rm bin}\left(\frac{2|d_N(x_N)-d_N(x)|}{m+n}\right),
\]
with \(H_{\rm bin}\) binary entropy.
The expected fractions for a given ball differ by at most a fixed multiple of the normalized disagreement count since degrees are bounded.
The same estimates apply to the limiting process by stationarity and C1642, using the number of possible sites in a fixed ball.
When a rank is zero the corresponding comparison is immediate.
Take the upper limit of the errors and then choose fixed tilts with \(d(x)\) tending to \(u\).

The marked fractions concentrate even after conditioning.
For a fixed ball the count of a specified pattern at one type changes by at most a constant \(C_0\) on flipping one bit.
In the revelation martingale for the count, the conditional means between the two next branches differ by at most \(2C_0\) by [the conditional coupling in C1647](Yin_C_A1647_v1.md#revealing-one-bit), counting also the revealed bit.
The variance is consequently at most \(4C_0^2(m+n)N\) by orthogonality of martingale differences.
A fixed positive deviation of the fraction has probability \(O(1/N)\) by Chebyshev.
Conditioning on the mode costs a factor \(O(\sqrt N)\) by the [mode probability estimate](Yin_C_A1647_v1.md#tilting-the-minor-size).
This proves the asserted local convergence in probability.

Finally (5) at varying tilt and C1647 (4) give the second limit of (1).
The first follows by expectation since the information at a prescribed order is \(\log Z_{N,k}-2\log V_{N,k}\).
These arguments include the deterministic zero matrix by direct evaluation.

### Coefficients and divisibility

For every finite \(x\),
\[
                N^{-1}\log Z_{N,k}\le \Psi_N(x)-xk/N.
\]
Take the upper limit and then the infimum to get the first bound of (3).
At \(u=0\) the matching lower bound follows from \(Z_{N,k}\ge1\).
For \(0<u<r\), \(x_N\) tends to the unique finite \(x_*\) with \(d(x_*)=u\), since \(d_N(x_N)\to u\) and the \(d_N\) are increasing with fixed tilt limits strictly increasing in \(x\).
In particular these tilts are eventually finite.
The functions \(\Psi_N\) are \(n\)-Lipschitz.
At \(x_N\) the difference between the two sides of the last display is the negative logarithm of the mode probability divided by \(N\), which tends to zero.
This proves convergence to \(\Psi(x_*)-u x_*=L(u)\), and (1) then gives the other limit in (2).

The variables \(V_{N,k}\) are positive integral multiples of \(D_{N,k}\).
Thus (1) and the upper bound just proved give the second part of (3).
The [variational endpoint formula of C1633](Yin_C_A1633_v1.md#optimizing-the-dimension-and-taking-the-limit) gives \(L(r)=2\mathcal P(T)\) and the entropy sum, proving (4).
In particular the logarithm is finite.
For the torsion-free bound apply [C1646 (1)](Yin_C_A1646_v1.md#statement) on both sides.

By [C1642](Yin_C_A1642_v1.md#the-entropy-error-and-the-dimension-integral), \(L,h,J\) are continuous at the upper endpoint here.
For \(r>0\) choose dimensions increasing to \(r\) from below and use the integer parts of \(N\) times each fixed dimension for all sufficiently large \(N\).
The ranks suffice eventually at each dimension.
Using successively smaller error tolerances in (2) and increasing the dimension sufficiently slowly gives a sequence attaining (2) at \(r\).
For \(r=0\) use the empty pair.
This proves necessity of \(J(r)=0\) for the asserted sublinear expectation for every sequence.
Conversely when \(J(r)=0\), (1), (3) and \(\log V_{N,k}\ge0\) give convergence of \(\log V_{N,k}/N\) to zero in \(L^1\) for every such sequence, and hence the limit of \(\log Z_{N,k}/N\).
At \(k=R_N\) this last quantity is precisely twice the normalized logarithm of the positive singular product.
The sufficient condition on all absolute minors implies the expectation condition by taking an upper bound and completes the proof.

## Current assessment

[Selected decision](#decision-reviewed-typical-minors)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T12:01 |
| status | open |
| reason | The conditional local convergence, endpoint distinctions and arithmetic consequences await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Marked local limits, entropy and typical absolute determinant of integer minors, common divisors and the endpoint criterion. |
| argument | [Argument](#argument) | Local approximation of the graph kernels, entropy convergence by regularization, conditioning on a mode and arithmetic at every dimension. |
| dependency | [C1631](Yin_C_A1631_v1.md#decision-reviewed-determinantal-entropy) | Finite patterns, entropy identity and regularization bound. |
| dependency | [C1633](Yin_C_A1633_v1.md#decision-reviewed-variational-minors) | Graph projection, variational formula and upper endpoint. |
| dependency | [C1642](Yin_C_A1642_v1.md#decision-reviewed-increasing-minors) | Nested selections, entropy modulus and continuity at the trace rank. |
| dependency | [C1646](Yin_C_A1646_v1.md#decision-reviewed-entropy-gap) | Torsion-free lower bound for the entropy of each support. |
| dependency | [C1647](Yin_C_A1647_v1.md#decision-reviewed-information-concentration) | Conditional coupling, mode size and probability, normalized information bound and generating polynomial. |

### Decision reviewed-typical-minors

| Field | Value |
| --- | --- |
| date | 2026-12-24T12:05 |
| status | proved |
| reason | I accept the proof after independent inspection of the local approximations, the conditioning step, the upper endpoint and the distinction between convergence and an upper bound. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Marked local limits, entropy and typical absolute determinant of integer minors, common divisors and the endpoint criterion. |
| argument | [Argument](#argument) | Local approximation of the graph kernels, entropy convergence by regularization, conditioning on a mode and arithmetic at every dimension. |
| dependency | [C1631](Yin_C_A1631_v1.md#decision-reviewed-determinantal-entropy) | Finite patterns, entropy identity and regularization bound. |
| dependency | [C1633](Yin_C_A1633_v1.md#decision-reviewed-variational-minors) | Graph projection, variational formula and upper endpoint. |
| dependency | [C1642](Yin_C_A1642_v1.md#decision-reviewed-increasing-minors) | Nested selections, entropy modulus and continuity at the trace rank. |
| dependency | [C1646](Yin_C_A1646_v1.md#decision-reviewed-entropy-gap) | Torsion-free lower bound for the entropy of each support. |
| dependency | [C1647](Yin_C_A1647_v1.md#decision-reviewed-information-concentration) | Conditional coupling, mode size and probability, normalized information bound and generating polynomial. |
| review | [R1608](../audits/reviews/Yin_R_A1608_v1.md#finding) | Independent inspection of the statement and argument, all five project interfaces and the contextual comparison with Mészáros. |
