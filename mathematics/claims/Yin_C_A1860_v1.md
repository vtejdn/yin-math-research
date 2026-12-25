---
author: Yin
---

# Less than one thirty-ninth near zero for a common central power

When \(a^3=b^2\), the three spectral branches of \(a\) give much more than the earlier mass bound of one sixth at zero.
Together with short words in the quotient and the exchange forced by the kernel, they bound the full singular mass below an explicit positive threshold.

I obtained the estimates on 25 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
They use [C9 v9](Yin_C_A0009_v9.md#small-singular-values-at-the-other-positive-eight-cycle), [C1858](Yin_C_A1858_v1.md#statement), [C1859](Yin_C_A1859_v1.md#statement) and the [integer enclosures of J19](../computations/programs/Yin_J_A0019/readme.md).

## Statement

Let \(a,b\) belong to any torsion-free group with \(a^3=b^2\).
For \(T=1+a\pm b\), the regular singular distribution with probability trace satisfies
\[
           \mu_{|T|}(\{0\})<\frac{253}{10000},\qquad
           \mu_{|T|}([0,10^{-10}])<\frac1{39}.                       \tag{1}
\]
In particular its regular rank exceeds \(9747/10000\).
This does not settle injectivity or logarithmic integrability in general.

## Argument

Work in \(G=\langle a,b\rangle\) by right coset decomposition.
If \(a^3=1\) then \(a=b=1\) and (1) holds.
Otherwise \(1,a,b\) are distinct, so \(\tau(|T|^2)=3\).
If \(G/G''\) is infinite then [C1858](Yin_C_A1858_v1.md#statement) gives injectivity and \(\tau\log|T|\ge0\).
For \(s>0\),
\[
                \log s\le \frac{\log3-1}{2}+\frac{s^2}{6}.
\]
The right side is positive and has integral \((\log3)/2\).
Use it above \(10^{-10}\) and use \(-10\log10\) below and at that point.
The mass in (1) is at most \(\log3/(20\log10)<1/39\), since \(3^{39}<10^{20}\).

Suppose henceforth that \(G/G''\) is finite.
Use \(\theta,A,B,E_j,u,v,C,R,P,\Lambda\) and the thirteen strings of [C1859](Yin_C_A1859_v1.md#statement), always with \(T=1+a-r\), \(r=\pm b\).
The measure on angles is \(d\theta/(2\pi)\).
First we prove a bound for the exact recursion, without any requirement that the numbers put into it arise from a kernel.
Then we estimate the error of using that recursion on a small spectral interval.

### A finite upper sum

Divide \([0,\pi/2]\) into \(N=2048\) equal cells numbered \(0,\ldots,N-1\).
Write \(F_s\) for the matrices of [C1859 (2)](Yin_C_A1859_v1.md#statement) with arbitrary inputs \(|x_s|\le1\).
In each interior cell \(k=1,\ldots,N-2\), choose nonnegative real weights \(w_{ij}\) summing to one and test matrices \(L_s\).
Set
\[
  Q_w(F)= 3\sum_i w_{ii}+9\sum_{s,i,j}w_{ij}|F_s(i,j)|^2 .
\]
There are choices and cell constants \(b_k\ge3\) such that throughout the respective cells
\[
    \max(3,Q_w(F))\ge b_k,\qquad
    \frac1{2N}\sum_{k=0}^{N-1}\frac1{b_k}<\frac{253}{10000},
                     \qquad b_0=b_{N-1}=3.                          \tag{2}
\]
Here the factor \(1/(2N)\) accounts for both signs of the angle, since reflection and the index permutation of C1859 give the same bounds on the reflected cells.

To verify this, use the bilinear pairing \([M,F]=\sum_{ij}M_{ij} F_{ij}\).
Start with \(M_s(i,j)=w_{ij}\overline{L_s(i,j)}\).
By the square of \(F_s(i,j)-L_s(i,j)\) in modulus,
\[
 Q_w(F)\ge 3\sum_i w_{ii}-9\sum_{s,i,j}w_{ij}|L_s(i,j)|^2
                      +18\operatorname{Re}\sum_s [M_s,F_s].
\]
Process strings in decreasing order of length.
Record \(c_s=[M_s,R]\) with the current matrix, as the coefficient of \(x_s\).
For a nonempty string, add
\[
  (C\Lambda^{s_1})^{\mathsf T} M_s
      \ \text{ to }\ M_{{}^-s},\qquad
  R^{\mathsf T}M_s(\Lambda^{s_m} C)^{\mathsf T}
      \ \text{ to }\ M_{s^-},
\]
where \(m\) is its length.
These are exactly the two terms from substituting [C1859 (2)](Yin_C_A1859_v1.md#statement) in the pairing, with ordinary transposes.
The last real part in the previous display is therefore bounded below by
\[
              \operatorname{Re}[M_\varnothing,C]-\sum_s|c_s| .
\]
This eliminates all unknowns simultaneously.

### Integer enclosures

[J19](../computations/programs/Yin_J_A0019/main.py) rounds each resulting lower bound down in units \(1/S\) with \(S=10^{20}\), takes its maximum with three and rounds the reciprocal up in the same units.
The [floating point search](../computations/programs/Yin_J_A0019/search.py) only supplies candidate weights and tests as integers in these units.
The [verifier](../computations/programs/Yin_J_A0019/enclose.py) checks the weights and uses integer arithmetic thereafter.
No claim of optimality is needed.

Here are the error rules for the entire cell.
Write \(\theta=\pi(2k+1+y)/(4N)\), \(-1\le y\le1\).
An enclosure of a complex scalar \(f\) has integer entries \(a,b,c,d,e\) with
\[
       S f=a+ib+(c+id)y+\epsilon,\qquad
       |\operatorname{Re}\epsilon|+|\operatorname{Im}\epsilon|\le e .
\]
* For a product of two enclosures use the constant and linear terms only.
  Write \(L_i=|c_i|+|d_i|\), \(D_i=|a_i|+|b_i|+L_i+e_i\).
  The discarded part before rescaling is bounded by
  \(L_1 L_2+e_1 D_2+e_2(D_1-e_1)\) by submultiplicativity of the displayed norm.
  Divide by \(S\) rounding this error up, and add four to cover flooring the four coefficients.
  Division by a positive integer uses the same four rounding allowances.
  Sums, conjugates and real parts use the triangle inequality.
* For a positive real \(f\) and a proposed real affine \(g\) for its inverse, bound \(|g-1/f|\) by \(|1-fg|\) divided by a checked positive lower bound for \(f\).
  For the square root use \(|g^2-f|\) divided by a checked positive lower bound for \(g\), since \(g+\sqrt f\ge g\).
  All radicands are nonnegative by [C1859 (1)](Yin_C_A1859_v1.md#statement) or are the constant three.
* Use \(\pi\) within \(1/S\) of \(314159265358979323846/S\).
  For example this follows by bounding each arctangent in
  \(16\arctan(1/5)-4\arctan(1/239)\) between its first sixteen and seventeen alternating partial sums.
  This expression is \(\pi\) by the tangent addition formula, since twice doubling the first angle gives tangent \(120/119\) and subtracting the second angle gives \(\pi/4\) in the first quadrant.
  Evaluate \(r_0=e^{i\theta/6}\) by its Taylor polynomial through degree eighteen.
  Since \(\theta/6<1/3\), the absolute sum of omitted monomial norms is at most \(2/(3^{19}19!)<1/S\).
  Use \(\omega=(-1+i\sqrt3)/2\), the real parts of \(r_0^3,r_0^5\omega^j\) for the cosines, and \(v_j=(\overline{r_0^3}+\omega^j\overline{r_0})u_j\).
  The sum of the two projections in [C1859 (1)](Yin_C_A1859_v1.md#statement) is \(I-R\).
* A lower bound for the scaled real part is \(a-|c|-e\).
  For the scaled modulus use \(D_i\) as above.

All 2046 interior cells gave bounds greater than three before the maximum.
The sum in (2), after rounding the reciprocals up, was bounded by
\[
        \frac{10344920768325561467758}{409600000000000000000000}
                      <\frac{253}{10000}.
\]
This proves (2).
For the kernel, [C1859 (3)](Yin_C_A1859_v1.md#statement) bounds the conditional density by \(1/b_k\), using also any diagonal test to give the bound \(1/3\).
Integration proves the first inequality of (1).

### Small positive singular values

Take \(h=10^{-10}\), \(p=1_{[0,h]}(|T|)\), and let \(d=E(p)\) with the [conditional trace of C1859](Yin_C_A1859_v1.md#conditional-trace).
By [C9 v9 (3)–(4) and the ensuing polar decomposition](Yin_C_A0009_v9.md#small-singular-values-at-the-other-positive-eight-cycle), \(d=0\) outside \(|\theta|\le\pi/2+4\pi h\) and \(d\le1/3\) everywhere, up to null sets.
For the latter apply the same partition by largest \(t_j\) on any central measurable subset.
On the interior cells of either sign,
\[
           \|pE_jp-t_jp\|\le3h,\qquad
           t_j\ge 1/(16N^2).
\]
The norm estimate uses \(\cos(\theta/2)\ge1/\sqrt2\).
For positive \(\theta\) here, \(t_1\ge1/3\), and
\[
  t_0=\frac{2\sin(2\theta/3)\sin(\theta/6)}{3\cos(\theta/2)}
      \ge\frac{8\theta^2}{27\pi^2},\qquad
  t_2=\frac{2\sin((\pi-2\theta)/3)\sin((2\pi-\theta)/6)}{3\cos(\theta/2)}
      \ge\frac{2}{9N}
\]
by the chord bound for sine, since both \(\theta,\pi/2-\theta\ge\pi/(2N)\).
For negative angles interchange \(t_1,t_2\).

On these central cuts \(3h<1/(16N^2)\).
Take \(V_j\) to be the polar part of \(E_jp\).
Then \(V_i^*V_j=1_{\{i=j\}}p\), \(AV=V\Lambda\), and
\[
         \|E_jp-u_jV_j\|\le 3h\,(4N)=12Nh
\]
by taking square roots on the range of \(p\) and dividing the difference of squares by at least \(u_j\).
These errors have orthogonal ranges.
Summing and then using coefficients of modulus at most two and \(\|Tp\|\le h\) gives
\[
             \|Vu-p\|\le21Nh,\qquad \|Vv-Bp\|\le43Nh .
\]
Thus \(BVP-VC\) has norm at most \(64Nh\) on each of the two columns \(u,v\) and vanishes on the complementary line.
The column matrix \((u,v)\) has least singular value \(\sqrt{1-\rho}\).
Consequently
\[
              \|BVP-VC\|\le64Nh\sqrt{2/(1-1/\sqrt2)}
                         <170Nh=:\eta .
\]

### Stability of the recursion

Where \(d>0\), use \(H_s(i,j)=E(V_i^*W_s V_j)/d\) as in [C1859](Yin_C_A1859_v1.md#word-compressions).
These are still contractions and the nine Bessel inequalities still hold with \(H_s\), since the columns have unchanged Gram matrix, eigenvalues and initial projection.
In the formulas for \(P H_s,H_s P\), replacing the exact exchange by its estimate above costs at most \(\eta\) in each operator norm.
Indeed for a constant column \(k\) the error \(Y=(BVP-VC)k\) satisfies \(Y=Yp\) and \(Y^*Y\le\eta^2\|k\|^2p\).
Pairing it with a unitary translate of \(Vl\) and using conditional Cauchy-Schwarz gives an error at most \(\eta\|k\|\|l\|\) after division by \(d\).
This also applies at the other end by taking adjoints.

Take \(R H_s R=x_s R\) and generate \(F_s\) by the exact recursion with these \(x_s\).
At length zero \(\|F_s-H_s\|\le2\eta\).
At length \(m>0\) the maximum error is at most \(2\eta\) plus twice the preceding maximum, by the two contraction products and the identical \(R,R\) corner.
The four error bounds are therefore \(2,6,14,30\) times \(\eta\).
The triangle inequality for the weighted Euclidean norm defining \(\sqrt{Q_w}\) now gives
\[
  \left|\sqrt{Q_w(F)}-\sqrt{Q_w(H)}\right|
       \le 3\eta\sqrt{2^2+2\cdot6^2+4\cdot14^2+6\cdot30^2}
       < 1/120 .
\]
Since \(1/d\ge\max(3,Q_w(H))\), (2) gives
\[
        1/\sqrt d\ge\sqrt{b_k}-1/120,\qquad
        d\le\frac{101}{100 b_k}
\]
using \(b_k\ge3\).
The final bound holds also on the two boundary cells of each sign by \(d\le1/3\).
The extra angular region outside the half-circle contributes at most \(4h/3\).
Integration thus gives a total strictly less than
\[
            \frac{101}{100}\frac{253}{10000}+\frac{4h}3
                <\frac1{39},
\]
as required.

## Current assessment

[Selected decision](#decision-reviewed-common-power-mass)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-25T04:28 |
| status | open |
| reason | The whole-cell certificate and the quantitative perturbation await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Explicit bounds at zero and throughout the interval through ten to the negative tenth power. |
| argument | [Argument](#argument) | Angular dual estimates with integer enclosures and perturbation through four layers of alternating words. |
| dependency | [C9 v9](Yin_C_A0009_v9.md#decision-reviewed-one-fifth) | Approximate compression, angular support and local one-third bound. |
| dependency | [C1858](Yin_C_A1858_v1.md#decision-reviewed-central-words) | Ordinary logarithm for infinite metabelianization and separation of the word family. |
| dependency | [C1859](Yin_C_A1859_v1.md#decision-reviewed-nine-tests) | Conditional Bessel inequalities, exchange and exact recursion. |
| dependency | [J19](../computations/programs/Yin_J_A0019/readme.md) | [Upper sum](../computations/programs/Yin_J_A0019/main.py) and [integer verification](../computations/programs/Yin_J_A0019/enclose.py) of the candidates from the [numerical search](../computations/programs/Yin_J_A0019/search.py). |

### Decision reviewed-common-power-mass

| Field | Value |
| --- | --- |
| date | 2026-12-25T04:32 |
| status | proved |
| reason | I accept both strict bounds after checking the whole-cell integer enclosures, the margin in the perturbation inequality and the independent reproduction of both resolutions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Explicit bounds at zero and throughout the interval through ten to the negative tenth power. |
| argument | [Argument](#argument) | Angular dual estimates with integer enclosures and perturbation through four layers of alternating words. |
| dependency | [C9 v9](Yin_C_A0009_v9.md#decision-reviewed-one-fifth) | Approximate compression, angular support and local one-third bound. |
| dependency | [C1858](Yin_C_A1858_v1.md#decision-reviewed-central-words) | Ordinary logarithm for infinite metabelianization and separation of the word family. |
| dependency | [C1859](Yin_C_A1859_v1.md#decision-reviewed-nine-tests) | Conditional Bessel inequalities, exchange and exact recursion. |
| dependency | [J19](../computations/programs/Yin_J_A0019/readme.md) | [Upper sum](../computations/programs/Yin_J_A0019/main.py) and [integer verification](../computations/programs/Yin_J_A0019/enclose.py) of the candidates from the [numerical search](../computations/programs/Yin_J_A0019/search.py). |
| review | [R1823](../audits/reviews/Yin_R_A1823_v1.md#finding) | Independent inspection of both signs, all cells, angular reduction, perturbation and conclusion. |
