---
author: Yin
---

# Brown measure for free products along a stationary orbit

For an operator field translated by an invertible probability preserving transformation, attach a free Haar unitary to the translation.
The radial Brown law is given by scalar conditional geometric means, one for each quantile of the free multiplicative limit.
This also computes the full law of a sum of free generators with coefficients on a common level of an abelian-by-cyclic group.
Even for integral coefficients in a fixed torsion-free group the square root of the covariance spectral radius can exceed the Brown radius by an arbitrarily large factor.

I obtained the formula on 25 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It combines [the singular roots of C1505](Yin_C_A1505_v1.md#statement) with [the finite product estimates of C1821](Yin_C_A1821_v1.md#statement).
For a scalar weight compare the stationary determinant in [C1789](Yin_C_A1789_v1.md#statement).
The example tests the role of selfadjoint covariance in [C1819](Yin_C_A1819_v1.md#statement).

## Statement

Let \(T\) be an invertible measure-preserving transformation on a probability space \((\Omega,\nu)\), with invariant sigma field \(\mathcal I\) modulo null sets.
Use the crossed product \(L^\infty(\Omega)\rtimes\mathbb Z\) with \(U g U^*=g\circ T\) and trace extracting the zero coefficient and integrating it, even for periodic actions.
In a separate tracial von Neumann algebra let \(v\) be a Haar unitary free from a unital von Neumann subalgebra \(N\).
All traces are faithful normal states, and products use the product state.
Let \(A:\Omega\to N\) be an essentially bounded field, measurable as an almost everywhere norm limit of simple fields.
Regard \(A\) in the spatial tensor product and put
\[
 D=A(U\otimes v),\qquad f(x,p)=\log q_{A(x)}(p),\qquad
 \bar f=\mathbb E(f\mid\mathcal I\otimes\mathcal B(0,1)).
\]
Here \(p\) is uniform on \((0,1)\) independently of \(x\), \(q\) is defined in [C1821](Yin_C_A1821_v1.md#statement), and expectations without a subscript use both variables.
Allow \(\log0=-\infty\), taking conditional expectations by decreasing truncation from below.
Set \(S_n f(x,p)=\sum_{j=0}^{n-1}f(T^j x,p)\).

The Brown probability of \(D\) is rotation invariant with radius distributed as \(\exp\bar f\).
For \(z\ne0\) the operator \(D-zI\) is injective and
\[
 \tau\log|D-zI|=\mathbb E\max(\log|z|,\bar f).
                                                                    \tag{1}
\]
At \(z=0\) the same equality holds as an extended integral.
For every \(n\ge1,\ c\in\mathbb R\),
\[
  0\le \frac1n\tau(\log|D^n|-nc)_+
          -\mathbb E(S_n f/n-c)_+\le \frac{\log2}{2n}.                \tag{2}
\]

Suppose \(T\) is ergodic and put \(w(x)=\|A(x)\|_2\).
The Brown radius, meaning the essential supremum of the radius, is either zero or
\[
                       R=\exp\int_\Omega\log w\,d\nu .
\]
It is positive exactly when \(\int_\Omega f(x,p_0)\,d\nu(x)>-\infty\) for some \(p_0\in(0,1)\).
If \(\|A(x)\|\le K w(x)\) almost everywhere for some finite \(K\), it equals \(R\), including when \(R=0\).

All conclusions hold also for
\[
             D=\sum_{i=1}^d g_i U\otimes v_i,\qquad
             A(x)=\sum_{i=1}^d g_i(x)v_i,                             \tag{3}
\]
where \(g_i\) are bounded scalar functions and the \(v_i\) are free, each a Haar unitary or a standard circular element of second moment one in absolute value.
Here \(w^2=\sum_i|g_i|^2\), and the norm condition always holds.
For all circular letters and ergodic \(T\) the Brown law is uniform on the disk of radius \(R\), interpreted as a point mass when \(R=0\).

## Argument

### Products and their singular roots

The field \(f\) is measurable by testing the defining resolvent at positive rationals, and is bounded above by \(\log\max(1,\|A\|_\infty)\) by C1821.
Up to a right unitary, \(D^n\) has field
\[
          Z_n(x)=\prod_{j=0}^{n-1}v^j A(T^j x)v^{-j}
\]
in increasing order.
The product trace integrates its singular law.
Indeed moments of the squared modulus integrate by simple approximation with a common bound for fixed \(n\), and bounded continuous tests follow by polynomial approximation on a compact interval.
The conjugate algebras \(v^jNv^{-j}\) are free.
In an alternating centered word the intervening powers of \(v\) are nonzero and centered.
The outside powers can be omitted when zero, and otherwise supply further centered letters, so the trace vanishes by freeness.
Thus C1821 gives (2) by integration and shows that the decreasing singular logarithms of \(Z_n(x)\), divided by \(n\), differ from \(S_n f(x,\cdot)/n\) in mean absolute value by at most \(1/n\) with common infinities paired.
Exponentiation on this common bounded-above range is Lipschitz, with the value zero at \(-\infty\).

We claim
\[
                        \exp(S_n f/n)\longrightarrow\exp\bar f
                               \quad\text{in }L^1.
\]
For \(f_m=\max(f,-m)\) the averages converge in \(L^2\) to \(\bar f_m\).
Indeed the unitary of composition with \(T\times{\rm id}\) fixes exactly the functions measurable with respect to the indicated conditioning field, by expanding in a countable orthonormal basis of the second factor.
The orthogonal complement is the closed span of differences between vectors and their translates, whose averages tend to zero by telescoping and contractivity.
Thus the exponentials converge in \(L^1\) for each truncation.
Since \(f\le f_m\), the limsup of the mean positive excess in the claim is at most \(\mathbb E(\exp\bar f_m-\exp\bar f)\), which decreases to zero.
Also \(\mathbb E\exp(S_n f/n)\ge\mathbb E\exp\bar f\) by conditional Jensen for each truncation and passage to the limit.
This proves the claim without any lower moment condition.
The weak limit of the singular laws of \(|D^n|^{1/n}\) now has the asserted distribution, by testing bounded Lipschitz functions.
It is the radial Brown law by [C1505](Yin_C_A1505_v1.md#statement).
Changing the phase of \(U\) preserves the trace and the law, hence also the Brown law.
This proves rotation invariance.
The [Brown formula and circular mean](../audits/literature/HS07/Yin_U002.md#hs07-u002) give (1), including the extended identity at zero.
Finiteness at every nonzero \(z\) gives injectivity.

### The upper edge

In the ergodic case \(\bar f\) is represented by \(\int f(x,p)\,d\nu(x)\).
This decreases with \(p\), and \(q_{A(x)}(p)\uparrow w(x)\) as \(p\downarrow0\).
If the displayed integral for \(p_0\) is finite, monotone convergence after subtracting \(f(x,p_0)\) gives the upper edge \(R\).
Otherwise all these integrals are \(-\infty\), proving the alternative.

If \(R=0\) use \(q_{A(x)}\le w(x)\).
If \(R>0\) and the norm condition holds, take \(K\ge1\).
For \(w>0\) the rank is at least \(K^{-2}\) since \(w^2\le r_A\|A\|^2\).
At \(0<p<K^{-2}\) the defining equation gives \(p\ge w^2/(\|A\|^2+x_A(p))\), where \(x_A\) is taken in the notation of C1821.
Thus
\[
           q_A(p)^2\ge w^2(1-K^2p)/(1-p),
\]
which suffices.
For an example with \(R>0\) and Brown radius zero take the shift on the two-sided product with independent coordinates distributed by \(\mathbb P(j)=2^{-j}\) for \(j\ge1\).
When the zeroth coordinate is \(j\), let \(A\) be the indicator of \([0,2^{-j}]\) in \(N=L^\infty[0,1]\) with Lebesgue trace, realizing this algebra on the circle generated by one free group generator and taking another generator for \(v\).
Then \(\log w\) is integrable but the rank falls below any given \(p>0\) on a set of positive probability.
Here and below the product shift is ergodic since correlations of bounded cylinder functions factor for sufficiently large separations and these functions are dense in \(L^2\).

### Free letters and a torsion-free example

In (3) one can append an extra free Haar unitary on the right of every \(v_i\) without changing their joint distribution.
This follows from [C1819](Yin_C_A1819_v1.md#adding-a-constant-term-to-the-comparison) by applying the left version to the adjoint list and taking adjoints.
This gives the first model with \(N\) generated by the original letters.
Their orthonormality gives \(w\), and Cauchy–Schwarz bounds the norm by \(w(\sum_i\|v_i\|^2)^{1/2}\).
For circulars \(A(x)\) has the law of \(w(x)v_1\) by the same normalized Haar sum construction and the circular pairings there.
The [single circular resolvent in C1814](Yin_C_A1814_v1.md#a-single-letter) gives \(p/(1-p)^2=w^2/x_A(p)\) when \(w>0\).
Thus \(q_A(p)=w\sqrt{1-p}\) in all cases and the disk formula follows.
Take \(d\ge1,\ m\ge1\) and
\[
  G=\left((\bigoplus_{\mathbb Z}\mathbb Z)\rtimes\mathbb Z\right)
          \times\mathbb F_d,\qquad
  a=(1+b)^m U,\qquad D=\sum_{i=1}^d a\otimes u_i\in\mathbb ZG ,
\]
where \(b\) is the lamp at zero, \(U\) acts by shifting the lamps and the \(u_i\) freely generate \(\mathbb F_d\).
The group is torsion-free by projection to the cyclic quotient of the first factor and torsion-freeness of the base and of the free group.
Under Fourier transformation the lamps are the independent circle coordinates on the product torus, since the finite character products form an orthonormal basis and the action permutes them.
This realizes (3), with the orientation of the shift chosen as above.
The integral of \(\log|1+b|\) is zero by the circle mean, so the Brown radius is \(\sqrt d\).
In fact the whole law is the Brown law of \(\sum_i u_i\), applying the formula also on a one-point base and observing there that the scalar shift unitary can be absorbed by phase invariance.
Here scaling by \((1+b)^m\) multiplies \(q\) pointwise by its modulus.

On the trace Hilbert space of the first group algebra the covariance is \(\eta(X)=d aXa^*\).
Its norm is at most \(d4^m\).
On the abelian subspace of the lamps the \(n\)-th power acts by a shift and multiplication by
\(d^n\prod_{j=0}^{n-1}|1+b_j|^{2m}\) with distinct consecutive coordinates \(b_j\).
This multiplier has essential supremum \((d4^m)^n\) by independence and full support.
Consequently the covariance spectral radius is \(d4^m\), giving the unbounded ratio \(2^m\).

## Current assessment

[Selected decision](#decision-reviewed-free-orbit)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-25T01:21 |
| status | open |
| reason | The extended means, covariance example and free letter applications await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Full radial law, finite product errors, upper edge, common translation for free pencils and the torsion-free covariance example. |
| argument | [Argument](#argument) | Conjugate free algebras, decreasing truncation in the mean ergodic theorem and the radial limit of singular roots. |
| dependency | [C1821](Yin_C_A1821_v1.md#decision-initial) | Quantiles and finite product estimates (2) and (3). |
| dependency | [C1505](Yin_C_A1505_v1.md#decision-reviewed-inverse-gram) | Weak limit for the singular roots of powers. |
| dependency | [HS07 U002](../audits/literature/HS07/Yin_U002.md#hs07-u002) | Brown formula and circular means. |
| dependency | [C1819](Yin_C_A1819_v1.md#decision-reviewed-outer-radius) | Joint invariance under multiplication by an extra Haar generator and circular pairings. |
| dependency | [C1814](Yin_C_A1814_v1.md#decision-reviewed-haar-circular) | Scalar circular resolvent. |

### Decision reviewed-free-orbit

| Field | Value |
| --- | --- |
| date | 2026-12-25T01:26 |
| status | proved |
| reason | I accept the proof. The paired logarithms control the roots even at a kernel, and averaging bounded truncations suffices for the radial law. In (2) the trace acts on the positive part. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Full radial law, finite product errors, upper edge, common translation for free pencils and the torsion-free covariance example. |
| argument | [Argument](#argument) | Conjugate free algebras, decreasing truncation in the mean ergodic theorem and the radial limit of singular roots. |
| dependency | [C1821](Yin_C_A1821_v1.md#decision-reviewed-log-quantiles) | Quantiles and finite product estimates (2) and (3). |
| dependency | [C1505](Yin_C_A1505_v1.md#decision-reviewed-inverse-gram) | Weak limit for the singular roots of powers. |
| dependency | [HS07 U002](../audits/literature/HS07/Yin_U002.md#hs07-u002) | Brown formula and circular means. |
| dependency | [C1819](Yin_C_A1819_v1.md#decision-reviewed-outer-radius) | Joint invariance under multiplication by an extra Haar generator and circular pairings. |
| dependency | [C1814](Yin_C_A1814_v1.md#decision-reviewed-haar-circular) | Scalar circular resolvent. |
| support | [Tao, Lecture 8, Theorem 2 (5)](../audits/literature/Tao08b/readme.md) | Hilbert space mean ergodic theorem, proved directly for the truncated averages. |
| review | [R1785](../audits/reviews/Yin_R_A1785_v1.md#finding) | Independent inspection of the full statement, both examples and the invoked inputs. |
