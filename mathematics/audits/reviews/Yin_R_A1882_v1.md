---
author: Yin
---

# Independent review of the simultaneous cycle restrictions in C1917

## Finding

At 2026-12-26T06:28 UTC I found that the full [statement](../../claims/Yin_C_A1917_v1.md#statement) follows from the [argument](../../claims/Yin_C_A1917_v1.md#argument) of [C1917 v1](../../claims/Yin_C_A1917_v1.md#decision-initial), dated 2026-12-26T06:26 UTC.
I was an isolated reviewing agent for Yin and had no part in developing or repairing the proof.
I received the fixed proposal and scope without development discussion, an author defense or a prior verdict.
I formed my findings from the mathematics and the relevant Task contracts before checking the four selected dependency decisions and their review coverage.
The review covers both exact failures, the positive singular values and the two minimality arguments.
It makes no Task completion judgment.

### Transfer and minimality

In [C1910 (1)–(2)](../../claims/Yin_C_A1910_v1.md#allowing-three-triangles-per-edge) use the boundary \(B\) itself.
Each of the three edge occurrences of a triangle representative translates in exactly one way to the representative of its edge orbit.
Freeness on the triangles makes this a bijection from occurrences in any row to incident triangles at that edge, even for repeated orbit types.
The degree bounds therefore hold before collecting terms.
The identity pivots shift rank by an integer, and a discarded zero column gives an identity block in the kernel projection.
Thus rank integrality is precisely the nullity test of [A0001](../../tasks/Yin_T_A0001_v1.md#contract).

For the rationality test, each leading Gram block of a square affiliated unit over \(D_G\) is injective because the corresponding columns have zero kernel.
These blocks are affiliated units, so successive scalar Schur pivots are units with inverses in \(D_G\), giving matrix inverse closure as in [C132](../../claims/Yin_C_A0132_v1.md#argument).
Polar decomposition gives \(1-Q=X(X^*X+P)^{-1}X^*\) in the affiliated algebra, with the added projection acting as the identity on the kernel.
Interchanging \(X\) and \(X^*\) proves the converse, even with nonclosed range.
For an invertible group-ring change of variables \(T\), the kernel projection of \(T^{-1}P\) is \(1-P\).
The same calculation thus gives rationality of the projection onto \(T^{-1}\operatorname{ran}P\) when \(P\) is rational, and the inverse change gives the converse.
For [A0003](../../tasks/Yin_T_A0003_v3.md#contract), [C137](../../claims/Yin_C_A0137_v1.md#the-number-of-auxiliary-vectors) uses all finite column counts and markings of the fixed finitely generated group.
Every single-vector witness has finite dimension, and in the reverse direction each entry of the projection for a matrix with \(k\) columns uses at most \(k\) auxiliary entries of a row of the relative inverse of \(X^*X\).
Enlarging the marking by the indicated finite supports is allowed.

The countability hypotheses in C1910 and C1912 cause no restriction here.
One can carry out the construction on the finitely generated subgroup of the labels and use the same finite matrix identities and inverses over \(\mathbb CG\).
The preceding projection calculation then takes place in the actual \(D_G\), requiring no ascent of nonmembership from a subgroup.
Singular laws and the projected vectors at identity sites are unchanged by decomposition over right cosets.
The tree, powers and finite-set arguments below also apply directly on any discrete group.

For [A0006](../../tasks/Yin_T_A0006_v2.md#contract), integrating the lower bound for \(b_B(u)\) up to \(1/C\) loses at most \(2n\log C\) from the input negative integral.
The constants and sizes stay bounded at fixed integral complexity.
Conversely \(X^*X\) doubles the negative integral by squaring the positive singular values and has coefficient sum at most \(\|X\|_{\ell^1}^2\).
The positive log integrals are bounded by the column count times the logarithm of the larger of one and the norm bound.
Minimizing the size sum for infinite loss makes all single deletions finite in the individual case.
Minimizing it for infinite supremum gives common bounds for all smaller sizes, and there are only finitely many size pairs at the minimum.
In a disconnected graph the losses add, so disconnected terms have bounded loss in the latter case.
The exact tests split over components too.
Empty blocks cannot witness failure.

### Deletion on both sides

If \(P\delta_{(j,1)}=0\) in the exact case, right translates exhaust that coordinate and extension by zero identifies the kernel after column deletion with the whole original kernel.
Its projection gains only a zero block and rank increases by one on restoring the column.
If a row is a left group-ring combination of the others, deleting it preserves the kernel and rank.
Either operation contradicts minimality, and the adjoint gives the other two exclusions by the projection equivalence.

For a dependent row at positive cutoffs, deletion preserves the kernel and cannot increase the output norm.
Projection from the closed lower spectral space of \(X\) to that of the deletion is injective since each nonzero vector in the upper open spectral space has strictly larger norm ratio than the threshold.
Polar decomposition and subtraction of the common kernel trace yield the stated comparison including atoms.
Thus all depths can be discarded within (2) in this case or its adjoint.

For a column deletion put \(B=DP_v\), with \(D\) the coordinate restriction.
Then \(BB^*\le I\), \(\mathrm t(BB^*)=a(v)-a_j\) and \(B^*\ker Y=0\) by extension by zero.
Splitting the trace at \(t=e^{-v/32}\) gives
\[
 a(v)-a_j\le b_Y(t)+t^{-2}\|YB\|_{2,\mathrm t}^2
 \le b_Y(t)+2e^{v/16}\big(n e^{-2v}+\|X\|^2 a_j\big).
\]
The first inequality uses the positive contraction on the low space and \(|Y|^2\ge t^2\) on the high space.
The second subtracts the omitted input from \(XP_v\), with squared trace norm \(a_j\) for that input.
When \(a_j<e^{-v/8}\), the errors including \(a_j\) are \(O_{m,n}(e^{-v/16})\).
The integral of \(b_Y(t)\) over all depths is \(32\mathcal L(Y)\).
The positive spectral projections for \(X\) and \(X^*\) have equal summed trace by polar decomposition, so the adjoint exceptions cost the row deletions in the very same measure \(a(v)\,dv\).
Finite unions and any initial interval of bounded length therefore fit (2).

### Components and the two markings

For \(s=k_i^{-1}gh_j\) the identity \(y_js^{-1}=(P\delta_{(j,1)})g^{-1}k_i\) changes an entire row by a common right translation after removal of scalar factors.
On the tree of an unmarked component a simple path crosses at most \(n-1\) rows between columns.
Two such comparisons to the root and one row comparison yield (3) by the line metric, including a parallel edge.
For \(a=\|y\|^2>0\), \(z=y/\sqrt a\), the vectors \(zs^j\) are projections of distinct coordinate vectors divided by \(\sqrt a\) when \(s\ne1\), by torsion-freeness.
Hence \(\sum_j|\langle z,zs^j\rangle|^2\le1/a\).
If the one-step distance were at most \(1/(\sqrt2 N)\) for \(N=\lceil2/a\rceil\), the terms from \(0\) through \(N\) would each be at least \(1/2\), a contradiction.
This proves the required lower bound with \(c_*=1/(3\sqrt2)\).
Thus (3) forces identity labels in both regimes with the proposed common choice of \(c\).
The adjoint reverses each edge and inverts its label, preserving transport along the same walk.
The two trees may differ, but each nontrivially labeled cycle must meet each marked set.

Any scalar row dependence after the changes pulls back to a group-ring dependence since each individual row multiplier is a unit.
The scalar restriction therefore has full row rank.
In the exact case the relations have conjugated coefficients, so a linear functional nonzero on the finitely many \(y_j\), followed by conjugation, gives the required null vector.
For positive cutoffs the scalar integral restrictions form a finite list at fixed sizes.
If coordinate \(j\) vanished on the kernel, a uniformly bounded linear combination of rows would give \(e_j^*\).
The translated row errors have norm at most \(e^{-v}\) each, contradicting \(\|y_j\|\ge e^{-v/16}\) at large depth.
Avoiding finitely many proper hyperplanes now gives simultaneous nonvanishing.
Each component has at least one excess column, including an isolated column, so \(m-s_R\le n-c_R\).

A noncollinear exact zero sum of at most three nonzero vectors has three terms with every pair independent.
The tree comparisons give exact proportionality in each unmarked component, so equal changed labels there would contradict independence at a marked row.
In the positive case a two-term distance is at most \(e^{-15v/16}\).
A marking pair has area greater than \(c e^{-v/4}\), and wedging the row error with either member costs at most \(e^{-v}\).
For the slack order the three vectors \(x,y,z\) by increasing length and put \(q=\max(0,\sigma)+e^{-v}/l_1\).
The triangle defect for the two shorter terms gives \(\|\widehat x-\widehat y\|\le2\sqrt q\), while \(|\sigma|\le q\) and the row error give \(\|\widehat z+\widehat y\|\le 2q+2\sqrt q\).
Since \(q\le2\), all squared line distances are \(O(q)\).
The marking threshold squared dominates the error \(e^{-15v/16}\) at large depth, giving the claimed positive slack.

Contracting the trivial components leaves a connected graph with \(3s_R\) edges and \(c_R+s_R\) vertices.
Normalizing a tree leaves \(2s_R-c_R+1\) possible generators, as each remaining edge closes a tree path.
The adjoint gives both column bounds.
Trivial \(H\) makes the entire matrix scalar after the changes, excluding either exact failure.
For signs the product of the positive Gram eigenvalues is then a positive integer, so the negative logarithmic integral is at most the uniformly bounded positive part.

### The larger angles

With one fixed tree of the whole graph, the phase-adjusted displacement of the normalized root vector is at most \(\sqrt2(2n+1)D_R(v)\).
Passing to squared absolute coordinates summed over types costs a factor at most two in \(\ell^1\), unchanged on inverting the translation.
Integrating boundaries of the finite positive superlevel sets and summing over the bounded label set gives \(\alpha_S\le C D_R(v)\).
For the other half of (4), rows indexed by \(f\in F\) use physical sites \(f^{-1}\), hence columns at \((fs)^{-1}\).
With \(l=|F|\), \(k=|FS|\), \(r=\operatorname{rk}X\), the [whole section](../../claims/Yin_C_A1474_v1.md#a-whole-row-section) has rank at least \(lr\).
Its integral Gram product gives nonnegative log sum, hence nonnegative sum on the largest mass \(lr\) by decreasing rearrangement, splitting a threshold atom.
The [upper comparison](../../claims/Yin_C_A1477_v1.md#two-finite-bounds) gives nonnegative log integral on the global top mass \(lr/k\).
Thus for \(R\ge\max(2,\|X\|)\) the truncated negative part costs at most \(r\log R+Vr(1-l/k)\), also for \(r=0\).
Since \(1-l/k\le(k-l)/l\), taking the infimum over \(F\) proves (4) on the entire interval.

If \(\alpha_S=0\), monotone convergence bounds the full loss.
Otherwise the retained depths with \(D_R(v)\le1/(1+v)\) lie below \(C/\alpha_S\), which costs a uniform constant by (4).
For fixed \(X\) one may take any smaller positive threshold than \(\alpha_S/C\).
Repeat on the adjoint and take the union of exceptions and the smaller of the two fixed thresholds when both expansions are positive.
All tests use finitely many spectral matrix coefficients and patterns, hence are measurable.
The loss left in either minimal failure is measured by total mass, with no inference about the integral of a particular coordinate.

I checked the selected decisions against the findings and bindings in [R1877](Yin_R_A1877_v1.md#finding), [R1875](Yin_R_A1875_v1.md#finding), [R166](Yin_R_A0166_v1.md#maximal-rank-fibers) and [R167](Yin_R_A0167_v1.md#finite-dimensional-tests).
I used those results at the scopes below without repeating unrelated conclusions or all transitive source proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Initial decision](../../claims/Yin_C_A1917_v1.md#decision-initial) | Fixed proposal of 2026-12-26T06:26 UTC with its four direct inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1917_v1.md#statement) | Both exact failures, simultaneous cycle and scalar restrictions, (1)–(2), areas, slack, larger angles and the two minimal loss conclusions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1917_v1.md#argument) | Whole proof including transfer, deletion, exceptional integrals, both choices of representatives, rank and generator counts, (3)–(4) and all uniformity assertions. |
| [Finding](#finding) | [C1912](../../claims/Yin_C_A1912_v1.md#decision-reviewed-projected-coordinates) | Tree and powers estimates, the three-length defect, expansion and the integrated whole row section estimate. |
| [Finding](#finding) | [C1910](../../claims/Yin_C_A1910_v1.md#decision-reviewed-all-triangles) | Boundary incidence with multiplicity, matrix equivalences, individual and bounded-complexity spectral transfer. |
| [Finding](#finding) | [C132](../../claims/Yin_C_A0132_v1.md#decision-maximal-fiber) | Affiliated Gram inversion and the equivalence for the two kernel projections. |
| [Finding](#finding) | [C137](../../claims/Yin_C_A0137_v1.md#decision-two-vanishing-tests) | All matrix sizes and finite markings for complete deletion on the fixed finitely generated group. |
