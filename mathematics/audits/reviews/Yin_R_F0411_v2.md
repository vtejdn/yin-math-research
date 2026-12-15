---
author: Yin
---

# Relative precision for a two-site restoration

## Finding

At 2026-12-15T17:51 UTC an isolated agent independent of proof development checked the entire [relative-scale argument](../../claims/Yin_C_F0407_v2.md#statement) for Yin.
The review used the candidate dated 2026-12-15T17:50, its mathematical inputs, the applicable rules and the F0012 contract, without prior review findings, development discussion or proposer defenses.
Both conclusions of (2) follow for every fixed positive \(\epsilon\), including for superexponentially small positive \(t_n\).
This finding concerns the deterministic frozen experiment and does not assess completion of F0012.

### Reduction and probability

Failure of an eventual exponential upper bound on \(s=s_1(M)\) gives increasing sizes with \(s>e^{-n/j}\) at step \(j\).
Here the zero-count case of the offset pair estimate applies with \(1/s\le e^{o(n)}\), contradicting (1) at exponent \(b\).
That case uses the whole old inverse, the same return witnesses without a left projection correction, and the invertible mixed determinant below with no old row or column.
It requires neither the total logarithmic bound nor the random choice of frozen data in the broader restoration theorem.

With one old direction retained, \(1/s_2(M)\) controls the complementary inverse even at \(s=0\).
The squared Hilbert–Schmidt norms of the random borders have bounded expectations by the \(1/n\) normalization and fixed channel and color counts.
Thus on a set of probability tending to one the shears and the reduced block have subexponential norms, including the offsets.
The discarded block cannot supply a singular value at scale \(t_ne^{o(n)}\).
The reduced block has fixed size \(m+1\), so (1) gives the claimed positive probability of a determinant disk of that radius.
Degree \(2m\) requires one fresh factor per new row and column, leaving exactly (3), including \(s\det(-RGC)\).

The two copies have truncated difference second moment \((2+o(1))/n\) uniformly by centering, (4) of the offset hypotheses and the lower cutoff \(1/n\).
The thinning with \(p=1/(8n\eta_n^2)\) therefore has conditional acceptance probability at most one and gives the stated weighted directions.
It leaves the orientation signs independent and fair given the copies and thinning.
At \(h=2m\) distinct accepted positions the coefficient is the full multilinear coefficient with one factor \(\lvert\Delta\rvert/2\) per position.
This keeps both reflected orientations with the same sign.
If the probability in (4) of the candidate were bounded below by a positive constant on a subsequence, old-site collisions would cost \(O(1/n)\), and the successful count would have mean at least \(c(np)^h\) and variance \(O((np)^{2h-1})\) by counting shared sites.
Since \(np\to\infty\) and only \(O(np)\) positions are accepted with high probability, a greedy disjoint matching has diverging size.
The real or imaginary projection retaining at least half the matching can be chosen before revealing the signs.
After division by the coefficient threshold \(t_ne^{\delta n}/(\sqrt2(2n)^h)\) the projected diameter is \(e^{-\delta n+o(n)}\).
The unit-interval estimate thus contradicts the unconditional disk probability, without conditioning the signs on either a small determinant or a norm event.

### Selection and exact kernels

For the \(P\)-basis the adjoint spread test applies to \(W\) at sufficiently small fixed exponent since \(M^*W=sY\).
The coefficient margins bound a pullback of each unit test functional below by a fixed constant for some color.
Successive distances from previous spans give the inverse bound with arbitrarily small fixed exponential cost, since the dimension is fixed.
Unit phases preserve these distances and uniform color choices cost only a constant factor.
For the ordered returns, one untouched site per color in each disjoint group gives \(s_{\min}(C_*)\ge\sqrt c\) even after correcting \(W^*C_*=0\) on separate basis sites.
The spread exception fraction for this forcing list can be chosen after the positive lower probability of forming it.
Now \(MG C_*=C_*\), so the polar frame of \(G C_*\) has forcing only there and the inverse Gram square root costs at most \(\|M\|/\sqrt c\).
The row basis test on this frame gives the required \(lq^2\) independent tuples for each fixed \(l\).
Omitting \(o(n)\) ordinary sites and keeping additional coordinates in the residual projection preserves all these estimates.

At each stage only finitely many lists and a fixed positive cost exponent are used.
Their joint success has positive lower probability by independence before excluding collisions and the finitely many violations of (4).
A failing probe conclusion supplies a positive lower probability on a further subsequence for the extra list.
Hence the diagonal choice gives subexponential costs and relative coefficient bounds for each fixed tuple, with no uniformity over growing lists assumed.
The countable ring admits the indicated simultaneous rate limits, and additivity under products and the triangle inequality give the proper prime ideal.
The inverse identities and nonzero rational constants survive.

On each finite segment the complementary projection has rank at most \(2q\) by minors, so modulo the retained kernel columns each segment has dimension at most \(2q\).
Any larger independent family in the quotient would already occur in a finite segment.
Deleting a finite set of labels before taking these projections adds at most its cardinality to the codimension.
This allows exclusion of the entire finite sets used in earlier column representations, even for entries vanishing in the field.
Crucially, division is first performed on actual disjoint columns with bounded entries and exactly zero linear observations.
The resulting identities then extend by multilinearity to field combinations of those columns.

The witnesses of every length give infinite rank for every nonzero scalar functional on either ordered return.
Vanishing on a product of finite-codimension subspaces would bound the rank by the sum of their codimensions.
Both joint projections are therefore onto, and after minimization the span persists under all further finite-codimension restrictions, including the two orders of cross returns with earlier pairs at either site.
The product of the two determinant polynomials is nonzero on this space, yielding an invertible off-diagonal \(U\) over the infinite field.
The last pair spans the same space for each preceding choice, justifying substitution from the last pair backwards.

### Relative comparisons

On a violating subsequence \(s>t_ne^{\epsilon n}\), division by \(s\) on the exact kernel columns leaves only the mixed coefficient of \(\det(-RGC)\), with rate at most \(-\epsilon\).
With cross returns zero, each distinct pair supplies exactly one quadratic slot.
Substituting \(U\) gives \(m!\det U=0\), impossible in characteristic zero.
This proves the eventual comparison for every fixed \(\epsilon>0\), hence \(s\le t_ne^{o(n)}\).

For the other conclusion the \(q+1\) columns admit a unit combination killing \(P\) exactly.
On success its \(Q\)-norm \(\lambda\) is at least \(t_ne^{\epsilon n}\) by the minimum over unit inputs.
After division by \(\lambda\), both the tested coefficient and the entire old-scalar contribution have modulus at most \(e^{-\epsilon n+o(n)}\), including when \(s=0\).
The normalized \(Q\) vector survives by a coordinate of modulus at least \(1/\sqrt q\).
The two linear slots force this vector and the opposite site's basis row in a unique order.
The other \(m-1\) pairs give the factor \((m-1)!\).
The bordered determinant equals \(-\det(U)p_bU^{-1}v_a\), which cannot vanish on the full row space at \(b\) because \(U^{-1}v_a\) is nonzero there.
Both site choices and \(q=1\) are covered.
Neither division requires the inverse of a superexponentially small number in the rate field.

### Source scope

The [recorded journal source](../literature/MNV16/readme.md) identifies Meka, Nguyen and Vu, Definition 1.5 and Theorem 1.6, PDF p. 3.
I checked the real multilinear sign, coefficient threshold, matching and interval hypotheses against the inspected source unit and accept the theorem at that scope.
I did not re-audit the original proof.
I found no missing substantive attribution or unresolved mathematical dependency in this use.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Relative bounds](../../claims/Yin_C_F0407_v2.md#statement) | Frozen hypotheses, all positive scales up to the exponential ceiling, both conclusions and both sites. |
| [Finding](#finding) | [Leading coefficient](../../claims/Yin_C_F0407_v2.md#coefficient) | Full argument from the old gap and reduction through the relative sign estimate. |
| [Finding](#finding) | [Late arguments](../../claims/Yin_C_F0407_v2.md#late) | Countable selection, exact kernel columns, finite restrictions and joint span. |
| [Finding](#finding) | [Old value](../../claims/Yin_C_F0407_v2.md#old) | Division on disjoint columns and the invertible mixed determinant. |
| [Finding](#finding) | [Extra direction](../../claims/Yin_C_F0407_v2.md#extra) | Normalization of the surviving observation and the bordered determinant contradiction. |
| [Finding](#finding) | [Offset experiment](../../claims/Yin_C_F0410_v1.md#pair) | Deterministic zero-count case, fixed offsets, supplementary coordinates and witnesses. |
| [Finding](#finding) | [Frozen hypotheses](../../claims/Yin_C_F0410_v1.md#statement) | Spread in (2), independent borders in (3)–(4), coefficient margins and norm bounds. |
| [Finding](#finding) | [Probes](../../claims/Yin_C_F0407_v1.md#statement) | Weighted law, transpose convention and rectangular minimum. |
| [Finding](#finding) | [Matching](../../claims/Yin_C_F0407_v1.md#experiment) | Complementary reduction, sign monomials and overlap count with the scalar retained. |
| [Finding](#finding) | [Concentration](../literature/MNV16/Yin_U001.md#matching-rank) | Definition 1.5 and Theorem 1.6 at fixed degree for the scaled real projection. |
| [Finding](#finding) | [Witnesses](../../claims/Yin_C_F0407_v1.md#witnesses) | One orientation and forced return tuples for both orders. |
| [Finding](#finding) | [Field](../../claims/Yin_C_F0407_v1.md#field) | Diagonal selection, rate ideal and the infinite-rank argument. |
| [Finding](#finding) | [Polarization](../../claims/Yin_C_F0407_v1.md#polarization) | Distinct labels, pair restrictions and successive backward substitution. |
| [Finding](#finding) | [Basis construction](../../claims/Yin_C_F0405_v1.md#linear) | Spread, coefficient pullbacks and cost of fixed bases. |
| [Finding](#finding) | [Elimination](../../claims/Yin_C_F0405_v1.md#reduction) | Singular basis change and shear norm transfer. |
| [Finding](#finding) | [Sign construction](../../claims/Yin_C_F0405_v1.md#signs) | Thinning, independent signs and fixed-degree disjoint counting only. |
| [Finding](#finding) | [Difference normalization](../../claims/Yin_C_F0402_v1.md#statement) | Truncated second moment and weighted direction law. |
| [Finding](#finding) | [Copy orientation](../../claims/Yin_C_F0402_v1.md#copies) | Acceptance independent of the orientation signs. |
