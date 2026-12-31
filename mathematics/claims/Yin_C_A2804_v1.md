---
author: Yin
---

# Dividing a transfer at its common output difference

For [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md), the extra positions of a proposed transfer in [C2802](Yin_C_A2802_v1.md#the-equal-weights) can change all the counts on the original positions.
Here we allow arbitrary extra entries outside the prescribed private positions.
The common direction on the right gives a restriction using the commensurator of its cyclic group.
The test uses the opposite inverse identity from the one defining the transfer.

## Statement

### A matrix factor and the commensurator

Take a torsion-free discrete group \(G\), a nonidentity \(z\in G\), and set \(Z=\langle z\rangle\).
Write
\[
  C=\{c\in G:c z^m c^{-1}=z^l\text{ for some nonzero integers }m,l\},
                       \qquad \lambda(c)=l/m .
\]
This is the commensurator of \(Z\), and \(\lambda:C\to\mathbb Q^\times\) is a homomorphism, since powers can be made common before composing the conjugations.

Use the left regular affiliated algebra \(U_G\) with group trace summed on matrix diagonals.
Let \(Y\in M_k(\mathbb ZG)\), \(A\in M_k(\mathbb QG)\), \(k\ge1\), satisfy
\[
                        Y A=(1-z)I_k .                                   \tag{1}
\]
Decompose \(Y=\sum_i Y_i x_i\) with \(Y_i\) over \(\mathbb Z C\) and \(C x_i\) distinct right cosets.
Then **each** \(A(1-z)^{-1}Y_i\) has finite rational support.
For any \(N\lhd C\) containing \(Z\), sum coefficients of \(A\) over the left cosets \(xN\).
Write \(\pi_N(A)\) for the resulting matrix over \(\mathbb Q[C/N]\), with each row split into rows by the left cosets \(xC\) it uses, identifying \(x cN\) with \(cN\) for a fixed representative \(x\).
Then
\[
                \boxed{\quad
                \pi_N(A)\left(\sum_{c\in C}\lambda(c)(Y_i)_c\,cN\right)=0
                \qquad\text{for every }i .
                \quad}                                                     \tag{2}
\]
Here \((Y_i)_c\) is the numerical coefficient matrix at \(c\).
No normality of \(Z\) in \(C\), or of \(C\) in \(G\), is needed for (2).

If \(Z\lhd C\), then either \(\pi_Z(A)\) has regular rank strictly below \(k\), or
\[
                 Y=(1-z)V,\qquad V\in M_k(\mathbb ZG),\qquad
                 V A=A V=I_k,\qquad
                 \mathcal P_G(Y)=\mathcal P_G(V).                          \tag{3}
\]
In fact (3) follows whenever all the second matrices in (2) vanish at \(N=Z\).
Here \(\mathcal P\) is the integral of the logarithm on positive singular values omitting the kernel.
Each entry of \(V\) is a sum of at most \(\|Y\|_{\ell^1}\) signed terms of the form
\[
                   (1+z+\cdots+z^{m-1})g,\qquad m\ge1,\quad g\in G .
\]
The bound does not restrict the lengths \(m\).

### Columns with private positions

Let \(Z\) be central in a subgroup \(H\) of \(G\) containing \(Z\).
Take an injective \(k\)-by-\(n\) matrix \(Y^{(0)}\) over \(\mathbb ZG\), and a finite nonempty family \(W_j\in(\mathbb QG)^n\) with
\[
                 Y^{(0)} W_j=a e_{r_j}g_j (1-z),\qquad
                 a\in\mathbb Q^\times,\qquad g_j\in G .                 \tag{4}
\]
For each \(j\) require one pair \((d_j,w_j H)\) of input coordinate and left coset where \(W_j\) has only the term \(w_j\) with coefficient one, and where all other \(W_l\) vanish.
Write \(J\) for this index set.
There are no restrictions on the entries at the other positions.

For each used row \(r\), choose one index \(j(r)\) on that row.
Then
\[
              c_j=g_{j(r_j)}^{-1}g_j\in C,\qquad
              c_j H\ \text{distinct within each row}.
                                                                          \tag{5}
\]
In particular \(|J|\le k[C:H]\).
When every row is used, \(n=k\) and (1) holds with
\[
             Y=\operatorname{diag}(g_{j(r)}^{-1})\,Y^{(0)},\qquad
             A=a^{-1}[\,W_{j(r)}\,]_{r=1}^k.
\]
If also \(Z\lhd C,\ [C:H]<\infty\), then
\[
                         |J|\le [C:H]\operatorname{rk}_{C/Z}\pi_Z(A).   \tag{6}
\]
If \(C/Z\) is torsion-free, either (3) holds, or \(|J|\le(k-1)[C:H]\), or there is a torsion-free counterexample even to individual finiteness in A0006.
For \(k=1\) the alternative between (3) and an individual counterexample requires no finite index, still assuming \(Z\lhd C\) and \(C/Z\) torsion-free.

In this scalar case with \(a\notin\mathbb Z\), (3) forces a nonmonomial unit of \(\mathbb Q[G/K]\) for every \(K\lhd G\) contained in \(H\), including the trivial subgroup.
In particular (3) is impossible if any such quotient has only monomial rational units.
The assertion is conditional and does not assume any general unit conjecture.

### Application to equal weights

For the common residual of [C2801 (2)](Yin_C_A2801_v1.md#statement) take \(z=\zeta,\ a=D_0/Q\).
A group element on the right of \(1-\zeta\) in \(H\) may be put on its left.
The data group \(H\) has \(H/Z\) torsion-free by the [triangle construction of C787](Yin_C_A0787_v1.md#a-central-element-for-prescribed-triangular-relations).
The additional normality and torsion conditions on \(C\) are not automatic in a larger group.
If (4) uses all rows and (3) holds, then \(D_0 A\) is integral for the placements of C2802.
With \(M\) occupied input pairs as there, and \(\|Y^{(0)}\|_{\ell^1}\le B\), one has at all large stages
\[
              \mathcal P_G(V)
                 \le k\log(2+B)-cP\,|J|/M                              \tag{7}
\]
for an absolute \(c>0\).
Thus in this case success with fixed order, bounded coefficient sum and \(P|J|/M\to\infty\) would also force unbounded negative logarithms for the indicated integral matrices with finite rational inverses.
The bounded coefficient sum is imposed only on \(Y^{(0)}\).

## Argument

### Separating the blocks on the right

The circle law on \(Z\) makes \(1-z\) invertible in \(U_G\).
Thus \(Y\) has the right inverse \(F=A(1-z)^{-1}\).
In a finite von Neumann algebra the affiliated algebra is directly finite.
Indeed a square with right inverse has full final support and hence full initial support by equality of the two traces in polar decomposition, and the relative inverse is then two-sided.
Consequently
\[
                            \sum_i F Y_i x_i=I_k.                       \tag{8}
\]
Each summand on the left has entries given by finite sums of fractions on left cosets of cyclic groups
\[
                              x_i^{-1} c^{-1} Z c x_i
                              \qquad(c\in C).
\]
This follows by moving the right multiplier \(c x_i\) to the left of the fraction.
All denominators are primitive and numerators rational.
Within one summand these subgroups are commensurable with \(x_i^{-1}Zx_i\).
Between different summands they have trivial intersection, since a nontrivial intersection would give commensurability and hence \(C x_i=C x_j\).
Apply [C2797 (1)](Yin_C_A2797_v1.md#coefficients-and-intersections) with rational coefficients to each entry of one summand against the other summands and the identity on the other side.
Every intersection has at most one element.
This proves finiteness with rational coefficients, also after removing \(x_i\) on the right.

Choose \(m>0\) so \(c z^m c^{-1}=z^{\lambda(c)m}\) on all supports of the \(Y_i\).
Write \(S_l(z)=(1-z^l)/(1-z)\) for any nonzero integer \(l\), a Laurent polynomial with coefficient sum \(l\).
Then
\[
          (F Y_i)(1-z^m)
                = A\sum_c (Y_i)_c S_{\lambda(c)m}(z)c .                \tag{9}
\]
Project onto \(G/N\).
The left side vanishes since \(F Y_i\) is finite and \(z^m\in N\).
Right multiplication by \(C\) is well defined there since \(N\lhd C\).
The right side therefore projects to the product in (2) times \(m\), proving (2).

If \(Z\lhd C\), then \(\lambda(c)\) is a sign, constant on each \(cZ\).
Thus vanishing of the second factor of (2) at \(Z\) is precisely vanishing of the ordinary projection of \(Y_i\) to \(C/Z\).
A nonzero second factor supplies a nonzero finitely supported kernel vector, forcing the stated strict rank drop by faithfulness of the regular trace.
Otherwise the coefficients of \(Y\) sum to zero on every right coset \(Z x\), since \(Z\) is normal inside \(C\).
Pair the signed monomials there after expanding integer multiplicities.
Each difference \(z^b x-z^d x\) with \(b<d\) is \(1-z\) times \((1+\cdots+z^{d-b-1})z^b x\), with the opposite order giving the negative.
This gives \(V\) with the stated interval bound.
Cancel \(1-z\) in (1) and use direct finiteness to get \(V A=A V=I_k\).
The [determinant multiplication rule of C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) and the circle logarithm zero give (3).

### Many columns

For each used row \(r\), (4) and the affiliated left inverse give
\[
          a (Y^{(0)})^\dagger e_r(1-g_j z g_j^{-1})
                           =W_j g_j^{-1}\qquad(r_j=r).
\]
The right side has a nonzero projection on the cosets of the conjugate cyclic group, since before translation the private term survives summation over \(Z\le H\).
Thus [C2802 (1)](Yin_C_A2802_v1.md#a-common-cyclic-subgroup) puts all the \(g_j z g_j^{-1}\) for the row in one infinite cyclic group.
This proves membership in (5).
If \(g_l=g_j h\) for \(h\in H\) on the same row, then \(W_l=W_j h\) by (4), centrality and injectivity.
The private position of \(W_j\) forbids this for \(l\ne j\).
This gives (5) and the count.

If every row occurs, the output in (4) at each such row is a unit in the affiliated algebra on that coordinate.
The range projection of \(Y^{(0)}\) is therefore full.
The initial projection is also full by injectivity, proving \(n=k\).
Equation (1) holds by construction.
Under \(Z\lhd C\) one has
\[
      W_j/a= A e_{r_j}(1-z)^{-1} c_j(1-z)
         =\begin{cases}
             A e_{r_j} c_j &\lambda(c_j)=1,\\
            -A e_{r_j} c_j z &\lambda(c_j)=-1.
           \end{cases}                                                 \tag{10}
\]
This uses \(1-z^{-1}=-z^{-1}(1-z)\).
Thus after projection these columns belong to the range of \(\pi_Z(A)\) on the Hilbert space over \(C/Z\).
In identifying rows, keep the same representatives \(x\) of \(xC\) for all columns and include zero rows if needed.

Now restrict the right action to \(H/Z\), so that the coordinates on cosets \(xC\) split further into the original \(H\)-positions with coefficients in the group algebra of \(H/Z\).
At its private position the projected \(W_j/a\) has one term of coefficient \(1/a\), absent in all other columns.
The column map on \(\ell^2(H/Z)^J\) thus has lower bound \(1/|a|\), and its range has \(H/Z\)-dimension \(|J|\).
By (10) it lies in the closed range space of \(\pi_Z(A)\), using right equivariance.
At finite index the latter dimension is \([C:H]\) times the regular rank over \(C/Z\), since every diagonal trace is repeated once per coset by right translation.
This proves (6).

In the torsion-free case for \(C/Z\), a nonintegral rank of this finite rational matrix is a failure of complex strong Atiyah, hence by [C1114](Yin_C_A1114_v1.md#statement) yields an individual torsion-free counterexample to A0006.
Otherwise a rank drop costs at least one.
For \(k=1\) even at infinite index, \(\pi_Z(A)\) is nonzero by the private term, so a drop in rank would already give a nonintegral rank.
Finally in (3) the scalar inverse \(A\) projects to a unit in \(\mathbb Q[G/K]\) whose inverse is integral.
The private term of coefficient \(1/a\) survives since \(K\le H\).
A monomial unit with this coefficient would have inverse coefficient \(a\), contrary to \(a\notin\mathbb Z\).

### The logarithmic estimate

With the placements in C2802, \(Q W_j\) is integral and \(D_0\) is polynomially bounded.
Thus \(D_0 A\) is integral.
The [private-position comparison of C2799](Yin_C_A2799_v1.md#dimension-on-the-assigned-cosets) applies to (4) as in C2802.
The input map has lower bound one and the output norm is at most \(2\sqrt{|J|} D_0/Q\), exponentially small in \(P\).
The positive singular mass of \(Y^{(0)}\) through \(e^{-c'P}\) is at least \((1-e^{-2c'P})|J|/M\) after choosing a sufficiently small fixed \(c'>0\).
The positive logarithmic integral is at most \(k\log(2+B)\).
The normalizing diagonal is unitary, so (3) gives (7).

## Current assessment

[Selected decision](#decision-reviewed-commensurator-transfer)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T20:00 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Right-coset blocks of the inverse, commensurator relations, rank bound, factorization, scalar units on quotients and estimate (7). |
| argument | [Argument](#argument) | Separation by intersections, clearing powers, detecting private terms and restricting the regular dimension. |
| dependency | [C2797](Yin_C_A2797_v1.md#decision-reviewed-primitive-denominators) | Finite sum on singleton intersections with rational coefficients. |
| dependency | [C2802](Yin_C_A2802_v1.md#decision-reviewed-orbit-counts) | Common period, auxiliary placements and small residual norm. |
| dependency | [C2799](Yin_C_A2799_v1.md#decision-reviewed-position-count) | Trace compression at private positions. |
| dependency | [C2801](Yin_C_A2801_v1.md#decision-reviewed-prescribed-weights) | Equal-weight construction and polynomial clearing factor. |
| dependency | [C787](Yin_C_A0787_v1.md#decision-reviewed-superlinear-loss) | Torsion-free quotient obtained by killing the central generator. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Determinant multiplication and logarithm of an injective square. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | A failure of complex rank integrality yields an individual torsion-free example. |
| support | [C2680](Yin_C_A2680_v1.md#decision-reviewed-orbit-cancellation) | Comparison with the scalar quotient test based on the original product. |

### Decision reviewed-commensurator-transfer

| Field | Value |
| --- | --- |
| date | 2026-12-31T20:08 |
| status | proved |
| reason | I accept the proof with both reviews. R2794 checks the two inputs outside the first review. One copy of Q clears every original row, including the removed lines, and the original and auxiliary apices give a single complex with the same central element through all repetitions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Right-coset blocks of the inverse, commensurator relations, rank bound, factorization, scalar units on quotients and estimate (7). |
| argument | [Argument](#argument) | Separation by intersections, clearing powers, detecting private terms and restricting the regular dimension. |
| dependency | [C2797](Yin_C_A2797_v1.md#decision-reviewed-primitive-denominators) | Finite sum on singleton intersections with rational coefficients. |
| dependency | [C2802](Yin_C_A2802_v1.md#decision-reviewed-orbit-counts) | Common period, auxiliary placements and small residual norm. |
| dependency | [C2799](Yin_C_A2799_v1.md#decision-reviewed-position-count) | Trace compression at private positions. |
| dependency | [C2801](Yin_C_A2801_v1.md#decision-reviewed-prescribed-weights) | Equal-weight construction and polynomial clearing factor. |
| dependency | [C787](Yin_C_A0787_v1.md#decision-reviewed-superlinear-loss) | Torsion-free quotient obtained by killing the central generator. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Determinant multiplication and logarithm of an injective square. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | A failure of complex rank integrality yields an individual torsion-free example. |
| support | [C2680](Yin_C_A2680_v1.md#decision-reviewed-orbit-cancellation) | Comparison with the scalar quotient test based on the original product. |
| dependency | [C1108](Yin_C_A1108_v1.md#decision-reviewed-divergence) | Original sheet and correction entries of V in (13) and the shared presentation over the copies, as used in C2801. |
| review | [R2792](../audits/reviews/Yin_R_A2792_v1.md#finding) | Independent review of the matrix and column assertions and (7), reserving the denominator and triangle presentation checks. |
| review | [R2794](../audits/reviews/Yin_R_A2794_v1.md#finding) | Independent verification of the full application, including the actual common denominator, central quotient and trace estimate. |
