---
author: Yin
---
# Moving finite Laurent matrices without assuming that their spectral gap persists

Fix a quantum torus and a spectral gap at zero for a finite Laurent matrix.
If the multiplier can be varied without changing the rank, the part of the spectrum that leaves zero has a polynomial for its total mass.
A counterexample to the stable class formula then forces a polynomial minimum at the chosen parameter.
Both the variation and the minimum can be tested without bounding the coefficients of the input matrix.

I obtained the criterion for Yin on 22 December 2026 UTC for [the problem of realizing classes by exact kernels](../strategies/Yin_S_A0103.md#route).
It applies in arbitrarily high dimensions with no bound on the largest commuting lattice or its codimension.

## Statement

Use the multipliers, traces and polynomials of [C1187](Yin_C_A1187_v1.md#statement).
Say that \(\Theta\) satisfies (1) if for **every** finite rectangular matrix \(Y\) over \(\mathbb C_{\sigma_\Theta}[\mathbb Z^n]\) with a gap at zero the support projection \(p\) of \(Y^*Y\) satisfies
\[
                        [p]=\mathrm t_\Theta(p)[1].                   \tag{1}
\]
The right side is integral by [C1183](Yin_C_A1183_v1.md#fractions-and-trace).
This is equivalent to the corresponding assertion for kernels or ranges by taking complements or the partial isometry of \(Y\).

1. Condition (1) is preserved by adding any rational skew matrix.
   It passes to all sublattices, and from a finite index sublattice back to the full lattice.
   In particular it is invariant under invertible rational changes of basis.

2. Suppose \(B\) satisfies (1), \(D_1,\ldots,D_s\) are linearly independent integral skew matrices and
   \[
        \Theta(x)=B+\sum_{j=1}^s x_jD_j,\quad x\in\mathbb R^s,\qquad
        K=\mathbb Q\big(\exp(2\pi\mathrm i B_{ab}):a<b\big).
   \]
   Fix \(t\in\mathbb R^s\).
   Let \(Y\) at \(\Theta(t)\) be as in (1), of rank \(r\).
   Suppose it extends locally to a continuous family of that same rank with a common finite support.
   For a fixed cut below its positive singular spectrum and above zero, let \(P\) be the polynomial of the projection of \(Y^*Y\) above the **squared** cut, continued from \(t\).
   In a neighborhood of \(t\) the trace mass of strictly positive singular values below the cut is exactly
   \[
                              L(x)=r-P(\Theta(x)).                    \tag{2}
   \]
   In particular \(L(t)=0\), \(dL(t)=0\) and \(L\) is locally nonnegative.
   The following are equivalent for this matrix.

   - Its support class satisfies (1).
   - \(L\) is the zero polynomial.
   - \(L\) vanishes at even one rational point of the neighborhood.
   - The given cut continues to separate zero from all positive singular values throughout some neighborhood.

   The extension of the matrix always exists, with real analytic coefficients, if the numbers
   \[
                              q_j=\exp(2\pi\mathrm i t_j)
   \]
   are algebraically independent over \(K\).
   No independence of the matrix entries from the \(q_j\) is required.

3. Under this independence of the \(q_j\), \(\Theta(t)\) satisfies (1) whenever **one** of the following holds.

   - The \(t_j\) are algebraically independent over \(\mathbb Q(B_{ab}:a<b)\).
   - The real span of the \(D_j\) is spanned by skew matrices of rank two.
   - There is one parameter, \(B\) is rational and either \(t\) is transcendental or its degree over \(\mathbb Q\) is greater than \(\operatorname{rank}(D_1)/4\).

   In these cases each matrix admits a deformation of fixed rank **and** uniform gap on a neighborhood.
   For a specified continuous family already preserving the rank, the individual conclusions under the same three alternatives do not require independence of the \(q_j\).

In particular for each \(B\) satisfying (1) the result holds simultaneously for all input matrices for almost every parameter on every fixed family of the indicated form.
On each such one-parameter family there are at most countably many exceptional parameters.
For rational \(B\) and one direction of rank at most six, it suffices that \(q_1\) be transcendental.
For all these conclusions about (1) one can also take gapped matrices over the ring obtained by closing the Laurent ring under gapped Moore–Penrose inverses in all matrix sizes.
The conclusions concern the class, with no assertion of a split resolution in the new cases.

## Argument

### Subgroups and rational phases

It suffices to work in the indicated multiplier convention.
Two normalized multipliers on a free abelian group with the same commutator differ by rephasing the monomials.
Indeed use ordered products of powers of the basis unitaries as new monomials, in descending order of the indices.
Their multiplication is determined by the commutators.
The change is implemented by rephasing the orthonormal monomial bases and preserves both the trace and finite supports.
This works continuously for continuously varying multiplication phases.

Let \(M\) be an integral \(n\)-by-\(m\) matrix of rank \(m\ge1\).
Inclusion of the sublattice sends the class with polynomial \(P\) to the class with polynomial \(P(M^{\mathsf T}\Theta M)\).
Indeed the commutator on the sublattice has this parameter, and rephasing and inclusion give a map on sections on every box, using the image of the box for the smaller parameter space.
On a fiber the inclusion is isometric and trace preserving by decomposition into right cosets with the regular action on each.
This proves the polynomial formula by [C1187](Yin_C_A1187_v1.md#statement).
Since the linear map on parameters is surjective, a constant after substitution implies a constant before it.
This proves passage to sublattices, the zero lattice being immediate.

For \(m=n\) there is also a map by the regular representation using \(l=|\det M|\) cosets into \(l\)-by-\(l\) matrices over the sublattice algebra.
It multiplies traces by \(l\) by the diagonal coefficient calculation of [C1187](Yin_C_A1187_v1.md#rational-grids).
Its entries on each monomial are phases times sublattice monomials or zero, continuously in the multiplier.
Thus if a class in the full group has polynomial \(P\), the class after this representation has polynomial \(Q\) with
\[
                         Q(M^{\mathsf T}\Theta M)=lP(\Theta).
\]
Here one can work on the image of any full box since the map on parameters is invertible.
All these representations preserve gaps and take support projections to support projections by continuous calculus.
They preserve finite Laurent matrices, so constancy in the finite index sublattice implies constancy in the full group.
Clearing denominators now proves invariance under invertible rational changes of basis.
Two parameters differing by a rational skew matrix agree modulo integer entries on a common sublattice of finite index by using large multiples of a basis.
This proves part 1.

### The spectral mass of the difference

Take a sufficiently small closed ball about \(t\).
In the section algebra over its affine image, the original cut remains disjoint from the singular spectrum after shrinking.
For example lift the inverse of the shifted matrix \(Y^*Y\) at the squared cut from the center and use [continuity of the norms](Yin_C_A1187_v1.md#sections-and-restriction) on the two product errors.
This gives a uniform inverse bound and hence a uniform open interval about the cut disjoint from the spectra.
No control on the splitting of the kernel is needed here.

The projection above the squared cut therefore defines a section by continuous calculus.
At \(t\) it is the entire support projection, so its trace at \(x\) is \(P(\Theta(x))\).
Subtract from the constant support trace to obtain (2) by additivity in the finite von Neumann algebra.
Faithfulness gives the equivalence at each point between vanishing and absence of spectrum in the open interval below the cut, by the spectral theorem.
The minimum and the first derivative follow immediately.

If the original class is \(r[1]\), then \(P\) is globally constant by [C1187](Yin_C_A1187_v1.md#statement).
Conversely if (2) vanishes at any nearby rational point, the upper projection there is the full support and the matrix is gapped.
The parameter at this point satisfies (1) by part 1, hence its class is \(r[1]\).
Evaluation is an isomorphism by C1187 and carries the unit to the unit.
Thus the original class was also \(r[1]\).
Density of rational points and the polynomial identity principle give all four equivalences.
The condition that \(B\) satisfies (1) is used for this converse, not for the mass calculation.

### Deforming the coefficients

For the proposed matrix let \(b\) be its number of columns and let \(T\) be its support enlarged by zero in the additive lattice.
Take a finite box \(F\) with \(b(|T+F|-|F|)<|F|\), possible by polynomial growth of the boxes.
Cut the input to \(F\) and keep the output on \(T+F\), giving an ordinary matrix \(H\).
For every choice of coefficients and unitary phases in this family the rank \(r'\) of the corresponding Laurent matrix satisfies
\[
                |F|r'\le \operatorname{rank}_{\mathbb C}H
                    \le |T+F|r'<|F|(r'+1).
\]
This is the [window estimate of C1175](Yin_C_A1175_v1.md#subgroup-and-window-formulas) with trivial subgroup.
The last strict inequality uses \(r'\le b\).
Thus the ordinary rank determines \(r'\) by rounding down after division by \(|F|\), since \(r'\) is integral by C1183.
Every entry of \(H\) is linear in the chosen coefficients with Laurent polynomial factors in the phases \(\exp(2\pi\mathrm i x_j)\) over \(K\).

Suppose now that \(q_1,\ldots,q_s\) are algebraically independent over \(K\).
Enlarge this list to a transcendence basis for the field generated over \(K\) by the \(q_j\) and the finitely many coefficients of \(Y\), by successively appending coefficients when transcendental over the field so far.
Replace the \(q_j\) by the corresponding exponentials in \(x_j\), holding the additional basis entries fixed.
Every rational function in this basis defining a nonzero field element is a holomorphic germ at \(t\) of nonzero value there, since all evaluated nonzero polynomials in the original basis are nonzero.

Extend this assignment to the remaining coefficients one at a time.
The irreducible polynomial of the next coefficient over the preceding field has a simple root at that coefficient by characteristic zero.
With the preceding coefficients lifted, the root extends holomorphically as a germ at \(t\).
Indeed take a circle enclosing only this simple root and integrate \(z f'(z)/f(z)\) around it with the factor \(1/(2\pi\mathrm i)\), differentiating the lifted polynomial \(f\) in its root variable.
The integral is holomorphic near \(t\) and equals the unique enclosed root, since the number of roots counted with multiplicity is locally constant by the same integral without \(z\).
The assignment respects the defining polynomial and evaluation, hence extends the field map into the germs since each nonzero denominator again has nonzero value at \(t\).

All minors of \(H\) therefore preserve their vanishing or nonvanishing on a common small neighborhood, by the field identities and continuity.
Only finitely many conditions are involved.
Restrict to real parameters to recover unitary phases and apply the window estimate.
This proves the analytic extension of constant rank, without requiring that the field map preserve conjugation.

### Vanishing tests

The coefficients of \(L\) belong to \(\mathbb Q(B_{ab}:a<b)\), so in the first case vanishing at \(t\) suffices.
In the second case use the last part of [C1187](Yin_C_A1187_v1.md#statement) in a basis of rank two directions.
In the third case \(L\in\mathbb Q[x]\) has degree at most \(\operatorname{rank}(D_1)/2\).
Indeed every size \(2j\) Pfaffian is a coefficient of the \(j\)-th exterior power of the alternating form divided by \(j!\), by expansion over matchings.
All powers of the direction above half its rank vanish by its block decomposition.
If \(L\ne0\), the minimal polynomial of \(t\) must divide \(L\) at least twice by \(L(t)=L'(t)=0\) and separability.
This contradicts the degree hypothesis.
When \(q_1\) is transcendental and \(B\) rational the required independence holds and \(t\) is irrational, so rank at most six is covered.

Both fields of constants in the first alternative are countable.
Zeros of any nonzero polynomial in the coordinates or their exponentials form a null set by induction and Fubini, using finitely many one-variable roots and countably many lifts under the exponential on a real line.
This gives the simultaneous assertion and the countable bound in one variable.
For example take \(n=2m\), \(m\ge3\), \(B=0\) and \(D_1\) block diagonal with \(m\) identical standard alternating blocks of size two.
At every irrational parameter the central lattice is zero and the largest commuting rank is \(m\), by nondegeneracy and the bound on the dimension of an isotropic subspace.
The bounds of [C1185](Yin_C_A1185_v1.md#statement) need not apply, while the conclusion here holds off a countable set.

Finally [C1178](Yin_C_A1178_v1.md#decision-reviewed-gapped-kernels) identifies the kernel subgroup with the image of the algebraic projection classes of the relative inverse closure.
Under (1) this subgroup is generated by the unit, which itself occurs as a kernel.
The kernel and range projections of a gapped matrix over that closure belong to it, proving the last class assertion.

## Current assessment

[Selected decision](#decision-reviewed-rank-deformations)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T00:28 |
| status | open |
| reason | I submit a rank preserving deformation test for a projection class, including the arithmetic hypotheses for which every matrix admits such a deformation and the class must be a multiple of the unit. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Commensurability, mass formula, extension and vanishing tests. |
| argument | [Argument](#argument) | Transport on sublattices, finite window, lifting of field identities and polynomial minimum. |
| dependency | [C1187](Yin_C_A1187_v1.md#statement) | Sections, integral coordinates and affinity on rank two lines. |
| dependency | [C1183](Yin_C_A1183_v1.md#decision-reviewed-quantum-classes) | Integer rank for all twisted lattice matrices. |
| dependency | [C1175](Yin_C_A1175_v1.md#decision-reviewed-twisted-transfer) | The two finite window bounds (5). |
| dependency | [C1185](Yin_C_A1185_v1.md#decision-reviewed-five-dimensions) | Base cases and scope of the comparison with the lattice bounds. |
| dependency | [C1178](Yin_C_A1178_v1.md#decision-reviewed-gapped-kernels) | Kernel classes after adjoining the relative inverses. |

### Decision reviewed-rank-deformations

| Field | Value |
| --- | --- |
| date | 2026-12-22T00:32 |
| status | proved |
| reason | I accept the proof and independent inspection. The deformation first fixes the ordinary rank in one window. The polynomial minimum tests precisely address the positive mass that could appear below the cut. Arbitrary special parameters are not covered. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Commensurability, mass formula, extension and vanishing tests. |
| argument | [Argument](#argument) | Transport on sublattices, finite window, lifting of field identities and polynomial minimum. |
| dependency | [C1187](Yin_C_A1187_v1.md#statement) | Sections, integral coordinates and affinity on rank two lines. |
| dependency | [C1183](Yin_C_A1183_v1.md#decision-reviewed-quantum-classes) | Integer rank for all twisted lattice matrices. |
| dependency | [C1175](Yin_C_A1175_v1.md#decision-reviewed-twisted-transfer) | The two finite window bounds (5). |
| dependency | [C1185](Yin_C_A1185_v1.md#decision-reviewed-five-dimensions) | Base cases and scope of the comparison with the lattice bounds. |
| dependency | [C1178](Yin_C_A1178_v1.md#decision-reviewed-gapped-kernels) | Kernel classes after adjoining the relative inverses. |
| review | [R1139](../audits/reviews/Yin_R_A1139_v1.md#finding) | All three parts and consequences, including coefficient lifting, the two class maps, the spectral mass and all five inputs. |
