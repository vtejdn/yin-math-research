---
author: Yin
---

# One conditional direction for separated numerator types

## Finding

At 2026-12-26T21:45 UTC an isolated Codex reviewer for Yin checked the full [statement](../../claims/Yin_C_F0673_v1.md#statement) and [argument](../../claims/Yin_C_F0673_v1.md#argument) of the fixed candidate.
The reviewer took no part in development and received the candidate, its specified mathematical inputs, the Axis B scope and the applicable rules, without development dialogue, defenses or prior findings.

**The proof establishes the claimed sufficient condition, including both convergence modes.**
I found no gap requiring repair.
The separation test includes self-pairs and all eligible signings on the active letters of a pair.
The conclusion concerns the specified Moore–Penrose realization, with no assertion of eventual denominator invertibility or necessity of the entry assumptions.

### Simultaneous entry tests

Fix a compact regular region and a positive target fraction \(\eta\).
For each marked letter the deterministic population has size \((1/2+o(1))n^2\).
Since \(a_n\to\infty\), one may eventually retain mass \(a_*/n\) at each tested position for any fixed \(a_*\), sampling the labels conditionally on the entries to preserve any coupling over sizes.
Within a size the product law gives independent labels.
One choice suffices when several types use the same letter.

For a fixed monomial the assignments to the differentiated and undifferentiated pairings have bounded cardinality, including repeated probe variables.
Absorbing \(a_\nu\) and \(A\) into the rows gives bilinear observations \(Z_e=\omega_{il}U_{il}+\bar\omega_{il}U_{li}\) in \(O(n)\) real parameters.
Use any fixed \(0<\eta'<\min(\eta/4,1/4)\).
For threshold \(D>0\) the block polynomials \(\sum |Z_e|^2\) and \(e^{100}L_0D^2\) have degree at most four.
If \(|Z_e|>nD\) on at least an \(\eta'\) fraction, a weak block must miss all those positions once \(n^2>e^{200}L_0\).
Its probability is at most \((1-\eta')^{L_0}\), so the word count applies with the stated enlarged fixed \(L_0\).
Conditioning \(O(n)\) draws on distinct positions costs a bounded factor.
Choosing \(a_*\) after the block count gives the requisite draws with exponentially small lower-tail probability.
The implication from a large population to at least \(c n\) sampled exceedances of \(D\) holds simultaneously in the rows, columns and threshold, including \(D=0\) by finite population approximation.
Zero padding for this test prevents any sampled exceedance from using an omitted or reserved endpoint.

For a test with both sites in \(O_1\), the [site choice](../../claims/Yin_C_F0502_v1.md#ordinary) is fixed before exposing its entry.
Conditioning on the offset, label, other entries and independent border lists preserves (1).
A maximal nonzero minor of \(Q\) shows that at most \(2q\) values of the parameter give a nongeneric width.
At fixed width the rank of the change in the bordered matrix is at most \(2(m+3q)\).
Thus for pairing degree \(s\) the derivative test on \(\Delta^s,\Delta^s p_X\) has bounded degree, even for marks occurring in \(Q\).
Where the inverse exists, the quotient rule gives the derivative bound in the original shared probe norm outside an event of conditional probability \(O(q_n)\).
One norm bound controls every monomial by Cauchy estimates on coordinate polydisks of radius \(c_0/\sqrt n\).
Only the threshold \(D\) incurs the polynomial factor.
The expected number of sampled failures per level is \(O_{\eta'}(n q_n)\) for the fixed polynomial list, with no union loss over monomials.
Integration and division by \(c n\) give the asserted area estimate.
The normalized observation \(Z_e/\omega_{il}=U_{il}+p_{il}U_{li}\) changes by the factor \(p_{il}^{-1}\) on reversal.
Counting each exceptional upper pair twice and including the missing positions and diagonal costs at most \(2\eta'|\mathcal E_n|+o(n^2)\) ordered pairs, where \(\mathcal E_n\) is the tested population.
These facts give (3), including zero probe norm.

### The two site variables

The [transverse border](../../claims/Yin_C_F0621_v1.md#border) disappears in the actual columns.
After undoing the triangular changes the last source group vanishes on the right, and projection of that equation onto \(\ker Q\) forces the border coefficient to vanish.
For the transpose the first source group vanishes and the projection is onto \(\overline{\ker Q^*}\).
Restricting to \(O\) leaves only the bounded coordinate supports in \(O_1\) and the permitted omitted ranges \(\mathcal J,\overline{\mathcal J}\).
The columns here retain their actual values on the reserved sites.

The [channel construction](../../claims/Yin_C_F0628_v1.md#actions) supplies an invertible substitution for \(H\), and transposing it supplies one for \(H^{\mathsf T}\) acting on \(\overline W\).
The two outer groups have constant types.
The opposite nonconstant types are the transposes of those of \(M_z\), giving exactly the required separation without a rank or absence assumption on the mark.
For fixed \(i\) the two stacked rows in the candidate evaluate to \(U_{il}\) and \(U_{li}\) respectively by ordinary transposition.
The \(n\) phase lists can be completed deterministically with ones at missing positions and on the diagonal.
The joint bound is simultaneous for the actual solutions and both rows, even when their coefficients depend on the whole sample.

For \(\eta<\beta/10\), at most \(\eta n/\beta\) first sites have at least \(\beta n\) exceptions in the second coordinate.
Since \(|O_1|=n-o(n)\), at least \(n/2\) first sites remain.
At each such site a witness from the joint lower bound lies among the good second sites, whence
\[
 H_{\rho_i}\le e^{2^{12}(\log n)^3+b_n}n^C\|p\|_X .
\]
This controls every ordinary site and every basis element of the selected input ideal.
For channel indices \(r,s\), take \(T=E^{\rm in}_{ys}\) and \(L=E^{\rm out}_{rx}\) in the designated pairing.
Writing \(P_a\) for the sum of the pure input selectors of type \(a\), we have \(T=P_a T P_a\), so \(T\) belongs to the selected ideal.
Its basis coefficients are bounded on the regular compact sets.
For fixed \(l\) the transpose scalar estimate now has zero residual and rows \(a_\nu(ATx_\nu(l))^{\mathsf T}\).
Transposing the generators and using the idempotent power construction places \(L^{\mathsf T}\) in the stable input ideal of \(H^{\mathsf T}\).
This gives the contraction with \(LAT=c_* E^{\rm common}_{rs}\) simultaneously on all copies, with bounded \(1/c_*\) on the regular region, even for interleaved copies and triangular extensions.
For sites in \(O_1\) insertion of this common unit between the two inverse factors gives exactly \(XVX\) for the corresponding coordinate insertion \(V\).
Summing coordinates and monomials costs polynomial factors and preserves the original probe identifications.
The relative bound therefore has logarithmic cost \(b_n+O((\log n)^3)=o(n)\).

### Passage to the limit and source scope

The [unrestricted fixed-rank test](../../claims/Yin_C_F0667_v1.md#statement) requires only a fixed list and is covered for both endpoints.
Enlarge the level-independent common exclusion to contain the omitted and reserved site axes and all kernel and cokernel channel images, closing under conjugation.
This still removes only \(o(n)\) dimensions and permits the same real isometry on both sides.
The [middle inverse calculation](../../claims/Yin_C_F0628_v1.md#middle) then identifies the compression with that of the completed inverse.
The [rank calculation](../../claims/Yin_C_F0667_v1.md#arrays) gives nullity \(o(n)\) on the initial space and the required rank inequalities for every nonempty list.
The [fixed cutoff](../../claims/Yin_C_F0639_v1.md#statement) persists under this further compression.
Thus the log maximum divided by \(n\) vanishes in area, with the empty maximum equal to one before taking logarithms.
For the potential error \(Z_n=U_{\mu_{R(W)}}-U_\mu\), subtracting values at two levels cancels the comparison constant and gives \(Z_n(z)-Z_n(z')\to0\) in product area.
The [centered kernel bound](../../claims/Yin_C_F0510_v1.md#centering) bounds this difference uniformly in \(L^2\) on every disk squared.
Thus it tends to zero there in \(L^1\), giving local \(L^1\) convergence after subtracting the unit disk mean and weak convergence by the distributional Laplacian since \(\mu\) has full mass.
The factor \(m\) in the comparison gives weights \(1/(mn)\) with algebraic multiplicity and normalized free channel trace.

Each compact set needs only a fixed positive fraction and a fixed sampling mass constant.
A countable exhaustion suffices under summability, with no uniform lower bound on \(\beta\) across charts.
When \(q_n\to0\), every deterministic subsequence has a further one with summable \(q_n\), giving convergence in probability.
The spectral probabilities depend only on the original arrays.
Bounded continuous tests give the mean limit, and continuity and boundedness of the centered kernel in each finite disk norm give the stated centered potential limits and all positive finite moments of the norm errors.

I checked the cited project inputs at the uses below and found no missing substantive source for the new argument.
This review uses the existing joint observation, scalar estimate and determinant comparison at their stated scopes.
It does not independently recertify their full antecedent chains or decide Axis B in general.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0673_v1.md#statement) | All hypotheses, multiplicities, single conditional direction and convergence conclusions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0673_v1.md#argument) | Whole proof from the simultaneous population test through the limiting assertions. |
| [Finding](#finding) | [Actual columns](../../claims/Yin_C_F0673_v1.md#transfer) | Both site variables, stable actions and passage to the common determinant. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Moore–Penrose evaluation on singular sizes and normalization only. |
| [Finding](#finding) | [Affine flag](../../claims/Yin_C_F0628_v1.md#statement) | Array, free and comparison hypotheses and empty list. |
| [Finding](#finding) | [Common units](../../claims/Yin_C_F0628_v1.md#units) | Stable powers, transpose orientation and designated pairing (13). |
| [Finding](#finding) | [Separation](../../claims/Yin_C_F0647_v1.md#statement) | Ordered pairs of nonconstant types including equal pairs. |
| [Finding](#finding) | [Conditional laws](../../claims/Yin_C_F0668_v1.md#statement) | Component conventions and weak and centered limit modes. |
| [Finding](#finding) | [Derivative decomposition](../../claims/Yin_C_F0668_v1.md#transfer) | Unprojected columns and shared probe coefficient expansion. |
| [Finding](#finding) | [Sampling](../../claims/Yin_C_F0668_v1.md#sample) | Simultaneity, padding and positive population fraction. |
| [Finding](#finding) | [Word estimate](../../claims/Yin_C_F0629_v1.md#sample) | Block length, variable count and sampling without replacement. |
| [Finding](#finding) | [Conditional estimate](../../claims/Yin_C_F0668_v1.md#conditional) | Generic width, norm bound, integrated exceptions and form of (7). |
| [Finding](#finding) | [Joint observation](../../claims/Yin_C_F0670_v1.md#statement) | Actual solution stacks, phases, positive fraction and scale on the selected ideal. |
| [Finding](#finding) | [Scalar estimate](../../claims/Yin_C_F0668_v1.md#scalar) | Transpose orientation with zero residual and stable multiplier. |
| [Finding](#finding) | [Determinant comparison](../../claims/Yin_C_F0668_v1.md#conclusion) | Unrestricted case after obtaining the relative estimate, including the limits. |
