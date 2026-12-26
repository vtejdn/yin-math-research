---
author: Yin
---

# Independent review of the lifted response at one site

## Finding

At 2026-12-26T15:29 UTC a separate Codex agent for Yin independently checked the full statement and argument of [Yin_C_F0626_v1](../../claims/Yin_C_F0626_v1.md#statement) as fixed in the [candidate decision](../../claims/Yin_C_F0626_v1.md#decision-lifting-candidate) of 2026-12-26T15:15 UTC.
The reviewer took no part in development and received the fixed candidate, its specified mathematical inputs, the relevant Task scope and the review instructions.
The reviewer examined the candidate and then its dependency interfaces without proposer discussion, defenses or prior review findings.

**The proof establishes the single-orientation prescription**, including the larger space \(\mathcal T\), the stated precision, the extra tests with their prescribed choices and the two examples.
I found no mathematical gap requiring repair at this scope.
The pencil, drive matrix, field maps and dimensions are fixed.
The almost sure event allows all the indicated sparse sources, solutions and common homogeneous linear conditions, with the exceptional sites allowed to depend on them.
An assertion for the two orientations with the same coefficients, or a conclusion on weak Brown convergence at singular sizes, would require further arguments.

### Accessible directions and the forcing

The substitution for the triangular system remains invertible on adding any fixed number of copies of \(Q^*\).
The constant diagonal factors have the same simple types as before.
Thus the middle selector in the amplified algebra still vanishes on the added blocks.
Products with the selector on both sides realize \(\iota C\pi\) for every middle \(C\).
Taking powers of the selector preserves it and gives representations with as many noise factors per word as needed.
Left and right multiplication by algebra elements preserves this property.

The matrix units \(I_a\otimes E_{rs}\) give the tensor factorization in (3).
The upper component of \(\iota\) vanishes, and \(\pi U^{-1}\) on a middle right side is \(M(U)^{-1}\).
This gives the two asserted middle components after taking the first auxiliary coordinate.
Conjugating a generator by \(U\) and transposing gives \(U^{-\mathsf T}(A_j^{\mathsf T}\otimes E_{sr})\).
Consequently the indicated transpose inclusion uses the same selector with the reversed product order and has middle block \(I\).
The zero outer components on opposite sides give the marked pairing.
For a full-column-rank middle drive, \(w_c^{\mathsf T}B_{\rm mid}\) spans all slot rows, which explains the independent lifted columns.

For (4), on the invariant space in (3) the row map \(\lambda A_0\otimes I\) equals \((\lambda\otimes I)U\) whenever \(\lambda\) kills all the noise images there.
Multiplication on the right by a noise generator kills this row map on the space, and multiplication by a drift generator acts by a matrix unit on its output.
It therefore kills the image of every \(D'e\), which together span the space.
In particular \(N\) in (17) kills all target images, including the drift.
A nonzero target has a nonzero noise image since otherwise the substitution would kill its amplification.

For the trace on \(a\) copies, the amplified output row space is the input row space times the copied \(U^{-1}\), by the equal dimensions and the inclusions.
Removing the common noise kernel restricts the input rows to the span obtained by right multiplication by the noise generators.
The removed output is the drift image of this kernel, so the two new row spaces again correspond by the substitution.
They remain invariant on the input side under all generators.
Thus the trace times \(D'\iota C\pi D''\) survives all removals, and its product with \(U^{-1}\) tests the final output.
These are fixed rows even when the inserted columns have unbounded coefficients.

Put \(t=(\log n)^3\).
Failure of (5) after normalizing the restriction to one leaves more than \(n/3\) small observations even after omitting the bounded supports and \(S\).
Restriction adds only omitted columns to the copied equations there.
The finite maps of the minimal pair satisfy the two-type inequality, and projection off the finite common kernel retains the coordinates of the final quotient.
The vector test with free omitted columns therefore bounds the quotient by \(C e^{-t}\) off an arbitrarily small fixed fraction.
For the recurrence return to all of \(O\).
The bounded supports miss the reserved rows in the first range and fit beside the \(l\) largest sites in the second.
The stacked noise maps are bounded below on this quotient, so the tail mass satisfies the recurrence with factor at most \(1+C(1+c_\sigma^{-1})/l\).
Its product is \(e^{O((\log n)^2)}\) since \(1+c_\sigma^{-1}=O(\log n)\).
This gives (6) from the tail bound \(C n e^{-2t}\).

The quotient output is a sparse part plus a vector in the omitted ranges and has norm at most a polynomial times \(\|Y\|\).
Projection off these ranges retains at least \(\sqrt{3}/2\) of the sparse part's norm by the available-site bound.
Restricting the resulting bound on the sparse part to the complement of \(S\) leaves the actual sources, whose left inverse costs at most \(n^{C_1}\).
Testing the surviving output rows gives (7) for each source separately.
Matrix units for \(C\) give independent column and row factors spanning \(\mathcal V\) and \(\mathcal R\), respectively.
The fixed basis changes are bounded on regular compacts, so (7) contradicts the normalized restriction.
The zero restriction case of (5) is automatic.
Equation (4) then lets one maximizing noise row supply (8), as \(e^{-2t}\) absorbs the fixed basis constants.

### Independent rows and weighted interpolation

For a fixed choice of the lists in (15), the Boolean estimate applies with no quadratics, \(r\) linear forms, degree \(L\) and no preliminary deletions.
Taking more groups than the deletion bound leaves a coordinate direction.
For the bad event of probability \(p_0\), repeated squaring by Cauchy–Schwarz on the independent groups gives probability at least \(p_0^{2^m}\) for all corners, also after averaging over the shared complement.
At a maximizing corner the surviving direction bounds \(|DP(Z_i)\Delta Z_i|\) by a constant times \(|P(Z_i)|\).

One must take a union over the possible corners and groups before freezing a particular base.
For each fixed orientation the base has the original row law independently of the random grouping.
Hence its derivative is fixed while the group samples a positive fraction of the detecting sites with probability \(1-o(1)\).
One color retains linearly many such sites and the unused copies are independent with a fixed translation.
The disk radius divided by the coefficient floor is \(O(e^{-\kappa n}/b_n)\) in the derivative test.
For an exact zero with nonzero gradient, take the radius down to zero at fixed size using the smallest retained positive modulus.
A nonzero partial derivative of smaller degree covers the zero-gradient case for a nonconstant polynomial.
These arguments give (9) uniformly without an upper bound on the lists.

The determinant of the monomial evaluations is a nonzero polynomial since the distinct monomials are independent.
Conditioning successively on the other copies and retaining a nonzero coefficient polynomial proves nonvanishing with probability \(1-o(1)\).
Applying (9) to each successive derivative and taking a finite union gives (10), including mixed derivatives in different rows.
An identically zero specialization causes no violation of the derivative inequality.

Differentiating exactly the selected rows of \(V\) and multiplying by \(V^{-1}\) leaves identity rows elsewhere.
Expansion in those rows gives the mixed principal minor in the proof of (11).
The derivatives act on the evaluation rows only.
If the maximal cycle geometric mean diverged, dividing by it and applying the path-based diagonal similarity would put all entries in the closed unit disk with a unit cycle.
In a convergent subsequence every mixed principal minor would vanish.
A shortest nonzero cycle in the limit has no chord or shorter loop, so choosing the indicated derivative in each of its rows gives a nonzero principal determinant.
This rules out cancellation as a way to evade the cycle bound.

Appending one edge to a path of length at most \(M-1\) either gives an allowed path or permits erasing a cycle, whose cost is bounded in these fixed dimensions.
This proves \(|D^\nu_{ac}|^2w_c\le Cw_a\).
Taylor expansion now costs \(O(e^{-3\kappa n})\) in the weighted norm for a displacement with coefficients at most \(e^{-4\kappa n}\).
Every path contributes at most \(M-1\) squared inverse determinants.
Thus (12) clears the weight denominators and uses the complex square of \(\Delta\ell_c\), retaining degree at most \(2L\) in the evaluation variable with no conjugate of that variable.

### Simultaneity and the final rank comparison

For the uniform table test, fixing the \(h_0\) bad indices loses at most \(2^n\).
For a fixed word the witness depends only on its designated tables.
Every unused table passes at the smaller exponent with conditional probability \(1-o(1)\), uniformly over that witness.
There are \(O(R_0 n)\) independent unused tables, so the joint cost is \(e^{-o(n)}\) for fixed \(R_0\).
The tests are finite real polynomial formulas with quantifiers, and one can select witnesses on their semialgebraic fibers.
One can also exhaust the regular levels by compact semialgebraic sets.

For that witness, the ratio \(P_0/Q_0\) on a designated table is at most \(e^{-\kappa n/2}\).
On the other tables the squared derivative estimate contributes at most \(C e^{-\kappa n/2}P_0\) to \(Q_0\).
One sufficiently small positive \(\mu\) works on all those tables since each \(P_0>0\).
Each differing letter therefore gives two suppressing factors in the normalized evaluation matrix.
The greedy packing retains log size at least \(\tfrac34 h_0\log R_0-h_0\log 2-(A_*+2)n\), exceeding \(2n\) for large fixed \(R_0\).
The Hamming separation forces full rank, whereas degree \(O(n)\) in \(O(|J_1|)+O(1)\) real parameters costs less than \(e^n\) monomials for small enough \(\lambda_*\).
These constants do not use the subsequent positive count fraction \(\alpha\).

In (13), extending the adjoint map by zero and taking its adjoint gives a map into \(\ker C_0\) whose composition with \(X_i\) is the inclusion of \(\mathcal T\).
On failure, projection onto the constraint row span gives the multipliers even with redundant rows.
Normalization on one target basis vector costs a bounded factor.
Changing just that component of \(X_i\) enforces (14) and removes \(b\) coordinates for \(d-1+s\) parameters.
The common matrix \(C_0\) has fixed size.

After excluding the changed sites and bounded supports, the large-site sets of (8) still have a fixed positive density.
The real and imaginary component thresholds give polynomially many patterns in fixed real dimension.
For a weak lower threshold a small common expansion of the row makes equalities strict while keeping all strict tests unchanged.
Sampling a fixed small fraction thus retains the required counts simultaneously.
Trimming loses fewer than \(D\alpha n\) sites in at most \(D\) dimension drops.
Any row killing the final span must kill \(\mathscr U\), so a coordinate projection injective on the span supplies both counts in (15).
No estimate on its inverse enters the perturbation of (16).

Strict expansion excludes shrunk subspaces, giving free injectivity of the middle block.
Only the free logarithm criterion of Yin_C_F0385_v15 is used here, so its fixed-law assumptions on the finite matrices do not enter the array estimate.
In the finite tracial algebra injectivity of \(Q(s)\) gives that of \(Q(s)^*\), so triangularity gives injectivity for the whole stack.
The weak singular laws at fixed levels and a finite cover using the drift's Lipschitz bound give nullity \(o(n)\) uniformly.
Deleting columns outside \(I\) costs at most \(D(|T|+|J_1|)\) in codimension.
The subsequent surjection onto the \(N\)-outputs cannot increase this deficit, proving the rank bound in (17).

The target columns vanish in (17) at every witness and may be omitted from the pivot formulas.
The pivot coordinates are affine in the remaining input and correction coordinates with a common denominator of degree \(O(n)\) in a fixed number of parameters.
This includes the empty pivot when \(r=D\).
After solving (14), the old-variable degree stays bounded independently of \(L\).
The excess over \(r|I|\) in the variable count is at most
\[
 D(g+1)|T|+D|J_1|+\delta_1 n-(b-d+1-s)|S_1|+O(1).
\]
The three positive fractions can be made small enough for (18).
The effect of the changes on (16) uses only the listed target images with coefficients bounded by \(n^C e^{-\epsilon n}\) for a fixed \(C\).

For fixed site sets the old entries leave the rectangle independent with its original law.
The proof imposes the rank and spread requirements on witnesses and takes a union over discrete choices, avoiding any conditional law given success of the original tests.
A conditional witness probability of at least \(e^{-An}\) gives the stated expected count on the \(M\)-copy table.
The uniform test with \(A_*=A+2\) costs at most \(M^{|I|}e^{-(A+2)n}\) in that expectation.
Fixing the common minor, target coordinates and retained rows costs \(e^{O(n)}\) independently of \(L\).
Discarding repetitions and packing on those rows costs at most \(2^n M^{3\delta n}\).

Each evaluation row uses its own lists in every polynomial column.
The common denominator clearing therefore preserves the ratios, and the Hamming distance gives the claimed strict diagonal dominance.
The old complex variables cost at most their count times \(\log L\) plus \(O(n)\) in log rank.
Only the cross lists and their fixed-length direction data require conjugates.
Their log cost can be made less than \(n\) by choosing \(\lambda_0\) after \(L\), and the fixed number of remaining variables costs \(O_L(\log n)\).
Thus the leading difference between (19) and (20) is at least \((3\tau/4-3\delta D)n\log L\), which pays for all fixed exponential losses.
The argument uses no rate for the common almost sure tests and summability suffices under arbitrary coupling across sizes.

With \(\epsilon n=128t\) and \(\kappa n=8t\) in these estimates, the half-exponent test has radius ratio \(O(e^{-2t})\).
The polynomial perturbation cost still fits within the allowed displacement, and both comparisons have decay \(e^{-c n t}\) against fixed exponential counts.
This verifies the explicit precision.

### Additional conditions and limitations

For (21) the induced graph bound permits a positive fraction of mutually nonadjacent bad sites.
Their total list size is at most \(k_1|S_1|\), so both the changed sites and these lists can be excluded from \(J_1\) by first choosing \(\tau\) small.
The neighbor values are unchanged and the substitutions now cost another \(s_1\) parameters per changed site, leaving a saving of at least one.
The coefficient rule is prescribed, with the fixed field dependence allowed in the statement.
The old entries and any extra data being frozen must be jointly independent of the fresh rectangle.
The edgewise candidate construction has this property for the selected edges.
The exponential number of prescribed assignments is paid for before choosing \(L\).

For the averaged version one draws independently of the represented sample, including the candidate data.
At a fixed failure witness the expected bad count is at least \(\eta^2 n\), so the probability of at least half that count is at least \(\eta^2/2\) by the bound \(n\) on the count.
A valid bad choice contributes its original mass, with no renormalization on valid choices.
Integrating the single-assignment estimate on the common input tests gives the asserted summability.
Independence only of separate marginals would not justify conditioning on their joint values.

For the transverse border one can use independent extra arrays per channel and per side, with the initial column interval omitted and its own rows filled by independent Gaussian entries.
Before masking, the full Gaussian columns are independent of the original kernels and give the required transverse projections almost surely.
Their restrictions to \(O\) belong to the enlarged omitted ranges, with conjugation for the transpose.
An almost surely sublinear nullity permits a dominating deterministic sublinear interval by taking stages on tail suprema.
In the derivative formula the changed row applied to the response gives precisely the entries of \(\sum_\ell w_{i\ell} C_\diamond X_\ell\).
This accounts for \(h\,\operatorname{rows}(C_\diamond)\) rows on the axes.
The transposed assertion separately reverses the weights.

In the first example \(s_1+s_2\) has no kernel atom, the two middle noise matrices leave only the coordinate lines to check for strictness, and the varying drift trace obstructs constant equivalence after normalizing the first noise.
The substitution has determinant \(4(3-2z)\).
The projection onto \(x\) followed by the drift generates \(x,y,u\) on columns and \(x,y,r\) on rows.
Triangularity excludes the remaining coordinate on each side.
In the second example normalizing any proposed equivalence at one regular level gives two changes fixing the three noise units.
These must be reciprocal scalar matrices, so they cannot remove the varying drift.
The noise images span for a line with nonzero first coordinate and the drift supplies the missing direction for the second axis.
The last unmodified equation indeed forces \(u=y\).

For unrestricted adaptive weights, take a row nonzero on the target being tested.
By (5) any nonzero coefficient vector yields a nonzero row evaluation on at least \(n/2\) sites, so removing one site still leaves a spanning set of rows.
At most \(b\) of them can reproduce the removed row, which then cannot be prescribed freely if the extra form must vanish.
For the smaller target (2) this obstruction uses a row nonzero there, and a zero target is vacuous.
The example supplies no such obstruction for the actual candidate differences.
The entropy calculation covers the prescribed families and the averaged conclusion only.

### Source scope

I checked the cited mathematical interfaces at the fixed locators below.
The [recorded real quantifier elimination theorem](../literature/Cos00/readme.md#ordered-real-field) covers numerical parameters, and the [complex concentration input](../literature/BCH24/Yin_U001.md#bch24-u001) is used through the good-row estimate with arbitrary translations.
The polynomial sign count and separated-product rank comparison have direct arguments in the listed inputs.
I found no missing source premise for this proof.
This check uses the established inputs at their indicated scopes and does not repeat the underlying literature proofs or assess novelty.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0626_v1.md#statement) | Full hypotheses, quantifiers, target, precision and scope of the extensions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0626_v1.md#argument) | Whole proof through the final limitations, including (3) and (4) and the transpose lift. |
| [Finding](#finding) | [Linear test](../../claims/Yin_C_F0626_v1.md#linear) | The actual sparse forcing and quotient estimates (5)–(8). |
| [Finding](#finding) | [Independent copies](../../claims/Yin_C_F0626_v1.md#fresh) | Exact zeros and directional derivatives in (9)–(10). |
| [Finding](#finding) | [Weights](../../claims/Yin_C_F0626_v1.md#weights) | Mixed principal minors, cycle bounds, polynomial weights and (11)–(12). |
| [Finding](#finding) | [Adaptive lists](../../claims/Yin_C_F0626_v1.md#adaptive) | Conditional selection, separated products and order of choices. |
| [Finding](#finding) | [Failure](../../claims/Yin_C_F0626_v1.md#failure) | Exact right inverses and perturbation along target vectors in (13)–(14). |
| [Finding](#finding) | [Rectangle](../../claims/Yin_C_F0626_v1.md#rectangle) | Selection, trimming and the complementary equations (15)–(17). |
| [Finding](#finding) | [Variables](../../claims/Yin_C_F0626_v1.md#variables) | Uniform rank, elimination, degrees and (18). |
| [Finding](#finding) | [Interpolation](../../claims/Yin_C_F0626_v1.md#rank) | Probability, degree budgets and the contradiction in (19)–(20). |
| [Finding](#finding) | [Precision](../../claims/Yin_C_F0626_v1.md#precision) | Both exponent replacements. |
| [Finding](#finding) | [Extra rows](../../claims/Yin_C_F0626_v1.md#changes) | Prescribed and averaged tests (21), borders and derivative rows. |
| [Finding](#finding) | [Examples](../../claims/Yin_C_F0626_v1.md#example) | Both tuples and their respective achievable and excluded channels. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_F0626_v1.md#limits) | Adaptive obstruction for a nonzero target and the limits of separate orientations. |
| [Finding](#finding) | [Task](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Scope of singular rational evaluations only. |
| [Finding](#finding) | [Array model](../../claims/Yin_C_F0592_v1.md#statement) | Within-size independence and the two qualitative truncation conditions. |
| [Finding](#finding) | [Middle system](../../claims/Yin_C_F0623_v1.md#statement) | Pencil, regular levels and the nonconstant strict block. |
| [Finding](#finding) | [Selector](../../claims/Yin_C_F0623_v1.md#active) | Amplification, many noise factors, copied rows and pairing. |
| [Finding](#finding) | [Minimal pair](../../claims/Yin_C_F0622_v1.md#argument) | Equal spaces and the finite construction for a trace row. |
| [Finding](#finding) | [Quotients](../../claims/Yin_C_F0622_v1.md#reconstruct) | Successive common kernels and the coordinates retained after projection. |
| [Finding](#finding) | [Two-type estimate](../../claims/Yin_C_F0494_v1.md#statement) | Vector estimate (2) at a fixed positive observed fraction. |
| [Finding](#finding) | [Free omitted columns](../../claims/Yin_C_F0495_v1.md#omissions) | Permitted additional variables in the vector estimate. |
| [Finding](#finding) | [Visibility](../../claims/Yin_C_F0623_v1.md#spread) | Recurrence (15), vector estimate (18) and the extra independent colors. |
| [Finding](#finding) | [Ordinary sites](../../claims/Yin_C_F0502_v1.md#ordinary) | Two ranges, reserved rows and the deterministic schedule. |
| [Finding](#finding) | [Ordinary recurrence](../../claims/Yin_C_F0502_v1.md#spread) | Bounded source exceptions and tail iteration. |
| [Finding](#finding) | [Available sites](../../claims/Yin_C_F0523_v1.md#proof) | Sparse projection and ordinary polynomial norm. |
| [Finding](#finding) | [Candidates](../../claims/Yin_C_F0441_v1.md#statement) | Nonzero packet weights and independence between unordered pairs. |
| [Finding](#finding) | [Concentration](../../claims/Yin_C_F0398_v1.md#proof) | Good-row estimate (6) with arbitrary coefficients and translations. |
| [Finding](#finding) | [Boolean derivative](../../claims/Yin_C_F0570_v1.md#statement) | No quadratic forms, no prior deletions and fixed degree. |
| [Finding](#finding) | [Row sampling](../../claims/Yin_C_F0623_v1.md#row) | Conditional grouping at a fixed orientation. |
| [Finding](#finding) | [Product comparison](../../claims/Yin_C_F0491_v1.md#rank) | Separation, evaluation rank and monomial bound. |
| [Finding](#finding) | [Quantifier elimination](../../claims/Yin_C_F0583_v1.md#convention) | Finite real formulas and sample-based selections. |
| [Finding](#finding) | [Linear patterns](../../claims/Yin_C_F0398_v1.md#spread) | Thresholds in a fixed real dimension. |
| [Finding](#finding) | [Signs](../../claims/Yin_C_F0409_v2.md#signs) | Polynomial bound on strict sign patterns. |
| [Finding](#finding) | [Singular laws](../../claims/Yin_C_F0397_v1.md#weak) | Fixed-level convergence under the array conditions. |
| [Finding](#finding) | [Free logarithm](../../claims/Yin_C_F0385_v15.md#statement) | The free implication from absence of a shrunk subspace. |
| [Finding](#finding) | [Transverse border](../../claims/Yin_C_F0621_v1.md#border) | The two ranges of the affine border in the ordinary equations. |
| [Finding](#finding) | [Derivative formula](../../claims/Yin_C_F0570_v1.md#response) | The single-orientation row in (5). |
| [Finding](#finding) | [Earlier prescription](../../claims/Yin_C_F0571_v1.md#surjection) | Comparison only with the full or signed prescriptions. |
| [Finding](#finding) | [Polynomial site test](../../claims/Yin_C_F0539_v1.md#statement) | Comparison only with the isometric frame test. |
| [Finding](#finding) | [Extra conditions](../../claims/Yin_C_F0624_v1.md#derivative) | Comparison only with the two orientations in (3). |
