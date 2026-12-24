---
author: Yin
---

# Four copies and two columns separating a spectral gap from determinant divergence

Take four copies of the same matrix and add two fixed columns from a free factor.
One column has constant weight and the other can carry any positive operator in an independent factor.
If the resulting Gram matrix is injective, the initial nullity is at most one half.
At integer ranks it is zero, so the first column alone opens a gap.
When the nullity is strictly between one quarter and one half, the gap depends on the second weight and its entire small spectrum is visible.

I obtained the transfer on 24 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions) and [S3](../strategies/Yin_S_A0003.md#route).
It uses [C1693](Yin_C_A1693_v1.md#statement) and [C1699](Yin_C_A1699_v1.md#statement).

## Statement

### Two integral columns

Let \(G,H\) be discrete groups, \(m\ge1\) a power of two, \(N=4m\), \(A\in M_m(LG)\) and \(T\in M_l(LH)\) positive, \(l\ge1\).
We allow arbitrary \(A\) and require positivity only for \(T\).
Use the group traces summed on matrix diagonals, \(\nu\) for kernel dimension, \(r\) for rank and \(b_X(t)\) for singular mass on \((0,t]\).
Work on \((G*\mathbb F_2)\times H\).

There are explicit columns \(F_1,F_2\in M_{N,1}(\mathbb Z\mathbb F_2)\), depending only on \(m\), of zero augmentation.
Put
\[
 \begin{split}
      B&=A^{\oplus4},\qquad q=4\nu(A),\\
      G_p&=BB^*+\sum_{j=1}^p F_j F_j^*\qquad(p=1,2),\\
      K(A,T)&=G_1\otimes I_l+F_2 F_2^*\otimes T .
 \end{split}
\]
If \(A\) is integral of identity augmentation and \(T=Z Z^*\) for a rectangular integral matrix \(Z\), then \(K(A,T)\) is an integral Gram matrix of identity augmentation.

The following formulas hold, including for noninjective \(T\).
\[
 \begin{split}
    \nu(G_p)&=(q-p)_+,\qquad
          G_p\ \text{boundedly invertible}\ \Longleftrightarrow\ q<p,\\
    \nu(K(A,T))&=(q-1)_+\nu(T)+(q-2)_+ r(T).                          \tag{1}
 \end{split}
\]
In particular if \(K(A,T)\) is injective and \(\nu(A)\) is integral, \(G_1\) is boundedly invertible and \(K(A,T)\ge a_1 I\) for some \(a_1>0\) depending on \(A\) alone.

### Transferring a singular distribution

Suppose \(1<q<2\).
Use \(a>0\) with \(G_2\ge a I\) and let \(L=\|F_2\|^2\).
For injective \(T\), the matrix \(K=K(A,T)\) is injective and
\[
             (q-1)b_T(t/L)\le b_K(t)\le N b_T(t/a)
                                      \qquad(0<t<a).                   \tag{2}
\]
The lower bound holds for every \(t>0\).
Thus the negative logarithmic moment on the positive spectrum of every order \(p>0\) is finite on one matrix if and only if it is finite on the other.
For example \(T=(1-z)^j(1-z^{-1})^j\), with \(z\) generating an infinite cyclic group and \(j\ge1\), gives positive singular mass comparable to \(t^{1/(2j)}\) at zero.

More precisely, for injective \(T\) put \(P=\pi_{\ker G_1}\) and \(D=P F_2F_2^*P\) in the \(P\)-corner with inherited trace.
Then \(D\ge a P\).
If \(b_T(t)>0\) for all \(t>0\) and for some \(\alpha\ge0\)
\[
                 \lim_{t\downarrow0}\frac{b_T(tx)}{b_T(t)}
                                   =x^\alpha\qquad (x>0),
\]
then
\[
           \lim_{t\downarrow0}\frac{b_K(t)}{b_T(t)}
                                    =\mathrm t_P(D^{-\alpha}).            \tag{3}
\]
For arbitrary injective \(T\) let
\[
      J_X(u)=\int_{(0,\infty)}\min(u,\log^- v)^p\,d\mu_{|X|}(v)
                          \qquad(p>0).
\]
Whenever \(J_T(u)\to\infty\),
\[
                     \lim_{u\to\infty}\frac{J_K(u)}{J_T(u)}=q-1.         \tag{4}
\]

## Argument

### Fixed columns and their supports

Use the last two columns \(E_1,E_2\), in reverse order, of the free unitary of [C1693](Yin_C_A1693_v1.md#statement) of size \(N\).
For \(a_0,b_0\) the free generators put
\[
        f=4-a_0-a_0^{-1}-b_0-b_0^{-1},\qquad F_j=N E_j f.
\]
These columns are integral by the dyadic construction and have zero augmentation.
In the regular representation \(f\ge (4-2\sqrt3)I\), the tree bound of [Kesten, Theorem 3, p. 347, (4.5)–(4.6)](../literature/pdf/Kes59.pdf#page=12) after multiplying the walk by four.
We give the needed inequality directly.
Indeed orient the edges of the degree four tree away from the identity.
On a parent and child bound twice the absolute product of the vector values by \(1/\sqrt3\) times the squared parent value plus \(\sqrt3\) times the squared child value.
Every vertex has total coefficient \(2\sqrt3\) except the root whose coefficient is \(4/\sqrt3\).
Use finitely supported vectors and right cosets for the passage to the larger group.
Consequently \(F_j F_j^*\) is bounded above and below by positive multiples of \(E_j E_j^*\).
The integral Gram assertion follows from the row of blocks \(B\otimes I_l,F_1\otimes I_l,F_2\otimes Z\) and the two zero augmentations.

Put \(Q_p=\sum_{j=1}^p E_j E_j^*\).
Then \(G_p\) and \(BB^*+Q_p\) are comparable in positive order by fixed positive factors.
The strict gap assertion of [C1699](Yin_C_A1699_v1.md#statement), applied after rescaling \(B\) by any common upper norm bound at least one, gives exactly \(q<p\) since \(p<N\).
The kernel of \(BB^*+Q_p\) is the kernel within \(I-Q_p\) of the compression of \(BB^*\) to that projection.
The projection and \(BB^*\) are free for the normalized trace by C1693.
The [compression rank formula of C1694](Yin_C_A1694_v1.md#statement) with no eliminated block gives support trace
\(\min(N-p,N-q)\) in summed trace, also immediate if \(B=0\).
This gives the first line of (1).

### Integrating over the second weight

Write \(Q=F_2 F_2^*\).
The law of \(K\) integrates the laws of \(K_y=G_1+y Q\) against the spectral measure of \(T\).
Indeed the trace factors termwise on powers and both measures have common bounded spectral support for fixed data.
The equality for continuous functions by polynomial approximation gives equality of measures, with the distribution functions of the fibers measurable by pointwise approximation.
At \(y=0\) the nullity is \((q-1)_+\), and at every \(y>0\) the kernel is the common kernel of \(G_1,Q\).
This gives (1).
If \(K\) is injective, \(q\le2\) since \(r(T)+\nu(T)=l>0\).
At integer \(\nu(A)\) this forces \(q=0\), so use \(G_1\otimes I_l\) for the asserted lower bound.

Suppose \(1<q<2\) and \(T\) injective.
On the input \(P\) the form of \(K_y\) is at most \(y L\) for \(y>0\).
Moreover \(K_y\ge G_1\) and \(K_y\ge a\min(1,y) I\).
By intersection with the strict upper spectral subspaces these comparisons give
\[
            (q-1)b_T(t/L)\le b_K(t)
                      \le (q-1+b_{G_1}(t)) b_T(t/a)                     \tag{5}
\]
for \(0<t<a\), with no upper restriction for the first bound.
For the right side only \(y\le t/a\) contributes and the count per such fiber is at most the full count for \(G_1\).
This proves (2).
For the cyclic example use \(|1-e^{iv}|=2|\sin(v/2)|\) on the circle with Haar probability.

Integration of \(b_X(e^{-v})p v^{p-1}\) on \(0<v<u\) gives \(J_X(u)\).
Replacing the threshold by \(c e^{-v}\) with fixed \(c>0\) has the effect of replacing \(\log^- x\) by \((\log(c/x))_+\).
Even after truncation the difference of these last quantities is at most \(|\log c|\).
For every \(\epsilon>0\) there is a constant \(C_\epsilon\) such that
\((z+|\log c|)^p\le(1+\epsilon)z^p+C_\epsilon\) for \(z\ge0\), by the limit of their ratio at infinity.
This proves invariance of finiteness and ratio one for divergent integrals under the threshold shift, in both directions.
A fixed initial interval in \(v\) also contributes a bounded quantity.
Since \(b_{G_1}(t)\to0\) as \(t\downarrow0\), (5) now gives (4) and the finiteness equivalence.
For \(\alpha=0\) formula (3) follows from (5) as well.

### The leading constant

For \(0<y\le1\) set
\[
             R_y=(y^{-1}G_1+Q)^{-1}\le a^{-1} I .
\]
These inverses decrease as \(y\downarrow0\) and have a strong limit \(R\).
Indeed the quadratic forms decrease and boundedness turns convergence of forms of the positive differences into strong convergence by squaring those differences.
Since \(R_y G_1 R_y\le y R_y\), the limit is supported on \(P\).
The identity \(P Q R_y=P\) then gives \(DR=P\), so \(R\) is \(D^{-1}\) extended by zero.
Here \(D=P G_2 P\ge a P\).

Let \(\alpha>0\) and take \(x>0\).
For small \(t\), the full count through \(t\) for \(K_{tx}\) is \(\mathrm t\mathbf1_{[x,\infty)}(R_{tx})\).
It tends to \(\mathrm t_P\mathbf1_{[x,\infty)}(D^{-1})\) except at atoms of the latter law, by bounded strong convergence, polynomial approximation and continuous upper and lower approximations to the interval indicator.
As a function of \(x>0\) the count for \(K_{tx}\) is decreasing by positive order and bounded by \(N\).
For \(t<a\) it vanishes beyond \(1/a\).

On \((0,2/a]\) use the measures \(d\mu_T(tx)/b_T(t)\), meaning dilation of the spectral measure by \(y\mapsto y/t\) and division by \(b_T(t)\).
Their masses on \((0,x]\) tend to \(x^\alpha\).
Thus the integrals of these counts converge to
\[
          \int_0^{2/a}\mathrm t_P\mathbf1_{[x,\infty)}(D^{-1})
                         \,\alpha x^{\alpha-1}\,dx
                     =\mathrm t_P(D^{-\alpha}).
\]
Indeed partition at continuity points of the limiting count, using \(N\) and zero as bounds near zero.
The upper and lower sums differ in the limit by at most \(2N\) times the largest limiting interval mass, which can be made arbitrarily small.
The integral before passage to the limit is \(b_K(t)/b_T(t)\), proving (3).

## Current assessment

[Selected decision](#decision-reviewed-two-columns)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T19:55 |
| status | open |
| reason | The two-column transfer and its leading constants await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two integral columns, nullity and gap, two-sided comparison (2), leading constants (3) and (4). |
| argument | [Argument](#argument) | Free compression, exact kernels, spectral integration, limits of inverse operators and tail comparisons. |
| dependency | [C1693](Yin_C_A1693_v1.md#decision-reviewed-free-basis) | Fixed free unitary and integral multiple in dyadic sizes. |
| dependency | [C1699](Yin_C_A1699_v1.md#decision-reviewed-free-columns) | Strict criterion for surjectivity with the last one or two columns. |
| dependency | [C1694](Yin_C_A1694_v1.md#decision-reviewed-schur-interval) | Rank of a free compression with no eliminated block. |

### Decision reviewed-two-columns

| Field | Value |
| --- | --- |
| date | 2026-12-24T19:59 |
| status | proved |
| reason | I accept the transfer after R1719 verified both spectral limits and the kernel and gap assertions. The tree bound now cites Kesten alongside the direct estimate. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two integral columns, nullity and gap, two-sided comparison (2), leading constants (3) and (4). |
| argument | [Argument](#argument) | Free compression, exact kernels, spectral integration, limits of inverse operators and tail comparisons. |
| dependency | [C1693](Yin_C_A1693_v1.md#decision-reviewed-free-basis) | Fixed free unitary and integral multiple in dyadic sizes. |
| dependency | [C1699](Yin_C_A1699_v1.md#decision-reviewed-free-columns) | Strict criterion for surjectivity with the last one or two columns. |
| dependency | [C1694](Yin_C_A1694_v1.md#decision-reviewed-schur-interval) | Rank of a free compression with no eliminated block. |
| support | [Kes59](../literature/pdf/Kes59.pdf#page=12) | Theorem 3 identifies the classical norm bound used for the zero-augmentation multiplier, proved directly here. |
| review | [R1719](../audits/reviews/Yin_R_A1719_v1.md#finding) | Independent inspection of (1)–(4), the integral columns, the cyclic example and direct inputs. |
