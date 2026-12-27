---
author: Yin
---
# The three links and the arithmetic label pairs in C2107

## Finding

At 2026-12-27T17:27 UTC I completed an initial independent mathematical review for Yin of [C2107 v1](../../claims/Yin_C_A2107_v1.md#decision-initial), dated 2026-12-27T17:24 UTC.
I was a separate agent outside proof development.
I formed my findings from the fixed statement and argument, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), the mathematical inputs and original passages, without development dialogue, drafts, strategy instructions or earlier verdicts on the proposal.
I then checked the six selected dependency decisions and their review coverage.
I find the full argument correct under the hypotheses attached to each test.
These are conditional obstructions to constructions, leaving the torsion-free questions open.

### Products and ranks

With the summed group trace, (1) gives nullity at least \(3-r/s\) per copy.
Under complex strong Atiyah the nonzero scalar has nullity zero and the first two equations determine the next two affiliated coordinates.
The third gives the kernel of \(\beta^2(X)\beta(X)X-8\) for \(X=\alpha(u)^{-1}u\).
Integral nullity at most one forces equality to one and hence this scalar relation, while \(\alpha(X)=X^{-1}\).
C1922 (5) then has nonintegrable tail in the logarithmic variable.
On failure of the conjecture the conditional **matrix** in C1114 has the same divergence by integrating \(t^{-1+\eta}\), possibly on a different group.
For (2), automorphisms preserve the two marginal laws separately and the unscaled products differ by the positive logarithmic shift \(\log q\) in the integral case of C2015.
Normalizing by \(n\) and scaling the factors to contractions preserve divergence for these injective inputs.

The finite vertex cover argument of C512 bounds regular rank by matching size, since covered rows and remaining covered columns bound the two summands separately.
It applies to the finite supports here even by restriction to the subgroup they generate.
Thus \(AB\) has a perfect matching of nonzero cells.
Each grouping factors the scalar array through a direct sum of spaces of dimensions \(|J_l|\).
A star has a fixed part and a fixed label on one side, so both label maps are injective there.
This contradicts (2) by equality of the two unscaled coefficient norms when \(|q|\ne1\).

For (3) the edgewise lower bounds include zero weights, and the gradient error is \(O(\sqrt\epsilon)\) in norm, even at zero margins.
The limit has squared Frobenius norm \(M\), its rank cannot increase, and without rectangles each off-diagonal row inner product has at most one summand.
The trace of the squared Gram matrix therefore subtracts the strictly positive fourth-power sum from the two squared margin sums.
On a matched square the repeated-index part is at most \(2h-1\) by the total mass \(h\) on \(h^2\) positions.
Each of the four triple products of squared moduli sums to \(h\) by the unit margins.
Their geometric mean at a quadruple is \(w^{3/2}\), so their arithmetic mean gives \(\sum w^{3/2}\le h\).
A strictly positive real part in the limit needs the same sign originally, and each unordered rectangle contributes four orders.
Hölder gives (3a), including strict positivity at \(h=2n,\ r=n\).
Restricting to \(t\) low-incidence rows and their partners gives \(4R_+\le2tL\) there, hence \(t\le r(2+(2L)^{1/3})\).
Counting columns too gives (3b).
The all-ones blocks give ratio \(j(j-1)^2/(j-2+1/h)^3\to1\).

### The two matchings and the angles

Augmentation has determinant factor \(-7\) per triple, excluding one-term \(u\).
For \(m\ge2\) a diagonal star has exactly \(m\) edges and squared margin cost \(1+1/m\), while a nonstar costs one using two edges.
For (4) I expanded the averaged squared norms at each end.
The inner products for \(AL,AD,LL,LD,DD\) are at most \(1/m,1/2,1/m^2,1/m,1/2\), respectively.
The third uses the distinct opposite centers and at most one common leaf.
Counting one center and one leaf distribution per star gives \(e=2a+c-2d\).
At \(m=3\) the coefficient of \(d\) is negative and the excess is at most \(a_0/4\).
For \(m\ge4\) substituting \(d\le a+c/2\) leaves nonpositive coefficients of \(b,c\) and coefficient \(-1/2+c_m\) of \(a\).
Using \(a\ge a_0\) gives (4), with \(2a_0\le 2n\) by disjointness of the centered incidences.

Separate parts give disjoint edges whenever both products occupy a cell.
This proves the diagonal test and forces absence of the correcting terms at the common centers when the first product survives in both cells modulo \(b\).
Here \(b\nmid 2c\) covers the off-diagonal multiplier too.
For omitted equations, only \(r+t<n\) needs lifting.
The certificate bound of C1922 (6) applies to the retained equations, since any certificate integer must be divisible by the modulus.
Evaluation only deletes formal edges.
Each restored row or column adds one star in a fresh part, and restoring columns with zeros on the repaired rows preserves the row equations.

For singleton parts every edge with two lists of size at least two lies in a four-cycle forcing four right angles at the middle.
Its two end angles are strictly smaller.
Deleting at most \(t\) matched pairs removes the other coordinates entirely on the retained square, preserves whole classes there and leaves \(l\ge n-t\).
For (1) the strict end bound \(c^-<1\) of C2015 requires rank above \(l\), impossible.
For (2) deletion works on both products because the automorphisms preserve the positions of the lists.
At a prime dividing \(q\) a singleton label of minimum cost survives collection at that exact valuation, contradicting the higher valuation on the right.
C2015 (3) on the restricted factors requires singleton sum \(>l-(n-t)\ge0\), since a surviving matching has finite costs.
When \(t=n\) the middle graphs alone give the contradiction.

### Width and cancellation

Consistent lengths put each long class wholly in \(C\).
On its matched blocks both end graphs exclude four- and six-cycles, so the matching-class estimate \(c^-\le1/2\) of C2015 gives rank at least \(2a\).
Projection onto the lower coordinates gives rank at least \(\operatorname{rank}F+\operatorname{rank}E\) because the kernel on the range contains the image of \(E\).
Thus clearing \(C\) cannot increase rank.
Short classes give \(2b\) disjoint entries there, with both short cycles excluded at the middle.
Together \(r\ge2a,\ r>b\) for \(b>0\) and \(a+b\ge n\) give (5)–(6), including the counts \(n-b,n-a\) of exclusively long and exclusively short blocks.
Both occur on the diagonal at a strict saving, even for choices representing a single translated coefficient.

The scaled square of side \(k=2b\) has fourth-power sum at least \(k/d\), giving (8).
A leaf forces an isolated unit edge, so for \(d\ge2\) removing all such components preserves equal side sizes and leaves average degree at least \(d\).
The second derivative of \(t\log(t-1)\) is \((t-2)/(t-1)^2\).
Averaging at each end and exponentiating gives the claimed lower count of three-edge paths.
Two paths with the same endpoints force a four- or six-cycle, and adjacent endpoints force a four-cycle.
Hence \(d(1+(d-1)^2)\le k\).
The function \(b/(1+2(2b)^{1/3})\) increases, so \(b>3s/2\) and \(r-b\le3(r-2s)/2\) give the second part of (7).
At \(r=2s+1<3s\), integrality forces \(b=2s\) and \(d\ge s+1/2\).
The degree bound fails by \(1/8\) already at \(s=2\), with increasing difference thereafter.

The same projection argument holds for a matrix supported on \(X\).
At most \(r/2\) matched blocks meet \(C\), proving (9) by the remaining matching, with twice the estimate for two disjoint entries per block.
Survival modulo \(b\) supplies one entry on every diagonal, and vanishing of the first class sums modulo \(b\) forces a second by simplicity.
This gives (10)–(11) even for composite \(b\).
When every diagonal entry of \(Z\) is nonzero, \(r_1>(n-r/2)/2\), hence \(r>6n/7\) with (11).
If in addition the correcting class sums vanish exactly, both parts have zero class sums and each width exceeds \(n-r/2\), contradicting a saving.
In mixed parts \(Y_0\) has rank at most \(r_0\) before restriction.
Every removed entry is divisible by \(b\), so the surviving matrix retains the quotient congruences and the diagonal residues.
Subadditivity gives (12), and a nonzero maximal minor supplies disjoint canceled positions without assuming that masking decreases rank.

### Arithmetic and sources

Multiplying C1108 (12) by \(Q_g\) kills all other prime terms modulo \(p\) by integrality of (10)–(11) there.
The remaining factor \((Q_g/p)w_p\) is a unit by (3) there, \(N<p\) makes the binomial weights units, and \(\zeta\) separates the diagonal labels.
The extra width divided by \(n_0\) is \(O(P^{-12+21\delta}/R)\), so the main width gives the stated \(O(P^{-\gamma})\).
Substitution in (3a) gives the cubic growth, and (3b) bounds the exceptional proportion by \(O(P^{-\gamma}(1+L^{1/3}))\).

Summing the parts gives (13) entry by entry, so each nonzero pair lifts to some part without spoiling distinct rows or columns.
Constant basis changes cancel before multiplying the group labels.
Combining \(r\ge2a\) with \(r>M(n-a)/2\) when \(a<n\) gives (14), and \(a=n\) suffices directly.

I checked the added faces in C1108.
They retain the original point edges, with simple apex links and girth at least eight at the tips.
In the quotient killing \(\zeta\), the tree change of C787 sends equality of parallel symbols to triviality of their based difference loop.
Lifts from a common vertex would have common endpoints.
Projection along incident half-disks and radial distance at vertices give local minimality.
Comparison at a locally minimizing joint forces comparison angle \(\pi\), so finite concatenation gives global minimality.
Uniqueness in the CAT(0) cover excludes such distinct lifts.
This applies separately to both lists for the same fixed block and sheet.

Consequently the two coefficient extractions select precisely \(z\) in each outer map.
The diagonal of \(M_p C_p C_p^{\mathsf T}\) is one there and removed lines only join different blocks.
The second map supplies \(c_t\) modulo \(p\), giving (15) before label multiplication.
On the chosen box the binomial upper arguments range from at least \(s-1\) to at most \(4s-2<p\), so all \(s^{21}\) pairs per diagonal are nonzero and disjoint.
This proves (16) with pairwise congruence before constant basis change.
A congruence after collecting products alone does not establish such a matching.

I found the sources adequate for these uses.
I checked [BR10b, Theorem 1](../../literature/pdf/BR10b--arxiv-v1.pdf#page=1) for the even-girth formula after deletion, [OP22, Theorem E](../../literature/pdf/OP22.pdf#page=2) and [Theorems 2.1–2.2](../../literature/pdf/OP22.pdf#page=3) for the flat links and complete simply connected cover, and [KPS01, Theorem 1](../../literature/pdf/KPS01--arxiv.pdf#page=2) for the integer certificate.
I checked statements and applicability without reauditing the external proofs.
The local counting and scaling proofs stand on their own.
For the unchanged inputs I verified the relevant coverage in [R1887](Yin_R_A1887_v1.md#finding), [R1068](Yin_R_A1068_v1.md#finding), [R1982](Yin_R_A1982_v1.md#finding), [R455](Yin_R_A0455_v1.md#finding), [R1065](Yin_R_A1065_v1.md#finding) and [R739](Yin_R_A0739_v1.md#finding).
This review covers the interfaces used here and makes no new assessment of their other results.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2107 v1 proposal](../../claims/Yin_C_A2107_v1.md#decision-initial) | Fixed proposal and selected inputs of 2026-12-27T17:24 UTC. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2107_v1.md#statement) | All product, path, angle, width, grouping, correction and arithmetic assertions with their hypotheses. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2107_v1.md#argument) | Whole proof through (1)–(16), including (3a)–(3b), source interfaces and limits. |
| [Finding](#finding) | [C1922](../../claims/Yin_C_A1922_v1.md#decision-reviewed-orbit-products) | Cyclic substitution, nullity, logarithmic tail, augmentation, polynomial lift and omissions. |
| [Finding](#finding) | [C1114](../../claims/Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Conditional torsion-free matrix and divergence of its logarithm. |
| [Finding](#finding) | [C2015](../../claims/Yin_C_A2015_v1.md#decision-reviewed-incidence-obstructions) | Discrepancy implication, minimum valuations, grouped arrays and end-link bounds for matching classes. |
| [Finding](#finding) | [C512](../../claims/Yin_C_A0512_v1.md#decision-reviewed-matching-bounds) | Finite cover bound for full regular rank. |
| [Finding](#finding) | [C1108](../../claims/Yin_C_A1108_v1.md#decision-reviewed-divergence) | Parameters, weights, lines, outer maps, quotient, extra coordinates, point labels and final links. |
| [Finding](#finding) | [C787](../../claims/Yin_C_A0787_v1.md#decision-reviewed-superlinear-loss) | Central quotient, tree change, universal cover and distinct parallel edges as used in (15). |
| [Finding](#finding) | [C442](../../claims/Yin_C_A0442_v1.md#approximate-diagonal-scaling) | Method for the locally proved scaling with general margins. |
| [Finding](#finding) | [BR10b](../../literature/pdf/BR10b--arxiv-v1.pdf#page=1) | Attribution and hypotheses of Theorem 1 for the locally proved girth-eight bound. |
| [Finding](#finding) | [C1222](../../claims/Yin_C_A1222_v1.md#an-invertible-output-with-a-small-pivot-cost) | Comparison only with the growing invertible Schur construction. |
| [Finding](#finding) | [C1620](../../claims/Yin_C_A1620_v1.md#statement) | Comparison only with the growing invertible pencils. |
