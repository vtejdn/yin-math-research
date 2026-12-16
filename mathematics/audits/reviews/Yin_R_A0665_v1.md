---
author: Yin
---

# Independent review of the finite scalar parameters for a rank limit

## Finding

At 2026-12-16T00:30 UTC I completed the mathematical inspection for Yin of the [C714 v1 candidate](../../claims/Yin_C_A0714_v1.md#decision-initial) at Git blob `c8486228280e488cdc047873ad08bb9f4b36cf9c`.
I worked in a separate agent context and took no part in development or repair.
I received the fixed input and scope without drafts, development discussions, defenses or prior verdicts.
I formed and reported my first findings from the candidate, the applicable contracts and the necessary mathematical inputs before consulting prior independent findings.
I then checked the earlier bindings, the unchanged passages used below and the original source statements.

**Both assertions hold under \(D(G)\) and the field assumption (1), and the proof establishes (4)–(9) at their stated scopes.**
The determinant hypothesis is the single-group bound with zero omitted and the sum of the matrix diagonal traces in [A0008 v2](../../tasks/Yin_T_A0008_v2.md#contract) and [A0007 v4](../../tasks/Yin_T_A0007_v4.md#contract).
The argument assumes this bound and does not derive it from hyperlinearity, settle arbitrary products or establish a modular characterization.
It proves no field property, fraction field descent or criterion for the division closure in [A0003 v3](../../tasks/Yin_T_A0003_v3.md#contract).
This finding covers the Claim only.

### Transport and the field condition

For projections \(P,Q\) the kernel of \(P-Q\) splits as the common range and the common kernel, by taking \(P\xi=Q\xi\) and its remainder.
The trace dimension formula gives the stated distance.
Projection onto the input identifies the intersection of two affiliated graphs with the module of \(\ker(X-Y)\), so (4) uses twice the rank even for rectangular unbounded operators.
For a rank Cauchy sequence, choose a subsequence with summable successive distances.
Its graph projections lie between their tail meets and joins, whose trace difference is bounded by twice the sum of the remaining graph distances.
Normality and faithfulness identify their limits, giving rank convergence.
Intersection dimensions with a fixed projection change by at most the distance, by first intersecting both ranges with their common part.
The limiting graph therefore has zero vertical intersection and full input dimension.
The input map has full image on affiliated columns by relative inversion, and (4) gives convergence of the operators, hence of the whole Cauchy sequence.

I checked [R418](Yin_R_A0418_v1.md#finding) for C476 part 2 and [R656](Yin_R_A0656_v1.md#finding) for the finite systems and scalar changes in C705.
Only the operations on equations are borrowed from C705.
Here C476 with constant zero on \(G\) itself preserves the nullities for every embedding, including those moving algebraic coefficients.
In particular, for a selector \(D\) the dimension of \(D\ker B\) is \(\nu(B)-\nu\binom{B}{D}\), since the second kernel is the kernel of the selector on the first.
The transported pair is therefore a graph by the same dimension and input argument.
Augmenting the equations for sums and compositions permits arbitrary finite matrices of ring expressions, allowing nonunique auxiliary lifts.
An adjoint already expanded in the equations contributes its actual scalar coefficients, with no assertion about taking the adjoint after transport.
The product bound and subadditivity pass each fixed expression to the limit.
Taking limits of the pairwise distances gives (5) and comparison across any two systems on a common coefficient field.

For an element of \(J\), the Fourier coefficients are constant on each \(A\)-conjugacy orbit and therefore vanish on infinite orbits by square summability.
The finite orbit sums span a unital involutive algebra whose closure in the trace \(2\)-norm contains \(J\), so its generated von Neumann algebra is \(J\) by trace-preserving expectation.
Those sums have integral coefficients and commute with \(f\).
Transport preserves the zero rank of each commutator.
The graph of the transported limit is invariant under the diagonal action of each sum and its adjoint, so its entries commute with \(J\).
Since \(A\) is abelian, its elements are singleton orbit sums, so the entries also lie in \(J\).
This puts the graph over \(Z\) and the operator in \(\mathcal F\).
Agreement on the coefficients of the first graph forces the distance of the two limits to be at most \(2\epsilon_1<1\).
Every nonzero difference in this field has rank one, proving equality.
Adding a prescribed finite list to \(L_0\) preserves the argument.

### The fixed torus and the two reductions

The transcendence bases used for \(L_0\) and \(L_j/L_0\) are finite, and the remaining extensions are finite separable in characteristic zero.
An embedding extends over the countable field \(L\) by choosing independent images and then adjoining roots one at a time.
For the measurable choices, the field generated by the fixed countably many independent images is countable.
Fubini and the one-variable root bound exclude the zeros of every nonzero polynomial over that field simultaneously up to a null set.
Adjoining a root algebraic over \(\mathbb Q(\theta)\) preserves the independence of the additional images over the enlarged base, by transitivity of algebraicity.
Every simple-root list admits local continuous labels, and sorting by real and imaginary parts gives Borel choices through the countable tower.
The graph systems use only countably many group labels.
Right coset decomposition preserves their ranks and supports on inclusion into \(G\).
On this countable subgroup the resolvents for kernel and image projections are measurable and the rank limits of projections converge in trace \(2\)-norm since \((P-Q)^2\) is bounded by its support.
The resulting fields of bounded graph entries lie in the asserted tensor product by their fiber membership in \(Z\) and trace-preserving expectation.
Taking the support after applying the inverse scalar change on both graph coordinates is measurable even without a uniform bound, for example on the increasing sets where its norm is bounded.
This proves (3) for the graph defining \(F\), including the point torus and the one-dimensional basis.

For (6), the successive kernels of block selection telescope to zero.
Applied to the intersection with the repeated target, their images lie in the intersections of the corresponding block images with \(P\).
This gives the required lower bound on the sum of intersection dimensions and thus the upper bound on the sum of distances.
The construction uses finite intersections and images over the same regular ring.

For (7), the intersection with \(P\) has dimension \(\nu\binom{B(x)}{(1-P)D}-\nu\binom{B(x)}{D}\).
This verifies the two positive nullity terms and the negative coefficient of the third in the distance.
As checked in [R164](Yin_R_A0164_v1.md#rank-strata-at-fixed-support), C128 permits arbitrary bounded operator coefficients, including the fixed \(P\).
After monomial clearing the three minima hold almost everywhere and their combination integrates to the product-group distance.
Only the positive terms need to approach their minima on the rational tuple.
At tolerance \(\eta/2\) for each, two proper algebraic exceptional sets suffice, and their union cannot contain the product of the infinite sets of nonzero rationals.
This avoids requiring a rational tuple outside a countable union.
Specialization acts on the equations, and for no extra variables one keeps the original projection.

### Simultaneous evaluation and the common projection

For (8), the product basis first evaluates by \(V_\theta\) in each block.
After grouping by the index \(i\), evaluation of the relative basis gives an invertible matrix of size \(e_j\) for each \(i\), since a relative power basis gives a Vandermonde matrix and any other basis differs by an invertible transformation.
No nonzero denominator vanishes at an independent tuple.
The full evaluation intertwines multiplication on all coordinates of the finite system, including the auxiliary variables.
On the target it only mixes \(e_j\) identical graphs for each \(i\), by the already established independence of extensions.
Both spaces and their intersection preserve dimension under this simultaneous invertible change.
Each of the \(s e_j\) pairs thus contributes \(2\epsilon_j\) by (4) and (5).
Integration and block selection leave a distance at most \(2s\epsilon_j\) before (7), so the final error tends to zero with fixed \(s\) even if \(e_j\) and \(b_j\) grow.
The upper left graph block is an affiliated unit, and multiplying the lower left block on the right by its inverse recovers \(F\) over the rational rank closure.

For (9), Fourier coefficients in the extra variables lie in \(J\) for every bounded entry commuting with \(A\), giving the stated relative commutant by Fourier approximation in \(L^2\).
Each entry of \(V-P_0\) has rank at most \(\epsilon\) by coordinate compression.
Intersecting their right kernels costs at most \((2s)^2\epsilon\) in the scalar trace.
Centrality of the entries of \(P_0\) and self-adjointness give both sides of (9).
The same \(q\) commutes with all central mixing matrices on repetitions.
It need not be central itself, and the assertion requires a given approximating projection commuting with \(A\).

### Input coverage and attribution

Restoring the initial selector and omitting the later decision reproduced the candidate hashes in R418, [R650](Yin_R_A0650_v1.md#finding), R656 and [R627](Yin_R_A0627_v1.md#finding) for C476, C699, C705 and C676 respectively.
I checked [R359](Yin_R_A0359_v1.md#rank-filtrations) for C417 and [R172 v2](Yin_R_A0172_v2.md#whole-finding) for C158 v2 against the actual operations.
Only the graph distance and recovery from the left blocks in C699 enter here, and both hold without a subgroup gap.
For the rational uses of C158 and C417, the relative inverse equations \(y=x^*w,\ x^*(xy-v)=0\) preserve rational group-ring coefficients throughout finite iteration, and the three-term relative inverse identity bounds the rank error by three times the original error independently of coefficients.
Each finite expression works in its finitely generated support subgroup, and the rank estimates pass to the ambient group.
The product argument used in C559 agrees with the passage in the blob inspected by [R503](Yin_R_A0503_v1.md#finding) and [R504](Yin_R_A0504_v1.md#finding).
For \(\mathbb Z^r\) its finite quotient permutations separate each finite word test, so the same normalized tests give \(D(G_0)\).
C676 then concerns projections over the actual rational regular closure and supplies no height estimate on its rank limits.

I checked the following primary passages for their stated uses and accepted the established inputs without a new full audit of their proofs.
I found no unresolved source dependency.

* [Jaikin-Zapirain, pp. 476–479](../../literature/pdf/JZ19.pdf#page=13), §§3.1–3.4 and Propositions 3.2 and 3.4, agree with the [regular closure conventions](../literature/JZ19/Yin_U001.md#regular-closure-definitions) for finite matrices with positive definite involution, support modules and finite iteration.
* In the Anantharaman and Popa draft, [Proposition 2.4.5](../../literature/pdf/AP18.pdf#page=43), [Propositions 7.2.3–4](../../literature/pdf/AP18.pdf#page=109), [Lemma 7.2.7 and Theorem 7.2.8](../../literature/pdf/AP18.pdf#page=111) give projection comparison, graph supports, trace subadditivity and affiliated operations.
  [Example 7.2.9](../../literature/pdf/AP18.pdf#page=112) describes measurable scalar multiplication in the standard probability-space representation.
  [Theorem 9.1.2 and Remark 9.1.3](../../literature/pdf/AP18.pdf#page=146) identify trace-preserving expectation with orthogonal projection on bounded inputs.
* In Hungerford, [V.3.8 and the remarks after V.3.10](../../literature/pdf/Hun74.pdf#page=286) justify extension to corresponding splitting fields followed by restriction and separability in characteristic zero.
  [Proposition V.6.15(i)](../../literature/pdf/Hun74.pdf#page=313) and [VI.1.3–8](../../literature/pdf/Hun74.pdf#page=338) apply to the primitive elements, independent substitutions and transcendence bases.
* For attribution, [Ber, Kudaybergenov and Sukochev, arXiv:1906.00243v1, pp. 4–5](../../literature/pdf/BKS20--arxiv-v1.pdf#page=4) identify the affiliated algebra for a finite trace and state rank completeness just before Proposition 2.4.
  The metric there uses the trace of either support, as here.
  I did not inspect their reference [13] for that assertion.
  C714 proves completeness directly by the graph argument checked above.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0714_v1.md#decision-initial) | Fixed input at the stated blob and its declared mathematical inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0714_v1.md#statement) | Both assertions with all hypotheses, field embeddings, added finite lists, group and matrix quantifiers, (1)–(3) and degenerate cases. |
| [Finding](#finding) | [Transport](../../claims/Yin_C_A0714_v1.md#graph-transport-in-rank-distance) | Graphs, completeness, finite matrix ranks, independence, centrality and the strict threshold in the field argument. |
| [Finding](#finding) | [Torus](../../claims/Yin_C_A0714_v1.md#the-fixed-matrix-on-a-torus) | Measurable extension choices, graph limits, countable support, scalar transformation and central affiliation. |
| [Finding](#finding) | [Reductions](../../claims/Yin_C_A0714_v1.md#two-reductions-of-finite-equations) | All projections in (6) and (7), rational specialization, signs and error bounds. |
| [Finding](#finding) | [Approximation](../../claims/Yin_C_A0714_v1.md#rational-approximation-on-the-fixed-group) | Product basis, simultaneous evaluation, (8), fixed matrix size and recovery over the rational rank closure. |
| [Finding](#finding) | [Common projection](../../claims/Yin_C_A0714_v1.md#a-common-reducing-projection) | Both equalities in (9), scalar trace loss, repetitions and the conditional height application. |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#operations-and-limits) | Matrix and subgroup operations, relative inverses and rank continuity also over rational coefficients. |
| [Finding](#finding) | [C699](../../claims/Yin_C_A0699_v1.md#the-formula-with-three-copies) | Distance and recovery for affiliated graphs. |
| [Finding](#finding) | [C705 equations](../../claims/Yin_C_A0705_v1.md#transport-of-a-graph) | Transport of coordinate images and extension of coefficient embeddings. |
| [Finding](#finding) | [C705 parameters](../../claims/Yin_C_A0705_v1.md#independent-circle-variables-for-the-scalar-coefficients) | Restriction of scalars and evaluation on independent torus tuples. |
| [Finding](#finding) | [C476](../../claims/Yin_C_A0476_v1.md#statement) | Part 2 for finite rectangular systems on the original group under the determinant bound. |
| [Finding](#finding) | [C158 v2](../../claims/Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems) | Relative inverse equations and representation of rational regular projections on arbitrary groups. |
| [Finding](#finding) | [C128](../../claims/Yin_C_A0128_v1.md#interpolation-on-the-coordinate-ring) | Polynomial rank sublevels and generic maxima with fixed bounded operator coefficients. |
| [Finding](#finding) | [C559](../../claims/Yin_C_A0559_v1.md#polynomial-tests-for-the-two-assertions) | Preservation of the determinant bound under the free abelian factor. |
| [Finding](#finding) | [C676](../../claims/Yin_C_A0676_v1.md#statement) | Scope of the height criterion on the fixed product group. |
