---
author: Yin
---

# One square tests homomorphisms of separable unital operator algebras

A unital completely contractive map on a separable operator algebra is multiplicative when it preserves the products in a dense sequence of pairs.
On 29 December 2026 UTC I asked in [S116](../strategies/Yin_S_A0116.md#route) for a single element testing all those pairs in the Banach presentation of the [A0009 v6 analytic module](../tasks/Yin_T_A0009_v6.md#completion-criteria).
The countable centralizer construction of [C2441](Yin_C_A2441_v1.md#statement) suggests a recursion.
A triangular unit records a product in its inverse.
A rotation brings the error for the next pair back into the same square.

## Statement

### Two generators and a single defect

Fix \(q=864\cdot13\), \(\lambda=3/5\), \(\mu=4/5\).
Write
\[
             U=\bigotimes_{i=1}^{\infty} M_q(\mathbb C),\qquad
             \widetilde A=U\otimes A
\]
for the norm completions with the spatial matrix norms.
For \(A\) any nonzero separable unital operator algebra, choose a sequence \((a_i,b_i)_{i\ge1}\) dense in the product of two copies of its closed unit ball.
There exist \(S\in\widetilde A\) and a fixed unitary \(T\in U\otimes1\) which generate \(\widetilde A\) as a norm closed unital algebra and satisfy
\[
                     S^2=T^3=(ST)^{1225}=1 .
\tag{1}
\]
There are fixed rational polynomials in the two generators recovering each \(1\otimes a_i,1\otimes b_i\), and another recovering \(S^0\in U\otimes1\) independent of \(A\) under this identification.
The elements \(S^0,T\) themselves generate \(U\otimes1\) as a norm closed algebra.
Their common commutant inside \(\widetilde A\) is \(1\otimes A\).

For every unital completely bounded complex linear map \(f:A\to D\) into any nonzero unital operator algebra, put \(F=I_U\otimes f\), where \(I_U\) denotes the identity map.
Then
\[
              \|1-F(S)^2\|
               =\sup_{i\ge1}\lambda^{2i}
                   \|f(a_i b_i)-f(a_i)f(b_i)\| .
\tag{2}
\]
In particular \(f\) is a homomorphism if and only if \(F(S)^2=1\).
On sets of such maps of uniformly bounded completely bounded norm the single value \(F(S)\) determines the map, and norm convergence of those values is equivalent to pointwise norm convergence on \(A\).

### Unitary data and the tracial faces

For a nonzero separable unital \(C^*\)-algebra \(A\), instead take any sequence \(a_i\) of unitaries generating \(A\) as a \(C^*\)-algebra.
In this version \(S,S^0,T\) can all be taken unitary, with (1), the same generation and commutant conclusions and fixed rational polynomial recovery of \(1\otimes a_i\) and \(S^0\).
For a unital complete contraction \(f:A\to D\) into a unital \(C^*\)-algebra the counterpart of (2) is
\[
 \|1-F(S)^2\|=
        \sup_{i\ge1}\lambda^{2i}
           \max\{\|1-f(a_i)^*f(a_i)\|,\ \|1-f(a_i)f(a_i)^*\|\}.
\tag{3}
\]
The condition \(F(S)^2=1\) is equivalent to \(f\) being a star homomorphism.

In both versions, by [the Banach presentation](Yin_C_A2442_v1.md#a-compact-test-space-from-three-vectors) the unital complete contractions between the original spaces are exactly the ordinary linear contractions between the stabilizations preserving the unit and the two fixed unitary marks in \(U\).
Thus the single additional square condition selects the corresponding homomorphisms from these contractions.
The marks here are the fixed unitaries of C2442.
The generator \(S\) of (1) need not be unitary in the general operator algebra version.

Closed two-sided ideals in \(\widetilde A\) correspond exactly to closed two-sided ideals of \(A\) by extension \(I\mapsto U\otimes I\) and contraction, and
\[
              C^*_{\rm env}(\widetilde A)
                   \simeq U\otimes C^*_{\rm env}(A)
\tag{4}
\]
by the natural generating map.
In the unitary version the tracial state space of \(A\) is affinely homeomorphic to a closed face of the tracial state space of the full group \(C^*\)-algebra of \(\Gamma\) in [C2428](Yin_C_A2428_v1.md#a-uniform-quotient-with-matrix-units), and also of \(C^*(F_2)\).
The faces are exposed when proper and nonempty.
Every trace there generates the tracial von Neumann algebra of the original trace tensored with a hyperfinite \(\mathrm{II}_1\) factor.
In particular the faces have no traces from finite-dimensional representations.

## Argument

### Changing two coefficient slots

We describe the finite formulas to be iterated.
Use the finite flip and rotation construction of [C2428](Yin_C_A2428_v1.md#decision-reviewed-universal-triangle) on four input slots.
Only the coefficient units of its first step will change.
In a unital operator algebra \(L\) work in \(M_{24}(L)\).
Keep the first two units of C2428 to generate the scalar matrices.
In the general case they are a cyclic shift and \(1+E_{12}\).
In the unitary case use the cyclic shift and \(1-2E_{11}\).
Use rational coefficients throughout.

For the general case take four further units from data \((a,b), X,Y,Z\) with \(X^2=1\).
Use the following formulas and the indicated inverses.
\[
 \begin{array}{ll}
 D(a,b)=1+\lambda a E_{12}+\lambda b E_{23},
       &D(a,b)^{-1}=1-\lambda aE_{12}-\lambda bE_{23}
                                  +\lambda^2 abE_{13},\\[2pt]
 R(X)=\begin{pmatrix}\mu&\lambda X\\-\lambda X&\mu\end{pmatrix},
       &R(X)^{-1}=R(-X),\\[5pt]
 D(Y,0),\ D(Z,0), &D(-Y,0),\ D(-Z,0).
 \end{array}
\tag{5}
\]
The two-by-two array here uses blocks of size twelve, with each entry repeated on the diagonal of its block.
In the unitary case the four data \(a,X,Y,Z\) are all unitaries.
Use, at each \(y\) from this list, the unitary
\[
                    R_*(y)=
            \begin{pmatrix}\mu&\lambda y\\-\lambda y^*&\mu\end{pmatrix}
\]
in the same block size.

To recall the rest of the finite construction, let \(V_1\) shift thirteen positions over these \(24\)-by-\(24\) blocks.
Let \(V_2\) be one identity block followed, for the six units \(D\) just prescribed, by the blocks
\[
       B(D)=\begin{pmatrix}0&D\\-D^{-1}&1\end{pmatrix}
       \quad\text{or}\quad
       B_*(D)=\begin{pmatrix}0&D\\-D^*&0\end{pmatrix}
\]
in the two cases respectively.
The inverse blocks are \(1-B(D)\) and \(-B_*(D)\).
Now use the weighted flip of size 36 over this coefficient algebra with weights \(V_1,V_2,1\), the same constant marker and the same rotation as in C2428.
Write \(U_{\rm f}\) for the resulting flip function of the four slots and \(T\) for the rotation matrix in size \(q\).
The proof in C2428 uses only the unit relations and the two paired block identities, so gives (1) and recovers all scalar prefix matrix units at that level and each of the slot data on its first corner.
In fact the constant rotation paths extract \(V_1,V_2\), the polynomial in \(V_2\) selects the identity block, and the two scalar generating units recover all size 24 units.
Reading entries in (5) or in \(R_*\) and dividing by \(\lambda\) now gives the specified inputs.
Inverses of the flip and rotation are powers, so the resulting extraction polynomials are ordinary rational-coefficient polynomials.

### Convergence in operator norm

On each tail of \(U\otimes A\) put \(T_i=T\) on the first site of that tail, using \(i=0\) at the root and suppressing identity factors.
Use the recursion
\[
  \begin{split}
       S_i&=U_{\rm f}(d_{i+1},S_{i+1},T_{i+1},S_{i+1}^0),\\
       S_i^0&=U_{\rm f}(o,S_{i+1}^0,T_{i+1},S_{i+1}^0),
  \end{split}
\tag{6}
\]
where \(d_i=(a_i,b_i), o=(0,0)\) or \(d_i=a_i, o=1\).
Here \(d_i\) is placed in the \(A\) factor.
The index \(i\) counts the sites preceding the current tail.
Set \(S=S_0,\ S^0=S_0^0\).

For fixed first slot the norm of the change in \(U_{\rm f}\) is \(\lambda\) times the maximum norm of the changes in the three remaining slots.
Indeed a weighted permutation matrix has norm equal to the maximum block norm of its weights, also for the difference with another matrix having the same permutation.
The changes in \(V_2,V_2^{-1}\) have equal norms.
The varying pieces of these paired blocks are off-diagonal and their norms are maxima of the two entry norms.
The formulas (5) for the final three slots and the unitary rotations now give the assertion.
For changes of the first slot as well, take also the maximum with the norm differences of its unit and its inverse.
In particular those two differences are uniformly bounded on the allowed data.

Terminate the recursion at a finite depth with both flips equal to one, keeping the rotations fixed.
At each earlier depth the two recursively used flips are involutions by the finite construction, and are unitary in the unitary case.
Their norms are bounded independently of truncation depth.
Indeed the maximum of the two norms at one step satisfies \(M_{\rm current}\le C+\lambda M_{\rm next}\), by the slot estimates and comparison with all later flips equal to one.
Here \(C\) is fixed since the first slots are bounded and \(T\) is fixed.
Thus truncations agreeing through \(m\) steps at any given tail differ there by at most \(C'\lambda^m\).
This gives norm limits satisfying (6) and (1) by continuity.
In the unitary case the limits are unitaries.

The argument of [C2441](Yin_C_A2441_v1.md#recovering-the-marked-ring) for prefix positions applies with the modified finite extraction.
At each stage we obtain all scalar prefix matrix units, the next data and the next two flips and rotation, identified on the repeated diagonal.
In particular the polynomials for every marked datum are independent of the original algebra, as is the formula for \(S^0\) using only the first extraction.
With the trivial marking the same extraction supplies all the scalar prefix units in the algebra generated by \(S^0,T\).
The norm limits at trivial marking belong to \(U\otimes1\), so its entire closed algebra is recovered.
The data generate \(A\) in norm, using adjoints of the unitaries in the second case, available since \(S,T\) have inverses their powers.
This gives generation of \(\widetilde A\).
As in [C2442](Yin_C_A2442_v1.md#all-marked-contractions), the commutant inside \(\widetilde A\) is \(1\otimes A\) by the prefix entries.

### The equality for defects

Applying \(f\) entrywise at each finite stage gives a bounded map \(F\) of norm \(\|f\|_{\rm cb}\), since the sizes \(q^n\) are cofinal and smaller sizes embed by padding.
This works also on each tail.
The operator \(F\) fixes all scalar prefix matrices and respects both actions by them.
Put \(E_i=\|1-F(S_i)^2\|\) using the tail maps.
These numbers are uniformly bounded.

In the general case after applying \(F\), the nonconstant inverse weight of the flip still has paired blocks \(1-F(B(D))\).
All other weights are fixed.
The square of the weighted flip is diagonal, so the norm defect is the maximum over the slots of
\[
 \big\|I-F(B(D))(I-F(B(D)))\big\|=
     \max\{\|I-F(D)F(D^{-1})\|,\ \|I-F(D^{-1})F(D)\|\}.
\]
The two outside directions give the same defect since any block commutes with its difference from the identity.
For the first variable slot of (5), both products differ from the identity only in position \(13\), with entry
\(\lambda^2(f(a_{i+1}b_{i+1})-f(a_{i+1})f(b_{i+1}))\).
For \(R(S_{i+1})\), the two products are diagonal in the size two decomposition with entries
\(\mu^2+\lambda^2 F(S_{i+1})^2\).
The other slots have zero defect.
It follows that
\[
               E_i=\lambda^2\max\big\{
                    \|f(a_{i+1}b_{i+1})-f(a_{i+1})f(b_{i+1})\|,\ E_{i+1}\big\}.
\]
Iterating and using uniform boundedness gives (2).
Continuity of multiplication and linearity give the homomorphism test by density and scaling.

On a uniformly completely bounded set, pointwise norm convergence on \(A\) gives convergence at \(S\) by finite tensor approximation.
Conversely, in the slot computation the norm of the difference of the two output flips dominates \(\lambda\) times the difference in the outputs on the next flip, by the entries of \(R\).
It also dominates \(\lambda\) times either norm difference at the first two entries \(a_{i+1},b_{i+1}\).
These inequalities need no preservation of products by the maps.
Iteration thus gives convergence on every prescribed datum and hence pointwise by uniform boundedness.
The same reasoning gives determination by one value.

In the unitary case \(f\) is completely positive, in particular adjoint preserving.
Now the inverse weight has paired blocks \(-F(B_*(D))\).
The resulting two defects are the defects of unitarity in the two orders for \(F(D)\).
For \(D=R_*(y)\), multiplication cancels the off-diagonal entries and the maximum is
\[
            \lambda^2\max\{\|1-F(y)F(y)^*\|,\ \|1-F(y)^*F(y)\|\}.
\]
The recursive flip \(S_{i+1}\) is self-adjoint as a unitary involution, so its contribution is \(\lambda^2 E_{i+1}\).
The other two recursive inputs are scalar on the coefficient algebra and have zero defect.
This proves (3) by the same iteration.

If these defects vanish, \(f\) takes all \(a_i\) to unitaries.
In a faithful concrete representation of the target take a Stinespring dilation of \(f\), as in [C2357](Yin_C_A2357_v1.md#extension-and-the-quotient-property).
Each represented \(a_i\) compresses to a unitary.
The subspace must therefore reduce the represented \(a_i\) by equality of the compressed vector norms in both directions.
Since they generate, compression is a star homomorphism on \(A\).
The converse is immediate.
There is no separability issue in choosing the unitary marking for any separable unital \(C^*\)-algebra, by taking a countable dense list and expressing each self-adjoint part after rescaling as the real part of a unitary as in C2428.

### Closed ideals and the envelope

Write \(E_m\) now for the projection onto \(M_{q^m}(A)\) obtained by normalized matrix trace on the later scalar sites.
It is completely contractive and preserves each closed two-sided ideal.
Indeed, on a larger finite stage the partial trace repeated on the diagonal is an average of conjugations by scalar unitaries on the intervening tensor factors.
Average first over diagonal signs and then over permutations to obtain that formula.
These averages, acting on the whole completion, converge pointwise in norm for fixed \(m\) as the last stage increases, since they stabilize on finite stages and are contractions.
The resulting projections \(E_m\) converge pointwise to the identity as \(m\to\infty\).

For a closed two-sided ideal \(J\), the intersection with any finite stage consists of matrices over \(I=J\cap A\), using the identification \(1\otimes A=A\).
This follows by extracting and repeating each entry with the matrix units.
The projections just proved give \(J=U\otimes I\), and every such \(I\) gives a closed ideal contracting to \(I\) by the same projections.

Let \(C=C^*_{\rm env}(A)\) from [C2357](Yin_C_A2357_v1.md#generated-covers).
The natural inclusion in \(U\otimes C\) of \(\widetilde A\) is completely isometric on the matrix stages and hence throughout.
It generates.
Any boundary ideal is \(U\otimes I\) by the preceding result on \(C\).
At matrices over \(1\otimes C\), the quotient norm agrees with that for \(C/I\), since the projection onto the coefficient algebra at \(m=0\) contracts the ideal onto \(I\) completely contractively.
Thus \(I\) is a boundary ideal for \(A\) in \(C\), hence zero.
This proves (4).

### Tracial state spaces

Every tracial state of \(U\otimes A\) in the unitary case is given by the unique normalized trace of \(U\) tensored with a tracial state of \(A\).
This is the normalized block trace formula on the increasing union.
Conversely the compatible traces there extend by continuity.
These operations are continuous by density.
In the tracial representation the two factors act on the two trace Hilbert spaces, since on elementary tensors the trace inner product factors and these tensors are dense.
Thus the resulting von Neumann algebra is the spatial von Neumann tensor product.
The first factor is hyperfinite and infinite dimensional by the growing matrix stages.
It is a factor since the trace Hilbert space projections of a central element onto the finite matrix stages are scalar by invariance under the stage unitaries and converge to that element.
This gives the stated factor of type \(\mathrm{II}_1\).

By (1) and generation we have full \(C^*\)-quotients onto \(U\otimes A\) from the two group algebras in the statement.
The face and exposure claims follow by vanishing on squares from the kernel and using a countable dense list in its unit ball, exactly as in [C2428](Yin_C_A2428_v1.md#faces).
The tracial representation contains unital matrix algebras of unbounded sizes, excluding any trace of a finite dimensional representation.

## Current assessment

[Selected decision](#decision-reviewed-one-square)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T20:24 |
| status | open |
| reason | The square condition and the two norm constructions with their consequences await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Generation of the stabilization, single square tests, defects, ideals, minimal cover and tracial faces. |
| argument | [Argument](#argument) | Coefficient units, norm recursion, exact two defect computations, averaging, quotient norms and the trace tensor product. |
| dependency | [C2357](Yin_C_A2357_v1.md#decision-reviewed-bloch-and-generated-cover) | Unital complete contractions, Stinespring dilation, boundary ideals and the minimal cover. |
| dependency | [C2428](Yin_C_A2428_v1.md#decision-reviewed-universal-triangle) | Finite flip and rotation, extraction, rational coefficients and tracial faces of full group quotients. |
| dependency | [C2441](Yin_C_A2441_v1.md#decision-reviewed-countable-centralizer) | Repeated prefix extraction in the countable construction. |
| dependency | [C2442](Yin_C_A2442_v1.md#decision-reviewed-banach-presentation) | Banach presentations with two unitary marks, arrow comparison and the commutant inside the stabilization. |
| support | [AP18](../audits/literature/AP18/readme.md#yin-edition) | Trace Hilbert space, tracial tensor products and factor conventions. |
| support | [Con90](../audits/literature/Con90/readme.md#yin) | Basic operator norms and representations. |

### Decision reviewed-one-square

| Field | Value |
| --- | --- |
| date | 2026-12-29T20:29 |
| status | proved |
| reason | I accept the proof in the two different arrow classes, including norm generation, the single defect equalities, ideal and envelope identification and tracial consequences. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Generation of the stabilization, single square tests, defects, ideals, minimal cover and tracial faces. |
| argument | [Argument](#argument) | Coefficient units, norm recursion, exact two defect computations, averaging, quotient norms and the trace tensor product. |
| dependency | [C2357](Yin_C_A2357_v1.md#decision-reviewed-bloch-and-generated-cover) | Unital complete contractions, Stinespring dilation, boundary ideals and the minimal cover. |
| dependency | [C2428](Yin_C_A2428_v1.md#decision-reviewed-universal-triangle) | Finite flip and rotation, extraction, rational coefficients and tracial faces of full group quotients. |
| dependency | [C2441](Yin_C_A2441_v1.md#decision-reviewed-countable-centralizer) | Repeated prefix extraction in the countable construction. |
| dependency | [C2442](Yin_C_A2442_v1.md#decision-reviewed-banach-presentation) | Banach presentations with two unitary marks, arrow comparison and the commutant inside the stabilization. |
| support | [AP18](../audits/literature/AP18/readme.md#yin-edition) | Trace Hilbert space, tracial tensor products and factor conventions. |
| support | [Con90](../audits/literature/Con90/readme.md#yin) | Basic operator norms and representations. |
| review | [R2414](../audits/reviews/Yin_R_A2414_v1.md#finding) | Independent verification of both constructions and all stated consequences, with pointwise norm convergence on sets with common completely bounded norm bound in the dense-pair version. |
