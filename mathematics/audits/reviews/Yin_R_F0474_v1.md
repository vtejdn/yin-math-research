---
author: Yin
---

# Independent review of regular graph recovery and the count uniform in precision

## Finding

At 2026-12-15T22:49 UTC, as an isolated Codex reviewer outside proof development, I checked the entire [F0470 v1 statement](../../claims/Yin_C_F0470_v1.md#statement) and its argument through the enumeration of records.
I used the candidate, its mathematical inputs and the Task scope, without prior findings, development dialogue or defenses.
The exploratory proposal supplies no premise.
The proof establishes the stated count, including the optional extensions and the product over samples.
This finding concerns the deterministic lemma only and leaves the convergence questions of [F0012 v4, Axis A](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) open to separate analysis.

### Recovery and regularity

The graph inputs from F0429 apply with the cut bound also for overlapping sets.
I checked the intersection estimates anew at the scales of F0470.
For the strong formula the two available directions differ from \(v_j,r_{ij}v_i\) by at most \(\eta+\epsilon\).
Thus the determinant changes by at most \(O(L^2)(\eta+\epsilon)\) from one of modulus at least \(L^{-1}e^{-\sigma}\).
The reverse relation controls the residual of \(v_i\) on the affine line and the forward relation controls its residual on the span, giving only fixed powers of \(L\) in addition to the inversion loss \(e^\sigma\).
For the two incoming lines, inversion costs \(O(L^2)\) when \(\eta\le Q^{-1}\).
The directional error is multiplied by the corresponding multiplier in the residual at \(v_j\).
Differentiation instead pairs the direction increment with \(T-p_{ij}\) or \(T-p_{lj}\), both bounded by a fixed power of \(L\) times \(M+\epsilon\) using the residual estimate.
This verifies both bounds in (3), including vanishing multipliers.

With many weak arrows the remaining fraction \(1/100-4\lambda\) exceeds \(4\cdot10^{-3}+10^{-5}\).
For any target set of size at least \(10^{-3}n\), a deficient set of size at least \(\lambda n\) would average at least \(D/4000\) neighbors there.
These counts persist under the descending iteration from \(V\) since both set operations are monotone.
At stabilization the transverse pairs exist in each required set by the neighbor hypothesis.
In maximum norm each output of each map uses only its selected pair, so (3) incurs no factor for the number of sites.
Since \(\log Q=o(\sigma)\) and \(\sigma=o(t)\), the first image stays within \(Q^{-1}\) of the true intermediate list, the composite derivative is bounded by \(2Q^3e^{-\sigma}<1/2\), and \(Q^4\epsilon=o(e^{-\sigma})\).
The closed ball is invariant and summing the geometric differences gives the stated fixed point error.
Using distinct copies on the two lists even at shared vertices, elimination of the intermediate increments gives \(I-D\Phi_2D\Phi_1\), invertible by the norm bound.

With few weak arrows, at least \((0.99^2/8-1/100)Dn\) edges are strong in both directions before the deletion of at most \(Dn/50\) edges.
The degree cap leaves more than \(10^{-3}n\) vertices.
For a nonempty set of size \(m\le b^4\), a closed neighborhood of size at most \(2m\le b^6\) would span at least \(Dm/100\) edges against the upper bound \(2Dm/1000\).
As \(2^H>b^4\), the probability of missing some ball is at most \(n e^{-b^2/2}\), while the expected root count is at most half the allowed count.
Along the resulting forest the error is at most \(e^{-t+g/100+o(g)}\) since \(H\log(2Q)+\log L=o(g)\).
Uniformly \(g/t\le(\beta/a)b^{-13}\), so every propagation meets the strong input bound.
The cut estimate gives the required coverage after one extension.
The forest uses free root values and triangular equations for subsequent sites.
In either branch extra targets use only the original recovered set and append identity diagonal blocks.
They need the mutual wedge of the two directions and no reverse relation.
The bounded number of extension steps leaves error at most \(e^{-t+g/5}\).
At a zero, clearing each nonzero complex denominator multiplies the residual differential by an invertible real linear map.

### Strict signs and source coverage

I checked the uniform degree formula in [Barone and Basu, BB12, arXiv:1104.0636v4, Theorem 1.1, p. 3](https://arxiv.org/pdf/1104.0636#page=3) directly.
It agrees with the displayed summand in F0470 and applies over \(\mathbb R\) to the actual real dimension \(k'\) of the common zero set.
I also checked both uses of the [real implicit function theorem, dO14, Theorem 5, p. 214](../literature/dO14/Yin_U001.md#do14-u001) against the recorded \(C^1\) graph statement.
I accept these two inputs at statement level without reviewing their original proofs.
I found no outstanding source issue for this argument.

With \(q>0\), fixing the first \(p\) coordinates at each regular witness leaves an invertible derivative in the other \(q\) coordinates.
Continuity preserves all strict signs on a common perturbation neighborhood since only finitely many witnesses are needed.
Normalizing one coefficient of a gradient dependence determines that row of the linear perturbation and all constant terms follow from the equations.
The resulting polynomial maps have domain dimension \(q(k+1)-1\), hence null images in perturbation space by the box estimate.
A good perturbation in that neighborhood preserves the degree bound and all witnessed patterns.
Every real zero then has a local \(C^1\) graph over \(p\) coordinates, so the countable patch argument rules out interior in every projection onto \(p+1\) coordinates.
Each retained pattern contributes a component, and for \(d_0=d\) each summand is at most
\[
  4^k(s+1)^p\bigl(2^{k+1}(2d)^k+2(k+1)\bigr).
\]
For \(k\ge1\) the at most \(k+1\) terms give (4), including \(p=0\).
The cases of no witnesses, no equations and no variables are immediate as stated.

### Uniform records

The local equations, squared denominator tests and squared wedge comparisons have bounded degree because each intermediate vector has its own coordinates.
The determinant of the implicit derivative only specifies regularity and need not be counted among the sign tests.
At most \(2\sqrt n+4n/b^2+1\) free real coordinates suffice, including the threshold.
For polynomially many tests this gives \(p\log(s+1)=O(n)\), with \(O(n)\) further implicit coordinates.
Fixed edge labels, bounded degree and bounded lists of additional pairs leave only \(\exp(O(n))\) discrete choices.
The wedge error is \(o(e^{-t+g/2})\) uniformly, so every tie-free threshold in the given interval separates the two required ranges, including their stated endpoints.
Counting with a free positive threshold covers all \(t\) with one list.
The allowed common choices and the separate lists over \(O(\log n)\) samples give \(\exp(O(n\log n))\).
Finally, for each pattern the compact projections with positive margins exhaust the coefficients admitting a strict regular witness of the original system.
This makes feasibility Borel and allows the indicated ordered enumeration.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0470_v1.md#statement) | Full uniform count, optional sites, sample products and measurability under the stated fixed data and bounds. |
| [Finding](#finding) | [Intersections](../../claims/Yin_C_F0470_v1.md#proof) | Strong recovery and two incoming lines, errors, derivatives and degree bounds. |
| [Finding](#finding) | [Weak arrows](../../claims/Yin_C_F0470_v1.md#weak) | Stable sets, contraction and nonsingular square implicit system. |
| [Finding](#finding) | [Strong arrows](../../claims/Yin_C_F0470_v1.md#strong) | Roots, propagation, both extensions, regularity and discrete counts. |
| [Finding](#finding) | [Strict signs](../../claims/Yin_C_F0470_v1.md#count) | Perturbation, dimension, external component estimate and all cases of (4). |
| [Finding](#finding) | [Records](../../claims/Yin_C_F0470_v1.md#records) | Coordinates, strict tests, threshold margins, sample product and Borel enumeration. |
| [Finding](#finding) | [Graph](../../claims/Yin_C_F0429_v1.md#statement) | Vertex, degree, overlapping cut and small-set assumptions only. |
| [Finding](#finding) | [Two formulas](../../claims/Yin_C_F0429_v1.md#formulas) | Intersections and common extension, rechecked at the new scales. |
| [Finding](#finding) | [Weak edge counts](../../claims/Yin_C_F0429_v1.md#many) | Remaining weak arrows and number of eligible targets. |
| [Finding](#finding) | [Short paths](../../claims/Yin_C_F0429_v1.md#few) | Degree deletion, expansion, ball covering and orientation of propagation. |
| [Finding](#finding) | [BB12, arXiv v4, Theorem 1.1, p. 3](../../claims/Yin_C_F0470_v1.md#bb12) | Uniform degree bound for sign components, statement and applicability only. |
| [Finding](#finding) | [dO14, Theorem 5](../literature/dO14/Yin_U001.md#do14-u001) | Recorded real implicit function theorem for perturbation and local graph dimension. |
