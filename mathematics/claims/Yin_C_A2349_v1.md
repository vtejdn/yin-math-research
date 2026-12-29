---
author: Yin
---

# Which Euclidean balls admit quadratic Bloch envelopes?

On 29 December 2026 UTC I investigated [the automatic algebraicity question in A0009 v6](../tasks/Yin_T_A0009_v6.md#flexible-working-milestones) as a test of the analytic comparison on [S116](../strategies/Yin_S_A0116.md#route).
A compact convex set with a closed family of two-dimensional tests can have least quadratic majorants and still give a nonassociative algebra.
The obstruction already occurs on a seven-dimensional ball.

## Statement

Take a finite-dimensional real Euclidean space \(E\) of dimension \(d\) and its closed unit ball \(K\).
Use the probes, Pauli matrices, axioms (G1), (G2), envelope \(Q=\mathcal Q_{\mathcal G}\) and polarized product of [C1281 v2, Definition 1](Yin_C_A1281_v2.md#bloch-probed-compact-convex-spaces-and-quadratic-lower-envelopes).
Thus the probes are affine maps from the density matrices of size two to \(K\).
They form a closed family \(\mathcal G\) containing the constants and stable under the stated matrix convex combinations.
For each continuous complex affine \(f\), (G2) asks for the least real affine \(h\) such that
\[
           \gamma^\#(h)\ \ge\ \gamma^\#(f)^*\gamma^\#(f)
           \qquad(\gamma\in\mathcal G),
 \qquad
 f(\gamma(\rho))=\operatorname{Tr}_2(\rho\,\gamma^\#(f)).
 \tag{1}
\]
Identify \(a\in E\) with the linear function \(x\mapsto\langle a,x\rangle\) and extend the dot product complex bilinearly.

Such a family exists exactly for \(d=0,1,3,7\).
For \(d\ge2\) it determines a unique real bilinear alternating product \(\times\) on \(E\) satisfying
\[
 a\times b\perp a,b,\qquad
 |a\times b|^2=|a|^2|b|^2-\langle a,b\rangle^2 .
 \tag{2}
\]
For \(d=0,1\) use the zero product.
In every case
\[
 \begin{split}
 Q(a+\mathrm i b)&=(|a|^2+|b|^2)1-2(a\times b),\\
 Q(\lambda 1+f)&=|\lambda|^2 1+\bar\lambda f+\lambda f^*+Q(f).
 \end{split}
 \tag{3}
\]
For \(d\ge2\), given (2), a family satisfying (G1) gives (3) if and only if it satisfies both requirements below.

* It contains, for every orthonormal pair \(u,v\), the map sending Bloch coordinates \(t\in\mathbb R^3\), \(|t|\le1\), to \(t_1u+t_2v+t_3(u\times v)\).
* All its maps satisfy (1) with \(h\) the expression (3).

In dimensions admitting (2) with \(d\ge2\), the smallest closed family with (G1) containing the indicated maps and the largest family satisfying the displayed inequalities both work.
The polarized product is automatically complex bilinear and on real linear functions has the formula
\[
                 a\star b=\langle a,b\rangle1+\mathrm i(a\times b).
 \tag{4}
\]
It is associative precisely in dimensions \(0,1,3\) among the possible dimensions.
Thus (G1) and (G2) do **not** imply (G3a) even when bilinearity is granted.
This does not decide automatic bilinearity by itself for general compact convex spaces.

## Argument

### Contact on the sphere

Write \(\Phi=\gamma^\#\).
In Pauli coordinates
\(\rho(t)=(I+\sum_j t_j\sigma_j)/2\), which runs over the density matrices for \(|t|\le1\) by the eigenvalues \((1\pm|t|)/2\).
A probe is \(t\mapsto c+At\) and
\[
         \Phi(a)=\langle a,c\rangle I+\sigma(A^{\mathsf T}a),
       \qquad \sigma(z)=\sum_j z_j\sigma_j .
\]
In particular \(\|\Phi(a)\|\le |a|\) for real \(a\).
We use the Pauli basis of C1281 v2, so direct multiplication gives
\[
      \sigma(z)\sigma(w)=(z\cdot w)I+\mathrm i\sigma(z\times_3 w)
\]
for the usual oriented cross product in three dimensions.
Every complex affine function on \(K\) is a constant plus a linear function by affineness on a neighborhood of the origin and scaling.

For a fixed \(f\) and \(x\in K\) let \(F(x)\) be the maximum of
\(\operatorname{Tr}_2(\rho\Phi(f)^*\Phi(f))\) over all \(\gamma,\rho\) with \(\gamma(\rho)=x\).
These sets are nonempty by the constants and the maximum exists since the affine coefficients of the maps are bounded, (G1) gives closedness and the maximand is continuous.
Compactness also makes \(F\) upper semicontinuous by taking convergent subnets of maximizers.
Condition (1) is equivalent to \(h\ge F\).
At a unit vector \(x\), every \(\delta>0\) gives a majorant
\[
            F(x)+\delta+C(1-\langle x,\cdot\rangle)
\]
for sufficiently large \(C\).
Indeed the constant term works near \(x\), and the last factor has positive minimum on the compact complement of that neighborhood.
Consequently \(Q(f)(x)=F(x)\).
One can use a pure density matrix at this maximum, since decomposing into pure states keeps each image at the extreme point \(x\) and the objective is linear in \(\rho\).
By unitary conjugation under (G1) we may make this the first coordinate vector.

For real \(a\), the constant function \(|a|^2\) is an admissible majorant and is forced by the constant probes at both ends of a diameter along \(a\).
An affine function bounded above by that constant and equal to it at the center is constant.
Thus \(Q(a)=|a|^2 1\), including at zero.
For any probe with first vector state \(x\) on the sphere, \(\Phi(x)\) has first diagonal entry 1 and has zero off-diagonal entries by contractivity.
For \(f=a+\mathrm i b\) the first column of \(\Phi(f)\) therefore has squared norm
\[
       |f(x)|^2 + |\ell(a_\perp)+\mathrm i \ell(b_\perp)|^2 ,
 \tag{5}
\]
where \(\ell\) denotes the lower left coefficient functional and the projections are onto \(x^\perp\).

If \(x\) lies in the span of \(a,b\), the two projected vectors are collinear.
The maximum of the second term is then \(|a_\perp|^2+|b_\perp|^2\), by contact for a single real function in their common direction.
Thus \(Q(f)\) equals \(|a|^2+|b|^2\) at all unit vectors of this span, so
\[
        Q(f)=(|a|^2+|b|^2)1-2C(a,b),
            \qquad C(a,b)\perp a,b .
\]
For dependent vectors \(C=0\) by scaling a real function.
For independent vectors, multiplying \(f\) by a phase preserves \(Q\) and rotates the two real parts so that they are orthogonal, by diagonalizing their real Gram matrix with an oriented orthonormal basis.
The bound \(\|\Phi(a+\mathrm i b)\|\le |a|+|b|\) for those rotated parts gives
\[
                  |C(a,b)|\le \sqrt{|a|^2|b|^2-\langle a,b\rangle^2}
 \tag{6}
\]
in the original notation, since this area is invariant under the rotation.
The scalar shift in (3) follows by expanding (1) and subtracting the same affine terms on both sides.
Dimensions zero and one now give (3) directly, and such families exist there by using all maps.
Indeed in dimension one the probe of the coordinate is a selfadjoint contraction \(H\), so the inequality follows from \(H^2\le I\), and contact at both endpoints forces the formula.

### A forced three-dimensional probe

Let \(x,u\) be any orthonormal pair.
Use contact for \(u\) at \(x\).
After a phase adjustment the probe has
\(\Phi(u)=\sigma_1\), since a selfadjoint contraction with first diagonal entry zero and unit length first column has off-diagonal entry of modulus one and second diagonal entry zero.
The real part of its lower left coefficient functional has Euclidean norm at most one and takes value one at \(u\), so equals \(u\).
The second coordinate state has some image \(y\in K\).
The images of the Bloch points \((\pm1,0,0)\) are \((x+y)/2\pm u\).
Both have norm at most one, forcing \(y=-x\).
Consequently this probe is
\[
             t\longmapsto t_1u+t_2v+t_3x
 \tag{7}
\]
for a vector \(v\) of norm at most one perpendicular to \(u,x\).
Orthogonality follows from the values of \(\Phi(u)\) and \(\Phi(x)\).

Apply (1) to \(x+\mathrm i u\).
The right side is \(2I-2\sigma_2\) and the left is \(2I-2\langle C(x,u),v\rangle\sigma_2\).
They have equal trace, hence coincide.
By (6) this forces \(v=C(x,u)\) and \(|v|=1\).
Thus the probe maps isometrically onto the unit ball in the oriented plane \(P=\operatorname{span}(u,v,x)\) of dimension three, with that ordered basis positive.
In particular dimension two is impossible.
The cyclic version with columns \(x,u,v\) belongs as well.
Indeed unitary conjugation by \((I-\mathrm i(\sigma_1+\sigma_2+\sigma_3))/2\) cyclically permutes the Pauli axes, as one checks by multiplication.

For all \(a,b\in P\), comparison in (1) again has equal traces.
The projection of \(C(a,b)\) on \(P\) is therefore the ordinary oriented cross product there.
Its length is the area bound (6), so there is no component outside \(P\).
Every pair lies in such a plane.
This proves (2) as an identity of lengths and orthogonality and shows that \(C\) is alternating and homogeneous separately for real scalars.

We still need additivity for triples that may lie in no common plane.
For a plane \(P\) just obtained, take \(a\in P\) and write \(b_P\) for the projection of an arbitrary \(b\).
Apply (1) to \(r a+\mathrm i b\) on this probe for arbitrarily large real \(r\).
The scalar part of the positive defect is \(|b-b_P|^2\), while its Pauli vector is
\[
              -2r\big(\operatorname{pr}_P C(a,b)-a\times_P b_P\big).
\]
Its length must be at most that scalar part.
Thus \(\operatorname{pr}_P C(a,b)=a\times_P b_P\).
For a fixed \(a\) and any \(z\) choose a plane containing \(a,z\).
This formula makes \(\langle C(a,b),z\rangle\) linear in \(b\), proving linearity in \(b\), and alternation gives linearity in \(a\).
We have proved the necessity of a bilinear \(\times=C\) and of all the indicated maps.

### Sufficiency and the least majorant

Suppose (2) holds in dimension at least two.
The trilinear form \(\langle a\times b,c\rangle\) is alternating by orthogonality and polarization.
On \(x^\perp\) for unit \(x\), \(J_x b=x\times b\) is a skew orthogonal map, so \(J_x^2=-I\) there.
For orthogonal unit \(u,v\) this gives the usual oriented cross product on \(P=\operatorname{span}(u,v,u\times v)\).
Also \(P\times P^\perp\subseteq P^\perp\) by alternation of the trilinear form.

Write \(q\) for the candidate (3).
A map onto such a plane satisfies (1) with \(h=q(f)\).
For \(f=a+\mathrm i b\), the Pauli formula shows that the defect has scalar coefficient \(|a'|^2+|b'|^2\) and vector \(-2\operatorname{pr}_P(a'\times b')\), where primes denote the components orthogonal to \(P\).
The vector length is at most the scalar coefficient by (2).
Adding a scalar to \(f\) cancels from the defect.

All maps satisfying these inequalities form a closed family stable under the combinations of (G1).
Indeed each combination replaces a block diagonal matrix \(Z\) by \(W^*ZW\), where the stacked coefficient matrix \(W\) is an isometry, and
\[
             (W^*ZW)^*(W^*ZW)\le W^*Z^*ZW .
\]
This follows from \(WW^*\le I\), using the combination formula of C1281 v2, Lemma 1.
The constants satisfy the inequalities too.
For any unit \(x\) the identity
\[
      q(a+\mathrm i b)(x)
        =|(a+\mathrm i b)(x)|^2+
           |a_\perp+x\times b_\perp|^2
 \tag{8}
\]
follows by expanding and using the alternating form.
The resulting scalar inequality extends from the sphere to the ball by convexity of the squared modulus.

Now fix \(x\) on the sphere and take a unit tangent \(u\) along \(a_\perp+x\times b_\perp\), using any unit tangent if that vector vanishes.
Use the probe with columns \(u,x\times u,x\), allowed since \(u\times(x\times u)=x\).
On its first vector state, the squared modulus of the lower left entry in (5) is the sum of the squares of the components of \(a_\perp+x\times b_\perp\) along \(u,x\times u\).
Indeed they are
\[
       \langle a,u\rangle-\langle b,x\times u\rangle,
       \qquad
       \langle a,x\times u\rangle+\langle b,u\rangle .
\]
Thus (8) is attained at every \(x\) on the sphere.
Any affine upper bound dominates \(q\) on the whole ball.
This proves sufficiency, both extremal family assertions and uniqueness of the recovered cross product.

### Possible dimensions and failure of associativity

The connection of normed products, doubling and Clifford representations is classical.
See [Bae02](../audits/literature/Bae02/readme.md), Theorem 1 and Sections 2.2, 2.3 and 4.1.
Here is a direct argument using just (2).

On \(\mathbb R\oplus E\) take the real product
\[
         (s,a)(t,b)=(st-\langle a,b\rangle,\;sb+ta+a\times b).
 \tag{9}
\]
It has multiplicative Euclidean norm by (2).
In this dimension argument, let \(J_a\) now denote left multiplication by \((0,a)\) on this larger space.
It is skew by the alternating form, so \(J_a^2=-|a|^2 I\).
For an orthonormal basis the corresponding \(J_j\) anticommute in distinct indices, by polarization.
On the complexification the \(k=\lfloor d/2\rfloor\) operators
\(\mathrm i J_{2j-1}J_{2j}\), \(1\le j\le k\), are commuting involutions.
Their joint sign spaces have equal dimensions, since \(J_{2j-1}\) interchanges the two signs at \(j\) and preserves every other sign.
These spaces sum directly to the complexification by the commuting projections onto the two signs.
Therefore \(2^k\) divides \(d+1\), leaving only \(0,1,3,7\).
Indeed from \(8,9\) on, the power already exceeds \(d+1\) and doubles every two steps.

The zero products in dimensions zero and one and the ordinary cross product in dimension three work.
To see existence in dimension seven, use the real quaternions \(\mathbb H\), realized by the matrices
\[
               \begin{pmatrix}z&w\\-\bar w&\bar z\end{pmatrix}
              \quad(z,w\in\mathbb C).
\]
Conjugation is adjoint, the squared norm is the determinant and the real part is half the trace.
Direct multiplication gives closure and \(p\bar p=|p|^2\), with real scalars identified with their scalar matrices.
On \(\mathbb H\oplus\mathbb H\) use the doubling convention
\[
           (p,q)(r,s)=(pr-\bar s q,\;s p+q\bar r).
\]
Its squared norm is multiplicative, since the cross terms
\(-2\operatorname{Re}(pr\bar q s)\) and \(2\operatorname{Re}(s p r\bar q)\) cancel by cyclicity.
The unit is \((1,0)\), and a vector \(a\) orthogonal to it has square \(-|a|^2 1\) by the displayed formula.
The real part of \(ab\) for two such vectors is \(-\langle a,b\rangle\) by the formula for the first coordinate.
Their imaginary product component is alternating by polarization of the square.
It is perpendicular to both vectors since left and right multiplication scale inner products by the squared norm of the multiplier, and its length follows from multiplicativity.
This gives (2) on the seven-dimensional orthogonal complement.

Finally extending \(\times\) bilinearly and expanding (3) in the polarization of C1281 v2 gives (4), with \(1\) a two-sided unit and the complex-bilinear extension on all functions.
Equivalently the complexification of (9) is isomorphic to this algebra by sending \((0,a)\) to \(-\mathrm i a\) and the unit to \(1\).
In dimension three the oriented orthonormal basis \(u,v,u\times v\) identifies (4) with Pauli multiplication.
Dimensions zero and one are ordinary functions on a singleton and on the two endpoints, respectively.
In dimension seven associativity would force \(J_uJ_v=J_{u\times v}\) for orthogonal unit \(u,v\) in (9).
Choose a unit \(w\) perpendicular to \(u,v,u\times v\).
Then \(J_w\) commutes with the left side and anticommutes with the right, impossible for invertible operators.
This proves the assertion independently of any classification up to isomorphism of the products (2).

## Current assessment

[Selected decision](#decision-reviewed-balls-and-associativity)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T14:27 |
| status | open |
| reason | The dimension classification and obstruction to automatic associativity await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All possible ball dimensions, admissible families and the failure of automatic associativity. |
| argument | [Argument](#argument) | Contact at exposed points, forced orientations, converse, dimension bound and doubling. |
| dependency | [C1281 v2](Yin_C_A1281_v2.md#decision-reviewed-bloch-ball-noncommutative-gelfand) | Definition 1 and Lemma 1 for the Bloch coordinates, matrix combinations and polarization. |
| support | [Bae02](../audits/literature/Bae02/readme.md) | Attribution for classical cross products, doubling and the Clifford argument, all proved here in the forms used. |

### Decision reviewed-balls-and-associativity

| Field | Value |
| --- | --- |
| date | 2026-12-29T14:33 |
| status | proved |
| reason | I accept the classification. Throughout the sufficiency proof the maps onto planes are the oriented probes of the statement. Arbitrarily reversing one of the three axes would invalidate the inequality. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All possible ball dimensions, admissible families and the failure of automatic associativity. |
| argument | [Argument](#argument) | Contact at exposed points, forced orientations, converse, dimension bound and doubling. |
| dependency | [C1281 v2](Yin_C_A1281_v2.md#decision-reviewed-bloch-ball-noncommutative-gelfand) | Definition 1 and Lemma 1 for the Bloch coordinates, matrix combinations and polarization. |
| support | [Bae02](../audits/literature/Bae02/readme.md) | Attribution for classical cross products, doubling and the Clifford argument, all proved here in the forms used. |
| review | [R2316](../audits/reviews/Yin_R_A2316_v1.md#finding) | Independent verification of sphere contact, additivity, the oriented converse, the dimension restriction and the nonassociative example. |
