---
author: Yin
---

# Comparing with augmentation at every logarithmic scale on amenable groups

For an amenable group local indicability is equivalent to a logarithmic comparison with augmentation.
For any fixed finite list of labels, the allowed loss grows more slowly than the logarithmic range, uniformly in the size and algebra of bounded coefficients.
This gives a rank comparison with arbitrary affiliated coefficients.
The argument also permits adding an amenable quotient to a nonamenable group.

I obtained the estimates on 31 December 2026 UTC for Yin on S49 for [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract).
They use [C2844](Yin_C_A2844_v1.md#statement) on just one finite set for each requested accuracy.

## Statement

### Two comparisons

For a discrete group \(G\) use the left regular representation \(\lambda_G\).
Let \(D\) be any von Neumann algebra with a faithful normal tracial state.
Use the product with the regular state for independent group coordinates, summing on matrix diagonals.
Write
\[
           J_s(X)=\tfrac12\mathrm t\log(X^*X+sI),\qquad 0<s\le1,
\]
and use rank equal to the trace of the range projection.
For a fixed finite list \(g_i\in G\) and coefficients \(a_i\in D\) write
\[
                 X_G=\sum_i a_i\otimes\lambda_G(g_i),
                        \qquad X_1=\sum_i a_i .
\]
Consider the following comparison for \(G\), for every finite list with repetitions.
For every \(\eta>0\) there is a finite \(C\ge0\), depending only on the list in \(G\) and \(\eta\), such that
\[
       \boxed{\quad J_s(X_G)\ge J_s(X_1)-C-\eta\log(1/s)
            \quad\text{if }\sum_i\|a_i\|\le1,\quad 0<s\le1 .\quad}     \tag{1}
\]
It holds uniformly over the indicated algebras and coefficients.
For square matrix coefficients evaluated with summed traces multiply the loss by the matrix size, by using their normalized matrix algebra in (1).

For every group, (1) implies [C2840 (1)](Yin_C_A2840_v1.md#comparing-with-an-independent-group-coordinate), namely
\[
                          r(X_G)\ge r(X_1)                            \tag{2}
\]
for arbitrary rectangular affiliated coefficients, without a norm bound.
In turn (2) implies local indicability, meaning that every nontrivial finitely generated subgroup maps onto the integers.
For **amenable groups** all three assertions are equivalent.

Both comparisons pass to subgroups, directed unions of subgroups and finite direct products.
If \(N\lhd G\) satisfies (1) and \(Q=G/N\) is amenable, then for every finite list as above
\[
                J_s(X_G)\ge J_s(X_Q)-C-\eta\log(1/s),                 \tag{3}
\]
with \(X_Q\) on the quotient labels, the same normalization on coefficients and the same type of uniformity.
There is no splitting hypothesis.
In particular \(G\) has (1) if \(N\) has (1) and \(Q\) is locally indicable and amenable.
The corresponding rank comparison \(r(X_G)\ge r(X_Q)\) holds already assuming (2) on \(N\) and amenability of \(Q\).

### An upper half-plane version

Suppose \(G\) has (1).
For a fixed finite list in \(G\), take a selfadjoint sum \(Y=\sum a_i\otimes\lambda_G(g_i)\) and its augmentation \(Y_1=\sum a_i\), with \(Y_1=Y_1^*\).
Use square matrix coefficients over \(D\) of any size \(m\), with \(\sum_i\|a_i\|\le B\) for a fixed \(B\ge1\).
Let \(Z\) be any matrix over \(D\) of that size with \(\operatorname{Im} Z\ge hI\), \(0<h\le1\), writing the same symbol in the independent tensor product.
Then for every \(\eta>0\)
\[
                 \ell(Z-Y)\ \ge\ \ell(Z-Y_1)
                               -m(C+\eta\log(1/h))                    \tag{4}
\]
with the full trace logarithm of the absolute value and \(C\) depending only on the original list, \(B,\eta\).
There is no norm bound on \(Z\).

None of these assertions removes a kernel of different dimension when passing to unregularized logarithms.

## Argument

### Passing to ranks

Divide (1) by \(\tfrac12\log s\) as \(s\downarrow0\).
The inequality reverses and the normalized logarithms tend to nullities by dominated convergence on bounded spectra.
The nullity on \(G\) is at most that at augmentation plus \(2\eta\), hence at most that at augmentation.
Rescale any finite tuple of bounded coefficients by a common nonzero scalar, use normalized matrix algebras and pad rectangular matrices by zeros.
The common scale does not affect rank.
Truncation of each affiliated coefficient in rank as in [C2840](Yin_C_A2840_v1.md#erasing-a-coordinate-with-arbitrary-coefficients) proves (2).

Restriction of regular traces proves subgroup closure, and directed unions suffice since only finite label lists occur.
For (1) on two factors add one group coordinate at a time with accuracy \(\eta/2\).
A single coefficient times a translation has the original coefficient norm, and the preceding algebra with its independent group factor is permitted as coefficient algebra.
This proves product closure, also for (2) by the same rank argument.

Suppose (2) holds.
A nontrivial element of finite order would give a violation by summing its distinct powers.
The sum has nonzero augmentation and is a multiple of the projection of trace the reciprocal of the order.
Thus the group is torsion-free.
If a nontrivial finitely generated subgroup had finite abelianization, [C252](Yin_C_A0252_v1.md#statement) on that subgroup would give an integral matrix with invertible augmentation and nonzero regular kernel.
This too contradicts (2).
Hence each such subgroup has infinite finitely generated abelianization and maps onto the integers.

### A finite compression

For a normal subgroup \(N\) let \(Q=G/N\) and denote the quotient map by \(\pi\).
Write
\[
            E=\{1\}\cup\{\pi(g_i)^{-1}\pi(g_j):i,j\}.
\]
Take a nonempty finite set \(S\subset Q\) and let \(m=|S|\), \(b=|ES\setminus S|\).
Use a representative \(t_x\in G\) for each required position \(x\in Q\).
Write \(B_S\) for the matrix over \(D\bar\otimes\mathcal N(N)\) restricting \(X_G\) to inputs at \(S\) and keeping all outputs.
At column \(x\) the term \(i\) has entry
\[
         a_i\otimes\lambda_N(t_y^{-1}g_i t_x),\qquad y=\pi(g_i)x ,
\]
in row \(y\).
Indeed the coset \(t_x N\) is identified by the unitary taking the basis at \(n\) to that at \(t_x n\).
Use the same convention in any compression, with trace summed over the retained positions.
For every bounded operator in the tensor product with the group algebra of \(G\) in its von Neumann representation, the diagonal compression at each position has trace the original trace, first on group sums and then by normality.

Under the norm bound of (1) we have
\[
     0\le J_s(B_S)-mJ_s(X_G)
           \le \tfrac b2 \log((1+s)/s).                              \tag{5}
\]
To see this put \(P=P_S\) for the projection onto these positions, \(M=X_G^*X_G+sI\), and on the compression write
\[
                  U=PMP,\qquad V=PM^{-1}P .
\]
Then \(sI\le M\le(1+s)I\) and the compressed logarithm satisfies
\[
                     -\log V\le P(\log M)P\le\log U .
\]
Indeed compressing the inverse of \(M+tI\) dominates the inverse of its compression by the positive Schur complement.
Integrate in the logarithm resolvent formula for the right inequality and apply it to \(M^{-1}\) for the left.
Also \(U^{1/2}VU^{1/2}\ge I\), with norm at most \((1+s)/s\).
Its difference from the identity has rank at most \(b\), since it is similar to
\[
                     UV-I=-PM(1-P)M^{-1}P ,
\]
and the middle summation can be restricted to the \(b\) positions in \(ES\setminus S\) by selfadjointness and the support of \(M\).
The expression is thus a product through \(b\) positions over the coefficient algebra.
By [bounded determinant multiplicativity](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms),
\(\mathrm t\log U+\mathrm t\log V=\mathrm t\log(U^{1/2}VU^{1/2})\le b\log((1+s)/s)\).
The compression of \(\log M\) has trace \(2mJ_s(X_G)\), and \(U=B_S^*B_S+sI\).
These facts give (5).

### Amenable groups and quotients

Use the Følner condition for amenability, taking the ratio \(b/m\) arbitrarily small for each fixed finite \(E\).
For a locally indicable amenable \(G\) use \(N=1\), so \(S\subset G\).
Applying C2844 (1) with a single input column and \(a_i\) as the operator coefficients gives
\[
                       J_s(B_S)\ge m J_s(X_1)-K(p,m),
\]
where \(p\) is the number of terms.
Choose \(b/m\le2\eta\) and use (5).
This gives (1) with \(C=K(p,m)/m+\eta\log2\), independent of every coefficient and \(s\).
Together with the implications already proved this gives the equivalence on amenable groups.

Next suppose \(Q\) amenable and \(N\) satisfying (1).
Choose one \(S\) with \(b/m\le\eta\).
After augmentation on \(N\) the matrix \(B_S\) becomes the corresponding restriction \(B'_S\) for \(X_Q\).
These are finite matrices, and the number and labels of their terms depend only on the group data and \(S\).
With a common square padding of size \(d\) apply (1) on \(N\) with accuracy \(m\eta/(2d)\) in the normalized matrix algebra of size \(d\) over \(D\).
Use one coefficient per term and input position, with the appropriate matrix unit.
Their norm sum is at most \(m\), so divide by \(m\) and use \(s/m^2\) in the comparison.
Upon undoing the scaling and padding the extra logarithmic terms cancel on the two sides.
This gives a finite constant \(C'\) independent of \(s,D,a_i\) with
\[
                     J_s(B_S)\ge J_s(B'_S)-C'
                                      -(m\eta/2)\log(1/s).
\]
Here \(C'\) absorbs the fixed logarithm of the scaling factor and the change to summed trace.
By (5) for both groups \(J_s(B'_S)\ge mJ_s(X_Q)\) and \(J_s(B_S)\le mJ_s(X_G)+\tfrac b2\log((1+s)/s)\).
This proves (3).
When \(Q\) is also locally indicable use the amenable case on \(Q\), with half the accuracy in each comparison.

For ranks (5) gives
\[
                   m r(X_G)\le r(B_S)\le m r(X_G)+b
\]
by the same limit as before.
Under (2) on \(N\) we have \(r(B_S)\ge r(B'_S)\ge m r(X_Q)\).
Let \(b/m\to0\), and use padding, rescaling and truncation again.
An empty original list gives identical zero matrices throughout and needs no scaling.

### Removing the norm of the constant term

In (4) work first in the normalized matrix algebra.
All of \(Z,Z-Y,Z-Y_1\) are invertible with inverse norm at most \(1/h\), since the imaginary part lower bound applies to each and yields the same lower norm bound on its adjoint.
Factor out \(Z\) on the left.
The new expressions are \(W=I-Z^{-1}Y\) and \(W_1=I-Z^{-1}Y_1\).
Their coefficient norm sums are at most \(M=1+B/h\).
Both inverse norms are at most \(M\) as well, since
\[
                  W^{-1}=(Z-Y)^{-1}Z=I+(Z-Y)^{-1}Y ,
\]
and the same identity holds at augmentation.

Apply (1) to \(W/M\) and \(W_1/M\) at \(s=M^{-4}\), using accuracy \(\eta/4\) and including the identity in the list.
Their singular values are at least \(M^{-2}\), so their regularized logarithms differ from their full ones by at most \(\tfrac12\log 2\).
Scaling back, the loss is at most a constant plus \(\eta\log M\).
The full logarithm of \(Z\) cancels by multiplicativity.
Using \(M\le(1+B)/h\) and multiplying by \(m\) for the trace convention in (4) proves that estimate.

## Current assessment

[Selected decision](#decision-reviewed-amenable-quotients)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T23:28 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform logarithmic comparison, rank consequence, characterization for amenable groups, passage through amenable quotients and upper half-plane bound. |
| argument | [Argument](#argument) | Compression and inverse compression, one finite set for each accuracy, adding the kernel labels, and normalizing away the constant part of a pencil. |
| dependency | [C2844](Yin_C_A2844_v1.md#decision-reviewed-log-volume) | Quantitative volume comparison with the augmented operator on a finite set. |
| dependency | [C252](Yin_C_A0252_v1.md#decision-full-inner-rank-in-the-presentation-example) | A matrix with injective augmentation and rank loss over a group with finite abelianization and an element of infinite order. |
| dependency | [C2840](Yin_C_A2840_v1.md#decision-reviewed-finite-relations) | Notation and rank approximation by bounded truncations. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Bounded determinant multiplicativity on the compression and in the two normalizations. |

### Decision reviewed-amenable-quotients

| Field | Value |
| --- | --- |
| date | 2026-12-31T23:32 |
| status | proved |
| reason | The compression estimates and bounds in the upper half-plane hold with the stated trace conventions. R2834 verifies both implications of the characterization and the passage to a fixed nonsplit extension, with its labels chosen before varying the coefficient algebra. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform logarithmic comparison, rank consequence, characterization for amenable groups, passage through amenable quotients and upper half-plane bound. |
| argument | [Argument](#argument) | Compression and inverse compression, one finite set for each accuracy, adding the kernel labels, and normalizing away the constant part of a pencil. |
| dependency | [C2844](Yin_C_A2844_v1.md#decision-reviewed-log-volume) | Quantitative volume comparison with the augmented operator on a finite set. |
| dependency | [C252](Yin_C_A0252_v1.md#decision-full-inner-rank-in-the-presentation-example) | A matrix with injective augmentation and rank loss over a group with finite abelianization and an element of infinite order. |
| dependency | [C2840](Yin_C_A2840_v1.md#decision-reviewed-finite-relations) | Notation and rank approximation by bounded truncations. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Bounded determinant multiplicativity on the compression and in the two normalizations. |
| review | [R2834](../audits/reviews/Yin_R_A2834_v1.md#finding) | Independent review of (1)–(5) and the associated closure and equivalence statements. |
