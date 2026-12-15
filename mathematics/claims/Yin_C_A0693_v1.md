---
author: Yin
---

# The integral determinant bound on a free product is decided one factor at a time

On 15 December 2026 UTC I investigated the free product operation for [A0007](../tasks/Yin_T_A0007_v4.md#contract) with a delegated researcher for Yin.
The researcher proved the inequality for the two groups by putting the entire regularization on one factor, using the [metric estimates](Yin_C_A0692_v1.md#statement) and [the free sum identity](Yin_C_A0691_v1.md#positive-summands).
I also give the converse and a criterion for the resulting condition on a single group, with no free product in the test.
[C515](Yin_C_A0515_v1.md#statement) treated finiteness of logarithms under its coefficient hypotheses.
Here we obtain the sign on integral matrices, including singular matrices.
We do not assume rank denominators or direct product permanence.

## Statement

For a discrete group \(\Gamma\), use left convolution, canonical trace and its sum on matrix diagonals.
Use \(\mathcal P\) for the logarithmic Fuglede–Kadison determinant omitting zero, with \(\mathcal P(0)=0\), and \(\ell=\operatorname{tr}\log\) on strictly positive invertible matrices.
Write \(D(\Gamma)\) for \(\mathcal P(X)\ge0\) on all integral square group matrices.
It then holds on every integral rectangular matrix by padding with zeros.

* For any two **nontrivial** groups,
  \[
               D(G_1*G_2)
           \quad\Longleftrightarrow\quad
               D(G_1*\mathbb Z)\ \text{and}\ D(G_2*\mathbb Z).
                                                                      \tag{1}
  \]
  The implication from right to left does not require nontriviality.
  More generally the class of groups \(G\) satisfying \(D(G*\mathbb Z)\) is closed under arbitrary free products.
  For any free product with at least two nontrivial factors, membership in this class and the ordinary determinant bound are equivalent.
* For every \(\Gamma\), including the trivial group,
  \[
   D(\Gamma*\mathbb Z)
       \quad\Longleftrightarrow\quad
      \text{there is a height on }\Gamma\text{ satisfying the entropy test below}.    \tag{2}
  \]
  Use a [height in the sense of C676](Yin_C_A0676_v1.md#statement).
  On \(n\ge1\) coordinates test all projections \(P\) over the actual \(*\)-regular closure of \(\mathbb Q\Gamma\) for which
  \(d(P\cap V)\le\rho\dim V\) for every complex scalar subspace \(V\), where \(d\) is trace dimension and \(\rho=d(P)/n\).
  The scalar subspace is amplified on the group Hilbert space.
  The test for every positive definite real symmetric \(B\) is
  \[
          2h(P)+\operatorname{tr}_P\log(PBP|_P)
                \ge \rho\log\det B+\tfrac n2 H(\rho).
  \]
  Here \(H(t)=-t\log t-(1-t)\log(1-t)\), with \(0\log0=0\).
  It is enough to take \(B\) of determinant one by scaling.
  Equivalently, one can require the height and the [flag estimate C692 (6)](Yin_C_A0692_v1.md#statement) on all its subspaces, with the flags constructed there.
* If the two groups have heights with the entropy test, then for any integral rectangular matrices \(X_i\) over the respective groups with the same number of columns,
  \[
      \ell(T+sI)\ge\nu\log s\qquad (0<s\le1),\qquad
      T=X_1^*X_1+X_2^*X_2,\qquad \nu=d(\ker T)                        \tag{3}
  \]
  in the matrices over the free product.
  The same holds given the flag estimates instead.
  This inequality will be proved before using (1) or (2).

The proof does not give the implication \(D(\Gamma)\Rightarrow D(\Gamma*\mathbb Z)\).
The gap in this implication is whether a height on \(\Gamma\) can always be chosen to satisfy the entropy test.

## Argument

### The contribution of a regularized row

For one group \(\Gamma\) with such a height \(h\), use the flag estimate [C692 (6)](Yin_C_A0692_v1.md#the-rational-flag-of-a-real-metric), which follows also from the entropy test.
Use [C691 (4)](Yin_C_A0691_v1.md#positive-summands) for \(\Psi\).
For a subspace \(Q\) use the notation \(F_Q(B)=2h(Q)+a_Q(B)\) of [C692](Yin_C_A0692_v1.md#statement), including \(F_0=0\) on zero coordinates.
Take a rectangular integral matrix \(X\) with \(n\) inputs and write \(P=\ker X\).
Let \(B>0\) be a real scalar metric, with the flag and numbers \(k_j,\lambda_j,r_j\) in that estimate.
For \(0<s\le1\) set \(A=X^*X\).
With \(x_+=\max(x,0)\), we claim
\[
 \Psi_{A+sI}(B)-\log\det B
       \ \ge\ \sum_j (k_j-r_j)(-\lambda_j)_+
                    +\sum_j r_j(\log s-\lambda_j)_+.                 \tag{4}
\]
For \(s=0\) the same bound holds with the last sum omitted, by the continuity at fixed \(B\) in [C691](Yin_C_A0691_v1.md#inversion-and-uniform-bounds).

Let \(V\) be the end of the prefix with \(\lambda_j<0\), and \(V'\) the end of the subprefix with \(\lambda_j<\log s\).
Use the zero space for an empty prefix.
Let \(D\) be the matrix of the first \(\dim V\) columns in the integer basis adapted to the flag, and \(D_0\) its first \(\dim V'\) columns.
Put \(B_V=D^*B D\).
The compression argument of [C691 (17)](Yin_C_A0691_v1.md#restriction-to-input-coordinates), valid for every positive summand, gives
\[
       \Psi_{A+sI}(B)-\log\det B
        \ \ge\
       \Psi_{(XD)^*(XD)+sD^*D}(B_V)-\log\det B_V .                    \tag{5}
\]
If \(V=0\), nonnegativity in C691 (4) gives the result.
Otherwise write \(Q=\ker(XD)\), \(Q_0=Q\cap\ker\pi\), \(Q_1=\pi Q\), with \(\pi\) projecting off the first \(\dim V'\) coordinates in the smaller space.
Denote by \(B_1\) the quotient metric on the remaining coordinates.
Use the factorization \(B_V=L^*L\) of [C692 (11)](Yin_C_A0692_v1.md#a-subspace-and-its-quotient), with these two blocks, and choose \(G=\operatorname{diag}(G_0,G_1)>0\).
Put \(C=sD^*D+L^*GL\).
Pivoting on \(Q\) gives
\[
    \ell((XD)^*(XD)+C)\ \ge\ 2\mathcal P(XD)+\ell_Q(C)
                          \ \ge\ 2h(Q)+\ell_Q(C).                    \tag{6}
\]
The first Schur complement dominates the restriction of \((XD)^*(XD)\) to its positive support, since the Schur complement of \(C\) is positive.
The second inequality uses the full-domain height inequality and nonnegativity.

From metric \(C\) to \(B_1^{1/2}G_1 B_1^{1/2}\) the projection \(\pi\) is contractive, because the latter quadratic form on \(\pi x\) is precisely the contribution of the last block of \(Lx\) to the form of \(L^*GL\).
The first block restriction of \(C\) dominates \(sD_0^*D_0\).
The [weighted height inequality C692 (7)](Yin_C_A0692_v1.md#changing-the-inner-product) on \(Q\) therefore gives
\[
    2h(Q)+\ell_Q(C)\ge
       2h(Q_0)+\ell_{Q_0}(sD_0^*D_0)+
       2h(Q_1)+\ell_{Q_1}(B_1^{1/2}G_1 B_1^{1/2}).
\]
The first two terms on the right have sum at least \(d(Q_0)\log s\).
Indeed \(D_0\) is integral and injective, so by [C676 (1)](Yin_C_A0676_v1.md#statement),
\(2h(Q_0)+\ell_{Q_0}(D_0^*D_0)\ge2h(D_0 Q_0)\ge0\).
Subtract the penalty \(\tfrac12\log\det(I+G^2)\) in C691 (4).
Let \(G_0\) decrease to zero and take the supremum in \(G_1\).
Thus the value of the first term on the right of (5), before subtraction of the scalar logarithm, is at least
\[
              d(Q_0)\log s+F_{Q_1}(B_1)
       \ \ge\ \sum_{\lambda_j<\log s}r_j\log s
               +\sum_{\log s\le\lambda_j<0}r_j\lambda_j
\]
by C692 (6) on the successive middle blocks.
Here \(D\) identifies the kernel and flag intersections with \(P\cap V_j\), and the quotient dimension calculation of C692 (6) gives the stated increments.
The proof of C692 (6) only requires the chosen blocks to have stable rescalings, which they inherit in \(B_1\).
Finally \(\log\det B_V=\sum_{\lambda_j<0} k_j\lambda_j\).
This gives (4), including when either of the two smaller blocks is absent.

### Two integral rows and the common kernel

Take integral rectangular \(X_i\) over \(G_i\) with the same \(n\) inputs.
Use their images on \(G_1*G_2\), let \(A_i=X_i^*X_i,\ T=A_1+A_2\) and put \(\nu=d(\ker T)\).
Use the same real scalar flag for each of the two estimates at a given \(B\), with \(P_i=\ker X_i\) and increments \(r_{ij}\).
The dimensions of the individual intersections are unchanged by extension from the factor to the free product, by the trace-preserving inclusion.
We prove (3).

Apply [C691 (5)](Yin_C_A0691_v1.md#positive-summands) to \(A_1+sI,\ A_2\) in the real case.
Their sum is positive invertible and the two group algebras are free over the matrix base with entrywise trace by the free product word calculation.
Use (4) with \(s\) on the first row and zero on the second.
For each metric \(B\) the expression in C691 (5) is bounded below by
\[
       \sum_j k_j(\lambda_j)_+
          -\sum_j(r_{1j}+r_{2j}-k_j)(-\lambda_j)_+
          +\sum_j r_{1j}(\log s-\lambda_j)_+.                        \tag{7}
\]
For \(t\ge0\), let \(V(t)\) end the prefix with \(\lambda_j<-t\).
The sum of \(r_{1j}+r_{2j}-k_j\) on this prefix equals
\[
  \delta(V(t))=d(P_1\cap V(t))+d(P_2\cap V(t))-\dim V(t)\le\nu
\]
by the dimension formula inside \(V(t)\), since the common intersection lies in \(\ker T\).
It is also at most \(d(P_1\cap V(t))\).
Integrate these finite step functions.
The second and third terms of (7) together equal
\[
      -\int_0^{-\log s}\delta(V(t))\,dt
       +\int_{-\log s}^{\infty}
                \big(d(P_1\cap V(t))-\delta(V(t))\big)\,dt
                       \ \ge\ \nu\log s .
\]
The first term of (7) is nonnegative, so taking the infimum gives (3).
This assigns the entire regularization to one factor.
No constant proportional to the nullity is lost.

Subtract \(\nu\log s\) and decrease \(s\) to zero.
Spectral integration on the positive spectrum gives \(\mathcal P(T)\ge0\).
Equivalently the integral matrix formed by stacking \(X_1,X_2\) has nonnegative omitted-zero logarithm, since its Gram matrix is \(T\).

### From stacked rows to arbitrary matrices

We use the [bounded-nullity chain in C481](Yin_C_A0481_v1.md#the-kernel-term-and-the-pencil-test), specifying the linearization here because the two rows must be over different factors.
Let \(A\) be any integral square matrix of size \(k\) over \(G_1*G_2\).
Put \(C=A^*A\) and \(\nu=d(\ker C)\).
Write \(C=\sum_w C_w w\) with integer \(k\)-by-\(k\) coefficient matrices and \(w\) reduced factor words.
Take the original \(k\)-vector \(z_1\) and auxiliary \(k\)-vectors \(z_w\) for the nonempty suffixes of those words.
For each such suffix \(w=g v\) impose the auxiliary row
\[
                               z_w-g z_v .
\]
The whole row is integral over the factor of \(g\).
The final row is \(\sum_w C_w z_w\), integral over either factor.
In order of increasing suffix length the auxiliary pivot \(D\) is unit triangular, with bounded integral inverse and ordinary logarithmic determinant zero.
Thus in auxiliary and original columns the displayed rows have the block form
\[
                       \begin{pmatrix}D&Q\\ U&V\end{pmatrix},
               \qquad V-UD^{-1}Q=C
\]
by direct substitution.
One may insert a separate identity row and column when the pivot is empty.

For an integer \(m\ge1\) use \(m\) diagonal copies of this matrix, with identity blocks on the first superdiagonal from original inputs to final output rows.
Call the resulting matrix \(M_m\).
Each entire row is still integral over one factor, so sorting the rows and using (3) gives \(\mathcal P(M_m)\ge0\).
The two elimination shears with off-diagonal entries repeated copies of \(-UD^{-1},-D^{-1}Q\) reduce \(M_m\) up to permutations to the direct sum of the \(m\) pivots and
\[
      I_m\otimes C+S_m\otimes I_k,\qquad
                   (S_m)_{ab}=\mathbf1_{b=a+1}.
\]
Their norms and inverse norms are bounded independently of \(m\), and their ordinary determinants are one.
On \(\ker C\) the last display has nullity \(\nu\) and only ones among the nonzero singular values.
On the orthogonal complement it is injective by back substitution, and the [triangular determinant formula](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) gives logarithm \(m\mathcal P(C)\), with the extended value allowed.
The [change of metric formula](Yin_C_A0347_v7.md#pseudodeterminants-under-a-change-of-metric) used in C481 bounds each change of the omitted-zero logarithm by \(\nu\) times the logarithm of the larger of the norm and inverse norm of the shear.
Indeed both the complementary initial and final projections have trace \(\nu\) and the ordinary shear logarithms vanish.
The nullity is still \(\nu\) before the shears since the shears are boundedly invertible.
Thus a constant \(c\) independent of \(m\) gives
\[
                    0\le\mathcal P(M_m)
                       \le 2m\mathcal P(A)+c\nu .
\]
Dividing by \(2m\) and letting \(m\) tend to infinity proves \(D(G_1*G_2)\) under the two hypotheses on heights.

### Free groups and finite index

We use preservation under subgroups by decomposing the regular representation into copies on right cosets.
In the other direction, if \(L\le G\) has finite index \(m\), every matrix over \(\mathbb ZG\) acts in [left coset coordinates](Yin_C_A0399_v4.md#coset-matrices-and-finite-index) by an integral matrix over \(L\).
The trace of each spectral projection in these coordinates is multiplied by \(m\).
Thus the omitted-zero logarithm is multiplied by \(m\), and \(D(L)\) implies \(D(G)\).

All free groups satisfy the bound.
For finite groups, expand in the finite regular representation.
The product of the nonzero eigenvalues of the integral Gram matrix is a positive integer by the characteristic polynomial, with empty product one.
Divide its logarithm by twice the group order.
For a free group on a finite set and an integer radius, on the finite word ball extend each generator's partial left shift inside the ball to a permutation.
This gives a finite quotient separating every nonidentity word of length at most the radius from the identity by acting on the identity vertex.
In the regular traces of these quotients the Gram moments of any fixed integral matrix therefore converge to those on the free group, and the norms are uniformly bounded by the coefficient sums.
This gives weak convergence of the spectral measures on a common bounded interval by polynomial approximation.
Apply [C641 (a)](Yin_C_A0641_v1.md#singular-limits) to these measures and divide by two.
An arbitrary number of generators reduces to a finite set by the support of the matrix.

### Necessity and sufficiency on one group

If \(D(\Gamma*\mathbb Z)\) holds then [C676](Yin_C_A0676_v1.md#statement) gives a height there.
By [C692](Yin_C_A0692_v1.md#statement) its restriction to \(\Gamma\) satisfies the entropy test, and that test implies the flag estimate.
Conversely the factor \(\mathbb Z\) has a height satisfying both tests by applying this necessity to the free group of rank two.
Given a height on \(\Gamma\) satisfying the flag estimate we have now proved \(D(\Gamma*\mathbb Z)\) by the two-row result and the linearization.
This establishes (2) in both versions.
Applying necessity separately to the two factors gives the sufficiency in (1).

### Subgroups of a free product

For nontrivial \(G_1,G_2\) suppose \(D(G_1*G_2)\).
If \(G_2\) has at least three elements, the free product contains three copies of \(G_1\) in free product position, by conjugating by three different elements of \(G_2\), including the identity.
Indeed each nonempty reduced product of nonidentity elements in successive different copies has nonidentity intervening letters of \(G_2\) after combining the conjugators.
Two of the copies supply an infinite cyclic subgroup generated by the product of nonidentity elements from the two copies.
Together with the original copy of \(G_1\) this gives \(G_1*\mathbb Z\).
If \(G_2\) has order two and \(G_1\) has at least three elements, take two such copies of \(G_1\) first, and use that same argument on \(G_1*G_1\).
If both have order two, the index two kernel of \(C_2*\mathbb Z\to C_2\) killing the infinite cyclic generator is free on that generator and its conjugate by the involution.
This follows by moving the involutions to the right for generation and expanding a reduced word in the two generators for freeness.
The finite-index observation proves the bound in this last case as well.
Exchanging the two factors proves necessity in (1).

For the closure assertion, \(D(G*\mathbb Z)\) implies \(D(G*F_l)\) for every finite free rank \(l\) when \(G\ne1\).
For \(l\ge1\), in \(G*\langle u\rangle\) the kernel of the map to \(\mathbb Z/l\mathbb Z\) trivial on \(G\) and sending \(u\) to \(1\) is the free product of \(\langle u^l\rangle\) and the \(l\) conjugates \(u^j G u^{-j}\), \(0\le j<l\), by the reduced word form.
In particular one can keep \(G\) and a free subgroup on \(l\) generators in the product of the other factors.
For an explicit choice when \(l>1\), fix \(g\in G\setminus\{1\}\) and use the conjugates of \(u^l\) by the \(l\) distinct elements \(1,u^j g u^{-j}\) for \(1\le j<l\).
A reduced product of nonzero powers with consecutive distinct conjugators has nontrivial intervening words in the other factors, proving the assertion.
Subgroup restriction preserves the determinant bound.
In particular \(D(G_1*\mathbb Z)\) implies \(D((G_1*\mathbb Z)*\mathbb Z)\).
Apply the proved sufficiency in (1) to \(G_1*\mathbb Z\) and \(G_2\) to get \(D((G_1*G_2)*\mathbb Z)\) whenever both original hypotheses hold.
This step also holds for a trivial factor, using the result on free groups.
Iteration and passage to the finite subfamilies supporting a given matrix prove closure of the class under arbitrary free products.
Conversely, if the bound holds on a free product with at least two nontrivial factors, apply necessity in (1) to each nontrivial factor and any other nontrivial factor by restriction.
The trivial factors also satisfy the condition in (2).
Closure now gives the last assertion of the first part of the statement.

## Current assessment

[Selected decision](#decision-reviewed-free-products)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-15T21:53 |
| status | open |
| reason | The candidate argument assigns the full scalar regularization to one side and uses the same rational flag on both. The singular case, the transfer to arbitrary matrices and the necessity assertions need review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalence for two nontrivial factors, arbitrary free product closure under the separate tests, the single-group criterion using heights and the regularized inequality. |
| argument | [Argument](#argument) | One-sided regularization, correction by the joint kernel, elimination with bounded nullity, finite groups, subgroup constructions and both directions of the equivalences. |
| dependency | [C691](Yin_C_A0691_v1.md#positive-summands) | The common real matrix, continuity in the positive summand and [restriction to coordinates](Yin_C_A0691_v1.md#restriction-to-input-coordinates). |
| dependency | [C692](Yin_C_A0692_v1.md#statement) | Entropy for each restriction, the weighted inequality and the flag lower bound, including the inherited middle blocks in the proof of (4). |
| dependency | [C676](Yin_C_A0676_v1.md#statement) | Heights on the actual rational regular subspaces, their existence under the determinant bound, nonnegativity and the integral restriction inequality. |
| dependency | [C481](Yin_C_A0481_v1.md#the-kernel-term-and-the-pencil-test) | Repeating a linearization while keeping a bounded-dimensional kernel. |
| dependency | [C347 v7](Yin_C_A0347_v7.md#pseudodeterminants-under-a-change-of-metric) | Change of an omitted-zero logarithm under a bounded invertible shear. |
| dependency | [Haagerup and Schultz](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Triangular logarithm in the complementary corner, allowing minus infinity. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#coset-matrices-and-finite-index) | Spectral trace and finite-index coordinates. |
| dependency | [C641](Yin_C_A0641_v1.md#singular-limits) | Upper semicontinuity of the logarithm with zero omitted for matrices on finite quotients. |
| support | [C515](Yin_C_A0515_v1.md#statement) | Finiteness of logarithms with its coefficient hypotheses. |

### Decision reviewed-free-products

| Field | Value |
| --- | --- |
| date | 2026-12-15T22:00 |
| status | proved |
| reason | The separate height tests give the regularized estimate with the exact joint kernel term. The bounded-nullity linearization and subgroup calculations establish both equivalences, including the case of two groups of order two. The proof leaves open whether every group satisfying the determinant bound keeps it on adjoining one free letter. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalence for two nontrivial factors, arbitrary free product closure under the separate tests, the single-group criterion using heights and the regularized inequality. |
| argument | [Argument](#argument) | One-sided regularization, correction by the joint kernel, elimination with bounded nullity, finite groups, subgroup constructions and both directions of the equivalences. |
| dependency | [C691](Yin_C_A0691_v1.md#positive-summands) | The common real matrix, continuity in the positive summand and [restriction to coordinates](Yin_C_A0691_v1.md#restriction-to-input-coordinates). |
| dependency | [C692](Yin_C_A0692_v1.md#statement) | Entropy for each restriction, the weighted inequality and the flag lower bound, including the inherited middle blocks in the proof of (4). |
| dependency | [C676](Yin_C_A0676_v1.md#statement) | Heights on the actual rational regular subspaces, their existence under the determinant bound, nonnegativity and the integral restriction inequality. |
| dependency | [C481](Yin_C_A0481_v1.md#the-kernel-term-and-the-pencil-test) | Repeating a linearization while keeping a bounded-dimensional kernel. |
| dependency | [C347 v7](Yin_C_A0347_v7.md#pseudodeterminants-under-a-change-of-metric) | Change of an omitted-zero logarithm under a bounded invertible shear. |
| dependency | [Haagerup and Schultz](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Triangular logarithm in the complementary corner, allowing minus infinity. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#coset-matrices-and-finite-index) | Spectral trace and finite-index coordinates. |
| dependency | [C641](Yin_C_A0641_v1.md#singular-limits) | Upper semicontinuity of the logarithm with zero omitted for matrices on finite quotients. |
| support | [C515](Yin_C_A0515_v1.md#statement) | Finiteness of logarithms with its coefficient hypotheses. |
| support | [R644, attribution](../audits/reviews/Yin_R_A0644_v1.md#independent-coverage-and-source-attribution) | Lück on the determinant convention, Schick's free group case, Balci and Skandalis on upper semicontinuity and the group results in Robinson, including normal forms and the Kurosh theorem. |
| review | [R644](../audits/reviews/Yin_R_A0644_v1.md#finding) | The complete statement, two versions of the criterion, arbitrary free products, the original inputs and comparisons. |
