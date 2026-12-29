---
author: Yin
---

# Entropy in five coordinates and the sign for a stack on two free factors

The two-coordinate estimate of [C2415](Yin_C_A2415_v1.md#statement) leaves room to discard a short lattice direction in the next three dimensions.
One must count the logarithm of the projection in that operation.
In a metric nearly minimizing the height expression it contributes at least \(-\log(1-r/n)\) up to a vanishing error, where \(r\) is the rank on \(n\) coordinates.
We prove the resulting inequality under intersection tests on **rational** subspaces alone.

## Statement

For a discrete group \(J\) assume \(D(J)\), the nonnegative omitted-zero logarithm \(\mathcal P\) for integral square matrices over \(J\), and integral ranks of matrices over \(\overline{\mathbb Q}J\).
Use left convolution, regular traces summed on matrix diagonals, real scalar metrics and the actual star-regular closure \(R\) of \(\mathbb QJ\) in the affiliated algebra.
All subspace operations use closed images.
Let \(h\) be any height of [C676, condition 2](Yin_C_A0676_v1.md#statement).
For a subspace \(P\) over \(R\) on \(n\ge1\) coordinates write \(r=d(P)\) for its trace dimension, \(\rho=r/n\), and for real positive definite \(B\) put
\[
  J_B(P)=2h(P)+\ell_P(B),\qquad
  \ell_P(B)=\mathrm t_P\log(PBP|_P).
\]
Here \(P\) also denotes its projection and \(\mathrm t_P\) is the inherited trace.
Write \(H(p)=-p\log p-(1-p)\log(1-p)\) with \(0\log0=0\).

For every \(n\le5\), assume
\[
                d(P\cap V)\le \rho\dim V
                    \quad(V\text{ rational scalar}).                \tag{1}
\]
A rational subspace of the coordinate space is extended to the complex numbers and amplified on the group Hilbert space.
Then for every \(B\)
\[
 \boxed{\quad    J_B(P)-\rho\log\det B\ge\tfrac n2 H(\rho). \quad}  \tag{2}
\]
There are the following improvements, with \(s=\min(r,n-r)>0\).
The right side may be replaced by
\[
 \begin{array}{c|c|c}
       n&s&\text{lower bound}\\ \hline
       2,3,4,5&1& L_n=\log n-\displaystyle\sum_{j=3}^n
                                       \frac{j-2}{j(j-1)}\log 2\\
       4&2& L_3+\tfrac23\log 2\quad\text{if (1) is strict on proper nonzero spaces}\\
       5&2& \log(20/3)-\tfrac3{10}\log 2 .
 \end{array}                                                       \tag{3}
\]
The lower bound for \(s=1\) in two coordinates equals the right side of (2).

Now take two groups \(J_1,J_2\) satisfying the hypotheses separately.
On \(G=J_1*J_2\), let
\[
    T(z_1,z_2,x)=(X_1z_1+Y_1 x,\ X_2z_2+Y_2 x),
                       \qquad X_i,Y_i\text{ over }\mathbb ZJ_i .
\]
The numbers of private coordinates \(z_i\) and of equations are arbitrary and finite.
For at most **five** common coordinates \(x\),
\[
                  \mathcal P_G(T)\ \ge\
           \sum_{i=1}^2\big(\mathcal P_{J_i}(X_i)-h_i(R_i)\big)\ge0,
                   \qquad R_i=\overline{\operatorname{im}}X_i,      \tag{4}
\]
for any heights \(h_i\) on the factors.
The claim includes singular matrices.
It does not require the determinant sign or integral ranks on \(G\).

## Argument

### Subspaces, quotients and complements

Projection traces over \(R\) are integers by [C399 v4](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures).
The height inequalities for a unimodular integer change of basis and its inverse leave \(J_B(P)\) unchanged when transforming \(P,B\) together, by [C692 (7)](Yin_C_A0692_v1.md#changing-the-inner-product).
For a rational \(V\), choose an integer basis starting with a basis of \(V\cap\mathbb Z^n\), as in [C692 (11)–(12)](Yin_C_A0692_v1.md#a-subspace-and-its-quotient).
Use those coordinates.
Denote by \(B_0\) the metric on \(V\), by \(B_1\) the quotient metric on the remaining coordinates and by \(\pi\) the projection to those coordinates.
The latter map from metric \(B\) to \(B_1\) is contractive.
Putting \(P_0=P\cap V,\ P_1=\pi P\), C692 (7) gives
\[
             J_B(P)\ge J_{B_0}(P_0)+J_{B_1}(P_1),\qquad
                        \det B=\det B_0\det B_1 .                    \tag{5}
\]
If equality holds in (1) on a proper nonzero \(V\), the two pieces satisfy (1) with the same \(\rho\).
For a subspace of the quotient, take its full preimage and subtract \(d(P_0)\) from the intersection dimension.
Indeed preimages and images here can be computed on affiliated columns, or by the dimension formula comparing the images in the quotient and its further quotient.
Thus the two smaller instances of (2) give (2) on \(P\).

Condition (1) is invariant under replacing \(P,\rho\) by \(P^\perp,1-\rho\).
In fact \(d(P^\perp\cap V)=\dim V-r+d(P\cap V^\perp)\).
The same holds for the strict version.
Furthermore
\[
           J_B(P)-\rho\log\det B
            =J_{B^{-1}}(P^\perp)-(1-\rho)\log\det B^{-1}.            \tag{6}
\]
The height terms agree, and the Schur complement after pivoting on \(P\) is the inverse of the compression of \(B^{-1}\) to \(P^\perp\).
We use [block additivity and multiplicativity on the supports](Yin_C_A0675_v1.md#maps-between-subspaces) with the finite inherited trace.
This permits choosing \(r\le n/2\).

### Finding the metric for a projection

We record the argument for any \(n\) under (1).
The infimum of \(J_B(P)\) at determinant one is finite.
For the lower bound choose successive shortest vectors in the lattice and its orthogonal quotients, with squared orthogonal lengths \(c_j\) in the metric \(B\).
Use [the elementary reduction in C692](Yin_C_A0692_v1.md#stable-metrics-of-determinant-one), so \(c_{j+1}\ge3c_j/4\).
Write \(r_j\) for the increments of the dimensions of intersections with the successive spans.
Iterating (5) with nonnegative heights gives \(J_B(P)\ge\sum r_j\log c_j\).
The numbers \(\log c_j-(j-1)\log(3/4)\) are increasing in the weak sense.
Their pairing with \(r_j-\rho\) is nonnegative by (1), summation by parts and equality of the total sums of \(r_j\) and \(\rho\) over the \(n\) places.
Since \(\sum\log c_j=0\) and \(0\le r_j\le1\), this gives a uniform lower bound at fixed \(n\).

Put \(P[B]=\pi_{B^{1/2}P}\), the projection onto the transformed subspace.
There is a minimizing sequence with
\[
                      E(P[B])\longrightarrow\rho I                   \tag{7}
\]
in operator norm, for entrywise group trace \(E\).
Indeed the [penalization argument of C692](Yin_C_A0692_v1.md#the-scalar-value-at-equal-expectations) needs only the finite infimum just proved.
For clarity, minimize \(J_B(P)+\epsilon\log\operatorname{Tr}B\) at determinant one.
The sublevels are compact and the unpenalized values tend to the infimum as \(\epsilon\downarrow0\).
On \(B^{1/2}e^{tL}B^{1/2}\) with \(L\) real symmetric traceless, the derivative of the first term at zero is \(\operatorname{Tr}(E(P[B])L)\), while the other derivative is bounded by \(\epsilon\|L\|\).
The expectation is real symmetric by coefficient conjugation.
Its trace is \(r\), which proves (7).

### Removing one short direction

Assume \(0<r<n\) and strict inequality in (1) at every proper nonzero rational space.
For each metric in (7) take a shortest nonzero integer vector \(v\), and set \(c=v^{\mathsf T}Bv\).
This primitive vector starts an integer basis.
Use (5) with \(V=\mathbb Rv\).
The kernel on \(P\) is zero by integrality, and \(\det B_1=1/c\).
For a rational subspace of the quotient of dimension \(l\) with \(1\le l\le n-2\), the intersection with \(P_1\) has dimension at most
\[
                        \left\lceil r(l+1)/n\right\rceil-1.          \tag{8}
\]
This follows by the full preimage calculation and strictness.
Hence for \(r\le2\) it satisfies (1) in dimension \(n-1\).
For \(r=1\) the bound is zero.
For \(r=2\) a positive bound requires \(2(l+1)>n\), so \(2l\ge n-1\) and the bound is one.

Retain the logarithm of \(\pi\) in C692 (7).
In the original coordinates transformed by \(B^{1/2}\), this quotient map is orthogonal projection off the unit vector \(w=B^{1/2}v/\sqrt c\), up to a scalar isometry on the target.
Consequently
\[
 \begin{split}
 J_B(P)&\ge J_{B_1}(P_1)-
           \tau\log\big(I-w^*P[B]w\big)\\
       &\ge J_{B_1}(P_1)-\log(1-\rho+o(1)).
 \end{split}                                                        \tag{9}
\]
Here \(\tau\) is the state on one coordinate.
Indeed the input Gram on \(P[B]\) is the identity minus the compression of \(ww^*\).
The nonzero spectra of that compression and \(w^*P[B]w\) agree with their trace multiplicities, and the zero spectrum contributes zero to \(\log(1-t)\).
This gives twice the logarithm of the restricted quotient map.
The last step is Jensen and (7), uniformly even when the primitive direction varies.

Thus if \(L\) bounds \(J_{B_1}(P_1)-\tfrac r{n-1}\log\det B_1\) below and \(c\le\gamma_n\), we have the following lower bound on the infimum in the original problem.
\[
                         L-\frac{r}{n-1}\log\gamma_n-\log(1-r/n).     \tag{10}
\]
The lower bound \(L\) here must hold uniformly for the projections actually used.
The entropy expression on the left of (2) is unchanged by scaling \(B\), so the conclusion applies to all metrics.

### The constants

For \(n=1\) or \(r=0,n\) the assertion is immediate.
For \(n=2,\ r=1\) use [C2415 (1)](Yin_C_A2415_v1.md#heights), since (1) excludes rational lines.
In dimensions three through five we may take
\[
                    \gamma_n=2^{(n-2)/n}
\]
by [Korkine and Zolotareff, §§13, 16 and 23](../audits/literature/KZ77/Yin_U001.md#kz77-u001) for a positive definite real form with determinant one.
The normalization uses squared lengths.

For rank one, (1) is strict on proper nonzero rational subspaces.
In (10) the last term is \(\log(n/(n-1))\).
Iteration gives \(L_n\) in (3).
For \(n=3,4,5\) these improve the right side of (2) by more than \(0.028,\ 0.030,\ 0.023\), respectively.
For \(n=4,\ r=2\), a nontrivial equality in (1) splits the estimate into two instances of dimension two.
In the strict case (10) uses \(L_3\) by (6) on the quotient.
It gives \(L_3+\tfrac23\log2>2\log2\).
For \(n=5,\ r=2\), condition (1) is strict on proper nonzero spaces by coprimality.
Take \(L=2\log2\) in (10), allowing equality cases on the quotient.
We get the last entry of (3), which exceeds \(\tfrac52 H(2/5)\) by more than \(0.006\).
For instance all decimal comparisons above follow by expanding \(\log x\) for \(x=2,3,5\) as
\(2\sum_{j\ge0} t^{2j+1}/(2j+1)\), \(t=(x-1)/(x+1)\), and bounding the tail after \(j=30\) by \(2t^{63}/(63(1-t^2))\).
This proves (2) and (3) by (6).

### The stack with private variables

Use \(Z_i=(1-R_i)Y_i,\ c_i=h_i(R_i)\), with \(R_i\) also denoting the projection.
As in [C2415 (6) and (7)](Yin_C_A2415_v1.md#eliminating-private-columns),
\[
 \mathcal P(X_i)\ge c_i,\qquad
 \mathcal P(Z_iD)+c_i\ge h_i(\ker(Z_iD)),\qquad
 \mathcal P(T)\ge\sum_i\mathcal P(X_i)+\mathcal P(Z),                 \tag{11}
\]
where \(D\) is any integral scalar matrix of compatible row size and \(Z\) stacks \(Z_1,Z_2\).
Those arguments do not use a bound on the number of common inputs.
For zero common inputs (4) follows already.

Write \(n\) for the number of common inputs, \(1\le n\le5\).
For every real scalar metric on at most \(n\) coordinates each of our heights satisfies [C692 (6)](Yin_C_A0692_v1.md#the-rational-flag-of-a-real-metric).
Indeed the hypothesis there for the entropy inequality tests complex scalar subspaces, so (1) applies to each of its test objects.
The derivation of the flag inequality from entropy is by induction through the given size, using only smaller coordinate subspaces and quotients and the entropy estimate in that size.
The necessity argument using an enlarged space in C692 is not needed here.

We give explicitly the change in the [two-row argument of C693](Yin_C_A0693_v1.md#the-contribution-of-a-regularized-row).
Take the rational flag of a real scalar metric \(B\) on the common inputs.
Let \(k_j,\lambda_j\) be the ranks and normalized logarithmic Gram determinants on its successive quotients.
Write \(r_{ij}\) for the increments of the dimensions of intersections of \(\ker Z_i\) with the flag spaces.
With \(\Psi\) as in [C691 (4)](Yin_C_A0691_v1.md#positive-summands), \(A_i=Z_i^* Z_i\), and \(0<s\le1\), we have
\[
  \Psi_{A_i+sI}(B)-\log\det B+2c_i
         \ \ge\ \sum_j(k_j-r_{ij})(-\lambda_j)_+
                     +\sum_j r_{ij}(\log s-\lambda_j)_+ .             \tag{12}
\]
The last sum is omitted at \(s=0\).
To verify this substitution in C693 (4), its compression (5) uses the integer columns \(D\) of the negative prefix of the flag.
The pivot on \(Q=\ker(Z_iD)\) is over the factor.
For the positive metric \(C\) in that argument the lower bound in C693 (6) becomes
\[
       \mathrm t\log((Z_iD)^*Z_iD+C)
           \ \ge\ 2h_i(Q)-2c_i+\ell_Q(C)
\]
by (11).
This is the only use of integrality of the original row in that estimate.
The subsequent projection of \(Q\) and the map on the earlier prefix use integral scalar matrices and the same height.
The flag inequality applies to the middle quotient, of size at most \(n\).
The zero prefix is covered by \(c_i\ge0\), and \(s=0\) follows as in C693 by continuity.
This proves (12).

The algebras of the two factors are free over the matrix base and the rows are real by coefficient conjugation.
Take \(s\) on the first row and zero on the second in (12).
The [common-kernel integration of C693 (7)](Yin_C_A0693_v1.md#two-integral-rows-and-the-common-kernel), with \(\nu=d(\ker Z)\), now gives
\[
               \mathrm t\log(Z^*Z+sI)+2(c_1+c_2)\ge\nu\log s
\]
by C691 (5).
In fact the two prefix dimensions minus the scalar prefix dimension are at most \(\nu\) and at most the first prefix dimension, exactly the two bounds in that integration.
Subtract the kernel contribution and let \(s\downarrow0\).
Then \(\mathcal P(Z)\ge-c_1-c_2\), proving (4) by (11).

## Current assessment

[Selected decision](#decision-reviewed-five-coordinates)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T19:11 |
| status | open |
| reason | Independent verification is pending for the rational intersection tests, quotient estimates and the dimension bounds used with the two factors. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Entropy and improved constants through five coordinates, and the bound on stacks with at most five common inputs on two factors. |
| argument | [Argument](#argument) | Equality cases, uniform balance, rank and angle estimates, low-dimensional bounds and the change to the free-sum argument. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | Integral ranks of subspaces and their images. |
| dependency | [C675](Yin_C_A0675_v1.md#maps-between-subspaces) | Multiplicativity and Schur complements on supports. |
| dependency | [C676](Yin_C_A0676_v1.md#decision-reviewed-heights) | Existence and axioms of the heights and preservation under subgroup inclusion. |
| dependency | [C691](Yin_C_A0691_v1.md#decision-reviewed-free-sum-formula) | Real variational formula for the sum and the individual terms. |
| dependency | [C692](Yin_C_A0692_v1.md#decision-reviewed-entropy-bound) | Change of metric, projection, elementary lattice reduction, penalization and deduction of the rational flag bound in bounded dimensions. |
| dependency | [C693](Yin_C_A0693_v1.md#decision-reviewed-free-products) | Compression, prefix and quotient comparisons and the two-row integration. |
| dependency | [C2415](Yin_C_A2415_v1.md#decision-reviewed-two-shared-inputs) | Two-dimensional bound and the private block inequalities before testing the number of shared inputs. |
| dependency | [Korkine and Zolotareff](../audits/literature/KZ77/Yin_U001.md#kz77-u001) | Upper bounds for the minimum of the form in dimensions three through five. |

### Decision reviewed-five-coordinates

| Field | Value |
| --- | --- |
| date | 2026-12-29T19:16 |
| status | proved |
| reason | I accept (2) and the improvements in (3) for rational intersection tests through five coordinates. The two-factor estimate (4) includes the private-coordinate terms and all nullities. The argument does not settle the unrestricted entropy criterion. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Entropy and improved constants through five coordinates, and the bound on stacks with at most five common inputs on two factors. |
| argument | [Argument](#argument) | Equality cases, uniform balance, rank and angle estimates, low-dimensional bounds and the change to the free-sum argument. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | Integral ranks of subspaces and their images. |
| dependency | [C675](Yin_C_A0675_v1.md#maps-between-subspaces) | Multiplicativity and Schur complements on supports. |
| dependency | [C676](Yin_C_A0676_v1.md#decision-reviewed-heights) | Existence and axioms of the heights and preservation under subgroup inclusion. |
| dependency | [C691](Yin_C_A0691_v1.md#decision-reviewed-free-sum-formula) | Real variational formula for the sum and the individual terms. |
| dependency | [C692](Yin_C_A0692_v1.md#decision-reviewed-entropy-bound) | Change of metric, projection, elementary lattice reduction, penalization and deduction of the rational flag bound in bounded dimensions. |
| dependency | [C693](Yin_C_A0693_v1.md#decision-reviewed-free-products) | Compression, prefix and quotient comparisons and the two-row integration. |
| dependency | [C2415](Yin_C_A2415_v1.md#decision-reviewed-two-shared-inputs) | Two-dimensional bound and the private block inequalities before testing the number of shared inputs. |
| dependency | [Korkine and Zolotareff](../audits/literature/KZ77/Yin_U001.md#kz77-u001) | Upper bounds for the minimum of the form in dimensions three through five. |
| review | [R2392](../audits/reviews/Yin_R_A2392_v1.md#finding) | Independent verification of the subspace and quotient argument, constants and factor estimates at the ten stated scopes. |
