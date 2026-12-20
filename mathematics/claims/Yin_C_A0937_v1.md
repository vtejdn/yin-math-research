---
author: Yin
---

# A planar estimate for the antiholomorphic derivative of an affiliated resolvent

A pole of order one has a tail of order \(t^{-2}\) in planar area.
To use the corresponding bound for an operator inverse, we first separate the right supports of its distributional derivative on disjoint disks.
This gives a dimension bound before taking any norms.
The same argument permits an arbitrary affiliated coefficient and an inhomogeneous polynomial on the right.

## Statement

### A polynomial identity

Let \((M,\tau)\) be a von Neumann algebra with a faithful normal tracial state, \(U=L^0(M)\) and \(dA\) ordinary planar Lebesgue measure.
On an open set \(O\subset\mathbb C\), let
\[
             Z\in L^1_{\rm loc}(O,dA\,;\,L^1(M,\tau))
\]
in the Bochner sense.
For a fixed \(T\in U\) assume
\[
                  Z(z)(zI-T)=P(z)                                 \tag{1}
\]
as affiliated operators for almost every \(z\), with \(P\) a polynomial with coefficients in \(U\).
We require no bounds on \(T\) or the coefficients of \(P\).
For a smooth compactly supported scalar test function set
\[
              \Lambda(\phi)=-\frac1\pi\int_O
                     \bar\partial\phi(z)\,Z(z)\,dA(z),\qquad
             \bar\partial=\tfrac12(\partial_x+i\partial_y).
\]
Then \(\Lambda(z^k\phi)=\Lambda(\phi)T^k\) in \(U\) for every nonnegative integer \(k\).
If \(\phi_i\) have supports in pairwise disjoint closed disks in \(O\), then
\[
              \sum_{i=1}^m\operatorname{rk}\Lambda(\phi_i)\le1 .     \tag{2}
\]
Here rank is the trace of the range projection.
For an equation with the polynomial on the same side of the equality but \(zI-T\) on the **left** of \(Z(z)\), the moment identity has \(T^k\) on the left and (2) also holds.

### A bound in trace norm

Fix a nonnegative smooth probability density \(\chi\) compactly supported in the open unit disk and write \(\chi_\delta(z)=\delta^{-2}\chi(z/\delta)\).
Take a compact \(K\subset O\), \(\delta>0\) with \(K_\delta=\{z:\operatorname{dist}(z,K)\le\delta\}\subset O\), and set
\[
       B_V(t)=\int_V\tau\big((|Z(z)|-tI)_+\big)\,dA(z),\qquad
       L_\delta(w)=\Lambda\big(z\mapsto\chi_\delta(w-z)\big)
                                      \quad(w\in K).
\]
For \(t>0\),
\[
 \begin{split}
       \int_K\operatorname{rk}L_\delta(w)\,dA(w)&\le9\delta^2,\\
       \int_K\|L_\delta(w)\|_1\,dA(w)
           &\le C_\chi\left(9\delta t+\delta^{-1}B_{K_\delta}(t)\right),
              \qquad C_\chi=\pi^{-1}\int|\bar\partial\chi|\,dA .    \tag{3}
 \end{split}
\]

Let \(V\) be a relatively compact open subset with closure in \(O\).
If
\[
                       b_V=\liminf_{t\to\infty}t B_V(t)<\infty,      \tag{4}
\]
then on each compact \(K\subset V\) there is a positive Borel measure \(\sigma\) supported on \(K\), of mass at most \(6C_\chi\sqrt{b_V}\), with
\[
                 \|\Lambda(\phi)\|_1\le\int |\phi|\,d\sigma          \tag{5}
\]
for all smooth \(\phi\) supported in the interior of \(K\).
In particular, if \(b_V=0\) on every such \(V\), \(Z\) has a holomorphic \(L^1(M)\)-valued representative.
If \(O=\mathbb C\) and its trace norm is essentially bounded, this representative is constant.
Local square integrability in the joint area and trace implies \(b_V=0\).
The scalar \(Z(z)=1/z\) has \(b_V=\pi\) for every such \(V\) containing zero and does not have a holomorphic representative there.

## Argument

### Polynomial moments and rank additivity

For a finite family of affiliated operators there is a sequence of projections increasing to \(I\) on which all are bounded on the right.
Take meets of their right spectral cutoffs.
The trace deficit is at most the sum of the individual deficits, by the dimension formula on [affiliated columns](Yin_C_A0837_v1.md#systems-on-affiliated-columns).
Use such projections \(e_j\) for \(T\) and the coefficients of \(P\).
Multiplying (1) on the right by \(e_j\) permits integration in \(L^1(M)\).
Against \(\bar\partial\phi\) the polynomial integrates to zero by integration by parts.
As \(\bar\partial(z\phi)=z\bar\partial\phi\), we get
\[
                   \Lambda(z\phi)e_j=\Lambda(\phi)T e_j.
\]
Letting the deficit go to zero gives the identity in \(U\), since a matrix vanishing on \(e_j\) has rank at most its deficit.
Iterate to obtain the moment identity.
The same proof uses left cutoffs for the other convention.

Put \(X_i=\Lambda(\phi_i)\).
We show that the row submodules \(U X_i\) are independent.
Suppose \(\sum_i a_i X_i=0\) with \(a_i\in U\).
By a common injective left multiplier, assume all \(a_i\) bounded.
For example use \((I+\sum_i a_i a_i^*)^{-1}\), which makes the row bounded by polar decomposition.
Right multiplication by every power of \(T\) now gives
\[
                      \sum_i a_i\Lambda(z^k\phi_i)=0 .
\]
For \(\zeta\) outside the disks form the \(L^1(M)\)-valued function
\[
            \sum_i -\frac{a_i}{\pi}\int
                 \frac{\bar\partial\phi_i(z)}{\zeta-z}Z(z)\,dA(z).
\]
It is holomorphic there, and zero near infinity by the absolutely convergent expansion and the moment identities.
The complement of finitely many disjoint closed disks is connected.
Apply the scalar identity theorem after continuous linear functionals, then integrate around a slightly larger circle enclosing only the \(i\)-th disk.
The scalar Cauchy formula and absolute integrability give \(a_i X_i=0\).
Undoing the common multiplier preserves this conclusion.

Each row submodule \(U X_i\) is \(U s_r(X_i)\), with \(s_r\) the input support.
The addition map from their direct sum to \(U\) is injective.
Equivalently the row multiplication map from \(U^m\) by the column of the \(X_i\)'s has kernel precisely the direct sum of \(U(I-s_l(X_i))\), where \(s_l\) is output support.
Thus its rank is \(\sum_i\operatorname{rk} X_i\), at most one by the output size.
This proves (2).
For the left convention use columns, or work in the opposite algebra.
All products with powers in this argument concern already defined affiliated operators, and no integration of an unbounded coefficient times a varying operator was required.

### The two scales

The map \(w\mapsto L_\delta(w)\) is continuous in \(L^1(M)\) on \(K\).
The rank is lower semicontinuous there by the [small-norm and small-rank decomposition](Yin_C_A0766_v1.md#families-of-affiliated-matrices).
Indeed for a difference tending to zero in measure, split it at any fixed positive singular threshold.
Above that threshold the rank tends to zero.
The upper tail of the limiting operator at any strictly larger threshold is therefore bounded by the lower limit of the approximating ranks.
Let the threshold decrease to zero.

For every translation of the lattice \(3\delta\mathbb Z^2\), the points in \(K\) have disjoint closed disks of radius \(\delta\).
By (2) the sum of the ranks at those points is at most one.
Integration over a fundamental square proves the first inequality in (3).

For the second inequality let \(U_w\) be the polar partial isometry of \(L_\delta(w)\) and write \(r_w=\operatorname{rk}L_\delta(w)\).
For any \(A\in L^1(M)\),
\[
               |\tau(U_w^* A)|\le t r_w+\tau((|A|-tI)_+).          \tag{6}
\]
In fact clip the modulus of \(A\) at \(t\), keeping the polar factor.
The clipped part is paired with an operator of trace norm \(r_w\), and the rest with a contraction.
Use this inequality inside the integral defining \(L_\delta(w)\), paired with \(U_w^*\).
The integral of the absolute derivative of the kernel divided by \(\pi\) is \(C_\chi/\delta\).
Integrate over \(w\), use the first part of (3) on the rank term and interchange the two scalar integrals on the remainder.
This gives precisely (3).
The clipping error is measurable, for instance by the variational formula
\(\tau((|A|-tI)_+)=\sup_{\|C\|\le1}\{|\tau(CA)|-t\|C\|_1\}\).
The upper bound follows by the same clipping and equality uses the adjoint polar factor on the upper tail.

### Passage to a measure

Take a sequence of \(t\)'s tending to infinity along which (4) is attained in the limit.
Choose
\[
                 \delta=\frac{\sqrt{B_V(t)+t^{-2}}}{3\sqrt t}.
\]
It tends to zero, hence \(K_\delta\subset V\) eventually.
By (3) the upper limit of the total mass of
\(\|L_\delta(w)\|_1 1_K(w)\,dA(w)\)
is at most \(6 C_\chi\sqrt{b_V}\).
Take a weak limit point on the compact metric space \(K\), using weak-star compactness of bounded positive measures.
For every \(\phi\) as in (5), the integral of \(\phi(w)L_\delta(w)\) converges in trace norm to \(\Lambda(\phi)\).
Indeed the reflected smoothing kernel applied to \(\phi\) and its first derivatives converges uniformly to the original functions, and all supports stay in a common compact set.
This proves (5) with the same limit measure for all the tests.

If \(b_V=0\) locally, the distribution \(\bar\partial Z\) vanishes.
To see the claimed representative, convolve \(Z\) locally with smooth approximate identities.
The resulting functions have zero antiholomorphic derivative and converge in local planar \(L^1\) of the trace norm, by translation continuity or approximation by continuous compactly supported functions.
The mean value bound on disks for the differences gives local uniform convergence on compact subsets.
For the bound one can apply scalar functionals of norm one and then take their supremum.
The Cauchy formula on each smaller disk passes to the limit and gives a holomorphic representative.
On the whole plane, essential boundedness of the trace norm implies boundedness of the continuous representative, so scalar Liouville gives constancy.
For joint square integrability use \(t(s-t)_+\le s^2 1_{\{s>t\}}\) and dominated convergence.
For the scalar pole integrate \(2\pi(1-tr)\) from zero to \(1/t\) for \(t\) large to obtain \(B_V(t)=\pi/t\).

## Current assessment

[Selected decision](#decision-reviewed-planar-derivative)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T11:53 |
| status | open |
| reason | Test if the distributional singularity of an affiliated resolvent has controlled mass at the critical planar exponent, with a polynomial right side allowed for linear changes in a Gaussian sample. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | One-sided polynomial identities in both orders, moment and rank bounds on separated disks, joint area estimates, domination by one measure on compact subsets, removability and the scalar endpoint. |
| argument | [Argument](#argument) | Common bounded cut before integration, separation by the scalar Cauchy formula, packing of translated lattices, clipping in the trace norm, optimization of the two scales and convergence of smoothings. |
| dependency | [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Rank and the dimension formula on affiliated rows and columns. |
| dependency | [C766](Yin_C_A0766_v1.md#families-of-affiliated-matrices) | Rank and singular tails for convergence in measure. |
| support | [Bla06 II.6.2.7](../literature/pdf/Bla06--author-2017-02-08.pdf#page=120) | Weak-star compactness on a compact metric space, also used in [C931](Yin_C_A0931_v1.md#decision-reviewed-flag-variation). |
| support | [BHV08 §A.3](../literature/pdf/BHV08--draft-2007.pdf#page=322) | Positive functionals as regular measures. |

### Decision reviewed-planar-derivative

| Field | Value |
| --- | --- |
| date | 2026-12-20T11:57 |
| status | proved |
| reason | The polynomial moments separate the row modules on disjoint disks. Packing the disks controls the sum of ranks, so clipping gives a trace norm bound at the critical area exponent. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | One-sided polynomial identities in both orders, moment and rank bounds on separated disks, joint area estimates, domination by one measure on compact subsets, removability and the scalar endpoint. |
| argument | [Argument](#argument) | Common bounded cut before integration, separation by the scalar Cauchy formula, packing of translated lattices, clipping in the trace norm, optimization of the two scales and convergence of smoothings. |
| dependency | [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Rank and the dimension formula on affiliated rows and columns. |
| dependency | [C766](Yin_C_A0766_v1.md#families-of-affiliated-matrices) | Rank and singular tails for convergence in measure. |
| dependency | [Bla06 II.6.2.7](../literature/pdf/Bla06--author-2017-02-08.pdf#page=120) | Weak-star compactness on a compact metric space, also used in [C931](Yin_C_A0931_v1.md#decision-reviewed-flag-variation). |
| dependency | [BHV08 §A.3](../literature/pdf/BHV08--draft-2007.pdf#page=322) | Positive functionals as regular measures. |
| review | [R895](../audits/reviews/Yin_R_A0895_v1.md#finding) | Full estimate, including constants, both orders, and constancy under local zero liminf and a global trace norm bound. Both external measure inputs are classified here as dependencies. |
