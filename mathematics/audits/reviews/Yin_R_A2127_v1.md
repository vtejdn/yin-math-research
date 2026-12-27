---
author: Yin
---

# Singular values of a product and the double coset graph

## Finding

At 2026-12-27T23:07 UTC I independently reviewed for Yin the entire statement and argument of [C2158 v1 submitted at 23:05 UTC](../../claims/Yin_C_A2158_v1.md#decision-initial).
I was an isolated agent outside proof development, with no development dialogue, author defense or prior finding on this proposal.
I formed my mathematical judgment from the fixed text, the Task contracts and the cited mathematics before checking the selected dependency decisions and their review coverage.
The proof establishes (1) and (2), the moment and power equivalences, both directions of the forest criterion and the conditional recovery of the kernel projection.

### Strict counts and the limit

By the least discarded rank characterization in C1867, cutting \(XW\) and \((I-W)Y\) at \(t\) leaves total norm at most \(2t\) in the two summands of \(T\).
Rectangular padding adds only zero singular values.
For \(Q=\mathbf1_{(u,\infty)}(|Y^*|)\), the polar inverse on \(Q\) gives \(uXQ=T(uC)\) with \(uC\) contractive.
Deleting \(S(I-Q)\) then costs at most \(r-h\) in (3).
The Grams \(X^*X,I-Q\) are free over the given base by bounded spectral approximation in the second algebra.
In C1613 the two measurements have maximum norm at most one, the input trace has mass \(r\), and the complement of the low count is the strict high count.
Thus subtracting \(r-h\) gives precisely (4), with \(2r(1+2(1+1))=10r\) as an upper bound for the linear coefficient.
In a finite-dimensional base each selfadjoint element has at most \(d\) spectral values, so the estimate drops the interval error and gives the exponent \(2d+2\) before the extra factor \(u\) in (3).

Both sides of (5) equal \(h\) minus the trace on \([1-u^2,1]\) of \(QWQ\), since the polar isometry of \(QW\) identifies this interval with the corresponding part of \(WQW\).
Its lower endpoint is positive and included, even at an atom.
In \((I-W)Y=(I-W)QY+(I-W)(I-Q)Y\) the last term has norm at most \(u\), so the count for the sum at \(2u\) is at most that for \((I-W)Q\) at \(u\).
Monotonicity then permits the common threshold \(2u\) in the cost.
At fixed \(k\) the limiting cost exceeds rank by at most \(3r/(k+1)\), and the opposite inequality follows from the first cut.
For a finite-dimensional base the projections form a norm compact set.
By lower semicontinuity a cluster point of minimizers as the threshold decreases to zero has cost at every fixed positive threshold at most the limit of the minima.
Normality gives the same bound at zero, proving attainment and (2).
Under freeness a zero product thus gives zero limiting cost, and an empty middle space has zero cost identically.

### Moments

Write \(g(t)=R-f(t)\).
The comparisons \(g(t)\le b_T(2t)\) and \(b_T((t/2)^D)\le g(t)+5rt\) yield the two changes of variable in the claim.
For large \(v\) the weight \(v^{a-1}\,dv\) changes by bounded factors uniformly at bounded \(d\), and on bounded intervals the bound \(r\) suffices even for \(0<a<1\).
The layer integral on \([v/2,v]\) dominates \((1-2^{-a})v^a b_T(e^{-v})\), controlling the endpoint term for the actual moment tail and allowing atoms.
A uniform bound \(g(t)=O(t^\alpha)\) gives exponent \(\min(\alpha,1)/\sup D\) for the positive spectral mass at bounded \(r,d\), and the first comparison gives the converse.
For example, with scalar base, \(X=\operatorname{diag}(1/4,3/4)\) and \(Y=I/2\), the unique minimizing cut changes from \(I\) at \(1/3\) to \(0\) at \(2/3\).

### Forest and converse

Equality of the two endpoints forces the same double coset and then \(x'x^{-1}\in L_i\) for two sites of that type.
Conversely this condition preserves both endpoints, so Fourier restriction on the diagonal type blocks is exactly the expectation that preserves an edge.
An alternating centered word would have to return to its initial edge midpoint without an interior reversal to contribute to this expectation.
A farthest vertex on that walk in a tree forces a reversal.
For bounded entries the approximation in C2156 applies because subtracting the expectation preserves finite group sums and multiplication on either side by each fixed bounded factor is continuous in trace square norm.
The two costs use only subgroup traces by right coset decomposition and conjugation by \(V\).

For the cycle test, unitary row and column changes reduce twice the product to the cyclic difference matrix of rank \(m-1\).
Each row of \(X\) and each column of \(Y\) uses two disjointly assigned middle coordinates with squared weights \(1/2\).
Retention of a same-type cross term would give \(y_jy_{j'}^{-1}\in K\) for a shared row or \(x_ix_{i'}^{-1}\in H\) for a shared column, contradicting simplicity.
Hence both expected Grams are \(E/2\), including the zero padding.
The sum of squared \(L^2(\mathrm t)\)-norms after cutting is \(\mathrm t(WE/2)+\mathrm t((I-W)E/2)=m\), with no commutation required.
For each resulting contraction \(Z\), taking the trace on its middle side gives \(\|Z\|_2^2\le F_Z(t)+rt^2\), so the total count is at least \(m-2rt^2\).
The zero cut gives the matching upper bound \(m\), so the limiting cost fails to equal rank already on group rings.

### Rationality and scope

Equality throughout the rank chain forces the stated image and kernel equalities by inclusion and faithfulness.
The intersection of the two kernels has codimension at most \(\operatorname{rk}T\) and lies in \(\ker T\), so the restriction of \(A\) to \(Q_0\) has kernel \(\ker T\) there and rank \(\operatorname{rk}A\).
Its closed image is therefore \(P_0\).
The kernel of \((I-W)VY\) is unchanged by multiplying on the left by \(V^*\).
The other given kernel projection supplies \(P_0\) through the relative inverse of \(XW\) in C1985.
For \(Z=AQ_0\), \(ZZ^*+I-P_0\) is injective and its affiliated inverse gives \(Z^*(ZZ^*+I-P_0)^{-1}Z\) equal to the right support of \(Z\) by polar decomposition.
Subtracting this support from \(Q_0\) gives the claimed projection even without closed range.
The Gram elimination uses only positive injective leading blocks and scalar division closure, so it also works for arbitrary discrete groups.
For trivial intersections the cut is complex blockwise and commutes with \(V\), giving the asserted transfers on group rings by the termwise factorization and subgroup inclusions.

I checked the cited uses against [R1573](Yin_R_A1573_v1.md#finding), [R1830](Yin_R_A1830_v1.md#finding), [R2125](Yin_R_A2125_v1.md#finding) and [R1952](Yin_R_A1952_v1.md#finding) at their recorded scopes.
I found no missing source for the substantive inputs.
The site and block forest in C2103 serves only as a comparison.
These results do not resolve the general questions of [integrality](../../tasks/Yin_T_A0001_v1.md#contract), [finite-rank criteria](../../tasks/Yin_T_A0003_v3.md#contract) and [determinant bounds](../../tasks/Yin_T_A0006_v2.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2158 v1 statement](../../claims/Yin_C_A2158_v1.md#statement) | All hypotheses and conclusions, including uniform tails, rank for every multiplicity and both subgroup transfers. |
| [Finding](#finding) | [C2158 v1 argument](../../claims/Yin_C_A2158_v1.md#argument) | Whole proof from the spectral cuts through the cyclic test and the affiliated inverse formula. |
| [Finding](#finding) | [C1613](../../claims/Yin_C_A1613_v1.md#decision-reviewed-free-thresholds) | Two free measurements in (1) and the finite spectrum estimate in (2), with summed input trace. |
| [Finding](#finding) | [C1867](../../claims/Yin_C_A1867_v1.md#decision-reviewed-circle-powers) | Least discarded rank for strict thresholds, contractions, norm perturbations and rectangular padding. |
| [Finding](#finding) | [C2156](../../claims/Yin_C_A2156_v1.md#decision-reviewed-coset-comparison) | Passage from centered finite sums to bounded entries one factor at a time in the rank comparison. |
| [Finding](#finding) | [C1985](../../claims/Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Rational Gram inversion and relative inverse recovery of image projections. |
| [Finding](#finding) | [C2103](../../claims/Yin_C_A2103_v1.md#statement) | Comparison only with the earlier incidence graph of sites and blocks. |
