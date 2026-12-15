---
author: Yin
---

# Diagonal outliers and the limits of row tests on a disk

<a id="elimination"></a>
## What can survive elimination

Yin's lead agent and the strategy agents considered two issues left by the [earlier comparison](Yin_L_F0080_v2.md#division) for [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).
The [general probability theorem](../claims/Yin_C_F0406_v4.md#statement) now treats all directions of the off-diagonal entries when the normalized diagonal logarithms have vanishing averages in probability.
It uses the [small doubled compression](../claims/Yin_C_F0413_v1.md#double) to resolve the previously proposed [transpose test](Yin_L_F0080_v2.md#doubling).
That test uses logarithmic control of physical compressions.

For weaker diagonal assumptions the strategy agent proposed using a small set of rows to choose the exceptional sites \(T\), leaving enough independent edges after principal elimination.
The [two-scale proof](../claims/Yin_C_F0416_v1.md#choice) charges the dependence on the fraction of reserved rows only to the small indices.
Its [iteration](../claims/Yin_C_F0416_v1.md#visibility) controls all but a fixed number of singular logs in probability even if the eliminated inverse has no bound.
For a scalar affine form the [remaining direction](../claims/Yin_C_F0403_v2.md#gaps) can be tested in the original matrix with unrestricted coordinates on \(T\).
The determinant of the eliminated block times the product of the large singular values of the correction is described by [bordered minors](../claims/Yin_C_F0403_v2.md#minors).
The scalar left by those polynomials measures a loss of control at infinity, which disappears from tests of the distributional Laplacian.

Two limitations of this approach matter for subsequent steps.
The first concerns replacing the scalar by the diagonal log sum.
The second concerns the sign of a transpose symmetry in several channels.

<a id="shift"></a>
## Frobenius norm alone does not give a diagonal formula

Take \(k=\lfloor n/\log n\rfloor\) and use \(\sqrt n\) times the \(k\)-th roots of unity on the first \(k\) diagonal positions, with zero elsewhere.
Their positive logarithms sum to \((1/2+o(1))n\).
On this block the diagonal is unitarily equivalent via Fourier coordinates to \(\sqrt n\) times the cyclic shift.
Deleting its closing edge is a rank-one perturbation of squared Hilbert--Schmidt norm \(n\), and the resulting matrix has only zero eigenvalues.
In diagonal coordinates the diagonal of the perturbation has each modulus \(\sqrt n/k\), since each Fourier column has entries of modulus \(1/\sqrt k\).
It may be absorbed into the original diagonal with change \(o(n)\) in the total positive logs.
The new off-diagonal squared sum is at most \(n\).
Thus even an \(o(n)\)-site matrix can lose order \(n\) in comparing the positive diagonal and eigenvalue logs under these bounds.
This deterministic example from the strategy work lacks independent centered entries.
It does not decide the comparison in the Wigner model.

<a id="skew"></a>
## An invisible spike in a Wigner product

Here is the effect of the rank-one example proposed by the strategy agent, in an actual two-channel model.
Take independent \(W_1,W_2\) with entries \(i\epsilon_{ab}/\sqrt n\) in the strict upper triangle for independent fair signs, Hermitian reflection and zero diagonals.
For \(z\ne0\) put
\[
         A=\begin{pmatrix}W_1&I\\ -I&-W_2/z\end{pmatrix},\qquad
                 A_t=A+t u u^{\mathsf T},\qquad u=\binom{e_1}{0}.
\]
Then \(\det A_t=\det(I-(W_1+t e_1e_1^{\mathsf T})W_2/z)\), by swapping the block rows and eliminating.
Since \(A\) is skew and \(u^{\mathsf T}A^{-1}u=0\), the determinant is independent of \(t\) wherever \(A\) is invertible and hence identically as a Laurent polynomial.
The input with \(t=e^{n^2}\) on this one diagonal satisfies (D-trunc).
All eigenvalues of the polynomial output are unchanged, with multiplicities.

Nevertheless a least singular value test on the ordinary Schur complement fails.
With probability tending to one \(\|W_1\|,\|W_2\|\le C\) for some fixed \(C\).
Indeed the Hermitian quadratic form at a fixed unit vector is a sum of independent signs times real coefficients with sum of squares at most \(2/n\).
The bound \(\cosh x\le e^{x^2/2}\) and a \(1/4\)-net of at most \(9^{2n}\) unit vectors give the assertion, since the norm is at most twice the maximum on the net.
Work on this event on a fixed annulus \(R<|z|<2R\) for sufficiently large \(R\).
All principal restrictions keeping both channels at each retained site are invertible with uniformly bounded inverse before adding the spike, by eliminating and using \(\|W_1W_2\|\le C^2\), also for restricted factors.
Their determinants stay unchanged after the spike.
Write
\[
              A^{-1}u=\binom{-W_2 v/z}{v},\qquad
                       v=(I-W_1W_2/z)^{-1}e_1 .
\]
For every \(T\ni1\) of size at most \(n/2\), \(O=T^c\), we have \(\|(W_2e_1)_O\|\ge1/\sqrt2\) and \(\|W_2(v-e_1)\|\le C^3/(R-C^2)\).
Hence \(\|(A^{-1}u)_O\|\ge c_R>0\).
The inverse of the Schur complement after eliminating \(T\) is
\[
     (A_t^{-1})_{O,O}
          =(A^{-1})_{O,O}
            +t(A^{-1}u)_O (A^{-1}u)_O^{\mathsf T}.
\]
Its norm is at least \(t c_R^2-O_R(1)\).
This holds even for an adaptive exceptional set of \(o(n)\) sites containing the spike.
The positive singular contribution of the correction can therefore cancel an arbitrarily large negative log in the last direction.
A criterion based on bounding that direction before cancellation would be too strong.

<a id="disk"></a>
## A disk of small determinants can survive every sign change in a row

The strategy agent examining area and conditional counting found a deterministic obstruction to the [proposed adjugate test](Yin_L_F0080_v2.md#area).
Put \(N=2m+1,\ a=N/2,\ E_m(t)=\sum_{k=0}^m t^k/k!\).
Take one square root \(\lambda_j\) of each zero of \(E_m(a u)\) in \(u\), and set
\[
      Y=\bigoplus_{j=1}^m
                 \begin{pmatrix}0&i\lambda_j\\-i\lambda_j&0\end{pmatrix},
       \qquad X=\begin{pmatrix}0&b^{\mathsf T}\\b&Y\end{pmatrix},
                 \qquad b_l=\pm N^{-1/2}.
\]
The roots are simple since \(E'_m=E_{m-1}\) has no common zero with \(E_m\).
Their moduli in the \(t\) variable lie between \(c m\) and \(2m\) for small absolute \(c>0\).
For the upper bound the leading term dominates the sum of the rest beyond \(2m\).
For the lower bound at \(|t|\le cm\), the Taylor tail is at most \(e^{cm}(cm)^{m+1}/(m+1)!\), smaller than \(e^{-cm}\) for small \(c\).
Consequently \(Y\) is normal with spectrum separated from a fixed disk at zero and with uniformly bounded norm.
All the matrices \(X\) have uniformly bounded norm.

Where \(H=(Y-zI)^{-1}\) exists,
\[
 \begin{split}
         \det(Y-zI)&=m!a^{-m}E_m(az^2),\\
         b^{\mathsf T}H b
              &=\frac{2z}{N}\sum_j(\lambda_j^2-z^2)^{-1}
                 =-z\,E_{m-1}(az^2)/E_m(az^2),\\
         \det(X-zI)&=-z^N .
 \end{split}
\]
The skew term on each two-dimensional block disappears and each of the two squares is \(1/N\).
The determinant identity holds everywhere.
On the small disk \(s_2(X-zI)\) is bounded below by the least singular value of \(Y-zI\) by restriction, in increasing order.
At every eigenvalue \(\lambda\) of \(Y\), normality and simplicity give
\[
 \|\operatorname{adj}(Y-\lambda I)\|
       =\left|\left.\frac{d}{dz}\det(Y-zI)\right|_{z=\lambda}\right|
       =N|\lambda|^N=N|\det(X-\lambda I)|.
\]
There is no exponential gain from these adjugates.

Even a dimension test on the derivative of the quadratic form does not resolve this example.
On a fixed compact annulus of positive area sufficiently close to zero,
\[
                 H b=(I+Y/z)(H+H^{\mathsf T})b/2 .
\]
If the derivative \((H+H^{\mathsf T})b\) could be approximated in area \(L^2\) with exponentially small error by vectors in a fixed physical subspace of dimension \(h=o(N)\), the vectors \((1,-Hb)\) would admit the same accuracy in dimension at most \(2h+1\).
Their residual under \(X-zI\) is exponentially small by the determinant formula and the uniform inverse bound for \(Y-zI\), taking the outer radius sufficiently small.
Outside a set of vanishing area the approximants would therefore have norm bounded below and exponentially small residual for the compression onto that space.
The remaining singular values of the compression are bounded.
Its characteristic polynomial would have log modulus at most \(-c'N\) on a set of area bounded below for some fixed \(c'>0\).
But the negative log of a monic polynomial of degree \(2h+1\) or less has integral \(O(h+1)\) there by factoring and integrating each negative log.
This contradiction shows why the individual derivatives can carry many independent directions although all actual sign changes cancel.
The matrix \(Y\) here is constructed, with no Wigner hypothesis.

<a id="fibers"></a>
## A conditional counting device and its missing step

For a good oriented edge with normalized law \(\mu\), take independent copies \(W,W'\).
By the [cutoff second moment](../claims/Yin_C_F0405_v1.md#signs), \(n\mathbb P\{|W-W'|\ge1/n\}\to\infty\) uniformly at the good positions.
Indeed the truncated second moment on \(1/n\le|W-W'|\le2\eta_n\) is \((2+o(1))/n\) with \(\eta_n\to0\).
For \(\mu^1\) the law of \(W'\) conditional on \(|W-W'|\ge1/n\), every disk of radius \(1/(3n)\) has mass at most \(1/2\) by exchangeability and separation.
One may thus write
\[
         \mu=(1-p)\mu^0+p\mu^1,\qquad p=\lambda_n/n,\qquad
                          \lambda_n\to\infty
\]
for a common sufficiently slow sequence, since the conditional subprobability before normalizing is dominated by \(\mu\).
Sample independent candidates from the two laws at each site, and an independent marking bit of parameter \(p\).
Keep the bit hidden only when the candidates are separated by at least \(1/(3n)\), which has probability at least \(1/2\).
After sampling the candidates the retained bits are still independent with the same parameter.
Ordering the marked positions uniformly, conditioning on their number and fixing all labels except a prescribed batch gives a uniform injection on the available positions.

The following argument from the same agent quantifies the choices in a successful fiber of such injections.
Use a fixed \(k\) and a subset \(\mathcal F\subset[n]^k\) of injections of size at least \(n^{k-D}\).
Fix \(D'>D\) and \(0<\tau<1\).
Starting with the remaining family of size at least \(n^{k-D'}\), take its uniform law.
Whenever any prescribed values of \(l\) still free coordinates have probability greater than \(n^{-\tau l}\), fix them.
Each step increases the density relative to all words on the free coordinates by a factor greater than \(n^{(1-\tau)l}\).
Thus at most \(D'/(1-\tau)\) positions are fixed.
The resulting cell has every atom on \(l\) free coordinates bounded by \(n^{-\tau l}\) for every \(l>0\).
Remove this cell and repeat until the remaining size falls below \(n^{k-D'}\).

Take a random pool including each site independently with probability \(p_0=n^{\delta-1}\), \(1-\tau<\delta<1\).
In any cell with \(f\) free coordinates, the fraction of tuples with all free values in the pool has mean \(p_0^f\).
Its second moment divided by the squared mean is at most
\[
                  1+C_k\sum_{l=1}^k (n^{-\tau}/p_0)^l .
\]
Indeed for two independent tuples, at least \(l\) shared free values require one of \(O_k(1)\) assignments of \(l\) distinct coordinates in the second tuple after fixing the first.
The intersection probability in the pool is \(p_0^{2f-l}\) for exactly \(l\) shared free values.
The second moment ratio tends to one, and \(O(\log n)\) independent pools suffice for any polynomial number of cells with any fixed polynomial failure bound.
The union has size \(O(n^\delta\log n)\) with the same probability by a binomial bound.
One may choose \(\delta<1/2\).

This permits moving a fixed number of row marks, apart from a bounded set, into a common small pool.
For linear tests with common column vectors a projection perpendicular to the pool columns would remove the moved contributions at a small dimension cost.
For a reflected quadratic row, the mixed terms with the original marks still depend on the moved marks.
Also the low singular spaces of principal restrictions depend on the deleted site.
A valid application would need simultaneous control of these terms or a common family of linear tests.
The counting argument alone and the deterministic disk example supply neither a summability estimate nor a counterexample for the Wigner arrays.
