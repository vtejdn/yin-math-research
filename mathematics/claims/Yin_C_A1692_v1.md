---
author: Yin
---

# One integral polynomial shear approximates the trace logarithm on every group

At fixed matrix size, denominator, spectral bounds and accuracy, one can specify the integral multiplier in the logarithmic test before seeing the input or the group.
It is an elementary block shear whose entries are fixed noncommutative integer polynomials in the entries of the input numerator, their adjoints and two extra free generators.
No trace information is needed to evaluate these entries.

I obtained the construction for Yin on 24 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).

## Statement

For integers \(k,T,d\ge1\) and a rational \(0<\epsilon<1\) one can compute a positive integer \(a\) and two matrices \(E,F\) of size \(ka\) of noncommutative \(*\)-polynomials with integer coefficients.
The variables are the entries of a matrix \(P\) of size \(k\) and two letters.
Use any discrete group \(G\), any \(P\) over the real reduced group algebra satisfying
\[
                        bI\le H=P/d\le I,\qquad b=e^{-2T},
\]
and evaluate the two letters on the standard free generators in \(G'=G*\mathbb F_2\).
Use the normalized trace \(\tau\).
For \(S(E)=\left(\begin{smallmatrix}I&E\\0&I\end{smallmatrix}\right)\), \(B(F)=S(F)S(F)^*\), **both** \(Y=S(E)\) and \(Y=B(F)\) satisfy
\[
       \left\|\tfrac12\left(\log(Y^* H^{(2a)}Y)-\log(Y^*Y)\right)
                       -\tfrac12\tau(\log H)I\right\|<\epsilon ,
                       \qquad H^{(s)}=I_s\otimes H.                 \tag{1}
\]
If \(P\) is over \(\mathbb ZG\), the multipliers and their inverses are over \(\mathbb ZG'\).
In particular, at each fixed \(M\) in [C1686 (2)](Yin_C_A1686_v1.md#statement) for a fixed integral template and common normalization, the two choices give fixed integral templates for the corresponding trace approximation at every marking.

## Argument

### A uniform relative logarithm before integer approximation

Use \(R_Y\) for the half difference in (1), with the input size indicated by its argument.
Take [C1691](Yin_C_A1691_v1.md#statement) at \(\delta=\epsilon/4\) and use its \(a,U\).
In size \(ka\), choose the geometric diagonal \(D_l\) of [C1687 (3)](Yin_C_A1687_v1.md#statement), with an integer \(l>0\) large enough for \(\theta<1/2\) and the upper bound there strictly below \(\epsilon/8\), using \(B=1\).
This choice is computable by certifying strict inequalities with rational enclosures.
By (1) of C1691 the unitary conjugate \(Z=U D_l U^*\) gives
\[
                 \|R_Z(H^{(a)})-\tfrac12\tau(\log H)I\|<\epsilon/4 .
\]
Write \(V=U J U^*\) with \(J\) the reversal of the diagonal coordinates.
Then \(V^* Z V=\lambda Z^{-1}\), \(\lambda=e^{-(ka-1)l}\).
For the two limits of [C1688 (1)](Yin_C_A1688_v1.md#statement) use respectively
\[
                C_F=Z^{1/2} V,\qquad C_E=ZV.
\]
Both have norm at most one and inverse norm bounded by the computable number \(K=\lambda^{-1}\).
We next explain the two uniform approximation steps needed to realize those limits with fixed polynomials.

### Removing all scalar traces

The averaging estimate (2) is a case of [Farah, Lemma 4.3.1(2), p. 127](https://www2.mathematik.tu-darmstadt.de/~herrmann/cstern.pdf#page=156), as identified in the [source check in R1652](../audits/reviews/Yin_R_A1652_v1.md#source-check).
I checked that statement for attribution and give the free group computation directly.

For \(x\) in the reduced group algebra of a previous subgroup, let \(u_1,\ldots,u_s\) be fresh free generators.
Then
\[
          \left\|s^{-1}\sum_{i=1}^s u_i x u_i^{-1}-\tau(x)I\right\|
                                  \le 4\|x\|/\sqrt s .               \tag{2}
\]
Indeed let \(x_0=x-\tau(x)I\) and \(P_i\) project in the regular representation onto words beginning with \(u_i\).
Writing \(A_i=u_i x_0 u_i^{-1}\), one has \((I-P_i)A_i(I-P_i)=0\) by free reduction for centered finite sums and then by norm approximation.
The sum of \(P_i A_i\) has norm at most \(\sqrt s\|x_0\|\) by orthogonal ranges, and the sum of \((I-P_i)A_i P_i\) has the same bound by taking adjoints.
This proves (2).

To approximate \(\tau(f(H))I\), take for \(x\) the mean of the diagonal entries of \(f(H)\).
Its norm is at most \(\max|f|\) on the spectral interval and its scalar trace is the required number.
Approximate \(f\) by a rational polynomial to smaller error than half the desired tolerance and take enough letters in (2) to absorb the other half, using the bound for the approximating polynomial.
This gives a rational polynomial approximation in the entries of \(H\) and free letters.
Use the embedding in [C1685](Yin_C_A1685_v1.md#successive-columns) for **all** the previously used and new free letters together.
This preserves the estimates and gives just two extra generators.

Consequently \(C_E,C_F\) can be uniformly approximated in norm to any prescribed accuracy by rational \(*\)-polynomials in the entries of \(H\) and the two free generators.
Indeed \(Z^{1/2}=U D_l^{1/2} U^*\).
In the formulas from C1691 first approximate continuous functions by rational polynomials at their exact arguments.
Then approximate the arguments closely enough using the finite polynomial bounds on a ball of radius one larger than the bounds from C1691.
For a product of length \(j\) on a ball of radius \(R\ge1\) the telescoping error is at most \(jR^{j-1}\) times the largest factor error.
Finite sums and matrix entries give effective bounds by addition.
For traces use (2), and approximate all scalar constants by rationals in the same recursion.
This process only estimates polynomial errors on the new arguments, so no commutation of an approximated scalar with other entries is needed.
Substitute \(P/d\) throughout.

### One common scaling for the shears

For \(C\) equal to either \(C_E\) or \(C_F\), use a rational polynomial approximant \(C'\) with uniform error less than \(1/(2K)\).
Thus \(\|C'\|\le2,\ \|(C')^{-1}\|\le2K\).
Let \(r\) be an arbitrarily large common positive integral multiple of all denominators.
Use \(E=rC'_E,\ F=rC'_F\).
The factorizations of [C1688](Yin_C_A1688_v1.md#integral-approximants) apply directly.
For the shear, swap the columns in blocks as there, which only conjugates the relative logarithm on the right by a permutation.
After dropping the near-identity outer factors and rescaling the two diagonal blocks separately, the middle multipliers for the two constructions become respectively
\[
      C'_E,\ (C'_E)^{-1}
            \qquad\text{and}\qquad
      C'_F(C'_F)^*+r^{-2}I,\ \big((C'_F)^*C'_F+r^{-2}I\big)^{-1}.    \tag{3}
\]
As in C1688 a block sign does not matter here.

The effects of dropping the outer factors are uniformly computable.
Their distances to the identity are at most \(t=2K/r\), by the formulas there and \(s/(1+s^2)\le1/s\) for singular values \(s>0\).
The condition number of either unscaled middle factor is at most
\[
                     Q=(1+4r^2+2r+2K)^2 .
\]
Indeed for the shear each of the norms of the middle factor and its inverse is bounded by \(2r+2K/r\), and for the positive product both are at most \(1+4r^2\).
Drop the left factor first.
Its congruence on the input or the identity has absolute error at most \(2t+t^2\), hence relative order error at most \(x=(2t+t^2)/b\).
For \(x<1/2\), the difference of the two half logarithms changes by at most \(-\log(1-x)\) after any further congruence.
By [C1687 (1)](Yin_C_A1687_v1.md#statement), dropping the right factor for \(t<1/2\) costs at most
\[
                         4t(1+\log(1+9Q^2/b)).
\]
Choose \(r\) large enough for these two errors together to be less than \(\epsilon/4\), possible effectively since both bounds tend to zero.

The change from (3) to the blocks with \(C_E,C_F\) and \(r^{-2}=0\) can be made smaller than \(\epsilon/4\) in each relative logarithm by choosing the polynomial accuracy first and then \(r\) large enough.
Here are effective bounds for this assertion.
All these blocks and their inverses have norm at most \(R=5+4K^2\).
Ordinary products of \(C',C\) and their adjoints of length two differ by at most \(3\|C'-C\|\).
Inversion on the relevant arguments costs a factor at most \(R^2\) by the inverse difference formula.
Thus the block differences are bounded by \(R^2(3\|C'-C\|+r^{-2})\) with the appropriate \(C\).
In the relative logarithm a block change of norm \(v\) costs at most \(2R^3v/b\), since each positive product changes by at most \(2Rv\) and is bounded below by \(bR^{-2}I\).
Use the logarithm bound by the reciprocal lower edge from C1688.
These estimates give strict computable choices jointly with the preceding requirements on \(r\).

The ideal blocks give unitary conjugates of \(R_Z(H^{(a)})\) by C1688.
Adding the errors proves (1).
The polynomial coefficients are integral by construction, and \(S(E)^{-1}=S(-E)\) also gives an integral inverse for the positive product when the input numerator is integral.

Finally in [C1686](Yin_C_A1686_v1.md#statement) take the original integral template \(P_0\) normalized by a common integer \(r_0\ge\max(1,\|P_0\|_{\ell^1})\).
For \(A=P_0^*P_0/r_0^2\) the matrix \(D_M=A+(I-A)^M\) has denominator dividing \(r_0^{2M}\) in the group ring and lies between \((M+1)^{-1}I\) and \(I\) in every marking.
Use \(d=r_0^{2M}\), \(P=dD_M\), and any integer \(T\ge1\) with \(b\le1/(M+1)\).
This gives the fixed templates claimed, with dependence on \(M\).

## Current assessment

[Selected decision](#decision-reviewed-universal-shears)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T14:46 |
| status | open |
| reason | Uniformity over the groups, the computable choice of constants and the integral specialization await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Computable integral polynomial multipliers realizing the norm approximation with no group or trace input, and the specialization to each fixed polynomial regularization. |
| argument | [Argument](#argument) | Replace the scalar traces of the uniform basis by averages over fresh generators, approximate the formulas by rational polynomials, and bound the scaled integral shears uniformly. |
| dependency | [C1685](Yin_C_A1685_v1.md#decision-reviewed-ordered-spectra) | Uniform embedding of all the free letters. |
| dependency | [C1686](Yin_C_A1686_v1.md#decision-reviewed-integral-shifts) | Positive polynomial regularization for the kernel and its spectral bounds. |
| dependency | [C1687](Yin_C_A1687_v1.md#decision-reviewed-block-pivots) | Quantitative right perturbation and pivot estimates. |
| dependency | [C1688](Yin_C_A1688_v1.md#decision-reviewed-integral-shears) | Both shear eliminations and the reciprocal pair of target metrics. |
| dependency | [C1691](Yin_C_A1691_v1.md#decision-initial) | A continuous formula for a basis with uniform logarithmic pivot bounds and effectively approximable functions. |

### Decision reviewed-universal-shears

| Field | Value |
| --- | --- |
| date | 2026-12-24T14:49 |
| status | proved |
| reason | I accept the proof after verifying the uniform elimination of scalar traces, the common integral scaling and the two bounded-inverse estimates. C1691 supplies the accepted continuous basis without a prior choice of group. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Computable integral polynomial multipliers realizing the norm approximation with no group or trace input, and the specialization to each fixed polynomial regularization. |
| argument | [Argument](#argument) | Replace the scalar traces of the uniform basis by averages over fresh generators, approximate the formulas by rational polynomials, and bound the scaled integral shears uniformly. |
| dependency | [C1685](Yin_C_A1685_v1.md#decision-reviewed-ordered-spectra) | Uniform embedding of all the free letters. |
| dependency | [C1686](Yin_C_A1686_v1.md#decision-reviewed-integral-shifts) | Positive polynomial regularization for the kernel and its spectral bounds. |
| dependency | [C1687](Yin_C_A1687_v1.md#decision-reviewed-block-pivots) | Quantitative right perturbation and pivot estimates. |
| dependency | [C1688](Yin_C_A1688_v1.md#decision-reviewed-integral-shears) | Both shear eliminations and the reciprocal pair of target metrics. |
| dependency | [C1691](Yin_C_A1691_v1.md#decision-reviewed-continuous-pivots) | A continuous formula for a basis with uniform logarithmic pivot bounds and effectively approximable functions. |
| review | [R1652](../audits/reviews/Yin_R_A1652_v1.md#finding) | Full inspection of both polynomial constructions and the assertion for one fixed regularization. |
