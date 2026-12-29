---
author: Yin
---

# One scalar Cauchy–Schwarz test for the Bloch duality

The Bloch description in [A0009 v6](../tasks/Yin_T_A0009_v6.md#contract) originally imposed a product law and a biconditional testing membership of every candidate probe.
On 29 December 2026 UTC I found on [S116](../strategies/Yin_S_A0116.md#route) that one need only compare three scalar entries for each pair of functions on each **existing** probe.
First-column maxima force associativity and also supply all missing compressions.

## Statement

### Recognition from the given probes

Use the compact convex space \(K\), complex affine functions \(V\), conjugation and pullbacks \(\Phi\) of [C1281 v2](Yin_C_A1281_v2.md#decision-reviewed-bloch-ball-noncommutative-gelfand), Definition 1.
The space is nonempty and the functions are continuous.
A pair \((K,\mathcal G)\) arises from a nonzero unital complex \(C^*\)-algebra with its full Bloch family if and only if the following three conditions hold.

1. The family has the closure properties `(G1)`, namely pointwise closedness, all constants and closure under finite matrix convex combinations at size two.
2. For every \(a\in V\) the function
   \[
        Q(a)(x)=\max\{\|\Phi(a)e_1\|^2:\Phi\in\mathcal G,\
                       \Phi(f)_{11}=f(x)\ \text{for all }f\in V\}
     \tag{1}
   \]
   is continuous affine.
3. Put \(H(a,b)=\tfrac14\sum_{j=0}^3\mathrm i^j Q(b+\mathrm i^j a)\).
   For every \(\Phi\in\mathcal G\) and \(a,b\in V\) one has
   \[
         |\Phi(H(a,b))_{12}|^2
             \ \le\ \Phi(Q(a))_{11}\,\Phi(Q(b))_{22}.
     \tag{2}
   \]

The product is \(a\star b=H(a^*,b)\).
The norm is \(\max_{\Phi\in\mathcal G}\|\Phi(a)\|\).
Condition (2) also recognizes membership of any further affine probe when it holds for that probe and all \(a,b\), using the already computed \(Q,H\).
Thus the three conditions give the same objects as Theorem 2 of C1281 v2 and the same two choices of arrows.
Pullback along a continuous affine map preserving the given probes corresponds to a unital \(2\)-positive map.
Requiring pullback also to commute with \(Q\) gives the unital \(*\)-homomorphisms.
Under these latter arrows the reduction from the structured character groups of [C2357](Yin_C_A2357_v1.md#decision-reviewed-bloch-and-generated-cover) and reassembly there remain inverse up to natural isomorphism.

Condition (2) can fail even with conditions 1 and 2 and an associative product.
Thus the test adds a real restriction.

## Argument

### From the scalar estimate to arbitrary Gram matrices

By [C2374](Yin_C_A2374_v1.md#statement), the first two conditions give precisely `(G1)` and `(G2)`, and \(H\) is Hermitian sesquilinear, conjugate-linear first, with \(H(a,a)=Q(a)\).
The product is complex-bilinear with unit, respects the involution and satisfies \(H(a,b)=a^*\star b\).
In particular \(Q(a)\) is nonnegative pointwise.
No associativity will be used until it is proved.

For any candidate affine probe with pullback \(\Psi\), define on \(V\otimes_{\mathbb C}\mathbb C^2\) the Hermitian form
\[
      [a\otimes v,b\otimes w]_\Psi
                =\langle v,\Psi(H(a,b))w\rangle ,
 \tag{3}
\]
using inner products linear in the second variable.
The diagonal values on simple tensors are nonnegative, since \(\Psi\) sends pointwise nonnegative real functions to positive matrices.
Every tensor has the form \(a\otimes e_1+b\otimes e_2\).
The \(2\times2\) determinant test on these two summands says precisely that (2) for \(\Psi\) and all pairs is equivalent to positivity of (3).
This is also equivalent to positivity of all matrices \((\Psi(H(a_i,a_j)))_{ij}\), by testing finite sums of simple tensors.
In particular the test for two functions in (13) of C1281 v2 is equivalent to (2), even before associativity.
This proves necessity by Theorems 1 and 2 there.

### Contact forces associativity

Assume all three conditions.
Write \(x(f)=f(x)\).
Given any \(x\in K\) and \(a\in V\), choose a maximizer \(\Phi\) in (1), put \(v=e_1\) and \(u=\Phi(a)v\).
The vector
\[
                       a\otimes v-1\otimes u
\]
is null in (3) for \(\Phi\), since its squared seminorm is \(x(Q(a))-\|u\|^2=0\).
It is therefore orthogonal to every tensor.
Testing against \(b^*\otimes w\) and also taking adjoints gives
\[
        \Phi(b\star a)v=\Phi(b)u,\qquad
        v^*\Phi(a^*\star b)=u^*\Phi(b)\qquad (b\in V).
 \tag{4}
\]
Applying both identities, in either order, yields
\[
          x(a^*\star(b\star a))= u^*\Phi(b)u
                    = x((a^*\star b)\star a) .
 \tag{5}
\]
This holds at every \(x\), hence as an equality between the outer expressions in \(V\).
For fixed \(b\) the difference with the first \(a\) replaced by \(c\) is sesquilinear in \(c,a\).
A complex sesquilinear form is determined by its diagonal, as is seen by expanding at \(c+a,c-a,c+\mathrm i a,c-\mathrm i a\).
Thus the difference vanishes identically.
Since the involution is onto, the product is associative.

### Bounded representations

For each \(x\) use the positive semidefinite form \(x(H(a,c))\) on \(V\).
By associativity and (5) with \(Q(b)\) in the middle, we have
\[
       x(Q(b\star a))=u^*\Phi(Q(b))u
                   \le \|b\|_{\mathcal G}^2 x(Q(a)).
\]
Here \(\|\Phi(Q(b))\|\le\|Q(b)\|_\infty=\|b\|_{\mathcal G}^2\) by (14) and (18) of C1281 v2.
Left multiplication descends to the quotient by the null space and extends to its Hilbert space completion.
It respects the adjoint, by associativity and the involution.
The direct sum of these representations is isometric since the images of the unit vectors represented by \(1\) under multiplication by \(b\) have supremum norm \(\max_x\sqrt{x(Q(b))}=\|b\|_{\mathcal G}\).
The probe norm is complete by Proposition 2 of C1281 v2.
Hence \(V\) is a unital \(C^*\)-algebra.

Its states are exactly the evaluations on \(K\).
Evaluations are states by positivity on squares.
Conversely a real \(h\) with \(0\le h\le1\) pointwise satisfies \(\|1-h\|_{\mathcal G}\le1\), by the selfadjoint norm identity, and so is positive in the algebra.
Scaling shows every state is positive on the pointwise cone.
Such a state belongs to the compact convex image of \(K\) in the pointwise dual, since a strict separation would give a real affine function on which its value lies outside the range on \(K\).
Indeed a continuous real linear test in the pointwise topology uses finitely many coordinates, which combine into a single selfadjoint test on states.
The identification is a homeomorphism by compactness, Hausdorffness and separation of points by \(V\).

### Recovering all compressions

Now take any candidate \(\Psi\) satisfying (2).
It is unital completely positive by (3), since a matrix square is the sum of the Gram matrices of the rows of its square factor.
Dilation gives a unital representation \(\pi\) and orthonormal vectors \(v,w\) with
\[
       \Psi(b)=
       \begin{pmatrix}
         \langle v,\pi(b)v\rangle&\langle v,\pi(b)w\rangle\\
         \langle w,\pi(b)v\rangle&\langle w,\pi(b)w\rangle
       \end{pmatrix}.
\]
Indeed use (3) itself modulo its null space, complete and act by left multiplication on the first factor, as in [C2357](Yin_C_A2357_v1.md#extension-and-the-quotient-property).
The norm bound for multiplication by \(b\) follows by testing (3) after multiplying by the positive square root of \(\|b\|_{\mathcal G}^2 1-b^*\star b\).
The two vectors are the classes of \(1\otimes e_j\).

Let \(x\) be the state of \(v\).
First consider the compression to \(v,\pi(a)v\) for any \(a\) with \(x(a)=0\), \(x(Q(a))=1\).
At a maximizer \(\Phi\) in (1), the vectors \(e_1,u=\Phi(a)e_1\) form an orthonormal basis.
By (4) and (5) the entries of \(\Phi(b)\) in this basis are exactly
\[
        \begin{pmatrix}
           x(b)&x(b\star a)\\
           x(a^*\star b)&x(a^*\star(b\star a))
        \end{pmatrix}.
\]
This is the desired compression and belongs to \(\mathcal G\) by unitary conjugation.

Write \(w=w_0+w_1\) according to \(L=\overline{\pi(V)v}\) and \(L^\perp\).
Both subspaces reduce \(\pi\).
If \(w_0\ne0\), approximate \(w_0/\|w_0\|\) by vectors \(\pi(a)v\) as in the preceding paragraph.
One can first approximate in \(\pi(V)v\), subtract the component along \(v\) and normalize, since \(w_0\perp v\).
Pointwise closedness puts the compression to \(v,w_0/\|w_0\|\) in \(\mathcal G\).
If \(w_0=0\), use the constant probe of \(x\) instead.
For \(w_1\ne0\) take as second probe the constant one for the state of \(w_1/\|w_1\|\), using \(x\) if \(w_1=0\).
The matrix convex combination with
\[
               W_0=\operatorname{diag}(1,\|w_0\|),\qquad
               W_1=\operatorname{diag}(0,\|w_1\|)
\]
is \(\Psi\), since all terms between the two reducing summands vanish.
This proves \(\Psi\in\mathcal G\).
Thus the reverse inclusion in `(G3b)` is automatic.

The arrow and reassembly statements now follow from Theorem 2 of C1281 v2 and [the two-level reconstruction of C2357](Yin_C_A2357_v1.md#two-levels-and-the-two-categories-of-arrows), since (1) is the same envelope.
For sharpness take the family of all operator Schwarz maps on \(M_2(\mathbb C)\) in C1281 v2, Proposition 3, part 2(c).
Its product is the usual associative one, but the family contains \(A\mapsto\operatorname{Tr}_2(A) I_2/4+A^{\mathsf T}/2\), which fails the two-function test and hence (2).

## Current assessment

[Selected decision](#decision-reviewed-scalar-bloch-recognition)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T16:06 |
| status | open |
| reason | The scalar inequality and the two automatic implications await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Three intrinsic conditions using only existing probes, automatic associativity and saturation, and the two arrow tests. |
| argument | [Argument](#argument) | Positive tensor forms, contact, polarization, bounded cyclic representations, compressions and the extra Schwarz map. |
| dependency | [C1281 v2](Yin_C_A1281_v2.md#decision-reviewed-bloch-ball-noncommutative-gelfand) | Definition 1, (14) and (17)–(18), Theorems 1 and 2, Proposition 3 part 2(c). |
| dependency | [C2374](Yin_C_A2374_v1.md#decision-reviewed-automatic-bilinearity) | Fibre maximum formula, sesquilinearity and complex-bilinear product. |
| dependency | [C2357](Yin_C_A2357_v1.md#decision-reviewed-bloch-and-generated-cover) | Tensor dilation proof and two-level reconstruction on the character group. |
| support | [Con90](../audits/literature/Con90/readme.md#yin) | Hilbert space, separation and positive square root facts. |
| support | [Pau02](../audits/literature/Pau02/readme.md#yin) | Attribution for the Stinespring dilation used in recovering compressions. |

### Decision reviewed-scalar-bloch-recognition

| Field | Value |
| --- | --- |
| date | 2026-12-29T16:14 |
| status | proved |
| reason | I accept the proof that a scalar comparison on the given probes forces both associativity and saturation. I checked the norm inequality and corrected the local symbol and printed page references in C1281 v2 identified in R2344. Its hypotheses, argument and conclusions are unchanged. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Three intrinsic conditions using only existing probes, automatic associativity and saturation, and the two arrow tests. |
| argument | [Argument](#argument) | Positive tensor forms, contact, polarization, bounded cyclic representations, compressions and the extra Schwarz map. |
| dependency | [C1281 v2](Yin_C_A1281_v2.md#decision-reviewed-bloch-ball-noncommutative-gelfand) | Definition 1, (14) and (17)–(18), Theorems 1 and 2, Proposition 3 part 2(c). |
| dependency | [C2374](Yin_C_A2374_v1.md#decision-reviewed-automatic-bilinearity) | Fibre maximum formula, sesquilinearity and complex-bilinear product. |
| dependency | [C2357](Yin_C_A2357_v1.md#decision-reviewed-bloch-and-generated-cover) | Tensor dilation proof and two-level reconstruction on the character group. |
| support | [Con90](../audits/literature/Con90/readme.md#yin) | Hilbert space, separation and positive square root facts. |
| support | [Pau02](../audits/literature/Pau02/readme.md#yin) | Attribution for the Stinespring dilation used in recovering compressions. |
| review | [R2344](../audits/reviews/Yin_R_A2344_v1.md#finding) | Full characterization, both categories, recovery of the family by cyclic and orthogonal compressions, and independence of the added condition. |
