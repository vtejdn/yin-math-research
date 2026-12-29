---
author: Yin
---

# Extreme ranks and traces in the relative interiors of all finite projections

## Finding

At 2026-12-29T19:12 UTC I independently reviewed for Yin the entire [statement](../../claims/Yin_C_A2420_v1.md#statement) and [argument](../../claims/Yin_C_A2420_v1.md#argument) of C2420 v1.
I checked the working file with Git blob ID `c0411e0732d8707b97bdd6da28b9b7b6093c9347` over base commit `d9f0e95c5d833d4f7278f07c0805b2ee774785bd`.
I worked in an isolated agent context outside proof development, with the fixed Claim, the Task contract for scope and the necessary mathematical inputs.
I received no earlier verdict on this Claim, development discussion or author defense.
I formed my findings before consulting the independent reviews of the earlier Claims.

**The proof establishes both criteria, the density statements and the full tracial prescription.**
The coefficient countability restriction concerns the simultaneous relative interior condition.
The extremality of the constructed ranks over every complex subfield and the prescription on a subset with infinite complement require no such restriction.
This finding covers the comparison of observations for these free algebras within A0009 v6 and leaves the general reconstruction and completion criteria open.

### Finite observations and obstructions

In a tracial GNS representation the commuting right action makes the cyclic vector separating for the generated von Neumann algebra.
The resulting trace is faithful and normal there.
For a matrix with \(q\) columns, polar decomposition equates its range trace with \(q\) minus its kernel trace, using sums along the diagonal.
These dimensions give normalized Sylvester ranks, with the triangular inequality obtained by projecting the image onto the lower output coordinates.
In a direct sum of tracial representations with positive summable weights of sum one, the restricted trace is faithful and normal and the support projections agree with the blockwise ones by spectral calculus.
Thus finite and countable combinations preserve the actual rank coordinates, also after restriction to fewer letters.
Word moments determine the trace by norm density, so the coordinate map preserves and reflects extremality.

For each finite list \(L\), work in the real affine hull of \(C_L\).
The simplex perturbation in the proof gives the same relative interior as for the closure.
At a relative boundary point one can separate the open relative interior from the point and pass to the closure, obtaining a proper supporting hyperplane.
Conversely an affine test vanishing at a relative interior minimum is constant on the hull.
This includes singleton ranges and needs no compactness of the joint observation space.

A finite alphabet gives a finitely generated algebra even with the chosen inverses.
The two simple modules meet both presentation hypotheses of C990.
Over \(\mathbb F_2\) one may use zero on an unrestricted letter or, when all are units, the irreducible quadratic action alongside the trivial module.
Each weight is one at its own rank and zero at the other, and the residual rank formula forces an extreme rank of positive weight to equal that module rank.
For the two characters the stacked kernels are reducing because each unitary acts there by a circle scalar.
Their projections are central, so intermediate mass would decompose the trace by central compression.
The two compressions give different traces, as witnessed by the corresponding kernel masses.

For distinct scalar shifts of a single element, interpolation recovers each summand of a sum of eigenvectors on every left module.
C982 therefore bounds every finite sum of nullities by one, allowing only finitely many above each positive threshold.
For an uncountable complex subfield the open disk of radius two contains uncountably many of its elements, since positive integer dilates cover the field.
Every such scalar is realized by a sum of two circle scalars in a character.
The argument for \(a+b\) requires neither normality nor closure of the coefficient field under conjugation.
In the algebraic case the scalar shifts of one letter already suffice.
The finite witnesses in C2417 make \(x(A)\) for a nonzero element \(A\) and \(q-x(B)\) for a noninvertible square \(B\) of size \(q\) positive somewhere.
Hence (1) forces both kinds of detection, whereas C2417 also gives detection at an extreme rank for finitely many letters over a countable field.

### Prescribing a law and preserving extremality

The free products in C839 apply to the tracial von Neumann algebra of the prescribed restriction and finitely many circle algebras over the scalars.
The reduced moments are compatible on deleting letters, and the universal norm bounds each finite law.
Every fixed finite support lies eventually in \(I_m\), even for an uncountable alphabet.
Iteration on \(I_m\) gives (2) with \(0<b_m<1\) and \(1-b_m\le\sum_{j\ge m}t_j\).
This gives exact agreement on \(I_1\) and the required positive share of \(\sigma\) on every finite alphabet, with the global law \(\rho_{m-1}\) as the other term.
It also gives convergence of ranks on all complex matrices there by affinity, independently of any continuity under moment convergence.

Use the image of the complex group algebra on \(I_m\) as the unital star algebra in C977.
Coefficient kernel elements have rank zero, and products, sums and entrywise matrix differences in the ideal they generate still have rank zero.
Thus passing to the image loses no comparison for extensions of that coefficient rank.
One new free Haar unitary suffices for C988, whose distinct binary exponents keep the nonzero squarefree minor terms separate.
For \(d:=lq\) the stack attains the smaller of \(d\) and \(l\operatorname{rk}_{\rho_m}(X)+h\).
It lies over \(I_{m+1}\), so its rank changes by at most \(d(1-b_{m+1})\) in the limit.
For any subfield containing the scalar coefficients of \(X\), all entries of the stack belong to the group algebra over that subfield.
Each of the two affine gaps is nonnegative for every competing rank there.
In a fixed proper decomposition each component gap is bounded by the average gap divided by its weight.
Thresholds strictly above the limiting nullity therefore bound both component nullities from above, and thresholds strictly below bound them from below.
The size bounds include the endpoints zero and \(q\), and matrices with no columns have rank zero.
This argument needs no extension of a competing subfield rank to complex coefficients.

Freeness at stage \(m\) gives (3) there for each fixed polynomial once its letters lie in \(I_m\).
The moving expression on \(I_{m+1}\) has uniformly bounded norm, so its trace error tends to zero by (2).
For the conjugation operators on \(L^2\), replacing a vector \(\xi\) in the correlation by \(\eta\) costs at most \((\|\xi\|_2+\|\eta\|_2)\|\xi-\eta\|_2\), uniformly in \(m\).
Thus every invariant vector attains equality in Cauchy–Schwarz against the vector of the identity and is scalar.
This covers central elements and the representing vector of any tracial component \(\varphi\) of weight \(c>0\).
Indeed \(|\varphi(P)|^2\le c^{-1}\rho(P^*P)\) gives the representing vector, and traciality makes it invariant under every conjugation by \(u_m\).
Normalization forces \(\varphi=\rho\).
The same tail estimate against fixed words shows \(u_m\) tends weakly to zero in \(L^2\) despite norm one.
This excludes a matrix factor, so the finite factor is of type \(\mathrm{II}_1\).

### Simultaneous strict tests and faithfulness

For countable \(k\) each finite alphabet gives a subspace of a countable product of real lines, hence a second countable space with a countable dense list.
There are only countably many pairs of finite type counts.
Every finite support fits into an available pair with a nonempty target for each type present.
Unused letters can act by one, so a globally nonnegative finite test stays nonnegative on every substitution.
A positive instance transfers by renaming and extension to a nonempty open set meeting a dense list.
The specified assignment on that support has positive probability, independently of the size of \(I\).
Averaging on common finite supports gives compatible laws and the countable positive mixture passes every strict test.

On a finite alphabet the identity assignment gives positive shares of the dense list of traces.
Moment density detects all positive elements seen by any trace because states have norm one.
For any represented polynomial on a unit vector, the prescribed letter steps and reversed inverse steps are restrictions of the same unitary for each letter.
Domain and image have equal dimension in the finite trajectory span, so one can complete their orthonormal bases to extend each prescription.
The resulting finite-dimensional representations norm the polynomials, hence the full algebra by uniform approximation.
Their normalized traces detect every nonzero positive element.
After mixing with an arbitrary target, the construction fixes its perturbed law on any requested finite alphabet and retains positive shares on all the others.
C2417 gives the corresponding algebraic conclusion.
This proves density in the indicated topologies.
For traces the retractions give isometric inclusions of the finite full algebras, and the GNS representation is isometric on their dense union by local faithfulness.
Its faithful normal trace therefore pulls back to a faithful state on the entire full algebra.

### Inputs and attribution

I checked the cited interfaces against the earlier arguments and compared their independent findings in [R793](Yin_R_A0793_v1.md#finding), [R935](Yin_R_A0935_v1.md#finding), [R940](Yin_R_A0940_v1.md#finding), [R946](Yin_R_A0946_v1.md#finding), [R948](Yin_R_A0948_v1.md#finding) and [R2387](Yin_R_A2387_v1.md#finding).
I checked Conway's [Theorem IV.3.7](../../literature/pdf/Con90.pdf#page=125) for the open convex set in the real affine hull and [Theorem I.3.4](../../literature/pdf/Con90.pdf#page=28) for bounded Hilbert space functionals.
The [isometry theorem](../../literature/pdf/Con90.pdf#page=262) and [GNS construction](../../literature/pdf/Con90.pdf#page=265) apply to the full unital algebras here.
I accept these textbook statements at the indicated scope without a fresh audit of their proofs.

The reviewed file supplies a complete local argument but omits attribution for separation by finite-dimensional representations.
I checked [Choi, Theorem 7, pp. 45–47](https://msp.org/pjm/1980/87-1/pjm-v87-n1-p04-s.pdf#page=6) for the full algebra on two free generators and [Fritz, Netzer and Thom, Lemma 2.7 and its proof, p. 10](https://arxiv.org/pdf/1207.0975v2#page=10) for the finite alphabet construction on integral group polynomials.
These are attribution and comparison only.
The trajectory argument above verifies arbitrary complex coefficients directly and uses no numerical dimension bound from either source.
The remaining citation correction does not affect the mathematical verdict.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2420 statement](../../claims/Yin_C_A2420_v1.md#statement) | Both cardinality criteria, density, detection, faithfulness, factoriality, extremality over every subfield and prescription with infinite complement. |
| [Finding](#finding) | [C2420 argument](../../claims/Yin_C_A2420_v1.md#argument) | Whole argument including both obstructions, compatibility, moving tests, correlation limits, substitution averages and passage to the full algebra. |
| [Finding](#finding) | [A0009 v6 contract](../../tasks/Yin_T_A0009_v6.md#contract) | Scope of the algebraic and tracial observation comparison only. |
| [Finding](#finding) | [C839](../../claims/Yin_C_A0839_v1.md#decision-reviewed-reduced-graph-law) | Scalar free products of finitely many faithful normal tracial algebras and compatibility of reduced moments. |
| [Finding](#finding) | [C977](../../claims/Yin_C_A0977_v1.md#decision-reviewed-internal-free-ranks) | Greatest rank with the represented complex coefficient algebra fixed and a single free Haar unitary. |
| [Finding](#finding) | [C982](../../claims/Yin_C_A0982_v1.md#decision-reviewed-arbitrary-base) | Additivity on products and dimension of the injective sum of eigenspaces. |
| [Finding](#finding) | [C988](../../claims/Yin_C_A0988_v1.md#decision-reviewed-free-extremes) | Positive powers, exact stack rank and rational nullity comparisons. |
| [Finding](#finding) | [C990](../../claims/Yin_C_A0990_v1.md#decision-reviewed-finite-weights) | Finite presentations, finite affine weights and extremality obstruction. |
| [Finding](#finding) | [C2417](../../claims/Yin_C_A2417_v1.md#decision-reviewed-free-detection) | Free algebra conventions, finite witnesses, simultaneous detection, moving tests and preservation of local convex components. |
| [Finding](#finding) | [Con90](../literature/Con90/readme.md#yin) | Separation, Hilbert space duality, GNS representations and isometry of injective star homomorphisms at the passages identified above. |
