---
author: Yin
---

# Kernel dimension and small singular values from two coefficient products

On 29 December 2026 UTC I obtained this project deduction for Yin for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It also separates the rank questions on [S3](../strategies/Yin_S_A0003.md#route), [S10](../strategies/Yin_S_A0010.md#route) and [S13](../strategies/Yin_S_A0013.md#route) from logarithmic divergence with zero kernel.
In the two products of [C2325](Yin_C_A2325_v1.md#statement), make the shifted product small and limit the growth of the individual factors by a power.
The remaining inverse error measures a kernel, with a threshold at every reciprocal integer.
The first threshold already determines rank, and its rate of approach tests the omitted-zero logarithm after correcting the columns.

## Statement

Fix a discrete group \(G\), a column \(b\in(\mathbb QG)^l\) and a matrix \(B\) there with \(l\) rows and any number of columns, possibly zero.
Write \(p\) for the projection onto the closure of the range of \(B\), and use the group trace \(\tau\), summed over entries on the diagonal for matrices.
Define
\[
 y=(1-p)b,\quad Z=|y|,\quad F(c)=\tau\mathbf1_{[0,c]}(Z),
       \qquad \nu=F(0),\qquad K=1+\|b\|_2^2 .
\]
Use the \(\ell^2\) norm of all group coefficients together.
For scalar \(a,d\) and a compatible column \(z\) over the rational group ring of an overgroup, and conjugation \(\alpha\) by a fixed element there, put
\[
 \begin{split}
   w&=(b-Bz)^*,\qquad r=\|1-ad\|_2,\qquad S=\|\alpha(a)d w\|_2,\\
   A&=\|a\|_2,\qquad J=\|d w\|_2 .
 \end{split}
\]

### The thresholds

For each integer \(m\ge2\) there is one overgroup \(\Gamma_m\) with such a conjugation for which
\[
 \boxed{
     \inf\{\liminf r^2\mid S\to0,\quad (1+AJ)S^{m-1}\to0\}
                        =(1/m-\nu)_+ .}                            \tag{1}
\]
The infimum is over sequences of finite trials.
Given any \(\xi\downarrow0\) the right value is attained as a limit with
\[
         S\le \xi,\qquad A=O(\xi^{-(m-2)}),\qquad
                   J+\|w\|_2=O(1).
\]
Here and in all realizations we can take \(z\) over \(\mathbb QG\).
The lower bound holds with any overgroups and automorphisms, even varying with each trial.

In particular suppose \(0\le\rho<1\) and \(1/m\le\nu+\rho<1/(m-1)\).
Among sequences with \(\limsup r^2\le\rho\) and \(S\le\xi\to0\), the least achievable nonnegative power \(q\) in \(AJ=O(\xi^{-q})\) is \(m-2\).

### The first threshold at finite scales

At \(m=2\), for \(T>1\) define
\[
  h_T(b,B)=\left(\tfrac12-\inf_{a,d,z}
       \big\{ r^2+T^4 S^2+T^{-1}(A^2+J^2)\big\}\right)_+ .
\]
Then
\[
 \boxed{\quad
   \min(\tfrac12,F(T^{-5}))-\frac{3K}{T}
     \ \le\ h_T(b,B)\ \le\
   \min(\tfrac12,F(T^{-1/6})) +4T^{-1/6}.
        \quad}                                                     \tag{2}
\]
Again the upper estimate on \(h_T\) holds for trials in any overgroups with arbitrary automorphisms.
In particular \(h_\infty=\lim_{T\to\infty}h_T=\min(\tfrac12,\nu)\).
There is a complementary test in the same overgroup, with the same conjugation.
If \(B\) has \(k\) columns, put
\[
       b'=\binom{1}{0_{k\times1}},\qquad
       B'=\binom{b^*}{B^*}.
\]
Then
\[
       \boxed{\quad
       \nu=\tfrac12+h_\infty(b,B)-h_\infty(b',B').
       \quad}                                                       \tag{3}
\]
For each \(m\) the group and the conjugation are independent of \(b,B\).
Both constructions preserve torsion-freeness and finite generation.
One choice also preserves amenability and a second choice preserves finite presentation.

### Consequences for torsion-free groups

1. On the corrected columns \(b_j,B_j\) of [C2323 (3)](Yin_C_A2323_v1.md#two-lower-bound-questions-and-the-domain-assertion) for an integral matrix \(M\), one has \(h_\infty=0\) for every \(j\) and
   \[
        \mathcal P_G(M)>-\infty\quad\Longleftrightarrow\quad
            \sum_j\sum_{n\ge1} h_{2^n}(b_j,B_j)<\infty .           \tag{4}
   \]
   At fixed size and bounded total absolute coefficient sum, a uniform lower bound on \(\mathcal P_G(M)\) is equivalent to a uniform upper bound on this sum.
   In the uniform test it suffices to bound the sum on a single finitely presented torsion-free universal group \(U\), using all integral inputs there and conjugation by **one fixed element** there.
   Here the trials use just the group ring of \(U\).
2. Without correction, test all integral \(b,B\).
   The condition \(h_\infty(b,B)\in\{0,1/2\}\) throughout the class of finitely generated torsion-free groups is equivalent to [A0001](../tasks/Yin_T_A0001_v1.md#contract) and to universal deletion in [A0003](../tasks/Yin_T_A0003_v3.md#contract).
   In the class of finitely presented torsion-free groups it is equivalent to [A0004](../tasks/Yin_T_A0004_v2.md#contract).
   Under failure for either class the limits in that class are dense in \([0,1/2]\).
   For the finitely presented test one can fix \(U\), an embedding of \(U\) into itself for the input coefficients, and one conjugating element of \(U\), using trials in \(U\).
3. For nonzero integral scalars \(b\) with empty \(B\) on finitely generated torsion-free amenable groups, requiring \(h_\infty=0\) throughout is equivalent to [A0002](../tasks/Yin_T_A0002_v2.md#contract).
   Under failure any countable list of limits in \((0,1/2]\) can occur on integral scalar squares on one such group.

These tests do not decide the questions.

## Argument

### Comparing the two copies of a spectral distribution

In any overgroup,
\[
                 ww^*=y^*y+(p b-Bz)^*(p b-Bz)\ge Z^2
\]
since the range of \(B\) still has closure projection \(p\) by decomposition over right cosets.
Fix \(c>0\), \(0<\epsilon<1\), and \(0<\delta<1\).
With \(e=\mathbf1_{(c,\infty)}(Z)\) this gives
\[
           \|de\|_2\le J/c,\qquad
           \|\alpha(a)de\|_2\le S/c.
\]
Write \(D=1/(c\sqrt{\epsilon})\).
Intersect \(e\) with the three low spectral spaces
\[
       |1-ad|\le1-\delta,\qquad |de|\le DJ,\qquad
                              |\alpha(a)de|\le DS .
\]
By the squared norm bounds and subadditivity of codimension, the resulting space \(L\) has trace at least \(1-d_0\) with
\[
                  d_0=F(c)+2\epsilon+r^2/(1-\delta)^2 .
\]
Zero norms in the last two tests cost no trace.
We show for any integer \(m\ge2\) that
\[
       m d_0+\epsilon<1\quad\Longrightarrow\quad
       (DS/\delta)^{m-1} A/\sqrt\epsilon\ \ge\ \delta/(DJ).
                                                                    \tag{5}
\]
Indeed for \(v\in L\),
\[
 \delta\|v\|\le\|ad v\|,\qquad
 \|dv\|\le DJ\|v\|,\qquad \|\alpha(a)d v\|\le DS\|v\|.
\]
Under the hypothesis of (5), \(L\ne0\), \(A,J>0\), and \(dL\) is closed of the same trace since \(d\) is bounded below there on \(L\) by \(\delta/\|a\|\).
On \(dL\) we thus have
\[
        \|a u\|\ge\delta\|u\|/(DJ),\qquad
        \|\alpha(a)u\|\le(DS/\delta)\|a u\|.
\]
Put \(f(t)=\tau\mathbf1_{[0,t]}(|a|)\), \(\lambda=DS/\delta\).
By intersection with \(dL\),
\[
        f(t)\le d_0\quad(0\le t<\delta/(DJ)),\qquad
        f(t)\le d_0+f(\lambda t)\quad(t\ge0).
\]
For the second inequality the intersection with \(|a|\le t\) has zero intersection with \(|\alpha(a)|>\lambda t\) by the displayed norm comparison.
The latter operator has the same distribution as \(|a|\) since \(\alpha\) preserves the trace.
Start at \(f(A/\sqrt\epsilon)\ge1-\epsilon\) and iterate \(m-1\) times.
The first inequality now gives (5).

If \(\liminf r^2<1/m-\nu\), pass to a subsequence staying strictly below that threshold by a fixed margin.
Taking small fixed \(c,\epsilon,\delta\) in (5) forces \(AJS^{m-1}\) bounded below by a positive constant.
This proves the lower bound in (1).
For \(m\ge3\) the same reasoning with \(m-1\) in place of \(m\) excludes any smaller power \(q<m-2\) in the statement, since \(AJS^{m-2}\) would vanish.

For (2) consider a trial with objective less than \(1/2\).
Then \(AJS<1/(4T)\).
Take \(m=2\), \(c=\delta=\epsilon=T^{-1/6}\).
The conclusion in (5) would give
\[
             AJS\ge c^2\delta^2\epsilon^{3/2}=T^{-11/12}.
\]
Thus \(2d_0+\epsilon\ge1\) and
\[
       r^2\ge(1-\epsilon)^2(1/2-F(c)-5\epsilon/2)
                   \ge 1/2-F(c)-4\epsilon.
\]
Since \(h_T\le1/2\), this proves its upper bound.

### Moving the small part to one of \(m\) projections

Use either of
\[
           H=(G\times\mathbb Z^m)\wr\mathbb Z,\qquad
           H=G*\mathbb Z^m*\mathbb F_2 .
\]
The wreath product uses a direct sum over the sites, with \(G,\mathbb Z^m\) at zero.
Let \(\alpha\) cycle the \(m\) coordinates of \(\mathbb Z^m\) in order, at every site in the wreath case, and fix all other displayed generators and copies of \(G\).
Take \(\Gamma_m=H\rtimes_\alpha\mathbb Z\).
The claimed preservation properties follow by generation, the presentations for free products and extensions by an automorphism, and closure of amenability under increasing unions, finite products and extensions.
Torsion-freeness follows by projection to the two infinite cyclic quotients successively for the first choice, and by cyclically reduced free product normal form followed by extension by \(\mathbb Z\) for the second.

Every nonidentity element of \(H\) has infinite conjugacy class.
In the wreath case shift any nonempty finite support, or conjugate an element of nonzero shift by all powers of a nontrivial cyclic lamp at zero.
The powers have distinct conjugation effects since a nontrivial such power moves to a different site.
In the free product choose one of the two free generators such that the given element lies outside the cyclic subgroup it generates.
Conjugation by increasing powers gives reduced forms with unbounded numbers of individual letters of that generator or its inverse, by free product normal form.

Write \(P_j\) for the region on the \(m\)-torus of the displayed \(\mathbb Z^m\) where coordinate \(j\) has the largest real part, \(0\le j<m\).
Haar measure gives ties measure zero, so these give orthogonal projections of trace \(1/m\) with sum one and \(\alpha(P_j)=P_{j+1\bmod m}\).
They are real in the sense of commuting with coefficientwise conjugation on \(\ell^2(H)\), by invariance under simultaneous inversion of the circle variables.

For \(s\ge0\), put \(p_s=\mathbf1_{(s,\infty)}(Z)\).
This is also real, by real functional calculus and the real data for the range projection.
Choose a real unitary \(V\) in the group von Neumann algebra of \(H\) such that
\[
           p'=V^*p_s V
             \quad\text{is contained in or contains }1-P_0
\]
according to the trace comparison.
Here are details of real comparison.
The center is scalar, since central Fourier coefficients are constant on conjugacy classes and square summable.
For two nonzero real projections \(f,g\) there is a group element \(h\) with \(f h g\ne0\), since the join of all conjugates of \(g\) is nonzero and central.
The polar partial isometry of \(f h g\) is real by uniqueness and gives matched nonzero subprojections.
A maximal matching by partial isometries with mutually orthogonal initial projections and mutually orthogonal final projections exhausts the smaller trace, as the remaining projections cannot both be nonzero.
Such a matching exists by unions of chains and its strong sum is real.
Matching the two remaining complements of the initial and final projections of the sum in the whole algebra completes it to a real unitary.
Applying this with \(1-P_0\) on the initial side and \(p_s\) on the final side proves the comparison.

Put \(R=1-p'P_0\), a projection because \(p'\) commutes with \(P_0\).
For \(0<x\le1\) take the bounded inputs
\[
        L_x=\sum_{j=0}^{m-1}x^{1-j}P_j,\qquad
        a=V L_x,\qquad d=L_x^{-1} R V^*,\qquad w=y^* .
\]
Then
\[
          r^2=(1/m-F(s))_+,\qquad A\le x^{-(m-2)} .
\]
The \(P_0\) part of \(R V^* y^*\) has norm at most \(s\) in \(\ell^2\), since \(P_0R V^*p_s=0\) and \(\|(1-p_s)y^*\|_2\le s\).
On \(1-P_0\), \(L_x^{-1}\) has norm at most one and \(\alpha(L_x)L_x^{-1}=x\) on that space.
On \(P_0\) the corresponding scalars are \(x^{-1},x^{-(m-1)}\).
Removing the unitary \(\alpha(V)\) on the left therefore gives
\[
          J^2\le\|b\|_2^2+s^2/x^2,\qquad
          S^2\le x^2\|b\|_2^2+s^2/x^{2(m-1)}.                       \tag{6}
\]

For each fixed choice the displayed bounds can be approached by rational group-ring trials.
Approximate \(a\) first in \(\ell^2\), then \(d\), by finite rational sums on \(H\) using reality.
Finally approximate \(w\) by \((b-Bz)^*\), using that \(p b\) on the identity vector is in the closed range of \(B\) and that real finite rational vectors are dense among real vectors.
The estimates for products follow at each stage by boundedness of the other fixed factors, trace preservation and the tracial norm inequality on either side.
This gives simultaneous approximation for all the norms in question.

Taking \(s=0\) and \(x=\xi/(2\sqrt K)\) for small \(\xi\), then approximating sufficiently closely, proves (1) with the stated power.
Taking \(m=2,\ s=T^{-5},\ x=\sqrt{s}\) gives \(S^2\le K s,\ A^2+J^2\le 2K\), proving the lower bound for \(h_T\) in (2).

### Complementation and the applications

The rank increment from \(B\) to \([b,B]\) is \(1-\nu\) by orthogonal projection away from the closed range of \(B\).
Thus the nullity increment is \(\nu\).
Projection of \(\ker[b,B]\) onto the first coordinate has closed span of trace \(\nu\), since the kernel of this projection within that space identifies with \(\ker B\).
Now \((u,0)\) belongs to the closed range of \(B'=[b,B]^*\) exactly when it is orthogonal to \(\ker[b,B]\).
The complementary data therefore have nullity \(1-\nu\) for the residual.
Using (2) twice proves (3).

For the corrected inputs [C2323](Yin_C_A2323_v1.md#the-corrected-columns-and-the-group-choices) gives full initial supports and the sum of \(\tau\log Z\) over the columns is \(\mathcal P_G(M)\).
Each positive part contributes at most \(K\), by the second moment.
The negative part integrates to
\[
                        \int_0^\infty F(e^{-t})\,dt .
\]
Replacing \(F\) by \(\min(1/2,F)\) changes this by at most a factor two.
For any fixed step \(v>0\) the resulting integral is between the corresponding right endpoint sum times \(v\) and that value plus \(v/2\), by monotonicity.
Use the steps \(5\log2\) and \((\log 2)/6\) in (2).
Both error series are summable with bounds depending only on \(K\).
This gives (4) and the uniform comparison since the corrected \(K\)'s stay bounded at fixed size and bounded coefficient sum.

Take the universal \(U\) of [C413](Yin_C_A0413_v1.md#two-elements-of-a-finitely-presented-group).
For \(G=U\) the free product choice gives a finitely presented torsion-free \(\Gamma_2\), so fix any embedding of it into \(U\).
Its restriction to \(G\) gives the promised self-embedding and the image of the acting generator gives the fixed element.
For embedded inputs the lower bound on \(h_T\) survives with all trials in \(U\), since every trial from \(\Gamma_2\) is available.
The upper bound is universal.
A uniform sum bound with this fixed conjugation and all inputs thus implies a uniform lower bound for \(\mathcal P_U\) on the original matrices in \(U\).
By the uniform test in [C2323](Yin_C_A2323_v1.md#two-lower-bound-questions-and-the-domain-assertion), this suffices on all torsion-free groups.
Indeed the determinant of each corrected column counting zero is bounded above in terms of \(K\) by the second moment, so a uniform lower bound on the product bounds each factor below and hence bounds the trials there with any conjugating element.
In the other direction the upper estimate on \(h_T\) suffices even without embedding the inputs.

For integral data \(b,B\), integrality of all ranks implies \(\nu\in\{0,1\}\) by rank increments.
If some integral matrix has nonintegral rank, adjoining its columns successively gives some \(0<\nu<1\).
Over either group class the set of attainable \(\nu\)'s is closed under complementation by the dual construction above.
It is also closed under multiplication.
Indeed for two data on separate direct factors the tensor column \(b_1\otimes b_2\) taken modulo the columns of
\[
           [B_1\otimes I_{l_2}, I_{l_1}\otimes B_2]
\]
has residual \(y_1\otimes y_2\) by the commuting projections onto the two range closures.
The initial support has trace \((1-\nu_1)(1-\nu_2)\).
Using complementary data before and after this operation gives multiplication.
All the input data remain integral, and both classes admit finite direct products.
Thus for any attained \(0<u<1\) the set contains the images of its points under both \(v\mapsto uv\) and \(v\mapsto 1-(1-u)(1-v)\).
Their images of \([0,1]\) cover that interval and both maps contract by a fixed factor less than one.
Iterating the cover gives intervals of uniformly vanishing lengths, each containing an attained point, proving density.
In particular even a single nullity \(1/2\) forces limits strictly between the two allowed endpoints.

Now apply [C779](Yin_C_A0779_v1.md#three-equivalent-tests) to pass between the complex assertions and the integral tests, restricting to finitely generated support subgroups for A0001.
Apply [C2090 (1)](Yin_C_A2090_v1.md#statement) for universal deletion.
For A0004 ranks pass unchanged to \(U\) by the right coset decomposition, and both sides of (2) hold there on embedded inputs as above.
Finally use [C2189](Yin_C_A2189_v1.md#the-scalar-case) for injectivity under A0002.
Under failure use [C1402 (2)](Yin_C_A1402_v1.md#the-amenable-question) on one-entry tuples of ranks one minus the prescribed positive limits.
This proves all the consequences.

## Current assessment

[Selected decision](#decision-reviewed-reciprocal-thresholds)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T12:24 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Reciprocal thresholds, sharp powers, finite scale bounds, dual formula and consequences for the five assertions. |
| argument | [Argument](#argument) | Distribution comparison, real matching, weighted projections, duality, series and density. |
| dependency | [C2323](Yin_C_A2323_v1.md#decision-reviewed-one-shift) | Corrected columns with full support, logarithm identity and the uniform transfer using finite trials. |
| dependency | [C413](Yin_C_A0413_v1.md#two-elements-of-a-finitely-presented-group) | The universal finitely presented torsion-free group. |
| dependency | [C779](Yin_C_A0779_v1.md#three-equivalent-tests) | Integral rank tests for the two complex assertions. |
| dependency | [C2090](Yin_C_A2090_v1.md#statement) | Universal equivalence with deletion. |
| dependency | [C2189](Yin_C_A2189_v1.md#the-scalar-case) | Scalar injectivity in the amenable domain case. |
| dependency | [C1402](Yin_C_A1402_v1.md#the-amenable-question) | Prescribed ranks for nonzero integral scalar squares under failure of A0002. |

### Decision reviewed-reciprocal-thresholds

| Field | Value |
| --- | --- |
| date | 2026-12-29T12:29 |
| status | proved |
| reason | Iterating the comparison of the two spectral distributions gives the sharp thresholds. Real comparison of projections gives matching trials, and the two finite scale bounds have summable errors at dyadic scales. R2294 checks the full proof including the six input interfaces and group choices. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Reciprocal thresholds, sharp powers, finite scale bounds, dual formula and consequences for the five assertions. |
| argument | [Argument](#argument) | Distribution comparison, real matching, weighted projections, duality, series and density. |
| dependency | [C2323](Yin_C_A2323_v1.md#decision-reviewed-one-shift) | Corrected columns with full support, logarithm identity and the uniform transfer using finite trials. |
| dependency | [C413](Yin_C_A0413_v1.md#two-elements-of-a-finitely-presented-group) | The universal finitely presented torsion-free group. |
| dependency | [C779](Yin_C_A0779_v1.md#three-equivalent-tests) | Integral rank tests for the two complex assertions. |
| dependency | [C2090](Yin_C_A2090_v1.md#statement) | Universal equivalence with deletion. |
| dependency | [C2189](Yin_C_A2189_v1.md#the-scalar-case) | Scalar injectivity in the amenable domain case. |
| dependency | [C1402](Yin_C_A1402_v1.md#the-amenable-question) | Prescribed ranks for nonzero integral scalar squares under failure of A0002. |
| review | [R2294](../audits/reviews/Yin_R_A2294_v1.md#finding) | Independent inspection of (1) through (4) and all their stated applications. |
