---
author: Yin
---

# Almost-sure Brown convergence of complex linear forms under qualitative Lindeberg and diagonal truncation

<a id="statement"></a>
## One event for the empirical measures and the potentials

Use [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) with centered strict upper entries of second absolute moment \(1/n\).
For fixed complex \(c_j\) with \(\sum |c_j|^2=1\), assume (L-off) and (D-trunc) on the active colors.
No other diagonal, pseudovariance, support or rate condition is imposed.
Put
\[
      X=\sum_j c_j W_j,\qquad x=\sum_j c_j s_j,\qquad
      U_n(z)=n^{-1}\log|\det(X-zI)|,\qquad U(z)=\tau\log|x-z|,
\]
with \(s_j\) free standard semicirculars.
Let \(\mu_n\) be the eigenvalue probability of \(X\) including algebraic multiplicities, and \(\mu\) the Brown probability of \(x\).
Fix \(R_0>\max(1,\|x\|)\).
Put
\[
     c_n=\int\log^+(|y|/R_0)\,d\mu_n(y),\qquad
                     d_n=n^{-1}\sum_i\log^+|X_{ii}|.
\]
For any coupling across sizes, on one event of probability one,
\[
     \mu_n\Rightarrow\mu,\qquad
               U_n-c_n\longrightarrow U
         \quad\text{in }L^p_{\rm loc}(\mathbb C)\quad(1\le p<\infty),
               \qquad 0\le c_n\le d_n+o(1).                            \tag{1}
\]
The mean measures tend weakly to \(\mu\).
On each fixed disk of positive finite radius every finite positive moment of the norm error in the potential assertion tends to zero.
The same assertions for an arbitrary fixed nonconstant scalar affine expression follow by a shift and nonzero dilation, transporting the indicated offset from the normalized expression.

<a id="test"></a>
## An offset from principal minors alone

Write
\[
     \det(zI-X)=\sum_{j=0}^n (-1)^j e_j z^{n-j},\qquad
     \gamma=\max_{|z|=R_0} U(z)-\log R_0,\qquad
     q_n=n^{-1}\log\max_{0\le j\le n}(|e_j| R_0^{-j})-\gamma .
\]
Thus \(e_j\) is the sum of all order \(j\) principal minors, with \(e_0=1\).
Then \(q_n-c_n\to0\) almost surely and in all positive finite moments.
In (1) we can subtract \(q_n\) instead, with the same modes of convergence.
Convergence of the **unadjusted** potentials to \(U\) in even one such disk norm, almost surely, in probability or in a specified positive finite moment, is equivalent to \(q_n\to0\) in the corresponding mode, equivalently \(c_n\to0\).
This also characterizes all the indicated disk norms in that mode.

For a pathwise version involving only small principal minors define, for \(0<\rho<1/2\),
\[
                   q_n(\rho)=n^{-1}\log\max_{0\le j\le\rho n}|e_j| .
\]
On the same event
\[
          \lim_{\rho\downarrow0}\limsup_n |q_n(\rho)-c_n|=0.             \tag{2}
\]
Thus almost-sure convergence without adjustment holds exactly when the iterated upper limit of \(q_n(\rho)\) vanishes almost surely.
The [rare-edge example](Yin_C_F0447_v1.md#statement) rules out replacing the offset universally by \(d_n\) almost surely for any coefficients off a common real line through zero.

This resolves the qualitative sufficiency and arbitrary-coupling questions of [F0012, Axis A](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) for scalar affine forms as regards weak convergence.
With bounded average raw diagonal second moments it also gives the hypotheses of the [power and logarithmic test bounds](Yin_C_F0393_v1.md#statement) of degree one.

<a id="proof"></a>
## The loss is nearly constant in area

We work on a fixed disk \(D_R\) of positive integer radius centered at zero.
Use the [common Schur complement](Yin_C_F0451_v1.md#statement), with sites \(T,O\), \(H=X_{T,T}-zI,\ P=X_{O,O}-zI,\ S=P-X_{O,T}H^{-1}X_{T,O}\), and write
\[
             b=\log n,\quad h=\lceil200 b\rceil,\quad
             \ell_j=\log^-s_j(S),\qquad L_h=\sum_{j=1}^h\ell_j ,
\]
using increasing singular values.
We have almost surely \(|T|=o(n)\), \(\|P\|\le n^3\) on the disk eventually by the [site and norm estimates](Yin_C_F0450_v1.md#statement), and
\[
 \begin{split}
       U_n-a_n+L_h/n &\longrightarrow U\quad\text{in } L^1(D_R),
                            \qquad 0\le a_n\le d_n+o(1),\\
               \int_{D_R}\sum_j\ell_j\,d^2z &=o(nb).                  \tag{3}
 \end{split}
\]
Here \(a_n\) is the bordered coefficient scalar.
In particular \(\ell_{h+1}/n\to0\) in \(L^1(D_R)\) by monotonicity.

Fix sufficiently small \(\eta>0\), \(a>0\) and \(0<r<R\).
Use the [common covering](Yin_C_F0451_v1.md#disks), the [recovery at the second loss and beyond](Yin_C_F0452_v1.md#statement) and the [isolated first loss](Yin_C_F0454_v1.md#statement) with threshold \(a\), tolerance \(a\), and annulus \(r\le |z|\le R\).
For this proof use one selection of all the lattice values.
Within this annulus, apart from area \(o(1)\), all the needed conclusions hold at a point using one disk containing it.
Indeed the omitted disks have total area \(o(1)\) and the original disk areas have bounded sum, with uniform relative exceptional area \(o(1)\).
Intersect these events for countable choices of the three parameters decreasing to zero and for the integer radii.

Take the sum \(V\) of the two ordinary spaces for \(S\), and \(W\) the sum of the conjugates of the two for \(S^{\mathsf T}\), including also \(\operatorname{ran}X_{O,T}\) in \(W\).
Use zero spaces if there are no disks of the isolated kind.
Enlarge \(V\) if needed to dimension at least \(h\).
These spaces are independent of \(z\), of dimensions at most \(50\eta n+o(n)<|O|\).
Apply the [two projected measurements](Yin_C_F0448_v1.md#statement) on the full disk with those spaces.
For the first test consider the following cases at one of the retained points.

* If \(t=v_1-v_0\ge2(v_2-v_1)^++an\), the isolated first loss gives the two distances at most \(e^{-\ell_1/2+an}\), using complex conjugation of the transpose vector for the adjoint.
* Otherwise \(\ell_1\le 2\ell_2+an+6n/b^{40}\).
  Both vectors are controlled to accuracy \(e^{-\ell_2+C_\eta(n/b^2+\ell_2/b)}\) by the second loss estimate.

In both cases the first test holds with \(u=an+C_\eta(n/b^2+\ell_2/b)\), increasing the constant if necessary.
If the residual test is needed then \(\ell_1>0\), so it holds on the chosen singular vectors.
The other tests use the first \(j\) right singular spaces of \(S\) and
\[
                    u_j=C_\eta(n/b^2+\ell_j/b),\qquad 2\le j\le h .
\]
Again, for \(\ell_j>0\) the residual norm on that space is at most \(e^{-\ell_j}\).
All terms of \(2u+\sum_{j=2}^h u_j\) besides \(2an\) have total integral \(o(n)\) by (3) at fixed parameters.

Write \(F\) for the resulting projected loss and \(A_n\) for its comparison constant.
With normalized area \(m_R\), the upper and lower tests therefore give
\[
 \begin{split}
       \int_{D_R}|F-A_n|\,dm_R &\le C_R\eta n+o(n),\\
       \int_{D_R}\min(1, |L_h-F|/n)\,dm_R
                         &\le r^2/R^2+2a+o(1) .
 \end{split}
\]
Indeed the upper bound uses \(\ell_{h+1}\) and \(O(h\log n)\) throughout the disk, and we allow cost one where the lower tests were not used.
The first constant is independent of the three small parameters.
It follows by the triangle inequality and then sending them to zero that
\[
                \inf_{A\in\mathbb R}
                \int_{D_R}\min(1, |L_h/n-A|)\,dm_R\longrightarrow0 .
\]
For each sample in the event take a constant within \(1/n\) of this infimum in cost and replace it by its positive part \(A_n'\), which cannot increase the cost.
Thus \(L_h/n-A_n'\to0\) in area on the disk.
No integrability of the comparison constants is needed.

<a id="brown"></a>
## Removing a scalar before taking the Laplacian

For a probability \(\nu\) use \(\ell(\nu)=\int\log^+|y|\,d\nu(y)\) and
\[
          V_\nu(z)=\int(\log|z-y|-\log^+|y|)\,d\nu(y).
\]
By the [centered kernel bound](Yin_C_F0393_v1.md#kernel) the norms of \(V_\nu\) in any finite \(L^p(D_R)\) are bounded uniformly over probabilities.
Here \(U_n=V_{\mu_n}+\ell(\mu_n)\), and likewise \(U=V_\mu+\ell(\mu)\) by the Brown potential identity.
Equation (3) and convergence in area imply
\[
          V_{\mu_n}-V_\mu-
             \big(a_n-A_n'-\ell(\mu_n)+\ell(\mu)\big)
                              \longrightarrow0\quad\text{in area}.
\]
The parenthesized constants are bounded along the path, since the difference of the two functions is bounded in \(L^1\).
The entire left side is then bounded in \(L^2\), hence tends to zero in \(L^1\).

Apply the [planar Laplacian and tightness argument](Yin_C_F0446_v1.md#limits) on the integer disks.
The constants vanish under the distributional Laplacian, so the empirical probabilities converge vaguely to the Brown probability, hence weakly, on this same event.
Bounded convergence gives the mean conclusion.
By the centered kernel bound and continuity, \(V_{\mu_n}\to V_\mu\) in every indicated disk norm almost surely and with every positive finite moment of the error tending to zero.
For the pathwise assertion integer exponents and radii suffice by restriction and Hölder.
Consequently the constants in parentheses tend to zero on each such disk.
Since
\[
              \ell(\mu_n)-c_n
                  =\int\min(\log^+|y|,\log R_0)\,d\mu_n(y)
                                         \longrightarrow \ell(\mu)
\]
almost surely and in every positive finite moment by bounded continuity and the support of \(\mu\), we obtain
\[
                      c_n=a_n-A_n'+o(1)\le d_n+o(1).
\]
The same bounded continuous term and the centered kernel limits prove the full potential assertion.
Subtracting a constant on a disk changes the potential by a function whose norm equals the absolute constant times the \(p\)-th root of the area.
Thus the stated equivalences with \(c_n\) follow by both triangle inequalities, using \((x+y)^s\le\max(1,2^{s-1})(x^s+y^s)\) for \(x,y\ge0,\ s>0\).

<a id="coefficients"></a>
## Two coefficient comparisons

First let \(M_n=\max_{|z|=R_0}U_n(z)\) and \(M_*=\max_{|z|=R_0}U(z)\).
Cauchy's coefficient bound and the triangle inequality give
\[
          0\le M_n-\log R_0-q_n-\gamma
                                          \le n^{-1}\log(n+1).
\]
We claim that \(M_n-c_n\to M_*\) almost surely.
Indeed for \(z\) on the circle the function
\[
                      \log|z-y|-\log^+(|y|/R_0)
\]
is uniformly bounded above, jointly upper semicontinuous, and extends at \(y=\infty\) with limit \(\log R_0\).
Take a subsequence of maximizing points converging on the circle.
The weak upper bound on the product of their point masses with \(\mu_n\) gives the required upper limit, truncating the logarithm from below first.
For the lower limit \(U_n\le M_n\) in the enclosed disk by the polynomial maximum principle.
The already proved local \(L^1\) convergence of \(U_n-c_n\), and continuity of \(U\) near the circle outside the free support, give \(\liminf(M_n-c_n)\ge M_*\).
The circle average of \(U_n\) is \(\log R_0+c_n\) by the elementary circular mean of each log factor, and the same integrand bound gives \(M_n\le c_n+\log(2R_0)\).
Thus the difference is deterministically bounded and convergence also holds in all positive finite moments.
This proves the assertions about \(q_n\).

For (2) the elementary symmetric functions of the eigenvalues satisfy
\[
          |e_j|\le\binom n j R_0^j e^{n c_n}.
\]
In particular \(q_n(\rho)\le c_n+\rho\log R_0+\rho\log(e/\rho)\).
For the lower bound fix \(R_1>R_0\) so large that \(\log 2+\rho\log(R_0/R_1)<-1\).
The terms of the characteristic polynomial divided by \(z^n\) with \(j>\rho n\) have total modulus at most \(e^{n(c_n-1)}\) on \(|z|=R_1\).
The supremum of the whole quotient is at least
\[
          \exp\left(n\int\log^+(|y|/R_1)\,d\mu_n(y)\right)
                                                   = e^{n(c_n+o(1))}.
\]
Use the circle average again, and weak convergence on the bounded continuous difference of the two positive logarithms, zero on the free support.
The remaining terms have total modulus at most \((n+1)e^{n q_n(\rho)}\), so \(q_n(\rho)\ge c_n-o(1)\) for this fixed \(\rho\).
All comparisons are deterministic on the weak convergence event.
This proves (2).

## Current assessment

[Selected decision](#decision-linear-reviewed)

## Assessment history

### Decision linear-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T21:37 |
| status | open |
| reason | The true low singular spaces give the projected loss estimates. After removing one scalar this suffices for a pathwise Laplacian argument. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Qualitative convergence](#statement) | Full sequence in every coupling, all finite disk norms after centering and a diagonal upper bound. |
| argument | [Constant in area](#proof) | Assembly of the projected tests and removal of an arbitrarily small disk. |
| support | [Two offset criteria](#test) | Weighted principal minors or initial fractions of all the orders. |
| support | [Brown limit](#brown) | Laplacian transfer, centering and convergence in moments. |
| support | [Coefficient proof](#coefficients) | Uniform circular maximum comparison and the two-limit test. |
| dependency | [Independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Independent Hermitian arrays and the two qualitative hypotheses. |
| dependency | [Rare-edge example](Yin_C_F0447_v1.md#statement) | Failure of a universal almost-sure diagonal offset for noncollinear coefficients. |
| dependency | [F0012, Axis A](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Affine subproblem, arbitrary coupling and distinction of modes. |
| dependency | [Power and logarithmic test bounds](Yin_C_F0393_v1.md#statement) | Implication for polynomial tests with bounded average diagonal second moments. |
| dependency | [Common Schur complement](Yin_C_F0451_v1.md#statement) | Schur decomposition of the potential and integral bound on the total loss. |
| dependency | [Site and norm estimates](Yin_C_F0450_v1.md#statement) | Eliminated sites and eventual polynomial norm off them. |
| dependency | [Common covering](Yin_C_F0451_v1.md#disks) | Simultaneous approximation and area cover. |
| dependency | [Recovery at the second loss and beyond](Yin_C_F0452_v1.md#statement) | Recovery of both flags with precision from the second loss. |
| dependency | [Isolated first loss](Yin_C_F0454_v1.md#statement) | Common first vectors on the disks satisfying the separation test. |
| dependency | [Two projected measurements](Yin_C_F0448_v1.md#statement) | Upper, lower and area variation bounds for the two compressed measurements. |
| dependency | [Centered kernel bound](Yin_C_F0393_v1.md#kernel) | Uniform integrability on disks and continuity of centered potentials. |
| dependency | [Planar Laplacian and tightness argument](Yin_C_F0446_v1.md#limits) | Distributional formula, tightness and weak convergence. |

### Decision linear-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T21:41 |
| status | proved |
| reason | The projected losses become constants in area. This proves full-sequence weak convergence in every coupling, with two ways of testing the potential offset. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Qualitative convergence](#statement) | Full sequence in every coupling, all finite disk norms after centering and a diagonal upper bound. |
| argument | [Constant in area](#proof) | Assembly of the projected tests and removal of an arbitrarily small disk. |
| support | [Two offset criteria](#test) | Weighted principal minors or initial fractions of all the orders. |
| support | [Brown limit](#brown) | Laplacian transfer, centering and convergence in moments. |
| support | [Coefficient proof](#coefficients) | Uniform circular maximum comparison and the two-limit test. |
| dependency | [Independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Independent Hermitian arrays and the two qualitative hypotheses. |
| dependency | [Rare-edge example](Yin_C_F0447_v1.md#statement) | Failure of a universal almost-sure diagonal offset for noncollinear coefficients. |
| dependency | [F0012, Axis A](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Affine subproblem, arbitrary coupling and distinction of modes. |
| dependency | [Power and logarithmic test bounds](Yin_C_F0393_v1.md#statement) | Implication for polynomial tests with bounded average diagonal second moments. |
| dependency | [Common Schur complement](Yin_C_F0451_v1.md#statement) | Schur decomposition of the potential and integral bound on the total loss. |
| dependency | [Site and norm estimates](Yin_C_F0450_v1.md#statement) | Eliminated sites and eventual polynomial norm off them. |
| dependency | [Common covering](Yin_C_F0451_v1.md#disks) | Simultaneous approximation and area cover. |
| dependency | [Recovery at the second loss and beyond](Yin_C_F0452_v1.md#statement) | Recovery of both flags with precision from the second loss. |
| dependency | [Isolated first loss](Yin_C_F0454_v1.md#statement) | Common first vectors on the disks satisfying the separation test. |
| dependency | [Two projected measurements](Yin_C_F0448_v1.md#statement) | Upper, lower and area variation bounds for the two compressed measurements. |
| dependency | [Centered kernel bound](Yin_C_F0393_v1.md#kernel) | Uniform integrability on disks and continuity of centered potentials. |
| dependency | [Planar Laplacian and tightness argument](Yin_C_F0446_v1.md#limits) | Distributional formula, tightness and weak convergence. |
| review | [Independent review](../audits/reviews/Yin_R_F0459_v1.md#finding) | Both singular-space inputs as used, disk limits, centering, weak and mean convergence and both coefficient criteria. The first-space proof has its own completed audit. |
