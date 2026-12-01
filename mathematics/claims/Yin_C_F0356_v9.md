---
author: Yin
---

# Ordinary determinants with a singular positive diagonal increment

<a id="statement"></a>
## A visible channel subspace

Let \(H_N=A_0\otimes I_N+\sum A_j\otimes W_j\) be a fixed Hermitian pencil with independent [F0013 Wigner inputs](../tasks/Yin_T_F0013_v1.md#input-model) and bounded raw upper and diagonal laws.
Fix a real \(E\) with the [isolated invertible physical root property](Yin_C_F0374_v1.md#statement).
Let \(O\) be a nonzero fixed orthogonal projection on the channel space and \(H_*\) the same physical pencil with all diagonal noise removed.
Write \(b=N^{-1/3}\), \(P=\mathbf1_{[-b,b]}(H_*-E)\).
Suppose for some fixed \(c_0>0\) the compression \(P(O\otimes I_N)P\ge c_0P\) fails with probabilities \(e_N\to0\) satisfying \(\sum_j e_{2^j}<\infty\).

Suppose the original joint diagonal law contains two distinct atoms \(t_+,t_-\) of positive mass with channel increment \(B=\sum_j(t_{+,j}-t_{-,j})A_j\ge c_1 O\) for some \(c_1>0\).
The projection \(O\) may have any rank.
Then \(\Pr(s_{\min}(H_N-E)\le N^{-3})=O_E(N^{-1/4})+O(e_N)\).
The ordinary normalized logarithm \((mN)^{-1}\log|\det(H_N-E)|\) converges to the finite free logarithm through all dimensions in probability and along the dyadics almost surely under every coupling.
Under each such coupling its full-sequence limsup equals the free logarithm almost surely.

<a id="argument"></a>
## Sampling the observed part of the near space

Use the [two-endpoint path](Yin_C_F0356_v6.md#endpoints), taking equal positive masses from the two given atoms and leaving the residual of the original law inactive.
The two endpoint values are fixed, every increment is positive semidefinite and bounded above by \(C I/\sqrt N\) on its site, and dominates \(c_1 O/\sqrt N\) there.
For both sampled original and diagonal-free matrices the [local block estimates](Yin_C_F0374_v2.md#statement) have arbitrary polynomial failure since all raw variables are bounded and the high cutoff eventually fixes them.
In particular \(\|PD_iP\|\le C b\) at each site \(D_i=I_m\otimes e_i e_i^*\), by the imaginary part of the local resolvent at height \(b\).

Under the unconditioned augmented law the active-lower indicators \(U_i\) are independent Bernoulli of fixed mean \(\alpha>0\), independent of \(H_*\).
On \(\operatorname{ran}P\) put \(F_i=P(O\otimes e_i e_i^*)P\).
Then \(0\le F_i\le PD_iP\), \(\sum F_i=P(O\otimes I_N)P\le I\), and \(\sum F_i^2\le C b I\) under the local guard.
The [symmetrized sign moment estimate](Yin_C_F0356_v6.md#available) therefore gives
\[
  \left\|\sum_i (U_i-\alpha)F_i\right\|\le\alpha c_0/2
\]
with arbitrary polynomial confidence.
This centered estimate at fixed tolerance applies irrespective of whether the compression in the hypothesis is large.
Transfer this estimate and the full local bounds through the two central counts as in the endpoint proof.
The exceptional event for \(P(O\otimes I_N)P\) depends on the unchanged upper sample alone and is paid once for the whole path, with no division by a central count probability.

On the simultaneous guards the still-lower sites at each central state \(q\) satisfy
\(\sum_{i\in J_q}\|(O\otimes e_i e_i^*)v\|^2\ge\alpha c_0\|v\|^2/2\) for \(v\in\operatorname{ran}P\).
For \(a=N^{-31/32}\) the \(2a\)-window space \(V_q\) for \(H_q-E\) obeys \(\|(1-P)v\|\le (2a+C N^{-1/2})\|v\|/b=o(1)\|v\|\) because every candidate diagonal tuple is bounded.
Projection onto the observed channels of the still-lower sites is contractive, so for unit vectors in \(V_q\) the same observed mass is bounded below by a fixed positive number.
The local guard at \(a\) gives \(\dim V_q\le CNa\) and each site's weight on a unit vector in \(V_q\) is at most \(Ca\), also for its projected weight.
Conditional on the data through \(q\), a batch \(I_q\) of \(l=\lceil N^{1/8}\rceil\) upcoming sites is uniform among the still-lower sites.
Applying [fixed-size sampling](Yin_C_F0356_v6.md#available) to their projected nonnegative weights gives
\[
 \|\Pi_{I_q}v\|^2\ge c(l/N)\|v\|^2,\qquad
 \Pi_{I_q}=\sum_{i\in I_q}O\otimes e_i e_i^*,\quad v\in V_q.
\]
The single-vector exponent \(l/(Na)\) dominates the \(O(Na\log N)\) sphere-net cost and every polynomial union over central states.

<a id="crossing"></a>
## Crossing and restoration of the ordinary logarithm

The batch increment is positive semidefinite everywhere and at least \(c_1\Pi_{I_q}/\sqrt N\).
For an ordered eigenvalue \(|\lambda_j(H_q-E)|\le N^{-3}\) decompose a unit vector in its upper spectral span as \(v=x+y\), with \(x\) in the spectral interval from this eigenvalue through \(\lambda_j+a\), and \(y\) above it.
Here \(x\in V_q\), and before the batch the Rayleigh quotient is at least \(\lambda_j+a\|y\|^2\).
If \(\|y\|\) is at least a sufficiently small fixed multiple of \(\sqrt{l/N}\), this already gives gain \(c a l/N>2N^{-3}\).
Otherwise \(\|\Pi_{I_q}v\|\ge\sqrt{cl/N}\|x\|-\|y\|\) gives gain \(c'l/(N\sqrt N)>2N^{-3}\) from the increment.
The min--max principle and monotonicity bound visits by \(l\) per eligible index.
The [expected eligible index bound](Yin_C_F0356_v6.md#crossing) uses only the endpoint local counts, monotonicity and the upper bound \(C D_i/\sqrt N\) on a site increment, all still valid.
It can be applied without the event involving \(e_N\) since it bounds a nonnegative count.
Combining with the central binomial maximum mass \(O(N^{-1/2})\) and paying the single reference-space exception gives the stated floor.

The bounded physical Dyson root near this real energy gives free spectral mass \(O(t)\) on \([E-t,E+t]\) for small \(t\), by tracing the imaginary part of the free resolvent at height \(t\).
The free pencil is a bounded operator, so its ordinary logarithm here is finite.
The [polynomially clipped log theorem](Yin_C_F0186_v40.md#determinant) at \(N^{-3}\) and the original floor give the probability and pathwise statements with the indicated channel normalization.

<a id="example"></a>
## A rank-one diagonal law in an irreducible two-channel pencil

Take independent real sign strict upper entries in three Wigner matrices \(W_1,W_2,W_3\).
Give the first raw diagonal equiprobable signs and set the other two diagonals to zero.
Consider
\[
 H_N=\begin{pmatrix}W_1&40I+W_2\\40I+W_2&W_3\end{pmatrix}.
\]
The diagonal support difference is \(2O\) with \(O=E_{11}\).
The coefficient matrices \(E_{11},E_{22},E_{12}+E_{21}\) have no nontrivial common reducing subspace, and every joint diagonal difference has rank at most one.
The [algebraic argument for the physical Dyson solution](Yin_C_F0356_v8.md#algebraic) uses just the fixed Hermitian coefficients to give the isolated invertible physical root outside a finite real set.

For completeness the three zero-noise reference Wigners have norm at most \(20\) except on an exponentially small event.
For a fixed real unit vector \(x\) its quadratic form is a centered sign sum with squared coefficients \(4\sum_{i<j} x_i^2 x_j^2/N\le2/N\).
The bound \(\cosh t\le e^{t^2/2}\) gives \(\Pr(|x^{\mathsf T}Wx|>10)\le2e^{-25N}\).
A \(1/4\)-net of size at most \(9^N\) and the symmetric Rayleigh quotient give \(\|W\|\le20\) on the good event.
Thus \(40I+W_2\) has least singular value at least \(20\), also on complex vectors.
For a unit pair \((v_1,v_2)\in\operatorname{ran}P\), its first residual gives
\[
 20\|v_2\|\le b+(20+|E|)\|v_1\|.
\]
Together with \(\|v_1\|^2+\|v_2\|^2=1\) this gives \(\|v_1\|^2\ge c_E>0\) for large \(N\).
The preceding argument gives the ordinary limits for this singular increment outside the finite real set and at any separately verified isolated root.

## Current assessment
[Selected decision](#decision-singular-increment-reviewed)

## Assessment history

### Decision singular-increment-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T19:08 |
| status | open |
| reason | A projected site-sampling argument can move every low eigenvector when the channel increment is positive only on a subspace seen by the reference spectral window. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Rank-deficient increment](#statement) | Bounded original Wigner laws, two actual diagonal atoms, the reference-space compression and the ordinary determinant at an isolated real center. |
| argument | [Sampling projected weights](#argument) | Conditioning, both spectral windows, predictable site batches and the single reference exception. |
| support | [Ordered eigenvalue crossings](#crossing) | Min--max with the projected mass, positive inertia flow, free log and probabilities. |
| support | [Two-channel example](#example) | An irreducible rank-one diagonal support, uniform reference estimate and real energies outside a finite set. |

### Decision singular-increment-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-01T19:11 |
| status | proved |
| reason | The projected channel mass moves every eligible eigenvalue even with a singular positive increment. The irreducible two-channel example verifies the observation estimate directly. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Rank-deficient increment](#statement) | Bounded original inputs, two diagonal atoms and a projection visible throughout the reference spectral window. |
| argument | [Projected sampling](#argument) | Central endpoint counts, predictable batches and a single reference-space exception. |
| support | [Explicit two-channel pencil](#example) | Rank-one diagonal difference and all real energies outside a finite coefficient set. |
| review | [Independent whole-proof review](../audits/reviews/Yin_R_F0364_v9.md#visible-singular-increment-whole-proof) | Both projected estimates, ordered crossings, ordinary determinant limits and explicit example. |
