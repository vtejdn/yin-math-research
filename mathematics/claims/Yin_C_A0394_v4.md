---
author: Yin
---

# Centralizers and rectangular intertwiners of weighted free product operators

## Statement

### Two operators on the same group

Fix any discrete group \(H\) and put \(\Gamma:=H*\langle u\rangle\) with \(\langle u\rangle\cong\mathbb Z\).
Write \(M:=\mathcal N(\Gamma)\), with canonical group trace \(\tau\), and \(U:=L^0(M)\).
Use the [division closure \(D_\Gamma\) and regular closure \(R_\Gamma\)](Yin_C_A0131_v1.md#statement) of \(\mathbb C\Gamma\) inside \(U\).
Use the closed sums and products in the affiliated algebra.
Write \(\operatorname{rk}_\Gamma\) for the trace of the range support using the unnormalized matrix extension of \(\tau\).

For \(j=1,2\), choose a positive integer \(n_j\) and a finite subset \(I_j\subset H\) of size at least two.
Require each map
\[
             (a,b)\longmapsto a^{-1}b,\qquad
             (a,b)\longmapsto ab^{-1}
\]
to be injective on the ordered pairs of distinct elements of \(I_j\).
This is required separately for the two sets.
For \(a\in I_j\), let \(c_{j,a}\in M_{n_j}(\mathbb C)\) be a nonzero scalar multiple of a unitary.
Extend the coefficients by zero to \(I_1\cup I_2\).
Use the left regular representation, put \(\mathcal H_j:=\ell^2(\Gamma)\otimes\mathbb C^{n_j}\), and set
\[
 X_j:=\sum_{a\in I_j}c_{j,a}a u,\qquad
 T_j:=X_j+X_j^*,\qquad S_j:=T_j+\Lambda_j ,
\]
where \(\Lambda_j\) is any constant complex matrix of size \(n_j\), possibly nonselfadjoint.
Let \(P_j\) be the componentwise [projection onto words ending in the positive letter \(u\)](Yin_C_A0394_v2.md#the-projection-onto-words-ending-in-the-free-generator).

### Classification and rank

Write \(K:=\mathbb C(t)\), with \(t\) a scalar indeterminate.
For a rational matrix \(A(t)=q(t)^{-1}\sum_{k=0}^m t^k A_k\) with \(n_j\) rows, constant matrix coefficients and \(0\ne q\in\mathbb C[t]\), use left evaluation
\[
              \Phi_j(A):=q(S_j)^{-1}\sum_{k=0}^m S_j^k A_k .
              \tag{1}
\]
For \(n_j\) columns use right evaluation \(\Psi_j(A):=(\sum_{k=0}^m A_k S_j^k)q(S_j)^{-1}\).
These are well-defined affiliated matrices.

Let \(F\in M_{n_2,n_1}(U)\) satisfy \(S_2F=FS_1\) in the affiliated algebra, and let \(Q_F\) project onto the graph of its closed operator in \(\mathcal H_1\oplus\mathcal H_2\).
The following conditions are equivalent.

1. \(F\) has entries in \(R_\Gamma\).
2. \(F\) has entries in \(D_\Gamma\).
3. \([P_1\oplus P_2,Q_F]\) has finite complex rank.
4. There are \(A,B\in M_{n_2,n_1}(K)\) with \(F=\Phi_2(A)\) and
   \[
   \begin{aligned}
           c_{2,a}B&=A c_{1,a},&
           c_{2,a}^*B&=A c_{1,a}^*
                                     &&(a\in I_1\cup I_2),\\
           (tI_{n_2}-\Lambda_2)B&=A(tI_{n_1}-\Lambda_1).
   \end{aligned}
   \tag{2}
   \]

If \(F\) is bounded, these are also equivalent to finite complex rank of \(P_2F-FP_1\).
Every solution of (2) gives an intertwiner \(F=\Phi_2(A)=\Psi_1(B)\) satisfying the conditions.
Its pair \((A,B)\) is unique and
\[
              \operatorname{rk}_\Gamma F=\operatorname{rank}_K A
                                       =\operatorname{rank}_K B .
              \tag{3}
\]
In particular the kernel has integral von Neumann dimension.
When \(I_1\ne I_2\), the only such intertwiner is zero.
Composition of intertwiners satisfying these conditions corresponds to multiplication of their pairs in the same order, component by component.

### Centralizers and the local commutation test

For \(S_1=S_2=S\) with identical data, (2) determines the full centralizer of \(S\) in matrices over either closure as a finite-dimensional algebra over \(K\), with \(t\) acting by \(S\).
With zero constant term, write \(T:=S\), \(n:=n_1=n_2\), \(I:=I_1=I_2\) and \(c_a:=c_{1,a}=c_{2,a}\).
In this case both centralizers equal
\[
    \left\{\sum_{\ell=1}^k f_\ell(T) C_\ell:
      k\ge1,\ f_\ell\in K,\ C_\ell\in M_n(\mathbb C),\quad
      C_\ell c_a=c_a C_\ell\text{ for every }a\in I\right\}.
    \tag{4}
\]
In particular this is exactly \(\mathbb C(T)\) for irreducible weights.
The rank formula also holds for arbitrary rectangular matrices over the centralizer, viewed as intertwiners between finite direct sums of \(S\).

If \(\Gamma\) is finitely generated, all entries of the given affiliated intertwiner satisfy the [unrestricted finite-rank equation](Yin_C_A0131_v1.md#statement) if and only if all belong to \(D_\Gamma\).
For this class one can therefore delete the [additional local commutation test](Yin_C_A0131_v3.md#statement).
In the scalar case this gives the individual equivalence for every affiliated element commuting with \(T\), with no matrix of further entries to test.
No torsion assumption is used.

## Argument

### Polynomial units and the two evaluations

For either \(j\), every matrix
\[
                 I_d\otimes S_j-C,\qquad C\in M_{dn_j}(\mathbb C),\quad d\ge1,
                 \tag{5}
\]
is an affiliated unit.
Indeed [C394 v3, constant shifts](Yin_C_A0394_v3.md#decision-reviewed-regular-band-annihilators) applies with the same labels and weights \(I_d\otimes c_{j,a}\), and with the constant shift \(C-I_d\otimes\Lambda_j\).
Its zero-kernel conclusion gives an affiliated inverse by finiteness of the matrix trace.
The same reasoning applies to \(S_j^*\).
Factoring scalar polynomials now shows that \(q(S_j)\) is a unit for every nonzero \(q\in\mathbb C[t]\).

Its inverse has entries in \(D_\Gamma\) by [scalar Gram elimination](Yin_C_A0131_v2.md#linear-pencils-for-scalar-rational-operations).
The argument here needs only a bounded square group-ring matrix with zero kernel.
The Gram matrices of its initial lists of columns are all injective and hence affiliated units.
Successive Schur complements are scalar affiliated units since the two successive Gram blocks are units.
Inverting these pivots in \(D_\Gamma\) recovers the full Gram inverse, and right multiplication by the adjoint gives the required inverse.
Thus both evaluations in (1) and its right-sided version have entries in \(D_\Gamma\).
Multiplying a numerator and denominator by the same nonzero scalar polynomial leaves each evaluation unchanged, with the factor kept on the indicated side.
Common denominators prove independence of presentation.

More explicitly, on the complex vector space of \(n_j\)-component columns over \(U\) let \(t\) act by left multiplication by \(S_j\).
All nonzero polynomials act invertibly, giving a vector space over \(K\).
On rows of length \(n_j\) over \(U\) use right multiplication by \(S_j\) in the same way.
These are algebraic actions on affiliated entries.
There is no assertion that the rational actions preserve the Hilbert spaces.

### Independent constant columns and their translates

For either \(j\) write \(S:=S_j\), \(X:=X_j\), \(n:=n_j\) and \(c_a:=c_{j,a}\).
In the column space just defined, the \(2n\) vectors
\[
                 e_l,\ X e_l\qquad (1\le l\le n)
                 \tag{6}
\]
are linearly independent over \(K\), where \(e_l\) denotes a standard constant column.
After clearing denominators a dependence would have the form
\[
                    \sum_{k=0}^m S^k d_k+\sum_{k=1}^m S^{k-1} X h_k=0
\]
with constant columns, and with \(h_0:=0\).
Take the largest \(m\) with \((d_m,h_m)\ne(0,0)\).
The case \(m=0\) is immediate.
Otherwise count the individual \(u^{\pm1}\) in expanded reduced words, as in the [word comparison of v2](Yin_C_A0394_v2.md#the-longest-words-in-the-coefficients).
At length \(m\) every letter survives and no constant term of \(S\) occurs.
The words \(u^{-1}a_1^{-1}\cdots u^{-1}a_m^{-1}\) determine every index by the intervening and final \(H\)-values, allowing the identity.
Their coefficients are \(c_{a_1}^*\cdots c_{a_m}^* d_m\).
Thus \(d_m=0\).
Likewise the words \(a_1u\cdots a_m u\) determine the successive indices and give \(c_{a_1}\cdots c_{a_m}(d_m+h_m)=0\), forcing \(h_m=0\).
This contradiction proves independence.
In particular left evaluation of any rational matrix with \(n\) rows is injective as a map on rational matrices, since the standard constant columns alone are independent over \(K\).
The rows \(e_l^*,e_l^*X^*\) are also independent over \(K\) for the right action of \(S\).
Indeed take adjoints after clearing denominators and use (6) for \(S^*=T_j+\Lambda_j^*\).

### The graph projection and the finite-rank tensor

Write
\[
 \mathcal S:=\operatorname{diag}(S_1,S_2),\quad
 \mathcal P:=P_1\oplus P_2,\quad Q:=Q_F,\quad
 V:=\binom{I_{n_1}}{F},\quad L:=(-F,\ I_{n_2}).
\]
In affiliated matrices the graph formula is
\[
                  Q=V(I_{n_1}+F^*F)^{-1} V^* .
                  \tag{7}
\]
Indeed \(V(I_{n_1}+F^*F)^{-1/2}\) is an isometry onto the graph by the spectral calculus of \(|F|\), since the range of its first component is \(\operatorname{Dom} F\).
In particular \(QV=V\) and \(LQ=0\).
For \(F\) over \(R_\Gamma\), (7) is over the same ring by [matrix regularity and relative inverses](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions).
Thus condition 1 implies condition 3 by [the commutator calculation for regular projections](Yin_C_A0394_v3.md#regular-closure-and-finite-systems).
Condition 2 implies condition 1 since an ordinary inverse of a unit is its relative inverse.

Suppose condition 3 holds.
The intertwining identity gives \(\mathcal S V=V S_1\) and \(L\mathcal S=S_2 L\).
Hence \((1-Q)\mathcal S Q=0\) by (7).
This last identity involves only bounded operators and holds on the whole Hilbert space.
Commuting \(\mathcal P\) with this zero product and writing \(Z:=[\mathcal P,Q]\) gives
\[
   (1-Q)[\mathcal P,\mathcal S] Q
      = Z\mathcal S Q-(1-Q)\mathcal S Z .
      \tag{8}
\]
All terms have finite complex rank, since \(Z\) does and
\[
     B_j':=[P_j,S_j]
            =X_j J_jJ_j^*-J_jJ_j^*X_j^*
\]
by [the terminal projection formula](Yin_C_A0394_v2.md#the-projection-onto-words-ending-in-the-free-generator), with \(J_j\) inserting the identity fiber.
The constant matrices \(\Lambda_j\) commute with \(P_j\).

Use the [finite-rank tensor identification](Yin_C_A0131_v1.md#balancing-and-ordinary-finite-rank) on these finite matrix amplifications.
Only the trace pairing in that argument is needed here, without any generation hypothesis.
A complex rank-one operator from \(L^2(M,\tau)^a\) to \(L^2(M,\tau)^b\) has the form
\[
             \xi\longmapsto x\sum_{l=1}^a\tau(y_l\xi_l)
\]
for a column \(x\) and row \(y\) of \(L^2\) entries.
This identifies finite-rank operators with the algebraic complex tensor product of the column and row spaces.
Indeed the trace pairing represents all continuous linear functionals, and expansion using linearly independent first factors proves injectivity.
Bounded matrices over \(M\) acting before or after the operator multiply the row on the right or the column on the left, respectively.

Include the \(L^2\) entries in \(U\).
Only after this inclusion, multiply the first tensor factor of (8) on the left by \(L\) and the second on the right by \(V\).
These operations are algebraic, including for unbounded \(F\).
With \(Y\) the resulting tensor from \(Z\), we obtain
\[
                   B_2' F-F B_1'=Y S_1-S_2Y
          \quad\text{in } U^{n_2\times1}\otimes_{\mathbb C}U^{1\times n_1}.
          \tag{9}
\]
Here the notation on both sides denotes the outer actions on tensors.
In fact \(L(1-Q)=L\), \(QV=V\) and the intertwining identities move \(\mathcal S\) past \(V,L\) on the right side of (8).
No unbounded operator has been applied to the range of a Hilbert space commutator.

Pass to the tensor product over \(K\) of the target column space with \(t\) acting by \(S_2\) and the source row space with \(t\) acting by \(S_1\).
The right side of (9) vanishes by balancing.
For either index the tensor of \(B_j'\) before this passage is
\[
                \sum_l (X_j e_l)\otimes e_l^*
                      -\sum_l e_l\otimes(e_l^* X_j^*) .
\]
Quotient the first factor over \(K\) by the span of (6) for \(j=2\).
The contribution of \(B_2' F\) disappears.
In the remaining tensor \(F B_1'\) the second factors \(e_l^*,e_l^* X_1^*\) are independent over \(K\).
Applying coordinate functionals on their span, extended linearly over \(K\), shows that all \(F e_l\) and \(F X_1 e_l\) vanish in the quotient.
Only the vanishing of the image of (9) was needed, with no injectivity of the passage to the balanced tensor product.

In particular the columns \(F e_l\) are in the \(K\)-span of (6) for the target.
Clearing a common nonzero scalar polynomial denominator \(q(t)\) gives a bounded group-ring matrix
\[
              Y_m:=q(S_2) F
                  =\sum_{k=0}^m S_2^k D_k
                    +\sum_{k=1}^m S_2^{k-1} X_2 H_k ,
              \tag{10}
\]
with constant rectangular \(D_k,H_k\).
Set \(H_0:=0\) and write \(Y_k\) for truncation to indices at most \(k\).
The matrix \(Y_m\) still satisfies \(S_2Y_m=Y_m S_1\).

### Comparing the maximal words at every degree

If \(Y_m=0\) then \(F=0\), which has the zero pair.
Otherwise choose \(m\) with \((D_m,H_m)\ne(0,0)\).
We descend from \(k=m\) to \(k=0\), starting with \(K_{m+1}:=0\).
At step \(k\) the identity is
\[
            S_2Y_k-Y_k S_1+S_2^{k+1}K_{k+1}=0
            \tag{11}
\]
for a constant matrix \(K_{k+1}\).
Put \(E_k:=D_k+K_{k+1}\).
We will show \(H_k=0\) and recover the coefficient equations (2).

The \(k+1\) individual free letters of any maximal-length contribution to (11) must all survive.
First prescribe \(k\) negative factors \(u^{-1}b_i^{-1}\) with \(b_i\in I_2\), followed by \(u^{-1}a^{-1}\) with \(a\in I_1\cup I_2\).
The resulting word records the entire ordered list.
Its coefficient in (11), after removing the invertible initial product \(c_{2,b_1}^*\cdots c_{2,b_k}^*\), gives
\[
                        c_{2,a}^* E_k=D_k c_{1,a}^* .
                        \tag{12}
\]
Indeed, neither occurrence of the \(X_2 H_k\) term can contribute to an all-negative extension.
For the all-positive word \(b_1u\cdots b_k u\,a u\), removal of the product \(c_{2,b_1}\cdots c_{2,b_k}\) gives instead
\[
                   c_{2,a}(E_k+H_k)=(D_k+H_k)c_{1,a}.
                   \tag{13}
\]
Both comparisons hold for \(k=0\) with the empty product.
At \(k=m\) they force \(I_1=I_2\), since \(E_m=D_m\).
Otherwise a label present on only one side, with invertible coefficient there and zero on the other side, would give \(D_m=0\) and \(D_m+H_m=0\).

For \(k\ge1\) choose \(b_k\ne a\) in the common set, and use the word
\[
       u^{-1}b_1^{-1}\cdots u^{-1}b_k^{-1}a u .
\]
It has length \(k+1\) in the free letters because \(b_k^{-1}a\ne1\).
The meeting pair is recovered uniquely from \(b_k^{-1}a\) by the ordered difference hypothesis.
The earlier indices are recovered from the intervening \(H\)-values, allowing the identity.
A term with different signs cannot contribute since no free letter can cancel at this length.
In the terms producing this word on the left of \(S_2Y_k+S_2^{k+1}K_{k+1}=Y_k S_1\) the last factor is positive.
On the right all \(k\) factors from \(Y_k\) are negative.
Removing the common invertible product \(c_{2,b_1}^*\cdots c_{2,b_k}^*\) gives
\[
                    c_{2,a}(E_k+H_k)=D_k c_{1,a}.
\]
Comparison with (13) gives \(H_k c_{1,a}=0\), hence \(H_k=0\).
At \(k=0\) this already holds by convention.

Equations (12)–(13) now give both weight equations for \(D_k,E_k\).
In particular
\[
              S_2 E_k-D_k S_1=\Lambda_2 E_k-D_k\Lambda_1=:K_k .
\]
For \(k\ge1\), replacing \(Y_k\) in (11) by \(Y_{k-1}+S_2^k D_k\) gives (11) at \(k-1\).
At \(k=0\), (11) gives \(K_0=0\).
Consequently
\[
 A(t):=\frac{\sum_{k=0}^m t^k D_k}{q(t)},\qquad
 B(t):=\frac{\sum_{k=0}^m t^k E_k}{q(t)}
\]
satisfy (2).
Indeed \(E_k-D_k=K_{k+1}\) and \(K_0=K_{m+1}=0\) give \(t(B-A)=\Lambda_2 B-A\Lambda_1\).
Formula (10) gives \(F=\Phi_2(A)\), proving condition 4.

### Evaluation, composition and bounded intertwiners

Conversely a pair solving (2) satisfies the formal identity
\[
                   (t-S_2)B(t)=A(t)(t-S_1)
                   \tag{14}
\]
over the group algebra with central variable \(t\), after clearing denominators.
Choose a common nonzero polynomial denominator \(q(t)\) and write \(\widetilde A:=qA\), \(\widetilde B:=qB\).
Taking left evaluation at \(S_2\) of the polynomial identity gives \(S_2\Phi_2(\widetilde A)=\Phi_2(\widetilde A)S_1\).
To compare the two evaluations, expand
\[
                (t-S_2)^{-1}\widetilde A(t)
                      =\widetilde B(t)(t-S_1)^{-1}
\]
in formal Laurent series at infinity, using \((t-S_j)^{-1}=\sum_{l\ge0}t^{-l-1}S_j^l\).
The coefficients of \(t^{-1}\) give \(\Phi_2(\widetilde A)=\Psi_1(\widetilde B)\).
This matrix intertwines \(S_1,S_2\), so we can divide by \(q(S_2)\) on the left or by \(q(S_1)\) on the right with the same result.
Thus \(F:=\Phi_2(A)=\Psi_1(B)\) is an affiliated intertwiner over \(D_\Gamma\), proving condition 2.
Uniqueness of \(A\) follows from (6), and the last equation of (2) then determines \(B\) since \(tI_{n_2}-\Lambda_2\) is invertible over \(K\).

For any rational matrix \(V(t)\) with \(n_1\) rows we have
\[
                    F\Phi_1(V)=\Phi_2(A V).
                    \tag{15}
\]
For a polynomial \(V\) this follows by moving each \(S_1^k\) past \(F\) and multiplying the constant coefficients of \(V\) on the right.
The same intertwining moves scalar denominators, proving the general case.
For a second pair \((A',B')\) from a third input to system 1, the product \((AA',BB')\) satisfies (2) for the outer data by substitution, using zero coefficients for missing labels.
Equation (15) therefore proves the composition rule.

If \(F\) is bounded and \(P_2F-FP_1\) has finite complex rank, the bounded row \((-F,I_{n_2})\) has a commutator of finite complex rank with the respective terminal projections.
Its kernel is the graph of \(F\), so condition 3 follows by the [kernel argument of v3](Yin_C_A0394_v3.md#regular-closure-and-finite-systems).
Conversely, for bounded \(F\) under condition 3 the first column blocks of \(Q_F\) are
\[
             Q_{11}=(I_{n_1}+F^*F)^{-1},\qquad Q_{21}=FQ_{11}
\]
by (7).
Both have the finite-rank commutator property, and \(Q_{11}\) has a bounded inverse.
The inverse commutator formula and the product rule give the same property for \(F=Q_{21}Q_{11}^{-1}\).
This completes the equivalences.

### Recovering rank from the rational matrices

For any \(j\) and any \(r\)-dimensional \(K\)-subspace of \(K^{n_j}\), \(r\ge1\), we can choose a polynomial matrix \(V(t)=\sum_{k=0}^d t^k V_k\) whose columns form a basis and whose leading coefficient \(V_d\) has full column rank.
Indeed begin with any polynomial basis matrix \(W(t)\) obtained by clearing denominators.
Choose an \(r\)-row submatrix \(M(t)\) with determinant of largest degree \(d\) among nonzero maximal minors.
Set \(V:=W\operatorname{adj}(M)\).
Every entry of \(V\) is a determinant formed by replacing one row of \(M\) by a row of \(W\), hence has degree at most \(d\) if nonzero.
The selected rows give \((\det M)I_r\), proving the claim.

For such a matrix the affiliated column map \(\Phi_j(V)\) is injective.
For \(d=0\) this is immediate.
Otherwise let \(L\) be a constant left inverse of \(V_d\).
Given a column \(x\in U^r\) in the kernel, set
\[
             y_1:=V_d x,\qquad
             y_{l+1}:=S_j y_l+V_{d-l}x\quad(1\le l\le d).
\]
Then \(x=L y_1\) and \(y_{d+1}=\Phi_j(V)x=0\).
The \(d\) equations \(S_j y_l=y_{l+1}-V_{d-l}L y_1\), with the last \(y_{d+1}\) zero, are precisely a homogeneous system with matrix \(I_d\otimes S_j-C\) for a constant \(C\).
By (5) all the \(y_l\) vanish, hence \(x=L y_1=0\).
Thus the rank is \(r\).
This use of the leading coefficients does not assert injectivity for every polynomial basis of the same subspace.

Now put \(r:=\operatorname{rank}_K A\).
Apply the preceding construction to \(\operatorname{im}_K A\), obtaining \(V=A W\) for a rational matrix \(W\).
By (15), \(\Phi_2(V)=F\Phi_1(W)\), so \(\operatorname{rk}_\Gamma F\ge r\).
Apply it also to \(\ker_K A\), obtaining \(V_0\) with \(n_1-r\) independent leading columns.
Again (15) gives \(F\Phi_1(V_0)=0\), hence the kernel projection of \(F\) has trace at least \(n_1-r\).
In both inequalities a zero-dimensional subspace requires no construction.
These comparisons use the [support description of images and kernels](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions) in the affiliated modules.
The two bounds give \(\operatorname{rk}_\Gamma F=r\), and the last equation of (2) gives \(\operatorname{rank}_K B=r\).

### The centralizer and a constant matrix term

With identical data and \(n:=n_1=n_2\), the solution pairs are a \(K\)-subalgebra of \(M_n(K)\oplus M_n(K)\) with identity \((I_n,I_n)\).
Evaluation is an algebra isomorphism onto the stated centralizer by uniqueness, surjectivity and (15).
The parameter pair \((tI_n,tI_n)\) acts by \(S\).
With zero constant term (2) forces \(A=B\), and the other equations require commutation with the weights and their adjoints.
Commutation with any nonzero scalar multiple of a unitary implies commutation with its adjoint, a scalar multiple of its inverse.
Clearing denominators and comparing coefficients now gives (4).
For irreducible weights a commuting complex matrix is scalar, since the nonzero eigenspace for any eigenvalue is invariant under every weight and therefore reduces them.
Finite direct sums use the original label set with weights \(I_d\otimes c_a\) and constant term \(I_d\otimes\Lambda\), so (3) applies to matrices over the centralizer.

For a nonzero constant term it would be too restrictive to replace (2) by simultaneous commutation with all the weights and the constant term.
For example, let \(H=\langle h\rangle\cong\mathbb Z\), take labels \(1,h\), and let
\[
 Y:=(1+h)u+u^{-1}(1+h^{-1}),\qquad
 C:=\begin{pmatrix}1&0\\0&-1\end{pmatrix},\qquad
 \Lambda:=\begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad
 S:=C Y+\Lambda .
\]
The two ordered differences are distinct for each map, and both weights equal \(C\).
A constant matrix commuting with \(C\) is diagonal, and commutation with \(\Lambda\) makes its diagonal entries equal.
But \(Y I_2\) commutes with \(S\), and \(S^2=(Y^2+1)I_2\) by anticommutation.
If \(Y I_2=f(S)\) for \(f\in K\), injectivity of evaluation would give \(f(t)^2=t^2-1\), impossible because the zeros at \(1,-1\) are simple.

### Scope for the two Tasks

For a fixed finite marking of \(\Gamma\), [C131 v1](Yin_C_A0131_v1.md#decision-group-algebra-criterion) identifies solvability of the unrestricted equation for each entry with membership in \(R_\Gamma\).
For a fixed entry one uses a single fraction pair in its finite-rank equation.
Different entries need not share denominators.
The equivalence of conditions 1 and 2 then gives the claimed deletion for the whole intertwiner.
There is no assertion that one entry passing the unrestricted test forces every other entry to pass.
Condition 3 instead uses only a single commutator of the graph projection and the indicated terminal projection.
For a scalar commuting with the specified scalar \(T\), the two closures therefore give precisely the rational functions of \(T\) inside its affiliated centralizer.

This project deduction for Yin uses the [reviewed v3](../audits/reviews/Yin_R_A0336_v3.md#whole-proof-finding) at its general group hypotheses.
It needs no preprint geometry.
The rank formula proves [A0001](../tasks/Yin_T_A0001_v1.md#contract) integrality for the group-ring intertwiners in this class and extends to their regular-closure counterparts.
The [A0003](../tasks/Yin_T_A0003_v3.md#contract) conclusion is limited by the specified intertwining identity.
Neither conclusion is a reduction of arbitrary group-ring matrices or arbitrary affiliated elements to these intertwiners.
A bounded search on 2026-12-12 UTC for centralizers of elements of free group algebras and division closures, weighted radial elements and finite-rank intertwiners supplied no external input to the proof.

## Assessment history

### Decision rational-intertwiners

| Field | Value |
| --- | --- |
| date | 2026-12-12T20:42 |
| status | open |
| reason | The graph argument, rational classification and rank formula with arbitrary constant matrices await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All four conditions, the bounded version, the rational equations, evaluations and rank, both centralizers and the simultaneous and scalar deletion conclusions. |
| argument | [Argument](#argument) | Affiliated graph, balancing over the rational function field, descending word comparisons, evaluation and composition, rank by leading columns, constant term example and Task applications. |
| dependency | [Constant shifts and projections](Yin_C_A0394_v3.md#decision-reviewed-regular-band-annihilators) | Injectivity of every constant shift with the same labels and amplified weights, and the finite-rank commutator calculation for projections over the regular closure. |
| dependency | [Terminal projection](Yin_C_A0394_v2.md#the-projection-onto-words-ending-in-the-free-generator) | Formula for the commutator with the free product operator, extended here by a commuting constant matrix. |
| dependency | [Finite-rank tensors and the unrestricted equation](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Tensor identification before inclusion in affiliated entries, and the criterion for each entry when the group is finitely generated. |
| dependency | [Scalar Gram elimination](Yin_C_A0131_v2.md#linear-pencils-for-scalar-rational-operations) | Inversion of an injective bounded square group-ring matrix inside the matrix ring over the scalar division closure. |
| dependency | [Regular closure and support projections](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions) | Regularity, relative inverses and support calculations in affiliated matrices and the regular closure. |

### Decision reviewed-rational-intertwiners

| Field | Value |
| --- | --- |
| date | 2026-12-12T20:54 |
| status | proved |
| reason | I accept the proof, including both affine constant terms and the joint test on all entries of a rectangular intertwiner. In the scalar case this gives an individual test for every affiliated operator commuting with the specified scalar. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All four conditions, the bounded version, the rational equations, evaluations and rank, both centralizers and the simultaneous and scalar deletion conclusions. |
| argument | [Argument](#argument) | Affiliated graph, balancing over the rational function field, descending word comparisons, evaluation and composition, rank by leading columns, constant term example and Task applications. |
| dependency | [Constant shifts and projections](Yin_C_A0394_v3.md#decision-reviewed-regular-band-annihilators) | Injectivity of every constant shift with the same labels and amplified weights, and the finite-rank commutator calculation for projections over the regular closure. |
| dependency | [Terminal projection](Yin_C_A0394_v2.md#the-projection-onto-words-ending-in-the-free-generator) | Formula for the commutator with the free product operator, extended here by a commuting constant matrix. |
| dependency | [Finite-rank tensors and the unrestricted equation](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Tensor identification before inclusion in affiliated entries, and the criterion for each entry when the group is finitely generated. |
| dependency | [Scalar Gram elimination](Yin_C_A0131_v2.md#linear-pencils-for-scalar-rational-operations) | Inversion of an injective bounded square group-ring matrix inside the matrix ring over the scalar division closure. |
| dependency | [Regular closure and support projections](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions) | Regularity, relative inverses and support calculations in affiliated matrices and the regular closure. |
| review | [Whole independent finding](../audits/reviews/Yin_R_A0336_v4.md#whole-proof-finding) | All rational equations, the graph commutator, composition, rank formula, centralizers and scope of deletion. |

## Current assessment

[Selected decision](#decision-reviewed-rational-intertwiners)
