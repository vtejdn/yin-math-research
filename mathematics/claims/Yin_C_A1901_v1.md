---
author: Yin
---

# Concentration on small sets and the logarithmic loss after independent deletion

For a fixed loss of input coordinates, a large remaining logarithmic tail forces a low singular vector of the original operator to put a definite fraction of its squared norm on a small set.
The size bound is logarithmic in the depth of the logarithmic tail.
The operator can have arbitrary propagation.
For an injective integral matrix the same vector must still have appreciable norm outside every set of that size.

I obtained the estimates on 26 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
They use [the independent deletion model of C1414](Yin_C_A1414_v1.md#distances).
The new input to the estimate is concentration of a deterministic spectral subspace on finitely many coordinates.
For the proof we keep track of the sets of variables in the orthogonal expansion of a random projection.

## Statement

Let \(G\) be countable and \(X\) a rectangular contraction over \(\mathcal N(G)\) with \(n\ge1\) columns, acting by left convolution.
Write \(I=G\times\{1,\ldots,n\}\) for the input sites and \(\mathrm t\) for the summed group trace, extended by expectation to stationary random operators.
For the diagonal projection \(D\) keeping sites independently with probability \(p\) put
\[
  F_D(t)=\mathbf1_{[0,t^2]}\big(DX^*XD|_D\big),\qquad
  a_p(t)=\mathrm t(F_D(t)), \qquad t\ge0.
\]
We extend the projection by zero on the omitted sites.
A kernel in the retained space is counted, and we index \(a_p\) here by the probability of **retention** and the threshold for **singular values**.
Write \(E_s=F_I(s)\) for the deterministic spectral projection on the full input, where \(I\) in the subscript means the full set.
For an integer \(m\ge1\) put
\[
             \theta_m(s)=\sup_{S\subset I,\ |S|<m}
                                \|\mathbf1_S E_s\|^2 .
\]
This is the largest possible fraction, as a supremum, of squared norm on fewer than \(m\) coordinates for a vector in \(E_s\).

For \(0<p<1\) write \(q=1-p\) and take the unique \(y\in(p,1)\) with
\(p=y^2+y(1-y)/2\).
Whenever \(\theta_m(s)\le q/12\) and \(s,t>0\), we have
\[
         a_p(t/4)
            \le 16\left(2^{-m}+\frac{3t^2}{q s^2}\right)a_y(t)
            \le 16\left(2^{-m}+\frac{3t^2}{q s^2}\right)a_1(t).            \tag{1}
\]
The bound at zero is \(a_p(0)\le16\cdot 2^{-m}a_y(0)\) under just \(\theta_m(0)\le q/12\).
A lower test uses any unit vector \(\xi\) supported on a nonempty finite set \(S\) with \(\|X\xi\|\le t\).
For \(t>0\),
\[
                         a_p(2t)\ge \frac{3p^{|S|}}{4|S|}.                  \tag{2}
\]
In particular (1) can use spatial information lost in the bound \(\theta_m(s)\le(m-1)a_1(s)\) from the trace.

### A consequence for injective integral matrices

Assume \(X\) injective.
For \(p\in(0,1]\) let
\[
      L_p=-\mathrm t_D\log(DX^*XD|_D)=2\int_0^\infty a_p(e^{-v})\,dv
\]
with the trace restricted to \(D\).
In [C1414](Yin_C_A1414_v1.md#distances) this is \(L(1-p)\).
Consider a family of such tests at bounded input size, possibly a single test, and **fix** \(0<p<1\).
If \(L_p\) has no common finite bound, then for every \(\gamma>0\) and every \(B>1/\log 2\) there are arbitrarily large \(v\), a member of the family and a unit vector
\[
 \xi\in E_{e^{-\gamma v}},\qquad
   \|\mathbf1_S\xi\|^2>q/12,\qquad
                    |S|<\lceil B\log v\rceil                              \tag{3}
\]
for some \(S\).
More generally, for any \(B>0\), conclusion (3) holds with \(q/12\) replaced by \(q e^{-2/B}/8\).
It gives no sufficiency of this concentration for divergence.

If \(X=T/R\) for an injective integral group-ring matrix \(T\) with \(\|T\|\le R\), \(R\ge2\), the same vector must satisfy
\[
                     \|\mathbf1_{I\setminus S}\xi\|
                          > \sqrt{q/12}\,R^{-|S|}-e^{-\gamma v}.           \tag{4}
\]
When the fraction in (3) is \(q e^{-2/B}/8\), use its square root in (4).
These estimates alone do not control the unweighted loss \(L_1\) or provide a bound uniform as \(p\uparrow1\).

## Argument

### An identity for the sets of variables

Take a mask \(D\) of retention \(y\) and write \(\delta=1-y\).
We first use any \(0<z<1\), setting \(p=y^2+zy\delta\).
A second mask \(D'\) copies each bit of \(D\) with probability \(z\) and otherwise resamples it with probability \(y\) of retention.
Use independent choices at each site.
Then \(D D'\) is an independent-site mask of retention \(p\).
The three projections
\[
                   F=F_D(t),\qquad F'=F_{D'}(t),\qquad J=F_{DD'}(t/4)
\]
are jointly stationary.
Bounded Borel functional calculus gives measurable fields by approximation with bounded continuous functions and polynomials.
We use the stationary trace on this joint probability space.
Its cyclicity for bounded operators follows by expanding the diagonal, exchanging the two sites by right translation and summing over types.
The products are absolutely summable there by Cauchy–Schwarz on the rows and columns.

On the range of \(J\), the squared norm of \(X\) is at most \(t^2/16\) on unit vectors.
It follows by spectral projection in each retained space that \(\|(I-F)J\|,\|(I-F')J\|\le1/4\) for \(t>0\).
For \(t=0\) both losses vanish by inclusion of kernels.
Consequently
\[
             \mathcal L(z):=\mathrm t(FF')=\|FF'\|_2^2
                      \ge\|FF'J\|_2^2\ge\tfrac14 a_p(t/4),                \tag{5}
\]
since \(\|FF'J-J\|\le1/2\) and \(\|\cdot\|_2\) uses the stationary trace.
Also \(a_y(t)\le a_1(t)\), since the projection onto \(E_t\) is injective on the range of \(F\).
A nonzero vector in that range orthogonal to \(E_t\) would have image norm strictly greater than \(t\) times its norm.
Use polar decomposition for the dimension comparison.

For each input root \(o_i=(1,i)\) expand in Hilbert space
\[
             F\delta_{o_i}=\sum_{S\subset I,\ |S|<\infty}
                          \chi_S f_{S,i},\qquad
             \chi_S=\prod_{j\in S}\frac{D(j)-y}{\sqrt{y\delta}} .
\]
These products form an orthonormal basis of the Bernoulli space since they span the functions of each finite list of bits and those functions are dense.
The coefficients \(f_{S,i}\) are deterministic vectors in \(\ell^2(I)\).
For \(D,D'\) the expectation of the corresponding product with sets \(S,T\) is zero for \(S\ne T\) and \(z^{|S|}\) otherwise, by the independent coupling across sites.
Parseval's identity therefore gives
\[
  \mathcal L(z)=\sum_{S,i} z^{|S|}\|f_{S,i}\|^2,\qquad
  \mathcal L(1)=a_y(t),\qquad
  \sum_{S,i}\|Xf_{S,i}\|^2\le t^2 a_y(t).
\]
Here the last inequality follows by applying \(X\) to the same expansion and using the spectral bound on the selected inputs.

The row at \(j\) vanishes when \(D(j)=0\), since \(DF=F\).
For each \(S\) omitting \(j\), the normalized bit at \(j\) is \(\sqrt{\delta/y}\) on the other event.
This gives the exact relation
\[
                     f_{S\cup\{j\},i}(j)=\sqrt{\delta/y}\,f_{S,i}(j).
\]
Hence, defining \(\mathcal B\) by the left side, we obtain
\[
   \mathcal B(z)=\sum_{S,i} z^{|S|}\|\mathbf1_S f_{S,i}\|^2
         =\frac{z\delta}{y}(\mathcal L(z)-\mathcal B(z))
         =\frac{z\delta}{y+z\delta}\mathcal L(z).                          \tag{6}
\]
In particular \(\mathcal B(1)=\delta a_y(t)\).

### Concentration and change of the retention probability

Write \(\theta=\theta_m(s)\).
For \(|S|<m\) split \(f=f_{S,i}\) according to \(E_s\).
Then
\[
        \|\mathbf1_S f\|^2
               \le 2\theta\|f\|^2+2\|(I-E_s)f\|^2
               \le 2\theta\|f\|^2+2s^{-2}\|Xf\|^2.
\]
For \(|S|\ge m\) retain the weight \(z^m\) and use \(\mathcal B(1)\).
Together with (6) this gives
\[
     \left(\frac{z\delta}{y+z\delta}-2\theta\right)\mathcal L(z)
               \le\left(\delta z^m+2t^2/s^2\right)a_y(t).                   \tag{7}
\]
If \(t=0\) each coefficient is in \(\ker X\), so use \(\theta_m(0)\) and omit the last error.
In every case \(q=\delta(1+(1-z)y)\).
For \(z=1/2\) one has \(\delta\ge2q/3\), so the coefficient on the left in (7) is at least \(\delta/4\) when \(\theta\le q/12\).
Equation (5) now gives (1), including the assertion at zero.
More generally for any fixed \(p,z\in(0,1)\) the equation for \(y\) has a unique solution in \((p,1)\) by strict increase and the endpoint values.
Since \(\delta\ge q/2\), the hypothesis \(\theta\le z q/8\) gives the coefficient at least \(z\delta/2\), whence
\[
              a_p(t/4)\le\frac{8}{z}
                    \left(z^m+\frac{4t^2}{q s^2}\right)a_1(t).            \tag{8}
\]

For (2), on the event \(S\subseteq D\) the squared norm of the projection of \(\xi\) onto \(F_D(2t)\) is at least \(3/4\) by the spectral theorem.
The sum of its diagonal entries on \(S\) is at least this squared norm.
That event has probability \(p^{|S|}\), and every expected diagonal entry is at most \(a_p(2t)\) by stationarity.
This proves (2).
For the comparison with the trace bound on \(\theta_m\), the squared norm of \(\mathbf1_S E_s\) is at most its squared Hilbert–Schmidt norm, the sum of the diagonals on \(S\).

### The size of an exceptional set of coordinates

Injectivity persists on every subset of the input sites.
Tonelli applied to the spectral measure gives the formula for \(L_p\).
For \(v>1\) set
\[
                   t=e^{-2\gamma v},\qquad s=e^{-\gamma v},
                 \qquad m=\lceil B\log v\rceil .
\]
If (3) were impossible for all sufficiently large \(v\) and every member, the hypothesis of (1) would hold throughout this range.
The bound by \(16n(v^{-B\log2}+3e^{-2\gamma v}/q)\) would be integrable for \(B>1/\log 2\).
The change of variable \(-\log(t/4)=2\gamma v+\log4\) then bounds \(L_p\) uniformly, using the size bound on the initial interval.
For any \(B>0\) the same reasoning with \(z=e^{-2/B}\) in (8) uses \(z^m\le v^{-2}\).
Whenever the supremum in \(\theta_m\) is strictly above the specified fraction, one may take a set and vector giving strict inequality, without needing attainment of that supremum.

For a nonempty finite \(S\) the Gram matrix of the columns of \(T\) on \(S\) is integral positive definite.
It has determinant at least one, so the least singular value of the column map is at least \(R^{1-|S|}\) by bounding all other singular values by \(R\).
On dividing by \(R\) this gives
\[
      R^{-|S|}\|\mathbf1_S\xi\|
                 \le \|X\mathbf1_S\xi\|\le e^{-\gamma v}+\|\mathbf1_{I\setminus S}\xi\|.
\]
This proves (4).
Thus the outside norm at the exceptional scales is bounded below by a power of \(1/v\) for uniformly bounded \(R\), even though the residual decays exponentially in \(v\).

### What the estimate tests

As an example of a sufficient condition, suppose that for some \(C>0\), uniformly at small \(s>0\) with \(a_1(s)>0\),
\[
                 \theta_m(s)\le C a_1(s)\log(2m)\qquad(m\ge1).
\]
For \(s=e^{-v}\) write \(a=a_1(s)\).
When \(a\) is sufficiently small depending on \(C,q\), take
\(m=\lfloor\exp(q/(24 C a))\rfloor\) in (1).
It follows with some \(c>0\) depending on \(C,q\) that
\[
             a_p(e^{-2v}/4)\le 16 a
                     \left(\exp(-\exp(c/a))+3 e^{-2v}/q\right).
\]
The case \(a=0\) has zero left side.
In particular \(a_1(e^{-v})=o(1/\log\log v)\) suffices for finiteness of every \(L_p\), \(0<p<1\), under this concentration bound.
Indeed eventually \(\exp(c/a)\ge 2\log v\).
The same argument gives uniform bounds with a common rate, common \(C\), common starting scale and bounded input size.

By [C1414, tests for torsion-free groups](Yin_C_A1414_v1.md#tests-for-torsion-free-groups), even a single fixed deletion probability with uniform finite \(L_p\) at each bounded size and coefficient sum supplies the uniform part of one joint test for complex strong Atiyah.
The additional individual weighted loss test there remains necessary for that argument.
Nothing above proves the displayed concentration bound for arbitrary integral templates or passes from fixed deletion to integrability at zero deletion.

## Current assessment

[Selected decision](#decision-reviewed-sparse-concentration)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T03:46 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The two retention probabilities, inequalities (1)–(4), the zero threshold and the necessary concentration at arbitrarily large depth. |
| argument | [Argument](#argument) | The coupled masks, orthogonal expansion, (5)–(8), integration, finite Gram estimate, sufficient condition and limitation. |
| dependency | [C1414](Yin_C_A1414_v1.md#decision-reviewed-random-past) | The notation for the deleted logarithm and the respective scopes of the uniform and weighted tests. |

### Decision reviewed-sparse-concentration

| Field | Value |
| --- | --- |
| date | 2026-12-26T03:55 |
| status | proved |
| reason | I accept the estimates and their scope with R1865 after checking the correlated masks and the rescaling. I have specified the replacement fraction after (4) without ordering it against the first one, as the order depends on B. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The two retention probabilities, inequalities (1)–(4), the zero threshold and the necessary concentration at arbitrarily large depth. |
| argument | [Argument](#argument) | The coupled masks, orthogonal expansion, (5)–(8), integration, finite Gram estimate, sufficient condition and limitation. |
| dependency | [C1414](Yin_C_A1414_v1.md#decision-reviewed-random-past) | The notation for the deleted logarithm and the respective scopes of the uniform and weighted tests. |
| review | [R1865](../audits/reviews/Yin_R_A1865_v1.md#finding) | Independent review of the formulas and scope, with the wording after (4) clarified as indicated. |
