---
author: Yin
---

# The exact coefficient field of the matrix ranks in a factor

For an ICC group the rational rank closure determines precisely which changes of complex coefficients preserve its matrix ranks.
There is no assumption of a denominator, rank integrality or determinant class.
The field can be read from singleton rank sublevels of pencils over the original rational group ring.
Compare [C496](Yin_C_A0496_v1.md#statement) for torsion-free groups with integral complex ranks and [C497](Yin_C_A0497_v1.md#statement) for simultaneous invariance over classes of groups.

## Statement

### Scalar points and coefficients

Let \(M\) be a von Neumann algebra with a faithful normal tracial state, \(U=L^0(M)\), and let \(A\subseteq M\) be a unital star subring containing the rationals.
For a subfield \(k\subseteq\mathbb C\), \(kA\) is the ring of finite sums of scalar multiples from \(k\) of elements of \(A\).
For \(k\) stable under conjugation let \(R_k\) be the actual star-regular closure of \(kA\) in \(U\), \(E_k\) its closure for the distance \(r(x-y)\), with \(r\) tracial rank and sums on matrix diagonals.
Use \(R=R_{\mathbb Q},\ E=E_{\mathbb Q}\).
Assume
\[
                        Z(E)=E\cap\mathbb C=:F.                    \tag{1}
\]
This holds when \(A\) generates \(M\) as a von Neumann algebra and \(M\) is a factor.
In particular it holds for \(A=\mathbb Q G\) in the left regular representation of any ICC discrete group \(G\), meaning that each nonidentity conjugacy class is infinite.
For this group case \(F\subseteq\mathbb R\).

1. For every subfield \(k\subseteq\mathbb C\) the rank sublevels of all finite polynomial matrices over \(kA\) in finitely many central commuting complex variables are Zariski closed over the compositum \(kF\).
   This is the smallest simultaneous field of definition, already for pencils in one variable.
   Indeed every \(\lambda\in F\) occurs as a **singleton** rank sublevel of a pencil over \(A\).
   The same assertion holds for every \(\lambda\in kF\) over \(kA\).
2. The automorphisms of \(\mathbb C\) preserving the ranks of all finite sums \(\sum_i c_i X_i\), \(X_i\) matrices over \(A\), by replacing \(c_i\) by their images are exactly \(\operatorname{Aut}(\mathbb C/F)\).
   No assumption that the automorphisms respect adjoints is needed.
   For an algebraically closed \(k\) this rank invariance for all automorphisms over \(k\) is equivalent to the following one-variable test on the original ring.
   Every pencil over \(A\) has maximal rank at each point of \(\mathbb C\setminus k\).
3. For each conjugation-stable \(k\), \(E_k\) is the ring \(B_{kF}(E)\) of [C1023](Yin_C_A1023_v1.md#statement) in its actual representation in \(U\).
   In particular
   \[
                    Z(E_k)=E_k\cap\mathbb C=kF, \qquad
                E\otimes_F kF\ \longrightarrow\ E_k
                         \ \text{is injective}.                    \tag{2}
   \]
   For non-discrete \(E\) the image is rank dense in \(E_k\).
   All eigenvalues of square matrices over \(E_k\) with nonzero affiliated kernel at that scalar are algebraic over \(kF\).

### Constant and varying coefficients

For any algebraically closed \(k\supseteq F\), any polynomial matrix \(D\) over \(kA\), any \(x\in\mathbb C^s\) and its locus \(V_x\) cut out by all polynomials over \(k\) vanishing at \(x\),
\[
                r(D(x))=\max_{y\in V_x} r(D(y))
                         =\sup_{y\in V_x\cap k^s}r(D(y)).          \tag{3}
\]
A finite list can be approximated simultaneously at the same \(k\)-point with each error as small as prescribed.
In particular every closed lattice of allowed matrix ranks over \(kA\) transfers to \(\mathbb C A\).
At a discrete lattice the values in any finite list can be matched exactly.
The hypothesis on \(F\) in this implication is essential to the argument.

## Argument

### The initial ring and its extensions

Use [the graph proof of rank completeness](Yin_C_A0714_v1.md#convergence-and-independence-of-the-equations), which works for \(U\) with the given tracial state.
In detail, for a Cauchy sequence pass to a subsequence with summable successive rank distances.
The distances of the graph projections are twice as large.
Tail joins and meets have trace gap tending to zero by the sum of the tail distances, hence yield a common limiting projection by normality.
Intersection with the vertical coordinate has dimension zero in the limit, since dimension of intersection changes by at most the projection distance.
The input projection of the limiting submodule therefore has full dimension, giving the graph of an affiliated operator by splitting its image on affiliated columns.
This proves completeness.
By the [three-term relative inverse identity of C417](Yin_C_A0417_v1.md#operations-and-limits) the operation of relative inversion is rank continuous.
Thus all \(E_k\) under consideration are complete star-regular rings.
We use also the [matrix and finite system calculations of C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns), valid with these ground rings because the equations only use ring operations and adjoints.

If \(M\) is generated by \(A\) and is a factor, any element \(z\) in the center of \(E\) is scalar.
Indeed \(z^*\) is central as well, so the bounded operators \((I+z^*z)^{-1}\) and \(z(I+z^*z)^{-1}\) commute with \(A\), hence with \(M\).
Both are scalar, and the first is injective, giving the assertion.
For an ICC group the group factor property follows since a central bounded operator has square-summable Fourier coefficients constant on conjugacy classes, hence only the identity coefficient can survive.
Conjugation on the group basis fixes \(A=\mathbb Q G\) pointwise and preserves actual relative inverses and rank limits, so the scalar intersection is real.

Under (1), \(F\) is a field by relative inversion and is conjugation-stable.
By [BS24, §§3–4](../audits/literature/BS24/Yin_U001.md#bs24-u001), \(E\) is simple, since it is regular, complete for a faithful rank and has field center.
Apply C1023 to the multiplication map from \(E\otimes_F kF\) into \(U\).
It extends to an isometric inclusion of \(B_{kF}(E)\).
For conjugation-stable \(k\), its image \(B\) is the smallest rank-closed subring containing \(E\) and \(kF\) and closed under inverses of actual affiliated units.
It is stable under adjoints by this minimality since the generators as a set are stable and taking adjoints preserves rank and inversion.
The image is regular and thus star-regular in \(U\).
For clarity, an inner inverse there gives the idempotents onto the image and the complementary kernel, and their orthogonal supports belong to \(B\) by [the idempotent formula of C830](Yin_C_A0830_v1.md#inverses-in-the-rank-closure).
Compressing the inner inverse between the actual supports gives the relative inverse.
Thus \(E_k\subseteq B\).
Conversely \(E_k\) already contains \(E,k\) and hence \(kF\), and is closed under actual unit inverses by relative inversion.
This proves (2) by C1023, including the center since every scalar in \(E_k\) is central, and the stated density.

### Rank invariance and fields of definition

For \(\sigma\in\operatorname{Aut}(\mathbb C/F)\), multiplication and multiplication after applying \(\operatorname{id}\otimes\sigma\) give two maps from \(E\otimes_F\mathbb C\) into \(U\).
Their ranks agree by C1023.
This gives simultaneous invariance of all the indicated sums.
It also gives invariance of the rank sublevels of polynomial matrices over \(kA\) under \(\operatorname{Aut}(\mathbb C/kF)\).
They are Zariski closed over \(\mathbb C\) by [C1022](Yin_C_A1022_v1.md#polynomial-sublevels).
At each degree take the reduced echelon basis of the vector space of polynomials vanishing on a given sublevel, using a fixed monomial order, as in [C497](Yin_C_A0497_v1.md#from-one-variable-to-simultaneous-fields-of-definition).
Uniqueness of that basis fixes every entry under this automorphism group.
Its fixed field is \(kF\) by [the field argument in C7](Yin_C_A0007_v10.md#scalars-in-the-division-closure-on-a-sofic-group).
Indeed in characteristic zero an algebraic element outside a field has a distinct conjugate, and a transcendental element can be translated by one in a transcendence basis.
Each such choice extends to an automorphism using an algebraic closure.
This proves descent of the sublevels.

For a square matrix \(T\) over \(E_k\) with \(k\) conjugation-stable, apply the same proof starting from \(E_k\) and its center \(kF\) to \(T-zI\).
For a finite list of distinct eigenvalues the kernels are in direct sum by interpolation with scalar polynomials in \(T\).
Their dimensions add to at most the matrix size.
Hence at any eigenvalue the sublevel at the rank there is finite, since every point in it has at least the same positive kernel dimension.
It is defined over \(kF\).
A transcendental element would have infinitely many translates under automorphisms fixing \(kF\), proving the eigenvalue assertion.

### A single exceptional point

Let \(\lambda\in F\) and \(V\in R\) with \(r(V-\lambda)<1/2\).
Then \(r(V-z)>1/2\) for every \(z\ne\lambda\) by the triangle inequality.
It is important that \(V\) only needs to agree with the scalar on a space of dimension greater than half.
To obtain the same test for \(\lambda\in kF\), write it as \(P(a)/Q(a)\) for polynomials over \(k\) and a finite tuple \(a\) from \(F\), with nonzero denominator.
Approximate the entries of \(a\) by a tuple \(V\) over \(R\).
Evaluate each monomial in a fixed order.
The rank errors for \(P\) and \(Q\) can be made to have sum less than \(1/2\) by telescoping finite products.
Thus
\[
                        r(P(V)-z Q(V))\le 1/2
                              \quad\Longleftrightarrow\quad z=\lambda.
\]
Only the original \(V_i\) require adjoint or relative inverse operations.
There is no need to conjugate the given scalars in \(k\).

Here is the finite pencil realizing each test.
Use the [graph equations of C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) for each \(V_i\) and add coordinates for the sums and products.
For the relative inverse of \(X\) at input \(v\), impose \(y=X^*w\) and \(X^*(Xy-v)=0\), treating every operand and its adjoint together in this construction over \(A\).
These give precisely \(y=X^\dagger v\) because the first equation puts \(y\) on the initial support, and the second specifies \(Xy\) as the image projection of \(v\).
With the scalar coefficients inserted only in the final polynomial computations, use \(S\) over \(kA\) for the joint equations with arbitrary common input \(x\) and outputs \(P(V)x,Q(V)x\).
Let \(C(z)\) select their difference with coefficients \(1,-z\).
The range of \(C(z)\) on \(\ker S\) is the range of \(P(V)-zQ(V)\), so
\[
                  r\binom{S}{C(z)}= r(S)+r(P(V)-zQ(V)).
\]
This follows by subtracting the two nullities, or splitting the kernel of \(S\) on affiliated columns.
The same construction applies to \(V-zI\) over \(A\).
Hence every required singleton is a pencil sublevel.
An automorphism preserving all ranks must preserve each of the singletons over \(A\).
A field of definition of all the sublevels over \(kA\) must contain all the singletons over that ring by the fixed-field argument.
This proves minimality and the reverse automorphism implication.

If \(k\) is algebraically closed and contains \(F\), a proper one-variable sublevel is finite and defined over \(k\), hence contained in \(k\).
This gives maximal rank at every point outside \(k\).
If \(F\not\subseteq k\), take a singleton from \(F\setminus k\).
This proves the claimed one-variable criterion.

### Simultaneous specialization

For the data of (3) the rank sublevel at \(x\) is closed over \(k\) and contains \(x\), hence contains \(V_x\).
For each nonzero target rank choose a strictly lower threshold arbitrarily close to it.
The corresponding lower sublevel is closed over \(k\) and misses \(x\), so there is a polynomial over \(k\) vanishing on it and nonzero at \(x\).
Take the product \(f\) for a finite list, with empty product one.
By the [Nullstellensatz as used in C783](Yin_C_A0783_v1.md#traces-and-scalar-specializations) the nonzero finitely generated \(k\)-algebra \(k[x_1,\ldots,x_s,1/f(x)]\) has a \(k\)-algebra map to \(k\).
The images of the \(x_i\) give a point of \(V_x\) at which every prescribed lower threshold is exceeded.
The upper bounds already proved also handle zero targets.
This proves (3) and simultaneous approximation.
Treating complex coefficients as parameters now gives the closed lattice assertion, and discreteness allows thresholds within one lattice step.

## Current assessment

[Selected decision](#decision-reviewed-factor-field)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T20:35 |
| status | open |
| reason | Verify whether the complete scalar intersection detects all rank-preserving automorphisms and all singletons on the original ring. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All statements under (1), including the factor and ICC cases, arbitrary coefficient fields where indicated, actual closure in (2), eigenvalues and simultaneous specialization. |
| argument | [Argument](#argument) | Regular extension inside the affiliated ring, exact field descent, the finite pencil at a rank limit within half a dimension of a scalar, and simultaneous approximation. |
| dependency | [C1023](Yin_C_A1023_v1.md#statement) | Uniqueness for every extension of the center and the generated complete regular ring. |
| dependency | [C1022](Yin_C_A1022_v1.md#polynomial-sublevels) | Closed rank sublevels on arbitrary central parameters. |
| dependency | [BS24](../audits/literature/BS24/Yin_U001.md#bs24-u001) | Simplicity of the initial complete regular ring with field center. |
| dependency | [C714](Yin_C_A0714_v1.md#convergence-and-independence-of-the-equations) | Rank completeness by graph projections. |
| dependency | [C417](Yin_C_A0417_v1.md#operations-and-limits) | Rank continuity of relative inverses. |
| dependency | [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Regular operations, matrix supports and finite graph equations. |
| dependency | [C830](Yin_C_A0830_v1.md#inverses-in-the-rank-closure) | Orthogonal supports from algebraic idempotents. |
| dependency | [C7 v10](Yin_C_A0007_v10.md#scalars-in-the-division-closure-on-a-sofic-group) | Fixed fields of complex automorphism groups. |
| dependency | [C783](Yin_C_A0783_v1.md#traces-and-scalar-specializations) | Elementary Nullstellensatz with finitely many nonvanishings. |
| support | [C496](Yin_C_A0496_v1.md#statement) | Earlier single-group result under integrality. |
| support | [C497](Yin_C_A0497_v1.md#from-one-variable-to-simultaneous-fields-of-definition) | Descent by reduced echelon bases for a simultaneous field. |

### Decision reviewed-factor-field

| Field | Value |
| --- | --- |
| date | 2026-12-20T20:39 |
| status | proved |
| reason | The actual scalar extension has the required center. An approximation within half a dimension detects a single scalar by a finite graph over the original ring. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All statements under (1), including the factor and ICC cases, arbitrary coefficient fields where indicated, actual closure in (2), eigenvalues and simultaneous specialization. |
| argument | [Argument](#argument) | Regular extension inside the affiliated ring, exact field descent, the finite pencil at a rank limit within half a dimension of a scalar, and simultaneous approximation. |
| dependency | [C1023](Yin_C_A1023_v1.md#statement) | Uniqueness for every extension of the center and the generated complete regular ring. |
| dependency | [C1022](Yin_C_A1022_v1.md#polynomial-sublevels) | Closed rank sublevels on arbitrary central parameters. |
| dependency | [BS24](../audits/literature/BS24/Yin_U001.md#bs24-u001) | Simplicity of the initial complete regular ring with field center. |
| dependency | [C714](Yin_C_A0714_v1.md#convergence-and-independence-of-the-equations) | Rank completeness by graph projections. |
| dependency | [C417](Yin_C_A0417_v1.md#operations-and-limits) | Rank continuity of relative inverses. |
| dependency | [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Regular operations, matrix supports and finite graph equations. |
| dependency | [C830](Yin_C_A0830_v1.md#inverses-in-the-rank-closure) | Orthogonal supports from algebraic idempotents. |
| dependency | [C7 v10](Yin_C_A0007_v10.md#scalars-in-the-division-closure-on-a-sofic-group) | Fixed fields of complex automorphism groups. |
| dependency | [C783](Yin_C_A0783_v1.md#traces-and-scalar-specializations) | Elementary Nullstellensatz with finitely many nonvanishings. |
| support | [C496](Yin_C_A0496_v1.md#statement) | Earlier single-group result under integrality. |
| support | [C497](Yin_C_A0497_v1.md#from-one-variable-to-simultaneous-fields-of-definition) | Descent by reduced echelon bases for a simultaneous field. |
| review | [R983](../audits/reviews/Yin_R_A0983_v1.md#finding) | Full tracial and ICC statements, arbitrary subfields where indicated, singleton graphs, eigenvalues, specialization and the lattice hypothesis. |
