---
author: Yin
---
# Equality in the direction count and the four exceptional points

## Finding

At 2026-12-26T16:23 UTC I independently reviewed the full statement and argument of [Yin_C_A1975_v1, decision initial](../../claims/Yin_C_A1975_v1.md#decision-initial), dated 2026-12-26T16:19 UTC.
I was the isolated reviewing agent for Yin and took no part in developing the proof.
I formed my findings from the fixed mathematics, the [A0001 contract](../../tasks/Yin_T_A0001_v1.md#contract) and the pertinent parts of the direct inputs before checking their selected decisions and review coverage.
I received no prior verdict on this claim, development discussion or author defense.
The proof is correct at the stated conditional scope, including the group test and the example with a different trace.
It leaves open the existence of the configuration in the regular representation and the general matrix question in A0001.

### The equality and the embedded field

For \(j\le r\), the subgroup map preserves and reflects affiliated units, and \(D_j\) is closed under their inverses.
Hence division descends from \(D_r\).
Adjoints preserve the defining closure, so the resulting division ring is star-regular and coincides with the star-regular closure, which must contain every actual inverse.
The discrete rank metric makes it rank closed.
Commutation with the group and the ICC hypothesis make its center scalar, so the identification with the real field in C1025 applies.

A complex dependence would allow elimination of an input from the given nonzero nonunit.
Thus the list is independent and each exceptional direction admits the indicated normalization with every coefficient nonzero.
The cofactor formula of C1971 puts the tuple in \(D_r\), since the alternating denominator is nonzero by C96.
The joint kernel is exactly the product projection module by uniqueness of the solution for the last \(r\) unknowns.
Finite interpolation separates the summands even when these projections are not orthogonal.

For any automorphism fixing \(F\), transport a transcendence basis of the coefficient field and act identically on \(D_1\).
This identifies the two finite extensions of the rational function division rings in C899 and preserves both the matrix size and the ordinary rank after expansion.
Thus the nullity \(a_c>0\) is constant on the orbit, without requiring the automorphism to preserve adjoints.
Finiteness of the orbit follows from (1).
Translation of a transcendental basis member rules out a transcendental coordinate, and separability gives exactly \(d=[E:F]\) images.
In \(D_1E=M_s(V)\) the positive nullity is at least \(1/s\).
The products of matrix units on independent factors sum on the diagonal to one, so their equivalent diagonal summands all have positive right \(D_r\)-dimension.
Hence
\[
  s^r\le\dim_{D_r}D_rE\le d\le a_c^{-r}\le s^r .
\]
This uses only the commuting matrix units from C104 and works for a nonnormal extension over \(F\).
Equality and \(a_c<1\) give \(s\ge2\) and exhaust (1).
A dependence of \(1,c_1,\ldots,c_r\) over \(F\) would reduce the expression to at most \(r\) rational affiliated inputs, contrary to C96.
An \(F\)-basis of \(E\) now stays independent over \(D_r\), hence over each \(D_j\) and its center.
For matrix size \(s_j\) in \(D_jE\), the \(j\) independent factors give \(s_j\ge s^j\), and combining that ring with the remaining factors gives \(s_j s^{r-j}\le d\), as required.

The finite direct sum is the image of an affiliated matrix, so its dimension one forces equality with the full module.
A polynomial over \(F\) annihilates the tuple exactly when it vanishes at \(c\), by restriction to the conjugate summands.
This realizes \(F[c]=E\) inside \(D_r\).
Permutations preserve the unique solution, and a central image has identical values at all embeddings, hence comes from \(F\).
On \(m\ge r\) copies the interpolation idempotents still sum to one.
The extra equations preserve their images and impose the remaining independent kernel projections separately there.
The graph of the solution over the first unknown therefore has dimension \(s^r s^{-m}\) with summed matrix trace, including one at \(m=r\).

### The diagonal subgroup

The two actions giving \(\Phi_I\) are left multiplication by \(\delta_I(D_1)\) and right multiplication by \(\iota(E)\).
They commute as actions, so the kernel is a left ideal.
On \(p_c^{\otimes r}\) the second factor in each product acts by its original scalar.
As \(\Phi_I(z)\) belongs to a division ring, its vanishing there is equivalent to its vanishing everywhere.
The resulting condition is inclusion of that tensor range in the range of \(\delta_I(\pi_{\ker z})\).
Restriction to a right coset gives a product of right translates times a constant.
Conversely, using \(p_c\delta_e\) in each omitted slot gives every prescribed product on the identity coset times \(s^{-(r-m)}\).
Continuity of restriction and density of tensors yield exactly the closed span in (4).

If an idempotent generator has ordinary rank \(l\), its kernel has dimension \(1-l/s\).
The closed product spaces are nonzero and right invariant, and multiplication by a fixed square-summable vector is bounded, so C935 iterates to give \(1-l/s\ge\min(1,m/s)\).
Right multiplication by a change of basis identifies the ideal with \(l\) column summands of equal left \(D_1\)-dimension \(d/s\).
Thus the image has dimension \(d(1-l/s)\), giving (4), with injectivity for \(m\ge s\).
At \(m=1\) the rank \(s-1\) element \(Z(c)\) already generates an ideal of the maximal allowed dimension.
For \(m\ge2\), vanishing in (5) would force a subspace of dimension strictly greater than \(1/s\) into \(A\).
This proves invertibility in the division ring.

### Four directions and a group ratio

For \(r=s=2\), every change of basis over \(F\) preserves complex independence.
A projective line through three exceptional points would give three distinct half-dimensional eigenspaces after choosing a unit on that line, contradicting additivity.
Consequently the four representatives can be scaled as indicated and \(W\) is a unit.
The images of \(P\) and \(1-P\) span the module and both have dimension one half.
Their intersection is zero and contains the image of \(P(1-P)\), proving idempotence.
The same reasoning applies to \(Q\).
Expansion shows that \(z\) commutes with the two idempotents.
On a nonzero kernel of \(z-\lambda\), their complex algebra reduces to the span of \(1,P,Q,PQ\).
The inverse of the restriction of \(W^{-1}L_0\) acts there and belongs to that algebra by its minimal polynomial.
This would make \(X\) algebraic on that module, whereas every nonzero complex polynomial in \(X\) is a unit by C96 and factorization.
Thus \(\mathbb C(z)\) is an actual field of affiliated operators.

In (7) the off-diagonal cuts of \(Q\) are \(e_{12}\) and \(z(1-z)e_{21}\).
Together with the dimension bound these identify the presented algebra with the simple matrix algebra, so its unital affiliated realization is faithful.
A singular matrix has a nonzero annihilator, ensuring the required inverses stay inside.
Conversely the quadratic characteristic identity recovers \((L_0^{-1}W)^{-1}\) in the algebra generated over the field by \(X,Y\), and hence recovers both idempotents.
The commutator \(C\) is nonzero by generation and is invertible in \(D_1\).
Its zero trace makes its square central in the matrix algebra, and a scalar square would contradict the polynomial unit property for the nonscalar \(C\).
This gives the common centralizer obstruction.

The characteristic identity gives \(XC+CX=\operatorname{Tr}_2(X)C\), so \(X'=CXC^{-1}\) differs from \(X\) and \(X+X',XX'\) give the trace and determinant in \(D_1\).
Direct expansion of (7) yields \(\alpha(\alpha+\beta+\gamma)+\beta\gamma z\) for the determinant of \(\alpha+\beta P+\gamma Q\).
Consequently the three coefficients of the binary determinant lie in a two-dimensional complex space even after division by the same nonzero determinant.
Injectivity in C899 descends the dependence to \(F\).
The resulting fractional expression for \(X'\) has invertible denominator and cannot be constant.
Conjugation twice fixes \(X\), so transcendence makes the rational transformation an involution, and \(X'\ne X\) excludes the identity.

For \(X=g\) the infinite order of \(g\) gives Haar spectral measure.
Truncate \(C,C^{-1}\) to norm at most \(M\), with each discarded part of rank below \(\epsilon\).
Replacing both factors in \(Cg^nC^{-1}\) changes rank distance by at most \(2\epsilon\) for every integer \(n\), and the truncated product has norm at most \(M^2\).
The spectral subspace of the absolute value above \(M^2\) meets the kernel of the difference trivially, so its trace is at most \(2\epsilon\).
This uniform bound for both signs of \(n\) forces \(|f(g)|=1\) by normality.
Uniqueness of the polar part gives the unitary intertwiner.

Left multiplication by \(f(g)\) preserves each right coset space for \(H=\langle g\rangle\), whereas right multiplication by \(g\) permutes them.
A nonzero component of the unitary's Fourier vector therefore has finite orbit by square summability.
For its least period \(n>0\), write \(hg^nh^{-1}=g^m\).
The \(H\)-expectation after right multiplication by \(h^{-1}\) has a nonzero coefficient function on a positive-measure set, forcing \(f(w)^n=w^m\) as rational functions.
The divisor gives \(m=\pm n\), and the root of unity multiplying \(w^{\pm1}\) is real since the rational function is defined over \(F\).
For \(-w\) the period is even and minimality excludes commutation with \(g^{n/2}\).
Both inverse cases give conjugacy to the inverse power.
Unique square roots exclude the first case directly and the second by passing from commutation of \(g^n\) with \(h^2\) to commutation with \(h\).

### Model and source scope

In C102 at \(j=r\), the represented rational closures through power \(r\) lie in the stated division algebras and contain the generators by inverse Cayley formulas.
A polynomial in \(u\) alone has zero determinant only on a null set unless it is zero.
For the normalized remaining combinations the determinant is \(h(w)h(-w)-\prod_i(\gamma_i-w^2)\) with \(w^2=t\).
Positive nullity forces an identity, and simplicity of the roots requires each monic solution to take one root from each pair.
Each coefficient is a nonempty signed sum of distinct basis elements, so no proper sublist produces such a direction.
The nonzero off-diagonal entries force rank one in the two-dimensional fibers, giving \(2^r(1/2)^r=1\).
The trace of the generator and the explicit group-algebra kernel in C102 preclude using this example as a regular counterexample.

All ten direct inputs have selected proved decisions and independent findings covering the sections used below.
I checked the cited mathematical interfaces and their review bindings, with no unresolved direct source issue.
I relied on the accepted inputs within those scopes without repeating the audits of their own external sources.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1975 v1 statement](../../claims/Yin_C_A1975_v1.md#statement) | All assumptions, orbit and splitting, permutation invariance, exact nullities, diagonal bounds, arbitrary basis, group consequences and tracial example. |
| [Finding](#finding) | [C1975 v1 argument](../../claims/Yin_C_A1975_v1.md#argument) | Whole proof through (1)–(7), including conjugate summands, both dimension conventions, the two idempotents, measure bounds, cosets and model. |
| [Finding](#finding) | [C453 v1](../../claims/Yin_C_A0453_v1.md#decision-reviewed-tensor-differences) | Images and kernels of affiliated matrices, finite direct sums, trace dimensions and extension to independent factors. |
| [Finding](#finding) | [C373 v3](../../claims/Yin_C_A0373_v3.md#decision-reviewed-subgroup-division-criterion) | Coordinate and diagonal inclusions on actual closures, coset action and preservation of kernel projections. |
| [Finding](#finding) | [C96 v1](../../claims/Yin_C_A0096_v1.md#decision-alternating-coefficients) | Alternation on at most r copies and the two-term scalar shift test. |
| [Finding](#finding) | [C900 v1](../../claims/Yin_C_A0900_v1.md#decision-reviewed-central-extension) | The ICC Fourier and spectral truncation argument identifying central affiliated elements as scalars. |
| [Finding](#finding) | [C1025 v1](../../claims/Yin_C_A1025_v1.md#decision-reviewed-single-group-field) | Identification of the rank field for the ICC powers and reality of its elements. |
| [Finding](#finding) | [C1971 v1](../../claims/Yin_C_A1971_v1.md#decision-reviewed-row-directions) | General lists in (5)–(7), ordered cofactors, interpolation, graph dimensions and the field argument in (8). |
| [Finding](#finding) | [C899 v1](../../claims/Yin_C_A0899_v1.md#decision-reviewed-commuting-field) | Scalar tensor injection, transport of finite coefficient stages, simple Artinian rings and normalized rank. |
| [Finding](#finding) | [C104 v1](../../claims/Yin_C_A0104_v1.md#decision-galois-divisor) | Commuting systems of matrix units and right dimension divisibility alone, without the Galois conclusion. |
| [Finding](#finding) | [C935 v1](../../claims/Yin_C_A0935_v1.md#decision-reviewed-regular-kneser) | Iteration of (3) on closed right invariant product spaces in the torsion-free regular representation. |
| [Finding](#finding) | [C102 v1](../../claims/Yin_C_A0102_v1.md#decision-rational-power-threshold-model) | Quaternion division through power r, multiquadratic basis, fiber matrices, normalization, inverse Cayley formulas and failure of the canonical trace and algebra faithfulness. |
