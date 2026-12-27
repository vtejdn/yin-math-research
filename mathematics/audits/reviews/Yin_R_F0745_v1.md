---
author: Yin
---

# Ordered triangular maps, observation and nullity

## Finding

On 2026-12-27T11:48 UTC a separate agent for Yin independently checked the full statement and proof of [the ordered estimate](../../claims/Yin_C_F0741_v1.md#statement) at the [candidate decision](../../claims/Yin_C_F0741_v1.md#decision-ordered-rectangles-candidate).
The reviewer took no part in development and received the fixed candidate, its indicated inputs and review instructions without prior findings, proposer discussion or defenses.
I checked the cited arguments at the interfaces below and found both versions, the example and the nullity consequence valid.
There is no outstanding proof gap at this scope.

The rates and bounds are fixed as in the statement.
For each fixed site set the menu is prescribed independently of its interior pairs.
Uniformity includes choosing the sites, a member of that menu, the observed rows, the channels and the projection after seeing the sample.
It would not cover choosing an unrestricted translation space from the interior data.
The estimate addresses singular samples in Axis B and implies neither eventual invertibility nor Brown measure convergence.

### Pair laws and the Fourier bound

After scaling a triangle by \(\ell^{-C_0}\), its entries are bounded by one and have second moments \(O(1/n)\).
In the trace moment of order \(q=\lceil\ell\rceil\) of its squared modulus, single edges vanish and \(e\) distinct repeated edges contribute \(O(1/n)^e\) on at most \(e+1\) vertices.
The bound \(n(Cq)^{2q}\) divided by \(\ell^{4q}\) is summable.
This norm test stays outside the probability calculation for a fixed center.

The smoothing product at scale \(\sqrt n/\varepsilon\) costs \(\exp(O(|I|p+n))\) by \(\log(1+x^2)\le x^2\) on the radius \(4\varepsilon\) event, even for small \(I\).
For a pair frequency coefficient \(\theta\) including both orientations, the fluctuation bound times \(\|\theta\|\) is at most \(O(\sqrt p\,\ell^{2C}e^{-s/5})=o(1)\).
Conditional Jensen bounds the squared characteristic modulus above by the expected cosine of the difference from a conditionally independent copy.
The offsets cancel, and the expected squared phase difference is \(2\mathbb E(\theta^{\mathsf T}Z')^2\ge 2ce^{-2a_n}\|\theta\|^2\).
Thus the unconditional lower bound suffices, even if some individual conditional laws are degenerate.
Independence is used across pairs after this averaging.

For \(t<u\), the two orientations in the mixed product have constant signs on \(I_t\times I_u\), so expanding the displayed trace gives precisely that product summed over the rectangle.
After deleting within-interval pairs the quadratic form on the specified frequency subspace therefore agrees with the restriction of the block diagonal form with blocks \(\pi_i R_{t(i)}\pi_i\).
With the identity added by Gaussian damping, all eigenvalues are at least one.
Interlacing loses at most \(mp^2\) eigenvalues of the comparison form, each with logarithm \(O(s+v)=O(s)\).
The half logarithm of each remaining factor \(1+ce^{-2a_n}x^2/\varepsilon^2\) dominates \(\log^+(x/\varepsilon)-a_n-O(1)\).
This gives (4) with the claimed growth in \(p\).

### Projections, gains and counting

The two determinant scans each have logarithmic growth at most \(p\log(1+g\ell^{2C}/\varepsilon^2)\).
Every failed comparison in that scan costs more than \(\log 2\).
Approximating the global center once costs \(O(zps)\) in logarithmic cardinality and leaves residual at most \(2\varepsilon\).
For that fixed center each class projection removes at most \(p\) site dimensions.
It preserves the row span inclusion in \(E_0\) and kills the center exactly.
The triangle norm bounds on the two exterior blocks give the two directional forms.
Regularity controls both interior triangles and bounds the sum in (6) by contraction of the site projection.
Consequently (5) and (6) give the claimed min-max comparison on the span of the first \(k\) right singular vectors whenever \(s_k(Y_A^\circ)>0\).

In particular \(s_k(Y_A^\circ)\le C'\ell^{C+C_0+2}(s_{k+a}(\pi_A R_t^{1/2})+\varepsilon)\) loses only \(O(v)\) per positive index, even below the cutoff.
On observed classes the shift leaves the first index free.
The trace hypothesis gives that index logarithmic size at least \(s/20-(\log p)/2\ge s/30\), also for a zero projected input.
In the example without this hypothesis the two columns from \(D,B^+\) on the row line are orthonormal, but the output stays on the first \(k=o(n)\) sites and \(k\le C\rho n\) eventually.

For the second version put \(H=\sum_{t,\sigma}\operatorname{Tr}H_t^\sigma\).
Applying the line bound to each row and using the residual gives
\[
 \ell^{-2C}\le H+\|YD^{\mathsf T}\|_{\rm F}^2
 \le (1+4g\ell^{2C_0+4})H+2\varepsilon^2.
\]
At least one sign carries inverse polynomial mass in \(\ell\).
Every full interval inside the corresponding zero end sees all that mass, from the right for plus and the left for minus.
At most \(\lceil n/m\rceil\) end sites are lost to the boundary interval.
Here the input on the end class vanishes, so the first index supplies the gain without any expansion by one dimension.

For each fixed center and class the removed input component has at most \(p^2\) real coordinates.
Its net and the right orthogonal basis cost \(O(p^2s)\), while the column balls cost at most \(|A|(J_A^*+O(pv))\).
Meshes smaller by fixed powers of \(\ell\) absorb the polynomial factors from combining classes and varying the maps on the norm test.
Representatives can obey the deterministic comparisons and gain counts without using the interior sample.
The bound holds for every fixed menu realization, and the existence events are measurable via finite real matrix inequalities with the logarithmic comparisons expressed as products.
Each discarded interval loses at most \(O(\lceil n/m\rceil ps)\) including the possible gain.
The total loss is \(O(n/\ell^6)\) since \(ps=O(\ell)\).
The remaining costs are negligible compared with \(ns\) in the first version by \(p(v+a_n)=o(s)\) and \(p\rho=o(1)\).
In the second, \(z=0\), \(p\) is bounded and \(\rho s/(v+a_n)\to\infty\), so even after discarding intervals the exponent has order \(-\rho ns\).
Both bounds are summable under arbitrary coupling.

Imposing the two end blocks costs at most \(2pb\) dimensions.
In a remaining space of dimension \(d>b\) the normalized Gaussian choice gives row bound \(3\sqrt{2p\ell/d}\le\ell/\sqrt n\) eventually since \(\rho\ell\to\infty\).
For the auxiliary substitution, projection onto \(k-1\) output dimensions has a kernel on the amplified \(k\)-plane.
On a unit vector there the unprojected norm is at most \((1+\sum_{j,\sigma}\|U_j^\sigma\|)s_k(M_E)\), proving the test with both signs under the stated polynomial bounds.

The cited local arguments supply the needed inputs.
I found no missing substantive source at this scope and used no earlier review verdict.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0741_v1.md#statement) | Both estimates, the example, nullity and auxiliary substitution. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0741_v1.md#argument) | Triangle norms, pair frequencies, cross terms and determinant bound. |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_F0741_v1.md#comparison) | Regular intervals, projection of the center and both sources of gain. |
| [Finding](#finding) | [Nets](../../claims/Yin_C_F0741_v1.md#nets) | Uniform representatives, entropy, summability and kernel reduction. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Scope of singular evaluations only. |
| [Finding](#finding) | [Pair records](../../claims/Yin_C_F0738_v1.md#statement) | Independence, unconditional fluctuation covariance and rates. |
| [Finding](#finding) | [Conditional difference](../../claims/Yin_C_F0738_v1.md#clip) | Conditional copies without clipping. |
| [Finding](#finding) | [Fixed input](../../claims/Yin_C_F0733_v1.md#fourier) | Moment bound, smoothing and Gaussian integration with growing dimension. |
| [Finding](#finding) | [Logarithms](../../claims/Yin_C_F0733_v1.md#comparison) | Singular value comparison at the cutoff. |
| [Finding](#finding) | [Input nets](../../claims/Yin_C_F0733_v1.md#nets) | Dyadic bins, column coverings and deterministic restrictions. |
| [Finding](#finding) | [Nullity](../../claims/Yin_C_F0733_v1.md#nullity) | Gaussian vector and amplified real plane test. |
