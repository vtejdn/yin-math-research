---
author: Yin
---

# Independent review of equal conditional weights on algebraic roots

## Finding

At 2026-12-16T00:53 UTC I independently reviewed for Yin the [initial C721 v1](../../claims/Yin_C_A0721_v1.md#decision-initial) of 2026-12-16T00:49 UTC, Git blob `64cb5e4502766267774d16c6fea623a9202192cb`.
I worked in a separate agent context and took no part in development or repair.
I received the fixed proposal and scope without drafts, development discussions, defenses or prior verdicts.
I formed my initial findings from the Claim, the three relevant contracts, the necessary mathematical inputs and the two cited primary statements before consulting earlier independent findings on those inputs.
I then checked the applicable coverage and additional source passages below.

**The argument proves (1) and the finite tuple assertion under the stated hypotheses.**
It uses \(D(G)\) on the original discrete group, with zero singular values omitted and the unnormalized sum trace on matrices.
The level is fixed, torsion is allowed and the normal element can be unbounded.
Membership in the rank closure over \(k=\overline{\mathbb Q}\) matters for the arithmetic test.
This result supplies neither the exact denominator lattice for arbitrary complex matrices under bounded torsion nor a proof that hyperlinearity implies \(D(G)\).
It also leaves the direct product and modular characterization questions open at the level of this argument.
I made no Task completion assessment.

### Base and joint measure

I checked the component, trace, lift and dimension arguments of [C718 with R669](Yin_R_A0669_v1.md#finding) for (1), (2), (5) and (6) there.
On the chosen component the phased orbit basis over \(k\) spans \(B\), and its complex span gives the complex invariant polynomials.
For a nonzero Laurent polynomial the zero set is null by induction on the dimension, using one nonzero coefficient polynomial and then the finite root bound in the last variable.
In dimension zero this just says a nonzero constant does not vanish.
Hence the support projection of its lift is exactly \(e\), so relative inversion realizes the fractions.
The inclusion of the two regular closures for \(k\subset\mathbb C\) persists under rank limits.
Since \(q\le e\) commutes with the base, (2) of C718 gives marginal \(\tau(q)m\) on invariant functions, with total mass \(\tau(q)\) even when \(w<1\).

Commutation in the affiliated algebra suffices here.
The base is closed under adjoints, so its compression also commutes with \(f^*\) and hence with the bounded functions \((q+f^*f)^{-1}\) and \(f(q+f^*f)^{-1}\) on \(q\).
Their scalar values recover the normal coordinate by division almost everywhere.
The countably many orbit sums and these two operators generate a commutative von Neumann algebra with a separable cyclic representation for the normalized trace on \(q\), since applying polynomials in the generators and adjoints to the cyclic vector gives a dense span.
This works even for uncountable \(G\).
The base is represented on \(X/I\) by C718, and the equation places the joint measure on the roots away from a null set of denominators and discriminant zeros.
Simple roots admit local continuous labels as used in [C714 with R665](Yin_R_A0665_v1.md#the-fixed-torus-and-the-two-reductions).
Indeed along converging monic coefficients the roots stay bounded, and any limiting list factors the limiting polynomial, so disjoint small disks at its simple roots each retain one root.
Sorting by real and imaginary parts gives Borel labels on the quotient.

### Compression, volume and coefficients

Taking an orthonormal scalar orbit basis separately in each coordinate gives the diagonal \(K_t\) in the trace calculation.
The \(L^1\) convergence in C718 (6) against the fixed bounded trace of \(L\) gives \(\operatorname{Re}\operatorname{Tr} L_t=o(n_t)\).
Triangularization gives (4) even for a nonnormal compression.
For \(j>ct\), the bound \((etM/j)^j\) and a geometric tail give the stated \(e^{-5Mt}\) estimate once \(c\) is sufficiently large.
For powers up to \(\lfloor ct\rfloor\), all partial frequency sums have size \(O(t)\) in every transformed box coordinate.
Thus each intermediate product starting in \(V'_t\) stays invariant and in \(V_t\), so compression introduces no error through this degree.
Each tail costs at most \(\sqrt{|U_t|}e^{-5Mt}\) in supremum norm on the unit ball of \(V'_t\), by evaluation for the compressed series and by the pointwise matrix norm for the other.
Multiplication by the inverse exponential costs at most \(e^{Mt}\) and returns the main term \(u\), proving (5).

The lattice argument in [C711 with R662](Yin_R_A0662_v1.md#weighted-polynomials-and-the-determinant-estimate) uses the real and imaginary parts of one embedding per pair.
Here \(i\in K\) excludes real places, and the evaluation matrix on a power basis gives a full lattice of real dimension \([K:\mathbb Q]n_t\).
In the active block the real log Jacobian is twice (4), up to \(O_I(n_t)\) for the orbit norms.
The small radii on the complement cost \(6Mt(n_t-n'_t)=o(tn_t)\) in log volume.
All the polynomial radii together cost \(O_{K,c_0}(n_t\log(2n_t))=o(tn_t)\).
Since the log covolume is \(O_{K,O}(n_t)\), the proposed dilation of the active block by \(\exp(o(t))\) achieves strict volume excess, also for the singleton torus.

The resulting lattice difference is nonzero at the given embedding by injectivity.
The lifted orbit sums are linearly independent and the fixed factor \(D\) clears the finitely many powers of the cyclotomic generator into the order.
The inactive coefficient sums are at most \(2D B_*c_0\) by C718 (5).
On the active complement the factor \(e^{2Mt}\sqrt{|U_t|}\) is absorbed by \(e^{-3Mt}\), and (5) applies to the remaining coordinates.
The ordinary coefficient sum costs at most a fixed multiple of \(\sqrt{n_t}\) times the column norm before lifting.
Thus \(e^{Mt+o(t)}\) suffices and \(C=M+1\) works independently of the field and the order, though the threshold may depend on both.

### The restricted row and the order of limits

By [C417 with R359](Yin_R_A0359_v1.md#rank-limits-and-extrema), the range projection of the power column is its product with its relative inverse.
The three-term rank estimate for relative inversion uses only the inherited involution and the rank product bound, so it applies to the conjugation-stable field \(k\).
Left supports of matrix approximants therefore give \(P_V\) within any prescribed rank error.
The first entry of the column on \(q\) is the identity of that corner.
Consequently its range is the line of \(\ell_y^{\mathsf T}\) on each fiber there and zero on the complement.

By [C516 with R459](Yin_R_A0459_v1.md#the-two-spectral-comparisons), retaining the output coordinates of a finite graph for \(P_V\) realizes its affiliated image.
The field can contain both the equation coefficients and the cyclotomic data before \(t\) varies.
The tuple from the equations has finite relaxed height, bounded by its original height using the constant approximating sequence.
Thus [C712 (3) with R663](Yin_R_A0663_v1.md#invariant-approximation) applies with \(l=r\), \(d=1\) and one output row.
The rational equation image has finite height by [C676 with R627](Yin_R_A0627_v1.md#finding), and the fixed evaluation change in [C710 with R661](Yin_R_A0661_v1.md#the-restricted-determinant) costs a bounded amount at this size even with a kernel.
No conjugation of orthogonal projections through arbitrary embeddings is needed.
At each inactive embedding the row is a contraction before restriction, giving a nonpositive logarithm and hence (7) for the given embedding.

At the exact projection the row uses the transpose, so its value on the unit column is \(\ell_y v/\|\ell_y\|\).
The coefficients of \(v\) lie in \(B\) although the test \(h\) can be complex.
Its nonzero polynomial of degree less than \(r\) is coprime to \(R\) in \(F[Y]\), so clearing a Bézout identity excludes any zero of that value outside a base null set for each fixed test.
The left eigenvector in (6) gives \(\ell_y\exp(-tL)=e^{-tz}\ell_y\) and \(|z|\le\|L\|\).
This proves (8) without integrating any power of an unbounded root separately.
The single positive value contributes once under the matrix sum trace.

The two rows differ by rank less than \(\epsilon\) by the product bound.
Intersecting the high spectral space for one row with the kernel of their difference loses at most \(\epsilon\) in dimension.
This intersection meets the other low spectral space trivially by strict inequality of norms, also for threshold zero.
Reversing the roles bounds each count difference by \(\epsilon\).
The positive support term in the cutoff calculation thus costs at most \(2Mt\epsilon\) and the integrated counts cost at most \((C+2M)t\epsilon\).
The cutoff dominates the omitted-zero logarithm at \(P_V\) and preserves the upper estimate at \(P_W\) because \(\operatorname{Re}z\ge-M\).
After division by \(t\) both \(C_V/t\) and the relative error vanish for fixed \(\epsilon\).
The coefficient \(4M+C\) is independent of \(V,K,O\), so \(\epsilon\downarrow0\) is legitimate.
The four phases of \(h\) force the centered complex trace to vanish.
The matrix of root evaluations is invertible almost everywhere and diagonalizes multiplication, giving precisely the factor \(1/r\) in (9).

### Recovering all weights

Taking \(h=1\) in the matrix construction bounds each \(D_b y_j^b\) uniformly off a null set.
Fourier density followed by averaging over \(I\) therefore extends (9) to bounded measurable base tests for both measures.
Restrict the joint measure to each ordered root graph and project to the base.
On sets with all \(|D_b|\) and root separations bounded away from zero and all root moduli bounded above, the matrix with entries \(D_b y_j^b\) has bounded measurable inverse by the Vandermonde determinant.
Multiplying the measure identities by that inverse gives \(\tau(q)m/r\) for each graph on the quotient.
These sets exhaust full measure, with no separation condition needed for \(r=1\).
The resulting equality of Borel measures extends to the specified completion.

For the finite extension the commuting spectral resolutions put every field expression in the same commutative affiliated algebra.
The inverse of a nonzero field element is its relative inverse on \(q\), so the primitive element is normal and belongs to \(qE_k(G)q\).
Each generator is polynomial in it over \(F\), and conversely the primitive element is polynomial in the generators since their finite-dimensional domain over \(F\) is a field.
These relations specialize simultaneously off a null set, so distinct primitive roots give distinct tuples.
Pushing (1) forward gives equal weights for all the embeddings without a global analytic labeling.

### Source coverage and limits

I checked the earlier independent relationships and versioned bindings at the uses above.
I reproduced the reviewed candidate hashes of C718, C712, C714, C711, C516 and C676 with LF endings, restoring initial decision selections and omitting later decisions where present.
For C711 this also restored the former C399 link outside the weight argument.
For C417 and C710 I compared the actual passages with the cited findings.
I reused only the applicable unchanged mathematics.

I checked the following primary statements and accept them at the indicated scope without a full review of the external proofs.

* [Vaughan, The Geometry of Numbers, Theorem 3.8, p. 4](../../literature/pdf/VauND.pdf#page=4) gives two distinct points with lattice difference in a measurable set of volume strictly exceeding the covolume.
* [Hungerford, Algebra, remark (ii) after V.3.10, p. 261](../../literature/pdf/Hun74.pdf#page=287) gives separability in characteristic zero.
  [Proposition V.6.15(i), pp. 287–288](../../literature/pdf/Hun74.pdf#page=313) applies to both the finite number fields and the finite extension over \(F\).
* In the Anantharaman and Popa author draft, [Example 1.3.8, p. 9](../../literature/pdf/AP18.pdf#page=15) gives the Fourier model with Haar probability and [Proposition 2.4.5, p. 37](../../literature/pdf/AP18.pdf#page=43) gives the dimension comparison for intersections.
  [Corollary 3.2.2, p. 53](../../literature/pdf/AP18.pdf#page=59) applies in the separable cyclic representation above.
  [Theorem 7.2.8 and Example 7.2.9, pp. 105–106](../../literature/pdf/AP18.pdf#page=111) cover the affiliated operations and the measurable function model.

I also used the source inspections of [Hungerford III.3.9 and III.3.11](../literature/Hun74/Yin_U006.md#hun74-principal-ideals) for the Bézout identity over the field \(F\) and [JZ19, §§3–4](../literature/JZ19/Yin_U001.md#regular-closure-definitions) for relative inverses and matrix regularity.
I found no unresolved mathematical dependency or substantive attribution gap at these uses.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0721_v1.md#decision-initial) | Fixed proposal and inputs at the stated Git blob. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0721_v1.md#statement) | All assumptions, quantifiers, (1), completion of the measure and unbounded elements. |
| [Finding](#finding) | [Matrix weight](../../claims/Yin_C_A0721_v1.md#a-matrix-weight-on-invariant-polynomials) | Entire proof of (2)–(5), all embeddings, constants and exceptional directions. |
| [Finding](#finding) | [Root test](../../claims/Yin_C_A0721_v1.md#testing-a-root) | Entire proof of (6)–(9), rank approximation, spectral counts, zero convention and both limits. |
| [Finding](#finding) | [Measures](../../claims/Yin_C_A0721_v1.md#recovering-the-measures-and-finite-tuples) | All graph measures, exhaustion, primitive element and specialized evaluations. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_A0721_v1.md#scope) | Coefficient and field restrictions and comparison with C711. |
| [Finding](#finding) | [C718](../../claims/Yin_C_A0718_v1.md#statement-at-one-level) | Fixed level, torsion, (1), trace (2) with commutation and weights. |
| [Finding](#finding) | [C718 lifts](../../claims/Yin_C_A0718_v1.md#uniform-denominators-and-coefficient-conjugation) | Orbit basis and (5) at all embeddings. |
| [Finding](#finding) | [C718 dimensions](../../claims/Yin_C_A0718_v1.md#size-of-the-invariant-spaces) | Projection diagonal, (6), margins and singleton case. |
| [Finding](#finding) | [C718 trace](../../claims/Yin_C_A0718_v1.md#testing-traces-by-one-variable) | Base marginal under the single-group bound. |
| [Finding](#finding) | [C712](../../claims/Yin_C_A0712_v1.md#the-determinant-inequality-on-the-closure) | Equation (3) on one copy of a finite equation tuple. |
| [Finding](#finding) | [C712 tuples](../../claims/Yin_C_A0712_v1.md#a-number-field-and-its-subspaces) | Order, embeddings and finite height of the coordinate image. |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#operations-and-limits) | Matrix supports, relative inversion and rank approximation over the conjugation-stable field. |
| [Finding](#finding) | [C711](../../claims/Yin_C_A0711_v1.md#lattice-choice) | Full real lattice at conjugate pairs and scalar comparison. |
| [Finding](#finding) | [C714](../../claims/Yin_C_A0714_v1.md#the-fixed-matrix-on-a-torus) | Local continuous and measurable choices for simple roots only. |
| [Finding](#finding) | [C516](../../claims/Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Finite equations for a regular projection. |
| [Finding](#finding) | [C676](../../claims/Yin_C_A0676_v1.md#statement) | Part 2 for the rational coordinate image. |
| [Finding](#finding) | [C710](../../claims/Yin_C_A0710_v1.md#a-lower-bound-independent-of-the-coefficient-frequencies) | Restriction of scalars and bounded change of metric for (3). |
| [Finding](#finding) | [Vaughan](../../literature/pdf/VauND.pdf#page=4) | Theorem 3.8 on lattice differences. |
| [Finding](#finding) | [Hungerford](../../literature/pdf/Hun74.pdf#page=313) | Proposition V.6.15(i) beginning here and continuing on PDF p. 314. |
| [Finding](#finding) | [Separability](../../literature/pdf/Hun74.pdf#page=287) | Remark (ii) after V.3.10. |
| [Finding](#finding) | [Bézout coefficients](../literature/Hun74/Yin_U006.md#hun74-principal-ideals) | III.3.9 and III.3.11 for polynomials over a field. |
| [Finding](#finding) | [Regularity](../literature/JZ19/Yin_U001.md#regular-closure-definitions) | Positive definite involution, matrices and actual relative inverses. |
| [Finding](#finding) | [Fourier model](../../literature/pdf/AP18.pdf#page=15) | Example 1.3.8 and Haar normalization. |
| [Finding](#finding) | [Projection comparison](../../literature/pdf/AP18.pdf#page=43) | Proposition 2.4.5 for the rank estimate. |
| [Finding](#finding) | [Abelian model](../../literature/pdf/AP18.pdf#page=59) | Corollary 3.2.2 in the separable trace representation. |
| [Finding](#finding) | [Affiliated operations](../../literature/pdf/AP18.pdf#page=111) | Theorem 7.2.8 and Example 7.2.9. |
| [Finding](#finding) | [A0005 v1](../../tasks/Yin_T_A0005_v1.md#contract) | Comparison with bounded torsion and the complex rank lattice only. |
| [Finding](#finding) | [A0007 v4](../../tasks/Yin_T_A0007_v4.md#contract) | Determinant convention and conditional scope only. |
| [Finding](#finding) | [A0008 v2](../../tasks/Yin_T_A0008_v2.md#contract) | Single-group hypothesis and limits for both branches only. |
