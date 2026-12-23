---
author: Yin
---
# Cyclic cosets and the relations from both sides of a range projection

A shortest zero divisor gives two spaces of finite vectors, one in the closure of its range and the other in the orthogonal complement.
We impose the adjoints of all these vectors as relations on one cyclic vector, allowing a small perturbation of the second space.
The images of the cyclic vector are linearly independent on every cyclic coset, yet the dimension of their span on inverse Følner sets grows sublinearly in the size of those sets.
There is also a unitary representation satisfying all the relations at once.

A delegated researcher for Yin developed this project deduction on 23 December 2026 UTC for [the amenable zero-divisor question](../tasks/Yin_T_A0002_v2.md#contract) along [S10](../strategies/Yin_S_A0010.md#current-allocation).
It combines the [cyclic denominator argument of C1098](Yin_C_A1098_v1.md#recovering-a-projection-on-cyclic-cosets) with the [support relations of C1399](Yin_C_A1399_v1.md#quotients-by-relations-on-one-support).
The simultaneous equations extend the idea of the [two approximate zeros in C1133](Yin_C_A1133_v1.md#why-a-first-variation-cannot-be-invertible) to all finite vectors in the two spaces.

## Statement

Let \(G\) be a torsion-free amenable discrete group.
Suppose \(x\) has least support size among the nonzero elements of \(\mathbb C[G]\) with a nonzero right annihilator in \(\mathbb C[G]\).
Normalize by translation and scaling so that its coefficient at the identity \(1\) is one.
Put
\[
 S=\operatorname{supp}x,\qquad m=|S|,\qquad H=\langle S\rangle,
 \qquad R=\mathbb C[H],\qquad A=\overline{xR}\subseteq\ell^2(H).
\]
Use left convolution, let \(P\in\mathcal N(H)\) be the orthogonal projection onto \(A\), and set \(Q=1-P\), \(\rho=\tau(P)\) for the group trace at \(1\).
Write
\[
 A_0=A\cap R,\qquad B_0=A^\perp\cap R.
\]
For any \(h\in R\) with \(\|h-1\|_{C_r^*(H)}<1\), form the left ideal, the left module and its cyclic vector
\[
 D_h=A_0^*+B_0^*h^*,\qquad V_h=R/D_h,\qquad v_h=[1].
\]
Here \(U^*=\{a^*:a\in U\}\), using the convolution adjoint.
Both \(A_0\) and \(B_0\) are right ideals since their defining spaces are invariant under right translation.
For \(L\subseteq H\) let \(\mathbb C[L]\) denote the finite sums supported in \(L\).

### Algebraic relations

For every left or right coset \(C\) of a cyclic subgroup of \(H\),
\[
                     D_h\cap\mathbb C[C]=0.                         \tag{1}
\]
Thus the labeled vectors \(g v_h\) are linearly independent on each such coset and \(V_h\) is infinite dimensional.
On the inverse of the shortest support one has
\[
          \dim_{\mathbb C}\mathbb C[S^{-1}]v_h>1/\rho .             \tag{2}
\]
In particular this dimension is at least three when \(\rho\le 1/2\).

For a finite nonempty \(L\subset H\) put \(L_h=\{t\in H:(\operatorname{supp}h)t\subseteq L\}\) and write \(U[L]=U\cap\mathbb C[L]\).
Then
\[
 \dim_{\mathbb C}\mathbb C[L^{-1}]v_h
 \le |L|-\dim_{\mathbb C} A_0[L]-\dim_{\mathbb C} B_0[L_h].          \tag{3}
\]
For each fixed \(h\) the right hand side is \(o(|L|)\) along every left Følner sequence in \(H\).
When \(h=1\) it equals the rank of the exterior block \((1-P_L)P P_L\), where \(P_L\) is coordinate projection onto \(\mathbb C[L]\).
In the sign case \((x^\chi)^*x=0\), with \(x^\chi=\sum_{s\in S}\chi(s)x_s s\) for a character \(\chi:H\rightarrow\{1,-1\}\), this upper bound at \(h=1,\ L=S\) is \(m-2\).

### Simultaneous unitary equations

For each \(h\) as above there exist a unitary representation \(\sigma\) of \(H\) and a unit vector \(\xi\) in its Hilbert space satisfying
\[
      \sigma(a^*)\xi=0,\qquad \sigma(b^*h^*)\xi=0
                     \qquad(a\in A_0,\ b\in B_0).                  \tag{4}
\]
Here \(\sigma\) extends linearly to \(R\).
The representation can be obtained from a state of \(C_r^*(H)\).
The independence in (1) is asserted in the algebraic quotient \(V_h\) only.

## Argument

### The projection along the perturbed space

The group \(H\) is countable, torsion-free and amenable.
Decomposing a nonzero right annihilator of \(x\) over right \(H\)-cosets and translating a nonzero component into \(H\) gives a nonzero right annihilator in \(R\).
Consequently \(0<\rho<1\) by polar decomposition and faithfulness of the trace.
Also \(H\) is nontrivial since \(x\) has an annihilator, so it contains an element of infinite order.

Put \(M=\mathcal N(H)\) and \(\mathcal C=C_r^*(H)\).
By [HK97, Corollary 1.3](../audits/literature/HK97/Yin_U001.md#amenable-assembly), the reduced degree-zero assembly map for \(H\) is onto.
By [BCM04, Theorem 6.3](../audits/literature/BCM04/Yin_U001.md#assembly-trace), torsion-freeness makes the canonical trace integral on its image.
We use these published statements at the scope of the linked source inspections.
In particular \(P\notin\mathcal C\).

The operator \(F=P+hQ=1+(h-1)Q\) is invertible in \(M\) by the norm bound.
It sends \(A\) identically onto \(A\) and \(A^\perp\) onto \(hA^\perp\).
Thus \(E=PF^{-1}\) is the bounded idempotent with range \(A\) and kernel \(hA^\perp\).
If \(E\in\mathcal C\), then \(EE^*\in\mathcal C\) vanishes on \(A^\perp\) and is bounded below by the identity on \(A\).
Indeed \(E\) fixes each \(\eta\in A\), giving \(\|E^*\eta\|\ge\|\eta\|\).
Continuous functional calculus across this spectral gap would give \(P\in\mathcal C\).
It follows that \(E^*\notin\mathcal C\).

For \(a\in A_0,\ b\in B_0\), the ranges of their convolution operators lie in \(A,A^\perp\), respectively, by right translation invariance and density of finite inputs.
We therefore have \(Ea=a\), \(Ehb=0\) and
\[
                   (a^*+b^*h^*)E^*=a^*.                           \tag{5}
\]
In particular \(D_h E^*\subseteq R\).

### Relations on a cyclic coset

Suppose a nonzero member of \(D_h\) is supported on a cyclic coset.
Writing it as a left coset by conjugating the subgroup if needed and multiplying on the left by the inverse representative, we obtain a nonzero \(p(g)\in D_h\) for a Laurent polynomial \(p\) and \(g\) of infinite order.
For a singleton use a constant polynomial and any infinite-order \(g\).
By (5), \(p(g)E^*\in R\).

Consider the column \(E^*\delta_1\) on each right coset \(\langle g\rangle t\), in the coordinates \(g^n t\), \(n\in\mathbb Z\).
Under Fourier transformation the column on this coset becomes a square-integrable function on the circle, and multiplication by \(p(g)\) multiplies the function by \(p(z)\).
The product is a Laurent polynomial, zero on all but finitely many cosets.
Since \(p(z)\ne0\) almost everywhere, the column vanishes on all the other cosets.
On each remaining coset the quotient of Laurent polynomials has no nonremovable circle pole, since such a pole would violate square integrability.
Each quotient thus agrees almost everywhere with a continuous function \(f_t\).
The finite sum \(\sum_t f_t(g)t\) lies in \(\mathcal C\) and has column \(E^*\delta_1\) at \(1\).
Operators in \(M\) are determined by this column because they commute with right translations.
This contradicts \(E^*\notin\mathcal C\) and proves (1), including the infinite-dimensionality conclusion.

### Both dimension bounds

The adjoint \(x^*\) has support \(S^{-1}\) generating the same group \(H\).
Its range projection has trace \(\rho\) by polar decomposition.
The [finite kernel criterion of C1092](Yin_C_A1092_v1.md#densities-of-finite-solutions-and-outputs) applied in \(H\) gives a nonzero right annihilator of \(x^*\) in \(R\).
The support of \(x^*\) has size \(m\), which is minimal for a zero divisor in \(R\) since a smaller example would also work in \(G\).
Let \(K=D_h\cap\mathbb C[S^{-1}]\) and \(k=\dim\mathbb C[S^{-1}]v_h\).
Then \(k\) is the codimension of \(K\) in \(\mathbb C[S^{-1}]\) and is positive by (1).
If \(k\rho\le1\), [C1399 (1)](Yin_C_A1399_v1.md#quotients-by-relations-on-one-support) applied to \(x^*\) gives \(\dim R/RK\le k\).
Since \(RK\subseteq D_h\), this contradicts the infinite dimension of \(V_h\).
This proves (2).

The spaces \(A_0[L]\) and \(h B_0[L_h]\) are supported in \(L\).
Their sum is direct, and multiplication by \(h\) preserves the dimension of the second input space, by invertibility of \(F\) on \(A\oplus A^\perp\).
The adjoint of this sum lies in \(D_h\cap\mathbb C[L^{-1}]\) with the same complex dimension, proving (3).

The space \(A_0\) is dense in \(A\) since it contains \(xR\).
The space \(B_0\) is dense in \(A^\perp=\ker x^*\) by [C1092 on finite solutions](Yin_C_A1092_v1.md#densities-of-finite-solutions-and-outputs).
Formula (7) there gives the limiting densities \(\rho,1-\rho\) for their supported dimensions on left Følner sets.
For fixed \(h\), the intersection \(L_h=\bigcap_{s\in\operatorname{supp}h}s^{-1}L\) differs from \(L\) by \(o(|L|)\) sites, since the support is finite and nonempty.
Changing the allowed support by this many sites changes its supported dimension by at most that number, by restriction to the removed or added coordinates.
This gives the asserted limit.

At \(h=1\) the kernel of the exterior block on \(\mathbb C[L]\) consists of those \(z\) for which \(Pz\) and \(Qz\) are both supported in \(L\).
It is \(A_0[L]\oplus B_0[L]\), giving the exterior rank identity of [C1357 (1)](Yin_C_A1357_v1.md#finite-sets-and-the-rank-of-the-exterior-block).
In the sign case, \(x\in A_0[S]\) and \(x^\chi\in B_0[S]\), the latter by taking the adjoint of the assumed equation.
Each space is one dimensional.
Indeed every nonzero vector in either space has convolution rank below one by right translation invariance and hence a nonzero right annihilator by C1092.
Two independent vectors in the same space would give a nonzero combination on fewer than \(m\) sites.
This proves the upper bound \(m-2\) in this case.

### A state for all the relations

For any finite list \(d_1,\ldots,d_n\in D_h\), the positive element \(T=\sum_i d_i^*d_i\) is singular in \(\mathcal C\).
Otherwise (5) would give \(E^*=T^{-1}\sum_i d_i^*(d_iE^*)\in\mathcal C\).
Thus there are unit vectors in the faithful regular representation on which the sum of the squared norms of the \(d_i\) tends to zero.
A weak-star cluster point of their vector states vanishes on each \(d_i^*d_i\).
The closed subsets of the state space defined by \(\varphi(d^*d)=0\), \(d\in D_h\), therefore have the finite intersection property.
Weak-star compactness gives a single state in all of them.
In its cyclic representation the unit cyclic vector is killed by every \(d\in D_h\), proving (4).

## Scope for the zero-divisor question

For a proposed shortest example, a single admissible \(h\) producing a nonzero cyclic-coset relation or reducing the dimension on \(S^{-1}\) to at most \(1/\rho\) would give a contradiction.
The sublinear growth in (3) does not by itself produce either event.
The unitary representation in (4) may impose additional relations on its cyclic vector.
The argument leaves the amenable zero-divisor question open.

## Current assessment

[Selected decision](#decision-reviewed-perturbed-relations)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T13:23 |
| status | open |
| reason | The perturbed joint relations, the two dimension bounds and the simultaneous unitary equations await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Cyclic-coset independence, the support and Følner dimensions, the sign specialization and the common unitary equations. |
| argument | [Argument](#argument) | The idempotent along the perturbed space, cyclic denominators, both dimension bounds and compactness of the state space. |
| argument | [Limits](#scope-for-the-zero-divisor-question) | What remains to exclude a shortest example. |
| dependency | [C1092](Yin_C_A1092_v1.md#decision-reviewed-exact-products) | Finite kernel criterion, density of finite solutions and the dimensions of supported right ideals along left Følner sets. |
| dependency | [C1399](Yin_C_A1399_v1.md#decision-reviewed-support-relations) | Formula (1) applied to the adjoint of the shortest zero divisor and the relations on its support. |
| dependency | [HK97](../audits/literature/HK97/Yin_U001.md#amenable-assembly) | Corollary 1.3 gives reduced assembly surjectivity for the countable amenable group. |
| dependency | [BCM04](../audits/literature/BCM04/Yin_U001.md#assembly-trace) | Theorem 6.3 gives integral canonical trace on the assembly image for the torsion-free group. |
| support | [C1098](Yin_C_A1098_v1.md#decision-reviewed-sign-cosets) | Cyclic Fourier calculation and the integral assembly trace argument. |
| support | [C1133](Yin_C_A1133_v1.md#decision-reviewed-deleted-fiber) | Comparison with simultaneous approximate zeros for two specified factors. |
| support | [C1357](Yin_C_A1357_v1.md#decision-reviewed-exterior-ranks) | The exterior rank identity used for comparison at the identity perturbation and its sign case. |

### Decision reviewed-perturbed-relations

| Field | Value |
| --- | --- |
| date | 2026-12-23T13:31 |
| status | proved |
| reason | I accept the proof after R1370. The bounded oblique projection converts every cyclic relation to a forbidden continuous projection, and the density and shortest-support estimates apply to the two summands in the indicated order. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Cyclic-coset independence, the support and Følner dimensions, the sign specialization and the common unitary equations. |
| argument | [Argument](#argument) | The idempotent along the perturbed space, cyclic denominators, both dimension bounds and compactness of the state space. |
| argument | [Limits](#scope-for-the-zero-divisor-question) | What remains to exclude a shortest example. |
| dependency | [C1092](Yin_C_A1092_v1.md#decision-reviewed-exact-products) | Finite kernel criterion, density of finite solutions and the dimensions of supported right ideals along left Følner sets. |
| dependency | [C1399](Yin_C_A1399_v1.md#decision-reviewed-support-relations) | Formula (1) applied to the adjoint of the shortest zero divisor and the relations on its support. |
| dependency | [HK97](../audits/literature/HK97/Yin_U001.md#amenable-assembly) | Corollary 1.3 gives reduced assembly surjectivity for the countable amenable group. |
| dependency | [BCM04](../audits/literature/BCM04/Yin_U001.md#assembly-trace) | Theorem 6.3 gives integral canonical trace on the assembly image for the torsion-free group. |
| support | [C1098](Yin_C_A1098_v1.md#decision-reviewed-sign-cosets) | Cyclic Fourier calculation and the integral assembly trace argument. |
| support | [C1133](Yin_C_A1133_v1.md#decision-reviewed-deleted-fiber) | Comparison with simultaneous approximate zeros for two specified factors. |
| support | [C1357](Yin_C_A1357_v1.md#decision-reviewed-exterior-ranks) | The exterior rank identity used for comparison at the identity perturbation and its sign case. |
| review | [R1370](../audits/reviews/Yin_R_A1370_v1.md#finding) | Independent inspection of both module estimates, the cyclic cosets, the common unitary equations and the invoked assembly and finite-support inputs. |
