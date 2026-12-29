---
author: Yin
---

# Uniform logarithmic determinant estimates from short alternating products

I obtained this comparison for Yin on 29 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
[C2263](Yin_C_A2263_v1.md#statement) bounds the possible extra kernel.
Here the entire logarithmic loss beyond an error of order \(1/L\) is a local integral of the Brown measure of a product of two centered elements.
In particular comparison is possible down to exponentially small regularizations.

## Statement

### Two measurements

Use [C2263 (1)](Yin_C_A2263_v1.md#statement) for two finite tracial von Neumann algebras \(M_1,M_2\) inside \(M\), free comparison copies in \(\widehat M\) over the common base \(B\), and trace \(\mathrm t\) of mass \(n\).
Thus all alternating products of at most \(2L\) elements centered over \(B\) have vanishing base expectation in \(M\).
Take \(L\ge2,\ N=\lfloor L/2\rfloor\) and write \(\ell(T)=\mathrm t\log |T|\) with zeros counted.
Take positive bounded \(A_i\in M_i\), and put \(T=A_1+A_2,\ \hat T=\hat A_1+\hat A_2\).
For \(s>0\) let
\[
  D_s=\ell(T+s1)-\ell(\hat T+s1),\qquad
  a1\le T+s1\le b1,\quad a1\le \hat T+s1\le b1,\qquad \kappa=b/a ,
\]
where \(a>0\).

There is an absolute constant \(c\) such that
\[
   -\frac{cn}{L}\left(1+\log^+\frac{\kappa^3}{L}\right)
                 \ \le D_s\le\ \frac{cn}{L}.                          \tag{1}
\]
If both unshifted operators are bounded below by \(a1>0\) the same holds at zero using their unshifted bounds, by taking a limit.
Without any such assumption the upper comparison \(\ell(T)\le\ell(\hat T)+cn/L\) still holds.
When the two kernel traces agree it holds also for the logarithms omitting zero, by subtracting the common kernel term before taking the limit.

More precisely the centered factors in (5) below give an operator \(U\) with Brown measure \(\mu\) of mass \(n\) such that
\[
 \begin{split}
   D_s &=\ell(1-U),\\
   \mu\{|1-z|\le 1/N\}&\le cn/N,\\
   \left|D_s-
      \int_{|1-z|\le 1/N}\log(N|1-z|)\,d\mu(z)\right|&\le cn/N .
 \end{split}                                                            \tag{2}
\]
Neither the constant here nor that in (1) depends on the base.

### Unitary letters

Take the trace on \(M\) normalized, and use summed traces on matrices.
Consider
\[
  P=B_0+\sum_\lambda B_\lambda w_\lambda,\qquad
  B_\lambda\in M_{b_0,a_0}(\mathbb C),\qquad
  K=a_0+\sum_\lambda k_\lambda\operatorname{rank} B_\lambda .
\]
Each \(w_\lambda\) is a product of \(1\le k_\lambda\le k\) unitaries, each letter chosen in either algebra.
Use finite sums, \(k\ge1\), and \(R>0\) with \(\|B_0\|+\sum_\lambda\|B_\lambda\|\le R\).
Take \(J_s(P)=\frac12\mathrm t\log(P^*P+s I)\) and \(\widehat P\) the same expression with the comparison letters.
For \(s>0\),
\[
 -\frac{cK}{L}\left(1+\log^+
        \frac{k^{12}(1+R^2/s)^3}{L}\right)
  \ \le J_s(P)-J_s(\widehat P)\ \le \frac{cK}{L} .                     \tag{3}
\]
Absolute constants denoted by \(c\) may increase.
The upper comparison at zero and the common kernel convention apply as in (1).

In particular for the pairs of [C2261](Yin_C_A2261_v1.md#a-sequence-of-generating-pairs) take \(L=\lfloor m_j/8\rfloor\) once at least two.
One may use arbitrary powers in each slot, even arbitrary measurable functions of modulus one on the circle, and vary the complex coefficients.
For fixed sizes, number of slots and \(R\), the difference tends to zero whenever \(\log^+(1/s)=o(m_j)\).
For the fixed power patterns of [C2261 (1)](Yin_C_A2261_v1.md#uniform-estimates-for-powers), with its uniform constants and exponent \(\alpha>0\),
\[
  \left|J_s(P_j)-\tfrac12\mu_P(\{0\})\log s-\mathcal P(P)\right|
     \le C\left(s^{\alpha/2}+\frac{1+\log(1/s)}{m_j}\right)
               \qquad(0<s\le1),                                      \tag{4}
\]
where \(P\) in (4) denotes the free evaluation and \(P_j\) the other one.
Thus a fixed positive loss relative to the free value, after removing only the free zero mass, requires going at least exponentially deep in \(m_j\).

The order of the upper error in (3) and the need for a term growing as \(\log(1/s)/L\) for very small \(s\) are sharp in general.
The examples below have torsion.

## Argument

### A product with orthogonal powers

Apply [C1287 (3)](Yin_C_A1287_v1.md#the-cost-of-the-shared-inputs) in the free model.
The same formula for \(s\ge1\) follows by simultaneous scalar rescaling of \(A_i,s\), with \(C,H_i\) rescaled back.
It gives \(C=\widehat E((\hat T+s1)^{-1})^{-1}\in B\) and \(s1\le H_i\le C\) in \(B\) such that
\[
  H_1+H_2=C+s1,\qquad
  E((A_i+H_i)^{-1})=C^{-1},\qquad
  \ell(\hat T+s1)=\sum_i\ell(A_i+H_i)-\ell(C).
\]
Here the individual expectations and trace laws agree in the two models.
Set
\[
 \begin{split}
 R_i&=C^{-1/2}(A_i+H_i)C^{-1/2},\qquad D_i=C^{-1/2}H_i C^{-1/2},\\
 R_*&=R_1+R_2-1=C^{-1/2}(T+s1)C^{-1/2},\\
 e_i&=R_i^{-1}-1,\qquad U=D_1^{1/2} e_1 e_2 D_1^{-1/2}.
 \end{split}                                                            \tag{5}
\]
In particular \(E(e_i)=0\), \(D_1+D_2=1+s C^{-1}\), and
\[
             R_1(1-e_1 e_2)R_2=R_* .
\]
By [bounded determinant multiplicativity](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation),
\(D_s=\ell(R_*)-\ell(R_1)-\ell(R_2)=\ell(1-U)\).
Also \(a1\le C\le b1,\ R_i\le (1+\kappa)1,\ R_*^{-1}\le\kappa1\).
Thus the inverse of \(1-e_1e_2\) has norm at most \(\kappa(1+\kappa)^2\).
By similarity the spectrum of \(U\) misses the open disk of radius \(1/(4\kappa^3)\) about \(1\).

We claim
\[
           \Big\|\sum_{j=0}^N c_j U^j\Big\|_2^2\le n\sum_{j=0}^N|c_j|^2,\qquad
           \mathrm t(U^j)=0\quad(1\le j\le 2N).                       \tag{6}
\]
Each power up to \(N\) lies in a different reduced word space of length \(2j\le L\), hence they are mutually orthogonal as in [C2263 (4)](Yin_C_A2263_v1.md#influence-of-a-kernel-on-the-first-layers).
Centering gives the trace assertion even for lengths through \(4N\le2L\).
For \(i\ne h\),
\[
 E(e_iD_i e_i)
    =E(R_i^{-1}D_i R_i^{-1})-D_i
    \le 1-D_i\le D_h ,
\]
using \(R_i\ge D_i\).
In \(\|U^j\|_2^2\) compress the central pair \(e_1 D_1 e_1\) to its expectation against the remaining word starting in color two.
This compression is exact by (1) of C2263, since subtracting the expectation gives a centered alternating product of length \(4j-1\).
Bound it by \(D_2\), repeat in the opposite color, and continue until the last bound \(D_1\) cancels the outside factors \(D_1^{-1/2}\).
This proves (6).

### What the Brown measure sees

Use [HS07, Theorem 2.7](../audits/literature/HS07/Yin_U002.md#hs07-u002) with trace normalized and then multiply the Brown probability by \(n\).
For a polynomial \(f\) the Brown measure of \(f(U)\) is \(f_*\mu\), by factoring \(f-z\) and applying multiplicativity to its logarithmic potential.
All polynomial moments are finite.
Indeed [HS07, Lemma 2.20 and scaling](../audits/literature/HS07/Yin_U002.md#powers-and-reciprocals) give \(\mu\{|z|>\|U\|\}=0\) by scaling to norm at most one, with scalar operators immediate.
This also verifies the logarithmic integrability at infinity needed for the pushforward argument.
The measure vanishes off the spectrum because the potential is harmonic on the resolvent set.
Locally factor \(U-z\) at an invertible \(U-z_0\) and use the real part of the trace logarithm series for the factor near the identity.
For that series, the derivative of \(\ell(V)\) on invertible differentiable paths is \(\operatorname{Re}\mathrm t(V^{-1}V')\), by differentiating \(\tfrac12\mathrm t\log(V^*V)\) using cyclicity and the norm series of the positive logarithm after scalar rescaling.
The same expansion at infinity, compared with the scalar potential, gives
\[
  \int z^j\,d\mu=\mathrm t(U^j) \quad(j\ge1).
\]
Applying the logarithmic positive-part inequality of Lemma 2.20 to \(f(U)/r\) for each \(r>0\), then integrating with \(4r\,dr\), gives
\[
                 \int|f|^2\,d\mu\le\|f(U)\|_2^2.                      \tag{7}
\]
Here \(4\int_0^x r\log(x/r)\,dr=x^2\), so Tonelli applies.

Write \(\delta=|1-z|\), \(r=|z|\).
We obtain a localized estimate
\[
         \int\frac{1+r^{2N}}{1+N^2\delta^2}\,d\mu\le cn/N .           \tag{8}
\]
Indeed use the two polynomials \(f_a=\sum_{j=0}^{N-1}(e^{a/N}z)^j\), \(a=0,1\).
By (6) and (7) the sum of their squared norms in \(L^2(\mu)\) is at most \(cnN\).
Since
\[
 (1-e^{a/N}z)f_a=1-e^a z^N,
\]
the two right sides together have sum of squares in modulus at least \(c_0(1+r^{2N})\) for an absolute \(c_0>0\), by invertibility of the scalar two by two system.
The left multipliers have size at most \(c(\delta+1/N)\).
This proves (8), and separately \(\int r^{2N}\,d\mu\le n\) by (6) and (7).

### Averaging the logarithm series

For \(z\ne1\) set
\[
  g(z)=\log|1-z|+
      \operatorname{Re}\frac1N\sum_{k=N+1}^{2N}\sum_{j=1}^{k-1}z^j/j .
\]
Its integral equals \(D_s\) by (6).
On \(\delta\le1/N\),
\[
                       g(z)=\log(N\delta)+O(1).
\]
Indeed \(|z^j-1|\le j\delta(1+1/N)^{j-1}\), and each harmonic sum differs from \(\log N\) by a bounded amount.
On \(\delta>1/N\) we claim
\[
          |g(z)|\le \frac{c(1+r^{2N})}{N^2\min(1,\delta)^2}.           \tag{9}
\]
To see this also **outside** the unit disk, conjugate if necessary to take \(0\le\arg z\le\pi\), with \(z=0\) immediate.
Integrate from zero to \(z\) along the reverse of
\[
       t(u)=z\exp(-u+i\min(u,1)),\quad u\ge0 .
\]
The real differential of \(g\) is the real part of
\[
                    -\frac{t^N(1-t^N)}{N(1-t)^2}\,dt .
\]
Along this path \(|1-t|\ge c_0\min(1,\delta)\max(1,|t|)\).
For \(|t|\ge2\) this follows by the triangle inequality.
For the other points the angle between \(\min(u,1)\) and \(\pi+1\) gives \(|1-t|\ge c_1\min(u,1)\) by distance to a ray.
If \(u\le1,\ |t|<2\), then \(|z|\le 2e\) and \(|z-t|\le c u\), giving the bound by the triangle inequality again.
Since \(|t'|\le2|t|\), integration of \(|t|^N+|t|^{2N}\) in \(u\) now gives (9).

Integrate (9) with (8) on \(1/N<\delta\le1\) and with the separate \(2N\)-th moment bound on \(\delta>1\).
The result is \(O(n/N)\).
Together with (8) inside the small disk this proves (2).
That disk meets the Brown measure only where \(\delta\ge1/(4\kappa^3)\).
Its logarithmic integral therefore lies between \(-(cn/N)\log^+(4\kappa^3/N)\) and zero.
This proves (1), including the limiting versions by monotone convergence with a fixed upper bound.

### Keeping the logarithm in a linear system

Divide the matrix by \(\max(R,\sqrt s)\) and \(s\) by the square of that number.
The difference of the two regularized logarithms is unchanged.
For this paragraph the new coefficient norm sum is at most one and the new \(s\) lies in \((0,1]\).

Discard zero coefficients and factor each nonconstant coefficient \(B_\lambda=C_\lambda D_\lambda'\) through its rank by a singular value decomposition with
\[
  \|C_\lambda\|^2=\|B_\lambda\|/(2k),\qquad
  \|D_\lambda'\|^2=2k\|B_\lambda\|.
\]
Write \(w_\lambda=u_{\lambda,k_\lambda}\cdots u_{\lambda,1}\).
Introduce one vector of size \(\operatorname{rank} B_\lambda\) per letter, with residuals
\[
   y_{\lambda,1}-u_{\lambda,1}D_\lambda' x,\qquad
   y_{\lambda,j}-u_{\lambda,j}y_{\lambda,j-1}\quad(2\le j\le k_\lambda).
\]
Collect them as \(v=Yy-Fx\).
Here \(Y\) is unit lower triangular, \(\|Y\|\le2,\ \|Y^{-1}\|\le k\) by the finite geometric series and \(\|F\|\le\sqrt{2k}\).
Let \(Gy=\sum_\lambda C_\lambda y_{\lambda,k_\lambda}\).
Then
\[
  P=B_0+G Y^{-1}F,\quad
  V=G Y^{-1},\quad
  H=VV^*=\sum_\lambda k_\lambda C_\lambda C_\lambda^*\le I/2 .
\]
Indeed each residual has its own column in \(V\), with a unitary suffix acting on that coordinate, and no two paths share such a column.

Take the stack
\[
  (x,y)\longmapsto
     \big(v,\ (I-H)^{-1/2}(B_0x+Gy),\ \sqrt s\,x\big).
\]
All rows separate between the two algebras and scalar rows can go to either.
The trace logarithm of its Gram is exactly
\[
             \mathrm t\log(I-H)^{-1}+\mathrm t\log(P^*P+s I).         \tag{10}
\]
To see this use the change from \((x,y)\) to \((x,v)\), of determinant one.
The weighted middle output now uses \(Px+Vv\).
With \(W=(I-H)^{-1}\), the lower diagonal block in the new Gram is \(I+V^*WV\), whose log determinant equals that of \(I+W^{1/2} H W^{1/2}=W\) by polar decomposition.
Its Schur complement is \(P^*P+s I\) since
\[
 W-WV(I+V^*WV)^{-1}V^*W=(W^{-1}+VV^*)^{-1}=I .
\]
These eliminations use determinant multiplicativity and unit triangular factors, each of determinant one by writing it as a product of elementary shears.
A shear is conjugate to its inverse by a sign and hence has determinant one.

In both models the Gram is at most \(c k I\) by the displayed norm bounds and \(\|G\|\le1\).
An output of norm \(d_0\) gives \(\|x\|\le d_0/\sqrt s\) and
\(\|y\|\le k(d_0+\sqrt{2k}\,d_0/\sqrt s)\), so the Gram is at least \(c_0 s k^{-3}I\).
Apply (1) at zero to the two parts of this stack, with input size \(K\) and \(\kappa\le c k^4/s\).
The scalar first term of (10) cancels.
Restoring the original scale gives (3).
The case without nonconstant terms is immediate.

### Powers and examples

The final paragraph of [C2263](Yin_C_A2263_v1.md#removing-auxiliary-variables) verifies (1) there over the scalar base for the required \(L\) on the C2261 pairs.
For the fixed power patterns the free positive singular law has cumulative bound \(C t^\alpha\) with \(0<\alpha\le1\), as used in [C2261](Yin_C_A2261_v1.md#uniform-estimates-for-powers).
Integrating \(\tfrac12\log(1+s/t^2)\) over that law costs at most \(C' s^{\alpha/2}\).
Indeed integrate the cumulative bound against \(s/(t(t^2+s))\,dt\) and rescale \(t=\sqrt s\,v\).
This gives (4) by (3), with constants uniform over the exponents.

Finally take the dihedral pair \(u,v\) in [the example of C2263](Yin_C_A2263_v1.md#splitting-at-the-free-kernel), with \(d=L+1\).
The law of \(uv\) is uniform on the \(d\)-th roots of unity and the free comparison has Haar law.
For \(P=1-\xi uv\), \(|\xi|=1\), take \(0<\rho<1\) with \(\rho+\rho^{-1}=2+s\).
Since \(2+s-2\operatorname{Re} z=\rho^{-1}|1-\rho z|^2\) on the circle, the difference in (3) is
\[
                       d^{-1}\log|1-\rho^d\xi^d| .
\]
This follows by the product over roots of unity and the zero circle average of \(\log|1-\rho z|\) by its convergent series.
For \(\xi^d=-1\) it tends to \((\log 2)/d\) at zero.
For \(\xi=1\) and \(\log(1/s)/\log d\to\infty\) as \(d\to\infty\), \(1-\rho\sim\sqrt s\), whence the difference is asymptotic to \(-\log(1/s)/(2d)\).
This proves the stated sharpness and leaves the unshifted lower bound for torsion-free groups open.

## Current assessment

[Selected decision](#decision-reviewed-local-logarithms)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T06:08 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both determinant comparisons, local Brown integral, application to changing markings and sharp orders. |
| argument | [Argument](#argument) | Centered product, polynomial estimates and spiral integral, weighted elimination, scale bounds and examples. |
| dependency | [C1287](Yin_C_A1287_v1.md#decision-reviewed-path-bound) | Formula (3) for the comparison sum at positive shifts over any tracial base. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Bounded determinant multiplicativity, including singular factors. |
| dependency | [HS07 potential](../audits/literature/HS07/Yin_U002.md#hs07-u002) | Theorem 2.7 for the Brown probability and logarithmic potential. |
| dependency | [HS07 inequality](../audits/literature/HS07/Yin_U002.md#powers-and-reciprocals) | Positive logarithms in Lemma 2.20 and scaling. |
| dependency | [C2263](Yin_C_A2263_v1.md#decision-reviewed-finite-freeness) | Hypotheses, orthogonality of reduced words, cyclic algebra test and dihedral example. |
| dependency | [C2261](Yin_C_A2261_v1.md#decision-reviewed-free-restrictions) | Markings, absence of short relations of powers and uniform free singular tail in the proof of (1). |

### Decision reviewed-local-logarithms

| Field | Value |
| --- | --- |
| date | 2026-12-29T06:11 |
| status | proved |
| reason | I accept (1)–(4) after R2231. The local Brown integral isolates the only term that can exceed the stated error. Weighted elimination gives exactly the desired Schur complement. The unshifted lower bound remains open, and the sharp examples use torsion. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both determinant comparisons, local Brown integral, application to changing markings and sharp orders. |
| argument | [Argument](#argument) | Centered product, polynomial estimates and spiral integral, weighted elimination, scale bounds and examples. |
| dependency | [C1287](Yin_C_A1287_v1.md#decision-reviewed-path-bound) | Formula (3) for the comparison sum at positive shifts over any tracial base. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Bounded determinant multiplicativity, including singular factors. |
| dependency | [HS07 potential](../audits/literature/HS07/Yin_U002.md#hs07-u002) | Theorem 2.7 for the Brown probability and logarithmic potential. |
| dependency | [HS07 inequality](../audits/literature/HS07/Yin_U002.md#powers-and-reciprocals) | Positive logarithms in Lemma 2.20 and scaling. |
| dependency | [C2263](Yin_C_A2263_v1.md#decision-reviewed-finite-freeness) | Hypotheses, orthogonality of reduced words, cyclic algebra test and dihedral example. |
| dependency | [C2261](Yin_C_A2261_v1.md#decision-reviewed-free-restrictions) | Markings, absence of short relations of powers and uniform free singular tail in the proof of (1). |
| review | [R2231](../audits/reviews/Yin_R_A2231_v1.md#finding) | Independent inspection of the whole proof, both sharp orders and the recorded interfaces of all inputs. |
