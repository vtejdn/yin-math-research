---
author: Yin
---
# A variational formula for the determinant using the order of a difference of logarithms

For an injective contraction in a diffuse finite factor, multiply on the right by a boundedly invertible positive operator.
The largest downward shift that can be forced everywhere in the logarithm of the modulus is the negative trace logarithm of the contraction.
The statement includes infinite loss.
A bound on the logarithm of the condition number of the right multiplier gives two quantitative comparisons with the truncated loss, with constants independent of the factor.

I obtained the formula for Yin on 24 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).

## Statement

Let \((M,\tau)\) be a diffuse finite factor with tracial state, \(X\in M\) an injective contraction, and \(L(Z)=\log|Z|\) for affiliated units.
Use
\[
  I_T(X)=\tau\min(TI,-L(X)),\qquad h=-\log\|X\|.
\]
For \(S\ge0\), let \(w_X(S)\) be the supremum of \(z\ge0\) such that
\[
     L(XY)\le L(Y)-z I
       \quad\text{for some }Y\in M,\qquad e^{-S}I\le Y\le I.         \tag{1}
\]
The order is in the selfadjoint part of the affiliated algebra.
Scaling \(Y\) by a positive constant leaves the relative inequality unchanged, so the restriction on \(Y\) is a bound \(e^S\) on its condition number.

For all \(S\ge0\),
\[
         w_X(S)\le I_{S+w_X(S)}(X)\le I_{2S+h}(X).                   \tag{2}
\]
For every \(0<\delta<1/2\) there is an absolute
\(C_\delta\le C\delta^{-1}(1+\log(1/\delta))\) such that for every \(T>0\),
\[
             w_X(C_\delta T)\ge I_T(X)-\delta\max(1,I_T(X)).         \tag{3}
\]
In (3) one may use \(Y\) with finitely many geometrically spaced eigenvalues on projections of equal trace.
In particular
\[
           \boxed{\quad\sup_{S\ge0} w_X(S)=-\tau L(X).\quad}         \tag{4}
\]
The supremum is unchanged if arbitrary positive affiliated units are allowed in (1) without the condition number bound.

For \(X\) boundedly invertible in \(M\), the two-sided approximation
\[
   \inf_{Y>0,\ Y,Y^{-1}\in M}
           \|L(XY)-L(Y)-\tau(L(X))I\|=0                             \tag{5}
\]
also holds.

## Argument

### Necessary bounds

For \(Y\) as in (1), the upper edge of the spectrum of \(L(XY)\) is \(\log\|XY\|\ge\log\|X\|-S\).
Thus \(z\le S+h\).
The order inequality gives domination of upper spectral tails, as in [C1681](Yin_C_A1681_v1.md#removing-the-bounds), and \(0\le-L(Y)\le SI\).
Consequently
\[
   \tau(-L(Y))+z\le I_{S+z}(XY)
                 \le I_{S+z}(X)+\tau(-L(Y)),
\]
using [C1328 (1)](Yin_C_A1328_v1.md#statement) for the upper bound when \(S+z>0\).
The case \(S+z=0\) is immediate.
Taking a supremum gives (2) by continuity in the cutoff.
The set is nonempty since \(Y=I,\ z=0\) works.
For any affiliated right unit satisfying the order inequality, [C1681 (2)](Yin_C_A1681_v1.md#statement) gives \(z\le-\tau L(X)\) with no assumption on \(L(Y)\).

### Equal trace pieces

For \(H=\min(TI,-L(X))\) and any integer \(n\ge1\), partition the identity into \(n\) projections \(P_j\) of trace \(1/n\) reducing \(H\), arranged in increasing spectral order.
Cut at quantiles and divide atoms as necessary.
Indeed each nonzero corner admits projections of any intermediate trace.
In the absence of minimal projections repeated splitting and taking the smaller piece gives arbitrarily small nonzero traces.
A maximal subprojection of trace at most the desired value then has exactly that trace, by normality on increasing chains and another small piece in the complement if necessary.
For each \(P_j\), let \(d_j,D_j\) be the lower and upper spectral edges of \(H\) there.
Then \(\sum_j(D_j-d_j)\le T\) and
\[
               I_T(X)-T/n\le a:=n^{-1}\sum_j d_j\le I_T(X).
\]
Put \(X_0=\sum_j e^{-d_j}P_j\).
By the spectral construction \(|X|^2\le X_0^2\).
Consequently \(L(XY)\le L(X_0Y)\) for boundedly invertible \(Y\), by congruence and operator monotonicity of the logarithm.
For this use of monotonicity add \(\epsilon I\) to the positive products, integrate the order of the resolvents, and let \(\epsilon\downarrow0\) in measure as in C1681.

By [comparison of equal trace projections](../audits/literature/AP18/Yin_U004.md#ap18-u004), partial isometries from \(P_1\) to \(P_j\) yield matrix units with these diagonal projections, by multiplying each isometry by the adjoint of the other.
In this unital matrix algebra apply [C1682](Yin_C_A1682_v1.md#statement) to \(X_0\) with tolerance \(\delta/2\).
Use
\[
          u=\max(1,I_T(X)),\qquad n=\lceil 2T/(\delta u)\rceil,\qquad
          l=C_1(1+a+\log(2/\delta)).
\]
The right multiplier \(Y\) has largest eigenvalue one and logarithmic condition number
\[
          (n-1)l\le\frac{2T}{\delta u}C_1(1+a+\log(2/\delta))
                       \le C_\delta T
\]
with the stated bound on \(C_\delta\).
The estimate of C1682 gives \(L(XY)-L(Y)\le -(1-\delta/2)a I\).
Since \(T/n\le\delta u/2\) and \(a\le u\), this proves (3).
Let \(T\to\infty\) and then \(\delta\downarrow0\) to obtain (4) and its affiliated version.

### Two-sided approximation

If \(X\) is boundedly invertible, take \(T>0\) with \(-L(X)\le TI\), so \(H=-L(X)\).
Keep \(n\) large and refine each \(P_j\) by spectral intervals of \(H\) of width at most \(\eta>0\).
There is a common subdivision into finitely many pieces \(P_{j,k}\) with traces independent of \(j\) for each fixed \(k\), still reducing \(H\) with width at most \(\eta\).
Indeed take the union of the subdivision points in the ordered trace intervals \([0,1/n]\) for all \(j\) and split further by quantiles within the pieces, again dividing atoms if needed.
Omit zero lengths.

For each \(k\), put matrix units on the \(P_{j,k}\) over all \(j\).
Replace \(H\) on each piece by its lower edge to obtain \(H_0\).
In each matrix block the mean \(a_k\) of these edges differs from \(\tau H\) by at most \(T/n\), since both numbers are between the means of \(d_j,D_j\).
Apply C1682 in each block to \(e^{-H_0}\) with sufficiently small relative tolerance to make the absolute error at most \(\eta\) in every block, possible since \(0\le a_k\le T\).
Take the direct sum \(Y\) of the resulting positive invertibles.
It has bounded inverse as there are finitely many blocks.
The inequalities
\[
         e^{-2\eta}e^{-2H_0}\le |X|^2\le e^{-2H_0}
\]
and the same logarithmic order argument show that
\(\|L(XY)-L(Y)-\tau(L(X))I\|\le 2\eta+T/n\).
This gives (5).

## Current assessment

[Selected decision](#decision-reviewed-logarithmic-shift)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T14:15 |
| status | open |
| reason | The order implication at a finite cutoff, the dimension and spacing choices, and the common refinement await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Recovery of the full negative trace logarithm as the optimal shift in operator order, quantitative bounds with a condition number budget, and norm approximation of the constant for boundedly invertible inputs. |
| argument | [Argument](#argument) | Use truncated subadditivity for necessity, apply the geometric finite matrix construction on equal trace spectral quantiles, and refine those quantiles for a two-sided estimate. |
| dependency | [C1328](Yin_C_A1328_v1.md#decision-reviewed-complementary-losses) | Subadditive truncated absolute logarithmic integral. |
| dependency | [C1681](Yin_C_A1681_v1.md#decision-reviewed-relative-logarithm) | Relative trace for arbitrary right factors, spectral order and limits in measure. |
| dependency | [C1682](Yin_C_A1682_v1.md#decision-initial) | Uniform finite matrix approximation with geometrically spaced singular values. |
| dependency | [AP18, U004](../audits/literature/AP18/Yin_U004.md#ap18-u004) | Equivalence of projections with equal trace in a factor. |

### Decision reviewed-logarithmic-shift

| Field | Value |
| --- | --- |
| date | 2026-12-24T14:21 |
| status | proved |
| reason | I accept the proof after checking the cutoff under the shift, the quantile partition including its last atom and the common refinement. The accepted finite matrix estimate in C1682 supplies the input left conditional in R1643. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Recovery of the full negative trace logarithm as the optimal shift in operator order, quantitative bounds with a condition number budget, and norm approximation of the constant for boundedly invertible inputs. |
| argument | [Argument](#argument) | Use truncated subadditivity for necessity, apply the geometric finite matrix construction on equal trace spectral quantiles, and refine those quantiles for a two-sided estimate. |
| dependency | [C1328](Yin_C_A1328_v1.md#decision-reviewed-complementary-losses) | Subadditive truncated absolute logarithmic integral. |
| dependency | [C1681](Yin_C_A1681_v1.md#decision-reviewed-relative-logarithm) | Relative trace for arbitrary right factors, spectral order and limits in measure. |
| dependency | [C1682](Yin_C_A1682_v1.md#decision-reviewed-geometric-spacing) | Uniform finite matrix approximation with geometrically spaced singular values. |
| dependency | [AP18, U004](../audits/literature/AP18/Yin_U004.md#ap18-u004) | Equivalence of projections with equal trace in a factor. |
| review | [R1643](../audits/reviews/Yin_R_A1643_v1.md#finding) | Independent inspection of the full variational claim with C1682 as input. |
