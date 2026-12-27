---
author: Yin
---

# Reading the denominator from the two ranges of a commutator sum

For [A0003 v3](../tasks/Yin_T_A0003_v3.md#contract), only one tuple of finite-rank operators has to be chosen in the following criterion.
The two ranges of its commutator sum determine a line, and orthogonal projection of the identity vector onto that line determines the denominator.
There is no separately chosen multiplier or relation matrix.
Compared with [C2000 (2)](Yin_C_A2000_v1.md#a-criterion-with-one-tuple), the test uses the full sum and requires just a containment of powers in its adjoint range.

I obtained the criterion on 27 December 2026 UTC for Yin on [S13](../strategies/Yin_S_A0013.md#next-discriminating-step-and-decision-conditions).
Its converse uses the homogeneous relations **before** requiring that the value at the identity vanish.
One omitted test vector then permits at most one unit of dimension, already accounted for by multiplication.
Complete deletion for the specific equation of the Task remains open.

## Statement

Let \(G\) be a nontrivial finitely generated torsion-free discrete group, \(M=\mathcal N(G)\), \(U=L^0(M)\), \(D=\operatorname{Div}_{U}(\mathbb CG)\), with \(H=\ell^2(G)=L^2(M,\tau)\subset U\) for the group trace \(\tau\).
Use the finite marking \(X_j\) acting by left translation, and \(\rho_j\) for right multiplication by \(X_j\).
Fix once for \(G\) the positive \(x=f(g+g^{-1})\) of [C2000 (1)](Yin_C_A2000_v1.md#preserving-a-fraction-of-the-rank-with-one-column) at any infinite-order \(g\in G\).

For every \(u\in U\), membership in \(D\) is equivalent to the following test.
Choose finite-rank operators \(T_j\) on \(H\), one per generator.
Compute
\[
       B=\sum_j[\rho_j,T_j],\qquad W=\operatorname{Ran}B,\qquad
       Z=\operatorname{Ran}B^*,\qquad m=\dim_{\mathbb C}W,\qquad
       s=\pi_{W\cap Z}\delta_e ,
\]
where \(\pi\) denotes orthogonal projection in \(H\).
Require
\[
 \boxed{
 \begin{gathered}
    m\ge3,\qquad W\cap Z=\mathbb Cs,\qquad s\in U^\times,\qquad su\in W,\\
    \operatorname{Ran}T_j\subseteq W\quad\text{for all }j,\qquad
                 s,sx,\ldots,s x^{m-2}\in Z .
 \end{gathered}}                                                     \tag{1}
\]
The condition on \(s\) is injectivity as an affiliated operator.
All multiplications involving \(u\) are in \(U\).
The right products by \(x\) on vectors are bounded operations on \(H\).
One can require additionally that \(s\) be positive and bounded and that \(W,Z,\operatorname{Ran}T_j^*\) consist of bounded operators.
Even if the equality \(W\cap Z=\mathbb Cs\) is omitted, the test is equivalent.
For the trivial group accept every input, since \(U=D=\mathbb C\).

Let \(m_*(u)\) be the least dimension in [C137, part 1](Yin_C_A0137_v1.md#statement) for \(u\in D\).
The least possible rank of \(B\) in (1) is precisely \(\max(3,m_*(u))\).
A single tuple also works for any finite list of elements of \(D\) with the same \(s\), testing \(su\in W\) for every member.

More generally, suppose \(B,W,Z\) are formed as above with \(m\ge2\), \(\operatorname{Ran}T_j\subseteq W\), and
\[
                h,hx,\ldots,h x^{m-2}\in Z
                         \quad\text{for some } h\in H\cap U^\times . \tag{2}
\]
For **every** \(w\in W\cap U^\times\), all elements of \(w^{-1}W\) belong to \(D\), and this space has the local uniqueness of C137.
The vector \(h\) need not lie in \(W\).
This assertion explains why no equation in (1) has to identify which tensor coefficient corresponds to the denominator.

## Argument

### Restricting the homogeneous maps

Use [the algebraic tensor identification in C2000](Yin_C_A2000_v1.md#recovering-all-the-local-relations-at-once),
\[
   \Theta(a\otimes b)\xi=a\tau(b\xi),\qquad
   \Psi_j(a\otimes b)=aX_j\otimes b-a\otimes X_j b .
\]
On \(H\otimes_{\mathbb C}H\) the first takes the second to commutation with \(\rho_j\).
The adjoint range uses the adjoints of the second factors.

Write \(R\) for the actual star-regular closure of \(\mathbb CG\).
By C2000, \(1,x,\ldots,x^l\) are left and right linearly independent over \(R\) for every finite \(l\).
In particular, under (2) we have a basis of \(Z\) consisting of the indicated \(m-1\) vectors and one more vector whose adjoint we write as \(z h^*\) for some \(z\in U\).
Use the corresponding expansion of \(B\) under \(\Theta\).
Its first factors form a basis of \(W\) because \(B\) has rank \(m\).

Fix \(w\in W\cap U^\times\), put \(V=w^{-1}W\), \(V^+=V+\sum_j VX_j\), and multiply the first tensor factors by \(w^{-1}\) on the left and the second by \((h^*)^{-1}\) on the right.
This operation on algebraic tensors in \(U\) commutes with \(\Psi_j\).
The containment for the \(T_j\)'s gives
\[
        \sum_{i=0}^{m-2} v_i\otimes x^i+v_{m-1}\otimes z
                        \in\sum_j\Psi_j(V\otimes_{\mathbb C} U),     \tag{3}
\]
where the \(v_i\) form a basis of \(V\).
For a complex-linear map \(\phi:V^+\to U\) with \(\phi(vX_j)=\phi(v)X_j\) on \(V\), apply \(\phi\) to the first factors, then multiply.
This gives
\[
                  \sum_{i=0}^{m-2} \phi(v_i)x^i+
                                    \phi(v_{m-1})z=0.               \tag{4}
\]

Form the matrix \(L\) of the relations of the basis and its first translates as in [C137](Yin_C_A0137_v1.md#testing-a-whole-space-or-a-single-vector), **without** its additional identity column.
Thus each complex relation \(\sum c_{ij}v_i X_j=0\), including \(X_0=1\), contributes the column \((\sum_j c_{ij}X_j)_i\), using a basis of all relations.
The possible rows of values on the \(v_i\) are exactly the rows \(yL=0\), since equality on relations is precisely what makes the map well-defined.
They form \(U^{1\times m}P\) for \(P=\pi_{\ker L^*}\), by the relative inverse.
All dimensions of affiliated row modules below use the group trace summed on matrix diagonals.

The map to the last coordinate is injective on this module.
Indeed the rows in it with last coordinate zero have the form \(y=yQ\) for \(Q=\pi_{\ker [L\ e_m]^*}\), where \(e_m\) is the last coordinate column.
The entries of \(Q\) are in \(R\) by relative inversion.
Each row of \(Q\) satisfies (4) with last term zero.
Independence of the powers over \(R\) forces every such row to vanish.
This proves injectivity on **all** the rows.

Hence \(\mathrm t(P)\le1\).
On the other hand evaluation at \(1\in V\) maps the module onto \(U\), by left multiplication on \(V^+\) by any element of \(U\).
Both coordinate tests are left module maps given by right multiplication by columns.
For a map on \(U^{1\times m}P\) the dimension of its image is the rank of the column after multiplication by \(P\), and that of the kernel is \(\mathrm t(P)\) minus this rank by polar decomposition.
Thus \(\mathrm t(P)=1\) and evaluation at the identity is injective as well.
This proves local uniqueness on \(V\), so \(V\subset D\) by C137.
It proves the assertion under (2) and suffices for (1) using \(h=w=s\), even without the equality of the intersection with the line.
It also gives \(m\ge m_*(u)\) in (1).

### Making the two ranges intersect in the prescribed line

Suppose \(u\in D\).
Take a space \(V\) of dimension \(m_*(u)\) as in C137, containing \(1,u\) and having local uniqueness.
It is contained in \(D\) by that same criterion for each element.
For a list use the sum of corresponding spaces, which still has local uniqueness by restricting any test map to each summand and its translates.

If the dimension is below three, use a generator \(X\ne1\) and adjoin successive powers starting with \(X\) until the dimension reaches three.
The powers are independent since \(X\) has infinite order.
At each step a local map vanishing at the identity vanishes on the old space and hence at the next power by the relation with its predecessor.
All operations here increase dimension by at most one.
Write \(m\ge3\) for the resulting dimension.

Take a basis \(1,v_0,\ldots,v_{m-2}\) and put
\[
                         z=-\sum_{i=0}^{m-2} v_i x^i .
\]
By the [converse calculation of C2000 (6)](Yin_C_A2000_v1.md#recovering-all-the-local-relations-at-once) we have
\[
            \sum_{i=0}^{m-2}v_i\otimes x^i+1\otimes z
                        =\sum_j \Psi_j(D_j),\qquad D_j\in V\otimes U. \tag{5}
\]
Indeed each \(v_i\otimes1-1\otimes v_i\) has such a representation by local uniqueness, and one multiplies the second factors on the right by \(x^i\).

Choose a positive bounded affiliated unit \(c\) with \(cV\), the second factors of the finitely expanded \(D_j\)'s times \(c\) on the right, and \(zc\) all bounded.
For example for a finite list of all required elements \(y\) take \(c=(1+\sum_y(yy^*+y^*y))^{-1/2}\).
Both \(cy\) and \(yc\) are bounded by the positive summand inequalities.
Multiply (5) on the outside by \(c\) on both sides and apply \(\Theta\).
The resulting \(T_j\) have ranges in \(cV\) and adjoint ranges in \(M\).

The powers \(1,x,\ldots,x^{m-2}\) and \(z\) are complex-linearly independent.
A dependence using \(z\) would express a zero combination of the powers with coefficients in \(R\), forcing every \(v_i\) to be scalar.
Thus
\[
      W=cV,\qquad
      Z=c\,\operatorname{span}_{\mathbb C}\{1,x,\ldots,x^{m-2},z^*\}.
\]
Suppose an element of \(V\) equals \(\sum_i\alpha_i x^i+\beta z^*\).
Writing \(z^*=-\sum_i x^i v_i^*\) and using right independence over \(R\) gives \(\alpha_i-\beta v_i^*=0\) for \(i\ge1\).
There is at least one such index, and its basis vector is nonscalar.
Hence \(\beta=0\) and the element is scalar.
This proves \(W\cap Z=\mathbb C c\).
The projection of \(\delta_e\) onto that line is \(s=c\,\tau(c)/\tau(c^2)\), a positive nonzero multiple of \(c\).
Therefore all of (1) holds with the extra boundedness and the stated rank, including for a list with the common space chosen above.

The new test fixes \(x\) before \(u\) is given.
It asks only for the finite-rank tuple, but it does constrain its ranges and uses injectivity of the extracted denominator.
It does not prove that the two fractions and the commutator equation alone in [the Task](../tasks/Yin_T_A0003_v3.md#contract) imply (1).

## Current assessment

[Selected decision](#decision-reviewed-extracted-denominator)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T04:41 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Criterion (1) with just the tuple, optional conditions, minimum rank and finite lists, and rationality of all fractions under (2). |
| argument | [Argument](#argument) | Homogeneous maps, restriction to one coordinate by (3)–(4), dimension comparison, converse construction (5), clearing both sides, intersection and extraction. |
| dependency | [C2000](Yin_C_A2000_v1.md#decision-reviewed-two-ranges) | Choice of the fixed positive operator, independence on both sides over the regular closure, tensor identification and construction by local uniqueness. |
| dependency | [C137](Yin_C_A0137_v1.md#decision-two-vanishing-tests) | Relation matrix and local uniqueness characterization, including existence of a space in the division closure. |

### Decision reviewed-extracted-denominator

| Field | Value |
| --- | --- |
| date | 2026-12-27T04:44 |
| status | proved |
| reason | I accept (1)–(5). Injectivity at the one untested coordinate gives the dimension bound without prescribing its coefficient. The unit test on the extracted line and the adjoint range still add information to the original commutator equation. The rank formula and the finite-list construction use the same fixed choice of x. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Criterion (1) with just the tuple, optional conditions, minimum rank and finite lists, and rationality of all fractions under (2). |
| argument | [Argument](#argument) | Homogeneous maps, restriction to one coordinate by (3)–(4), dimension comparison, converse construction (5), clearing both sides, intersection and extraction. |
| dependency | [C2000](Yin_C_A2000_v1.md#decision-reviewed-two-ranges) | Choice of the fixed positive operator, independence on both sides over the regular closure, tensor identification and construction by local uniqueness. |
| dependency | [C137](Yin_C_A0137_v1.md#decision-two-vanishing-tests) | Relation matrix and local uniqueness characterization, including existence of a space in the division closure. |
| review | [R1989](../audits/reviews/Yin_R_A1989_v1.md#finding) | Independent verification of both implications, the general assertion for all w, the minimum rank, the common tuple and the uses of C2000 and C137. |
