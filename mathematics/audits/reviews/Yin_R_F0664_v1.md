---
author: Yin
---

# Independent review of the two changes of kernel equations

<a id="finding"></a>
## Finding on the Moore–Penrose limit

At 2026-12-26T20:13 UTC an isolated Codex reviewer for Yin checked the full statement and argument of [Yin_C_F0660_v1](../../claims/Yin_C_F0660_v1.md#decision-shears-candidate), including both alternative tests and the restriction by size events.
The reviewer had no part in the development and received the fixed candidate, its specified mathematical inputs, the Axis B scope and the applicable rules.
No development discussion, author defense or prior review finding entered the inspection.

**The proof establishes (W)**, the mean and centered conclusions and their indicated restrictions for arbitrary fixed multiplicities under the stated hypotheses.
I found no unresolved step or required repair at this scope.
In the signed option the letters used include every active letter of (2), even one occurring only in an auxiliary block.
The concentration option carries the full phase and diagonal requirements of its cited version.
This is a sufficient condition for the specified regularization in Axis B.
It leaves the general denominator classification open.

I checked the applications of the fixed project inputs below, including the changes to their proofs needed here.
Their underlying results are used at their established scopes, without a new audit of all their antecedents.
I found no missing substantive external source in the new argument.
This finding gives neither a priority judgment nor a completion review of the Task.

### The two determinants and the middle inverse

Write \(r=r_\perp+Ut\) with \(r_\perp\perp\ker N_L\), and use \(V_b^*u\) and a vector of \(\ker V_b^*\) as coordinates for \(u\).
The first row on \((r_\perp,V_b^*u)\) is invertible because the columns of \(U_b\) complement \(\operatorname{ran} N_L\).
At the other end \(N_R\) maps \(\ker V_b^*\) bijectively onto \(\operatorname{ran}N_R\), since \(V_b^*\) is invertible on \(\ker N_R\).
These choices work simultaneously for finitely many retained configurations at each size by the independent Gaussian lists.
One can now solve the first row before the middle equations and determine the remaining component of \(u\) afterwards.
The remaining equations on \((c,t)\) are the middle row and the last row multiplied by \(V^*\), with exactly the signs on the left of (1).
All factors in the determinant from these eliminations and coordinate choices are nonzero and independent of the level, including for unequal outer orders.

The two triangular multipliers have unit determinant.
In the original small border the bottom constraint puts the denominator input \(y\) in \((\ker Q)^\perp\).
For a free output variable \(x\) and homogeneous complementary equations,
\(Bx+Qy\in\ker Q^*\) then gives \(y=-Q^\dagger Bx\).
At \(x=0\) the extra unknown also vanishes by the full column rank of \(D_L\).
The complementary square is therefore invertible and the Schur complement is \(R-z\).
Arbitrary level-independent bases and the two minus signs affect only the constant factor.
For \(k=0\) these computations omit all kernel coordinates.

The inverse product has the opposite order of the shears, so its leading block is
\[
 [I,-Z_L]\begin{pmatrix}G_z&B'\\ C'&D'\end{pmatrix}
       \binom{I}{-Z_R}=G_z-Z_L C'-B'Z_R+Z_LD'Z_R .
\]
For a pure middle source the first elimination has zero right side, which identifies this block with the middle solution map of the new system.
Let \(E\) include all single-channel site projections of the common image space for \(Z_L,Z_R^*\) and their conjugates.
Compression off \(E\) kills \(Z_L\) on the left and \(Z_R\) on the right, with no bound needed on the four inverse blocks or the shears.
The dimension cost is at most twice the middle order times the dimension of that space.

### Comparing the two choices of coordinates

On the direct sum, the common substitution can be chosen by repeating substitutions to a common order and intersecting the nonempty determinant open sets.
In the reversed three-group order the map taking the middle diagonal block preserves sums, products and inverses of invertible block triangular matrices.
The normalized generators thus agree there, and every lifted idempotent and corrected inter-coordinate unit has equal middle blocks on the two systems.
The columns used to change bases are obtained by applying those maps to corresponding coordinate columns, which gives identical middle changes.
The outer pencils have constant strict types.
Consequently the multiplicity matrix selected at a nonconstant noise entry is a direct sum of two identical matrices, even for interlaced copies.
The final inverse normalization restricts to the same change on each.

For the signed construction the exchange in the transpose involution is internal to each system, with reversed order in its second orientation.
A common nonzero auxiliary entry in the inverse substitution gives identical middle corners.
The partner exchange and the fixed-point average in (S8) preserve this equality, so the plus changes by \(T_a\) and the corresponding output changes agree in the middle.
For each fixed number of required noise factors, restricting the word expressions to either summand preserves that requirement.
This justifies both the recovery maps on the new tuple and the singular index bounds on the original tuple with the very same middle bases.
The original multiplicities determine the cutoff.

Undoing the upper triangular output change on an initial source gives zero in the \(N_L\) row.
Projection there kills the border, leaving \(r\in\ker N_L\).
In the transpose equations the opposite projection kills the transposed border.
Thus the initial solutions have the raw forcing on the specified coordinates.
Enlarge \(E\) by the site images of \(\ker N_R^*,\ker N_L,\ker Q,\ker Q^*\), their conjugates and the required ordinary and reserved omissions.
On this complement the extra \(N_R\) source vanishes under \(V^*\) and the extra extracted term from \(r\) vanishes under compression.
Indeed channel matrices preserve the space of vectors with all components in \(E^\perp\) and likewise the space with components in \(E\).
The kernel filling in the completed inverse vanishes there too.
This gives equality with the original compressed inverse and imposes no such equality at the initial \(X\).

The completed matrix differs from the original triangular numerator by rank \(O(k)\).
The principal matrix on the constant factors has nullity \(o(n)\) by the diagonal rank estimates and triangularity.
If an input to the nonconstant inverse block lies in its kernel, its full inverse image is supported on those constant factors and lies in this principal kernel.
The correspondence is injective.
Hence compressing further by \(o(n)\) dimensions gives nullity \(o(n)\), and the larger initial \(X\) has nullity \(o(n)\) as well.
Free injectivity gives \(k=o(n)\) almost surely.
The unbordered rank test also follows directly by summing the three diagonal nullity bounds, with the permitted exceptional diagonals costing \(o(n)\) more rows.

### Marked directions

For \(A=H_*\), let \(C_1\) include the chosen input columns and \(D_1\) restrict to the chosen output rows.
The minor \(D_1 A C_1\) is triangular in blocks with invertible diagonal minors chosen identically on each type.
Its diagonal inverse uses the common output-to-input units.
Multiplication by \(A\) and restriction to the selected input corner gives identity plus a strictly block upper triangular element there.
The finite inverse series is in the normalized input corner, so \(K=C_1(D_1 A C_1)^{-1}D_1\) is an allowed map.
By (R) the columns of \(AC_1\) span \(\operatorname{ran}A\), giving \(AKA=A\).
In particular (R) forces both outer diagonal coefficients at the mark to vanish, since their ranks add to the diagonal lower bound.
It permits off-diagonal entries and tests their contribution to the full rank.

In the separated case the ideal generated by the selected nonconstant idempotents is idempotent and contained in every noise power.
Its products with the identity-drive target span that target by idempotence, so at least one selected idempotent acts nontrivially on each simple quotient.
A signed transpose of this type cannot be constant.
Thus the two-list prescription needs only the indicated nonconstant pairs, including each type with itself.
Transposition exchanges the two actions and gives the reverse generalized inverse.
The second prescription uses a pure common unit, available from the designated multiplicity normalization even when the designated entry differs from the mark.

In the signed case \(N_*=\operatorname{diag}(A,\sigma_* A^{\mathsf T})\) has twice the rank.
On each combined class the second diagonal group has factor \(\tau_a\) and its inverse minor has the same factor.
This is exactly the map furnished by (S4), so the corner inversion gives one simultaneous \(K\).
The two second-direction observations in (S16) have coefficients \(\tau_a,1\) after the reverse edge sign is included.
The minus components of the recovered rows each contribute \(\tau_a\), yielding the two insertion coefficients \(1,\tau_a\) in (S18).
This covers a symmetric or alternating fixed point, unequal multiplicities of partners and an empty partner.
Exchanging the representatives and the endpoints gives the reverse restriction, without requiring any symmetry of \(X\).

### Matching, probability estimates and alternatives

Write \(A_j\) for the changed coefficients and \(N\) for the tuple in the prescription.
For the common stack of all placements, \(S_i=\sum_\nu c_{i\nu}S_{h_\nu}\) gives
\[
 \sum_\nu N_* (c_{i\nu}K) N_* S_{h_\nu}=N_*S_i
\]
on either separate tuple or on the combined tuple.
In the latter case \(d=\sigma_j\bar d\) for the oriented change, so the common drive \(\bar d\) has exactly the required second coefficient \(\sigma_j A_j^{\mathsf T}\).
For \(g_1=n/(\log n)^6\) the spanning cost \(e^{g_1/100}\) and prescription cost \(e^{O((\log n)^3)}\) fit \(e^{g_1/30}\) for the fixed number of lists.
For any row \((1,\ell)\) impose \(\ell x=0\) on the first axes while solving with leading coordinate one.
The row takes value one on \((1,x)\), giving restriction norm at least \(e^{-g_1/20}\) on the homogenized kernel outside the allowed site fraction for this row.
The kernel itself uses the actual matching equations and excludes the extra row and the coefficients \(c_{i\nu}\).
The second sites can be selected disjointly by the simultaneous row estimates on the remaining pool.

For the tests by left multiples the same sum over \(\nu,j\) uses \(N_*\sum_jK_jN_j=N_*\).
For the concentration option the stable output selectors fix the masked forcing, and the mark acts nontrivially on the stable input ideal by its diagonal entry.
The solution stacks times the determinant have degree \(O(n)\) after clearing fixed factors.
Their independent Gaussian groups enter with the same site mask, counting a repeated variable just once.
These checks allow [reproduction on the larger primary pool](../../claims/Yin_C_F0659_v1.md#second) under the stated concentration hypotheses.
The separated versions using the whole stable ideal require separation on all noisy types, including noisy constant factors.
In the concentration version with signed diagonal exceptions, [condition (2b)](../../claims/Yin_C_F0657_v1.md#partial) must hold throughout.
The equations then need only the ordinary target rows but retain the input at every site.

At fixed \(k\) the raw slots and Gaussian prefixes are fixed, so the entire change is affine in the primary variables even when the kernels move.
The \(qn+1\) possible labels and a fixed number of site choices cost only a polynomial factor before the product of cubes is chosen.
With \(h\) primary sites and physical order \(a\), the increment has rank at most \(2ah\) by its row and column supports.
Thus the determinant and each cofactor have primary degree at most \(2ah\), multiplied by at most the fixed number of factors in a product.
Common clearing factors preserve the pointwise ratios and the comparisons at the test point.
The disk suprema and deficits can be taken on the cleared lists throughout.

The first equations annul the first variations of all individual evaluations.
The mixed subtraction therefore keeps the weighted sum with the polynomial partial derivatives at the base.
For the separated case the observation \(D_a A\) is fixed by right multiplication by \(C_a(D_a A C_a)^{-1}D_a A\), and the corresponding stable multipliers recover each required coordinate.
For signed observations (S9)–(S10) do this on the combined class.
The ordinary forces in the recovery step use only the sitewise inputs modulo the original omitted ranges and the two border lists.
The tested probes are absent from those ranges.
The filter bound is simultaneous over the weights and the discrete observation choices before selecting the successful tuples.
Indeed the loss from \(\exp(O(n\log n))\) choices is absorbed by the exponent of order \(g_1(\log n)^9\), and the fixed number of placements leaves the exceptional dimension \(o(n)\).
In the signed recovery each weight misses the group used by its leaf term, so the resulting polynomial is multilinear after polarization even when a group switches roles.
The finite choices of recovery spaces are independent of the positive threshold used to treat zero norms.
This gives the derivative bounds on the initial probe balls with either endpoint restricted, preserving the required variable identifications.

### Fixed ranks and size events

In the separated case \(\dim\ker X=o(n)<\min_a\dim\mathscr F_a\) eventually for the nonempty list.
This gives the nonvanishing needed for the power traces.
In the signed case use a common conjugation-invariant exclusion and real coordinates, discarding at most one more site dimension for even order.
The diagonal squares then have the required transpose relations.
The nonvanishing test applies on the final compression because filling their \(o(n)\) missing ranks in compatible coordinates gives a triangular inverse up to rank \(o(n)\).
Intersecting the kernels of the difference on the finitely many copies still leaves forms of rank comparable to \(n\), enough for the paired tests and the two-dimensional singleton tests.
In both regimes the fixed-rank perturbations act on the retained spaces, so their determinants on \(X\) equal those on the final compression.
The finite derivative lists bound the logarithm of the maximum by \(O(n/(\log n)^6)\) off vanishing area.
For an empty list the maximum is one.
The respective potential comparisons therefore give weak convergence with weight \(1/(mn)\) and the normalized free output trace.

On a size event the eliminated determinant and the compressed middle equality before the field basis changes involve rational functions, even if the shears themselves do not.
Almost-everywhere agreement suffices and persists after the common field changes on regular sheets.
The extra image space need only cost \(o(n)\) at the final compression.
Intersecting failure and goodness with the size event before the selections keeps every chosen corner and alternative in that event.
The product-law bounds are used on this intersection without conditioning.
The integrated bounds and the pathwise cutoff therefore apply on the selected sizes under arbitrary cross-size coupling.
The centered kernel is uniformly bounded in each finite disk norm and continuous in its pole in that norm.
Bounded convergence applies to all positive finite moments of the centered norm errors and to bounded continuous test errors, multiplying by the size indicator first in the restricted version.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Yin_C_F0660_v1 statement](../../claims/Yin_C_F0660_v1.md#statement) | All hypotheses, both regimes, full and subsequence conclusions, means and centered potentials. |
| [Finding](#finding) | [Yin_C_F0660_v1 argument](../../claims/Yin_C_F0660_v1.md#argument) | Whole argument from the rank-\(k\) elimination through the size restriction, including (3). |
| [Finding](#finding) | [Common flag](../../claims/Yin_C_F0660_v1.md#bases) | Both normalizations, rank tests and final compression. |
| [Finding](#finding) | [Marked directions](../../claims/Yin_C_F0660_v1.md#directions) | Full coefficient rank, first and second prescriptions, weighted derivatives and fixed-rank comparison. |
| [Finding](#finding) | [Variants](../../claims/Yin_C_F0660_v1.md#options) | Both action tests and the concentration alternative. |
| [Finding](#finding) | [Selected sizes](../../claims/Yin_C_F0660_v1.md#indicator) | Almost-everywhere identities, measurable event and indicator-weighted errors. |
| [Finding](#finding) | [Yin_T_F0012_v4 Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Regularized finite evaluation, free target and normalization only. |
| [Finding](#finding) | [F0628 statement](../../claims/Yin_C_F0628_v1.md#statement) | Original realization, flag, unrestricted determinant comparison and potential criterion. |
| [Finding](#finding) | [F0643 reduction](../../claims/Yin_C_F0643_v1.md#reduction) | Transversality with unequal orders and the zero-shear kernel representations. |
| [Finding](#finding) | [F0647 statement](../../claims/Yin_C_F0647_v1.md#statement) | Signed equivalences to test in the separated regime. |
| [Finding](#finding) | [F0655 statement](../../claims/Yin_C_F0655_v1.md#statement) | Common gauge, exact off-diagonal signs and exceptional diagonal sites. |
| [Finding](#finding) | [F0644 middleonly](../../claims/Yin_C_F0644_v1.md#middleonly) | Complementary determinant and signs of the smaller border. |
| [Finding](#finding) | [F0621 border](../../claims/Yin_C_F0621_v1.md#border) | Constrained inverse and the kernel filling term. |
| [Finding](#finding) | [F0628 units](../../claims/Yin_C_F0628_v1.md#units) | Common selectors, corrected lifts and multiplicity normalization. |
| [Finding](#finding) | [F0639 statement](../../claims/Yin_C_F0639_v1.md#statement) | Persistence under further common compressions and the fixed rank. |
| [Finding](#finding) | [F0653 signed](../../claims/Yin_C_F0653_v1.md#signed) | Tied input and output changes and pure signed maps. |
| [Finding](#finding) | [F0653 cutoffs](../../claims/Yin_C_F0653_v1.md#cutoffs) | Both singular index estimates on the original summand. |
| [Finding](#finding) | [F0655 unprojected](../../claims/Yin_C_F0655_v1.md#unprojected) | Raw slots without auxiliary projection pencils. |
| [Finding](#finding) | [F0628 middle](../../claims/Yin_C_F0628_v1.md#middle) | Completion after source and extraction restrictions. |
| [Finding](#finding) | [F0647 probes](../../claims/Yin_C_F0647_v1.md#probes) | Rank of the nonconstant inverse block. |
| [Finding](#finding) | [F0647 support](../../claims/Yin_C_F0647_v1.md#support) | Stable corner inversion at the rank of the full coefficient. |
| [Finding](#finding) | [F0647 prescription](../../claims/Yin_C_F0647_v1.md#prescription) | Two simultaneous responses and selection of nonconstant quotients. |
| [Finding](#finding) | [F0643 fewer](../../claims/Yin_C_F0643_v1.md#fewer) | Identity drives for an idempotent subideal. |
| [Finding](#finding) | [F0655 actions](../../claims/Yin_C_F0655_v1.md#actions) | Signed minor inversion and the combined action test. |
| [Finding](#finding) | [F0653 mixed](../../claims/Yin_C_F0653_v1.md#mixed) | Signs and recovery of the linked insertion. |
| [Finding](#finding) | [F0643 sites](../../claims/Yin_C_F0643_v1.md#sites) | Bounded-width stacks and their common coefficients over a disk. |
| [Finding](#finding) | [F0643 matching](../../claims/Yin_C_F0643_v1.md#matching) | First equations, cost and homogeneous row test. |
| [Finding](#finding) | [F0649 colors](../../claims/Yin_C_F0649_v1.md#colors) | Several primary lists and the contribution of the selected second sites. |
| [Finding](#finding) | [F0643 selection](../../claims/Yin_C_F0643_v1.md#selection) | Product of primary cubes at fixed labels. |
| [Finding](#finding) | [F0648 polynomials](../../claims/Yin_C_F0648_v1.md#polynomials) | Relative cofactor estimates and zero-norm cases. |
| [Finding](#finding) | [F0648 weights](../../claims/Yin_C_F0648_v1.md#weights) | Weight uniformity and recovery on the raw inputs. |
| [Finding](#finding) | [F0648 dual](../../claims/Yin_C_F0648_v1.md#dual) | Transposition and the other restricted endpoint. |
| [Finding](#finding) | [F0650 trace](../../claims/Yin_C_F0650_v1.md#trace) | Nonvanishing by nullity and boundedly many power traces. |
| [Finding](#finding) | [F0655 selection](../../claims/Yin_C_F0655_v1.md#selection) | Signed comparisons on the common pool with fixed slots. |
| [Finding](#finding) | [F0655 transfer](../../claims/Yin_C_F0655_v1.md#transfer) | Scalar combination on one list of Gaussian variables. |
| [Finding](#finding) | [F0655 interpolation](../../claims/Yin_C_F0655_v1.md#interpolation) | Recovery for variables in both roles. |
| [Finding](#finding) | [F0654 statement](../../claims/Yin_C_F0654_v1.md#statement) | Paired determinant criterion including nonvanishing on a further real compression. |
| [Finding](#finding) | [F0651 statement](../../claims/Yin_C_F0651_v1.md#statement) | Diagonal transpose constraints, parity and the constrained comparison. |
| [Finding](#finding) | [F0510 centering](../../claims/Yin_C_F0510_v1.md#centering) | Centered norm bounds and the passage to means. |
| [Finding](#finding) | [F0643 actions](../../claims/Yin_C_F0643_v1.md#actions) | Stable left multiples on separate orientations. |
| [Finding](#finding) | [F0659 stacks](../../claims/Yin_C_F0659_v1.md#stacks) | Full stable prescriptions and reproduction of the actual stacks. |
| [Finding](#finding) | [F0659 statement](../../claims/Yin_C_F0659_v1.md#statement) | Concentration, phase and diagonal requirements. |
| [Finding](#finding) | [F0657 partial](../../claims/Yin_C_F0657_v1.md#partial) | Relaxed color tests and the one-step condition with exceptional rows. |
| [Finding](#finding) | [F0659 second](../../claims/Yin_C_F0659_v1.md#second) | Size of the primary pool and widths of the lists for reproduction. |
| [Finding](#finding) | [F0644 recovery](../../claims/Yin_C_F0644_v1.md#recovery) | Use of the event before integration and the pathwise conclusion. |
