---
author: Yin
---

# Quadratic Bloch envelopes on Euclidean balls

## Finding

At 2026-12-29T14:32 UTC an isolated agent outside proof development independently reviewed the whole statement and argument of [C2349 v1](../../claims/Yin_C_A2349_v1.md#statement), working-tree blob `e82a0bf55e386a897e93f41560cfc789f164691f` prepared on base `b519271d7c0bdf26db662fb278e64fae1981476e`.
The initial review used the fixed Claim and the indicated parts of C1281 v2, without development discussion, author defenses or prior findings on C2349.
The reviewer then compared the attribution with the local [Bae02 source notes](../literature/Bae02/readme.md#yin).
This review checked the dimension and doubling arguments directly and did not audit the original publication or its corrections.

**Verdict.** The proof establishes the stated classification, the characterization of the families for each fixed product, and the seven-dimensional counterexample to automatic associativity.
The orientation specified in the statement is essential in the converse.
This is a result about balls, leaving general automatic bilinearity and completion of A0009 outside the finding.

### Contact and recovery of the product

With the unnormalized trace in [C1281 v2](../../claims/Yin_C_A1281_v2.md#bloch-probed-compact-convex-spaces-and-quadratic-lower-envelopes), the Pauli coefficients of a probe are recovered from its values at the center and the six axis endpoints.
Thus pointwise convergence is coefficient convergence, the probe family is compact by (G1) and boundedness, and joint evaluation is continuous.
Lemma 1 gives the stated matrix combinations by cycling the trace, with a zero weight contributing a zero matrix.
In particular a single unitary permits the changes of vector state and phase.

Constants give nonempty fibers and compactness gives maximizers whose limit points over a convergent sequence lie in the limiting fiber.
This gives the required upper semicontinuity of \(F\).
Testing all states detects matrix order, so the affine upper bounds of \(F\) are exactly the admissible majorants.
At a unit vector \(x\), the function \(1-\langle x,\cdot\rangle\) vanishes only at \(x\), which justifies the arbitrarily small excess of the displayed majorants there.
Extremality keeps every positive-weight pure summand over \(x\), and linearity gives a pure maximizer.

For nonzero real \(a\), contractivity gives the constant upper bound \(|a|^2\), and the two antipodal constant probes force equality at the center and hence everywhere.
For \(a=0\) the zero bound is attained directly.
At a first vector state over a unit vector \(x\), contractivity forces the off-diagonal entry of \(\Phi(x)\) to vanish.
When \(a_\perp,b_\perp\) are real multiples of a common unit vector, one real maximizer attains the upper bound in (5) for both, and if both vanish the second term is zero.
Antipodal values in the span fix the constant term and force \(C(a,b)\perp a,b\).
Complex scaling handles dependent pairs.
Rotation of the two real parts preserves both \(Q\) and the Gram determinant, and the squared triangle bound for the orthogonal pair gives (6) by taking the supremum of the affine \(Q\).
Translation by the scalar terms in (3) bijects the two sets of majorants.

For orthonormal \(x,u\), saturation of the first column of the selfadjoint contraction \(\Phi(u)\) forces its columns to be orthogonal.
After the phase change the first Bloch axis is \(u\), and averaging the squared norms at its two endpoints forces the center to vanish.
In (7), the identity
\[
  (\sigma_3+\mathrm i\sigma_1)^*(\sigma_3+\mathrm i\sigma_1)=2I-2\sigma_2
\]
fixes the sign.
The positive defect has trace zero, so \(\langle C(x,u),v\rangle=1\), forcing equality of these two vectors and unit length.
This excludes dimension two.
The cyclic Pauli rotation and its inverse supply the required order of the columns.

For each resulting three-dimensional subspace \(P\), zero trace of the defect for pairs in \(P\) determines the projection of \(C\), and (6) excludes an orthogonal remainder.
Every pair fits in one such subspace, extending a line to an orthonormal pair when necessary.
This already gives separate homogeneity.
For \(a,z\) fixed, choose \(P\) containing both independently of \(b\).
Positivity for \(ra+\mathrm i b\) yields
\[
  2|r|\,|\operatorname{pr}_P C(a,b)-a\times_P b_P|
       \le |b-b_P|^2 .
\]
Letting \(|r|\) grow proves linearity after pairing with \(z\), with no assumption that \(a,b,z\) fit in a common such subspace.
Alternation gives the other variable, and (3) determines the product uniquely for the family.

### Converse and boundary cases

For a bilinear alternating product satisfying (2), polarization of orthogonality makes the scalar triple product alternating.
The skew isometry \(x\times\cdot\) on \(x^\perp\) for unit \(x\) squares to \(-I\).
Thus for an orthonormal pair \(u,v\) the subspace \(P:=\operatorname{span}(u,v,u\times v)\) is closed under the product, and alternation gives \(P\times P^\perp\subseteq P^\perp\).
The phrase “a map onto such a plane” in the converse refers to the indicated probes with ordered columns \(u,v,u\times v\).
For columns \(u,-v,u\times v\) and \(f=u+\mathrm i v\), the defect is \(-4\sigma_3\).
For the specified orientation, the mixed terms vanish on projection and the remaining vector length is at most \(2|a'||b'|\le |a'|^2+|b'|^2\), as required.

In (8) the cross term is \(-2\langle a\times b,x\rangle\).
Convexity extends the scalar bound to the entire ball, so the constant probes qualify.
Choosing \(u\) along \(a_\perp+x\times b_\perp\) captures the full squared norm in the lower left entry, including zero for any tangent choice when this vector vanishes.
The probe exists since \(u\times(x\times u)=x\).
Thus the bound is attained on the sphere and is least by affinity throughout the ball.
The stacked isometry compresses the block inequalities with a positive extra term \(W^*Z^*(I-WW^*)ZW\).
Closedness follows by continuity of pullbacks, and intersection inside this largest family gives the smallest family satisfying (G1) and containing the indicated probes.
In dimension one the coordinate contraction satisfies \(H^2\le I\), and the endpoints force leastness.
In dimension zero all functions are constant.

### Dimensions and associativity

In (9) the scalar and vector cross terms involving \(st\langle a,b\rangle\) cancel, and (2) gives multiplicativity of the norm.
Skewness and norm scaling imply \(J_a^2=-|a|^2I\) without assuming associativity.
After polarization, products of disjoint pairs of generators commute, and \(J_{2j-1}\) reverses precisely the \(j\)-th sign for \(1\le j\le\lfloor d/2\rfloor\).
The commuting involutions therefore give \(2^{\lfloor d/2\rfloor}\) equal-dimensional summands in complex dimension \(d+1\).
Divisibility excludes \(2,4,5,6\), and the divisor exceeds \(d+1\) starting at \(8,9\) and thereafter by steps of two.

The quaternion matrix realization gives multiplicative determinant and cyclic real part of products.
The squared norm after doubling has opposite mixed terms from \(pr\bar q s\) and \(s p r\bar q\).
For vectors perpendicular to the unit, squaring gives the negative squared norm and the real part of the product is the negative inner product.
Polarization gives alternation of its imaginary part.
The identities \(\langle ab,a\rangle=|a|^2\langle b,1\rangle\) and \(\langle ab,b\rangle=|b|^2\langle a,1\rangle\) prove perpendicularity, and the norm gives (2) in dimension seven.

For complex scalar and vector coordinates define
\[
 B((\lambda,z),(\mu,w)):=
 (\lambda\mu+z\cdot w,\ \lambda w+\mu z+\mathrm i z\times w).
\]
Then (3) is \(Q(f)=B(f^*,f)\), so the four phases in C1281 v2, (12), select \(B(f,g)\) in exactly that order.
This checks bilinearity, the unit, and the identification with the complexification of (9) by \(a\mapsto-\mathrm i a\).
Evaluation at the singleton or the two endpoints and Pauli multiplication give associativity in dimensions zero, one and three.
In dimension seven a unit vector perpendicular to \(u,v,u\times v\) gives an invertible generator commuting with \(J_uJ_v\) and anticommuting with \(J_{u\times v}\).
Both are invertible, so the equality required by associativity is impossible.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2349 v1 statement](../../claims/Yin_C_A2349_v1.md#statement) | All finite real Euclidean dimensions, characterization and extremal families for a given product, formulas (1)–(4), bilinearity and associativity. |
| [Finding](#finding) | [C2349 v1 argument](../../claims/Yin_C_A2349_v1.md#argument) | Whole proof, including contact, orientation and additivity, the converse, dimensions, doubling, polarization and the obstruction in dimension seven. |
| [Finding](#finding) | [C1281 v2 selected decision](../../claims/Yin_C_A1281_v2.md#decision-reviewed-bloch-ball-noncommutative-gelfand) | Lemma 1 and Definition 1 for Bloch coordinates, trace, pullbacks, matrix combinations, (G1), (G2), (12) and (G3a) only. |
| [Finding](#finding) | [Bae02](../literature/Bae02/readme.md) | Attribution checked against the local notes for Theorem 1 and Sections 2.2, 2.3 and 4.1 only. |
