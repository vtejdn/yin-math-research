---
author: Yin
---

# Identity augmentation and divergent logarithm on three fixed labels with bounded operator coefficients

The logarithmic loss in [C2845](Yin_C_A2845_v1.md#two-comparisons) cannot be bounded independently of the depth, even with uniform invertibility at augmentation and one fixed torsion-free amenable locally indicable group.
One can have an infinite loss for a single bounded operator tuple.
In finite dimensions the coefficients can all be dyadic, with augmentation exactly the identity.

I obtained the construction on 31 December 2026 UTC for Yin on S49 for [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract).
It uses short binary words to implement a long cyclic polynomial.
A small change to a uniform probability list makes the inverse at augmentation bounded without suppressing the singular tail in the regular representation.

## Statement

### Finite matrices

Use the group
\[
       G=\mathbb Z[1/2]\rtimes\mathbb Z,\qquad
       (a,j)(b,l)=(a+2^j b,j+l),\qquad x=(1,0),\quad t=(0,1).
\]
It is torsion-free, amenable and locally indicable.
Set \(u_0=t,\ u_1=xt\).
Use left convolution, group trace and normalized matrix trace for the tensor product, denoted by \(\tau\).
For \(Y\) write
\[
  b_Y(s)=\tau\mathbf1_{(0,s]}(|Y|),\qquad
  \mathcal P(Y)=\int_{(0,\infty)}\log y\,d b_Y(y),\qquad
  J_s(Y)=\tfrac12\tau\log(Y^*Y+sI).
\]
The constructed \(X_k\) and \(X\) are injective.
With the sum trace of the Task multiply the displayed matrix logarithms and counts by the matrix size.

There exist absolute constants \(B\ge2,\ c>0\) with the following properties.
For each integer \(k\ge1\) set
\[
                        h=2^k,\qquad M=h^2 .
\]
There are matrices \(A_*,A_0,A_1\) over \(\mathbb Z[1/2]\) of common order \(d_k\le 12h\), computable from \(k\), such that
\[
 \begin{split}
                   &A_*+A_0+A_1=I,\qquad
                         \|A_*\|+\|A_0\|+\|A_1\|\le B,\\
                X_k&=A_*\otimes 1+A_0\otimes u_0+A_1\otimes u_1,\\
             \ker X_k&=0,\qquad
             \mathcal P(X_k)=-\frac{M\log2+\log M}{d_k},\\
                 b_{X_k}(e^{-cM})&\ge\frac{1}{3d_k}
                                         \quad\text{for all sufficiently large }k .
 \end{split}                                                         \tag{1}
\]
In particular for the **fixed** list \(1,t,xt\), at every sufficiently large \(L\) the supremum of
\[
           J_{\exp(-L)}(Y_1)-J_{\exp(-L)}(Y_G)
\]
over the coefficient choices in C2845 (1) is at least \(c'\sqrt L\) for an absolute \(c'>0\).
Here \(Y_1\) denotes augmentation.
The supremum can use just matrix coefficients with norm sum at most one and an augmentation which is a fixed positive scalar times the identity.

### A single tuple

There is a finite von Neumann algebra \(D\) with a faithful normal tracial state and three bounded coefficients in \(D\) summing to the identity such that on the same labels
\[
         X\in D\bar\otimes\mathcal N(G),\qquad
         \ker X=0,\qquad \mathcal P(X)=-\infty .
\]
One can arrange, for all sufficiently large \(L\),
\[
                  b_X(e^{-L})\ \ge\
                      \frac{c''}{\sqrt L(1+\log L)^2}               \tag{2}
\]
for a constant \(c''>0\).
The algebra can be a direct product of finite matrix algebras with dyadic entries in every coordinate of the coefficients.
The scalar denominators and matrix orders of the construction are unbounded.
This does not give a single matrix over \(\mathbb ZG\) or counterexamples at bounded integral complexity.

## Argument

### Binary words and two probability lists

The projection to \(\mathbb Z\) and its additive kernel show torsion-freeness.
Every nontrivial finitely generated subgroup has nontrivial projection or is a cyclic subgroup of the dyadic rationals, so it maps onto the integers.
For amenability use the finite sets
\[
  \big\{(2^j a,j): -n\le j\le n,\quad
          a\in 2^{-n}\mathbb Z,\ |a|\le2^{2n}\big\}.
\]
Left translation by \(t\) loses only one level and translation by \(x\) shifts \(a\) by \(2^{-j}\), at most \(2^n\) and on the same grid.
Both relative boundaries tend to zero.
These elements generate the group since conjugating \(x\) by negative powers of \(t\) supplies all dyadic steps.

Put \(m=2k+1\).
Products of \(m\) letters have the form
\[
                    u_{b_1}\cdots u_{b_m}=x^j t^m,\qquad
                     j=\sum_{l=1}^m 2^{l-1}b_l,\quad b_l\in\{0,1\}.
\]
Each index \(0,\ldots,2M-1\) occurs once.
Take \(\mu\) the law of \(J+Z\) where \(J\) is uniform on \(0,\ldots,M-1\) and \(Z\) is independently binomial with \(M\) trials of probability \(1/2\).
Use the reference law \(\nu\) of \(J+M/2\).
Then
\[
           \sum_j|\mu_j-\nu_j|
                    \le 2\mathbb E|Z-M/2|/M\le M^{-1/2},
                  \qquad \max_j|\mu_j-\nu_j|\le 1/M .                \tag{3}
\]
Indeed the difference between two shifts of the uniform law has absolute sum at most twice their separation divided by \(M\), the variance of \(Z\) is \(M/4\), and each mass of either law is at most \(1/M\).
View the differences as entries of an \(h\)-by-\(2h\) matrix \(E\), indexed by a prefix of \(k\) digits and suffix of \(k+1\) digits in this order.
Its operator norm is at most its Frobenius norm, hence by (3)
\[
                                      \|E\|\le M^{-3/4}.             \tag{4}
\]

The two weighted group sums are
\[
 \begin{split}
   P&=\sum_j\mu_j x^j t^m=
                  \frac{1+x+\cdots+x^{M-1}}{M}
                        \left(\frac{1+x}{2}\right)^M t^m,\\
   P_0&=\sum_j\nu_j x^j t^m= U^{m-2}V,\qquad
     U=(u_0+u_1)/2,\quad V=(u_0u_1+u_1u_0)/2 .
 \end{split}                                                         \tag{5}
\]
For \(P_0\) the last two digits are \(01\) or \(10\), and all earlier digits are free.

### A reference system with bounded inverse at augmentation

For position \(l\) take \(c_l=2\) if \(32\) divides \(l\) and \(c_l=1\) otherwise.
Put \(\gamma=\prod_{l=1}^m c_l=2^{\lfloor m/32\rfloor}\).
Use \(m-1\) factors
\[
            F_l=c_l U\quad(1\le l\le m-2),\qquad
            F_{m-1}=c_{m-1}c_m V .
\]
They multiply in order to \(\gamma P_0\).
Use the column variables \(z_1,\ldots,z_{m-1}\), with \(z=z_{m-1}\) the input.
Take output \(F_1 z_1\) and equations
\[
                          z_{l-1}-F_l z_l\qquad(2\le l\le m-1).
\]
Eliminating the equations with identity pivots gives \(\gamma P_0 z\).
At augmentation solve instead from the output, then solve the equations in increasing order for \(z_l\).
The inverse entries have absolute values bounded by the reciprocals of products of consecutive \(c_l\)'s.
Across \(r\) successive factors the bound is at most \(2^{-\lfloor r/32\rfloor}\), since at least \(r\) consecutive letter positions are used.
The sums of absolute values along rows and along columns of this inverse are therefore uniformly bounded, and so is its operator norm by Cauchy–Schwarz.

To use only single letters, replace the computation of \(Vz\) by the two auxiliary variables \(w_b=u_b z\) and the combination \((u_0w_1+u_1w_0)/2\).
Add the two identity-pivot equations.
Their elimination uses uniformly bounded shears with uniformly bounded inverses, and hence preserves the uniform inverse bound at augmentation.
The original system and this enlarged one have uniformly bounded norm on the group and at augmentation, by their bounded blocks per row and column.

### Computing the difference with two trees

At the positions \(1,\ldots,m\) put \(r_l=1\) if \(3\) divides \(l\) and \(r_l=1/2\) otherwise.
Use the following additional equations with the same input \(z\), writing each as the variable minus the indicated expression.

* Starting with \(v_\varnothing=z\), compute all suffixes of length at most \(k+1\) by prepending the letter at its position.
  For a suffix \(b\beta\) starting at position \(l\) put
  \[
                          v_{b\beta}=r_l u_b v_\beta .
  \]
* For each prefix \(\alpha\) of length \(k\) put
  \[
           y_\alpha=\sum_{|\beta|=k+1} E'_{\alpha,\beta}v_\beta ,
              \qquad E'=\gamma\,2^{\lceil2m/3\rceil}E .
  \]
* For shorter prefixes \(\alpha\) of length \(l-1\) use
  \[
                       y_\alpha=r_l(u_0 y_{\alpha 0}
                                          +u_1 y_{\alpha 1}) .
  \]
  Add \(y_\varnothing\) to the previous output.

Each word occurs once in this change, and \(\prod r_l=2^{-\lceil 2m/3\rceil}\).
Thus after elimination the change in output is exactly \(\gamma(P-P_0)z\).
The auxiliary block is unit triangular in the computation order.
The new Schur complement on \(z\) is \(\gamma P\).

The middle matrix has bounded norm since
\[
           \|E'\|\le
           2^{\lfloor m/32\rfloor+\lceil 2m/3\rceil-3(m-1)/4}
                         \le 4 ,
\]
using \(M=2^{m-1}\).
Each binary layer has norm at most \(\sqrt2\, r_l\), by stacking or summing two unitaries on disjoint scalar coordinates at each pair.
In either tree, a product over three consecutive positions has norm at most \(1/\sqrt2\).
Consequently on \(j\) consecutive layers in the combined computation the norm is at most \(C_1 2^{-j/6}\) with a fixed \(C_1\).
Indeed the middle matrix occurs at most once and there are at most two incomplete runs of fewer than three layers.
The strictly triangular part of the auxiliary equations shifts from each level to the next.
Its \(j\)-th power has norm bounded by the maximum over such consecutive products since the different input levels also have distinct output levels.
So the inverse of the auxiliary block has bounded norm by summing the geometric estimates.
All these bounds hold also at augmentation.

Let \(T\) be the entire system with output first and all auxiliary and intermediate equations retained.
Its size is bounded by the \(m-1\) reference variables, the two extra variables for \(V\), at most \(4h-2\) nonempty suffixes and \(2h-1\) prefix variables including the empty one.
This is at most \(12h\).
It has bounded norm uniformly, by the layer bounds and the two bounded couplings to the reference variables.
At augmentation eliminating the two trees changes the reference output by zero since the two probabilities sum to one each.
The eliminating shears are bounded with bounded inverses by the auxiliary inverse bound.
Hence the augmented scalar matrix \(T_1\) has uniformly bounded inverse.

All coefficients of \(T\) are dyadic.
At augmentation the inverse of the reference system is dyadic by the backward recursion, and the remaining unit triangular equations and elimination shears are dyadic.
Therefore \(T_1^{-1}\) is dyadic.
Take \(X_k=T_1^{-1}T\).
The three scalar coefficient matrices have norms at most \(\|X_k\|\) each, by taking individual matrix blocks between the group identity and each respective label.
Their sum is the identity by construction, proving the coefficient assertions.

### Logarithms and small singular values

First use summed trace.
Over \(G\), eliminating all intermediate variables on the input \(z\) gives the scalar \(\gamma P\).
In the order of the computations the pivot block is unit triangular, with permutations of rows and columns allowed.
All shears have determinant one since conjugation by a diagonal sign takes each to its inverse.
In the infinite cyclic group of \(x\) the two polynomial factors of \(P\) are injective with finite full logarithms.
Indeed their zero sets on the circle have measure zero, and each unscaled polynomial has logarithmic mean zero by its leading coefficient and its roots on the unit circle.
The trace is the same in \(G\) by decomposition over right cosets, and \(t^m\) is unitary.
Thus \(P\) is injective with full logarithm \(-\log M-M\log2\).
By [determinant multiplicativity](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) the full logarithm of \(T\) is \(\log\gamma-\log M-M\log2\), with injectivity also following from the elimination.
At augmentation this logarithm is just \(\log\gamma\).
Subtracting and dividing by \(d_k\) proves the equality in (1).

Use the spectral subspace \(|1+x|\le1\), of trace \(1/3\) by the circle arc.
Take its inverse image under \(t^m\) for the input \(z\).
The first factor of \(P\) in (5) is a contraction, so \(\|Pz\|\le2^{-M}\|z\|\) on this space.
Lift the input to all the variables by the exact computations, making all the equations except the first zero.
This is a bounded map for fixed \(k\), bounded below by one since the original input is a coordinate of the lift.
Its closed image has the same summed trace dimension \(1/3\) by polar decomposition.
There \(X_k\) has norm at most \(\|T_1^{-1}\|\gamma 2^{-M}\).
This is at most \(e^{-cM}\) for all large \(k\), for example with \(c=(\log2)/2\).
A subspace of larger dimension than the spectral subspace through this threshold would intersect the subspace strictly above it, contradicting the norm bound.
Injectivity removes zero, proving the last part of (1).

To check the denominator cost, let \(2^r\) clear the entries of all three matrices for this \(k\).
The integral matrix \(2^rX_k\) is injective and has nonnegative logarithm.
Indeed each finite input restriction with all outputs is injective and integral, hence its Gram determinant is a positive integer.
At every positive regularization the logarithm on this restriction is therefore nonnegative.
Apply [C2845 (5)](Yin_C_A2845_v1.md#a-finite-compression) with trivial subgroup, taking larger Følner sets in \(G\), with the coefficient algebra the normalized matrix algebra of order \(d_k\).
For a fixed matrix one can rescale to meet the norm condition and use \(s\) divided by the square of that scale factor, since the identical changes of input logarithms cancel after normalization by the number of sites.
The error per site tends to zero at fixed \(s\), and then \(s\downarrow0\) gives the sign.
Consequently
\[
                        r\ge (M+\log_2 M)/d_k .
\]
This loss cannot be ignored in passing to integral matrices.

### Depth and a fixed tracial algebra

Scale \(X_k\) by \(1/B\), taking \(B\) fixed as in (1).
The norm sum is at most one and the augmentation is \(I/B\).
For large \(L\) choose the least \(k\) with \(2cM\ge L\).
Then \(M<2L/c\).
At \(s=e^{-L}\) the part of the spectrum in (1) contributes at most \(\tfrac12(-L+\log 2)\) per unit mass to \(J_s\).
The rest contributes at most \(\tfrac12\log 2\) per unit mass by the norm bound.
The augmented logarithm is at least \(-\log B\).
Thus the difference is at least \(L/(6d_k)-\tfrac12\log2-\log B\), giving the asserted lower bound.

Use the von Neumann direct product \(\prod_{k\ge1}M_{d_k}(\mathbb C)\) with the sum of the normalized traces weighted by \(1/(k(k+1))\).
Take the three sequences of the original unscaled matrices.
They are bounded, sum to the identity and give an injective \(X\) by (1).
Its positive logarithm is bounded and the sum of the weighted negative logarithms diverges by the equality in (1).
Taking instead the least \(k\) with \(cM\ge L\), the single corresponding coordinate contributes at least \(1/(3d_k k(k+1))\) to \(b_X(e^{-L})\).
Since \(h=O(\sqrt L)\) and \(k=O(1+\log L)\), this proves (2).

## Current assessment

[Selected decision](#decision-reviewed-identity-augmentation)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T23:49 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Three fixed labels with uniformly bounded dyadic matrix coefficients, identity augmentation, measured loss and denominator cost, and divergence for one tuple with operator coefficients. |
| argument | [Argument](#argument) | Binary word evaluation of a smoothed probability list, uniformly bounded realization and inverse at augmentation, determinant and spectral subspace calculations. |
| dependency | [C2845](Yin_C_A2845_v1.md#decision-reviewed-amenable-quotients) | Compression estimate for the denominator lower bound and comparison whose loss is tested. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Trace logarithms of products under block elimination and the scalar normalization. |

### Decision reviewed-identity-augmentation

| Field | Value |
| --- | --- |
| date | 2026-12-31T23:53 |
| status | proved |
| reason | R2838 verifies the two probability lists, the uniformly bounded dyadic realization, the spectral tail and the denominator bound. The divergence occurs with operator coefficients in a direct product and does not resolve the integral contract. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Three fixed labels with uniformly bounded dyadic matrix coefficients, identity augmentation, measured loss and denominator cost, and divergence for one tuple with operator coefficients. |
| argument | [Argument](#argument) | Binary word evaluation of a smoothed probability list, uniformly bounded realization and inverse at augmentation, determinant and spectral subspace calculations. |
| dependency | [C2845](Yin_C_A2845_v1.md#decision-reviewed-amenable-quotients) | Compression estimate for the denominator lower bound and comparison whose loss is tested. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Trace logarithms of products under block elimination and the scalar normalization. |
| review | [R2838](../audits/reviews/Yin_R_A2838_v1.md#finding) | Independent review of the entire construction and its limits, using the specified determinant and compression inputs. |
