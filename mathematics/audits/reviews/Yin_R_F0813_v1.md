---
author: Yin
---

# Small connected sets in the centered Bernoulli comparison

## Finding

The sufficient condition in [Yin_C_F0809_v1](../../claims/Yin_C_F0809_v1.md#statement) **is valid**, including the changed system, (J), the algebraic verification and the reduced observation variant.
I found no gap requiring repair in this version.
The conclusion concerns the stated fixed realization with the Moore–Penrose convention at every size.
The kernel conditions remain hypotheses for general centered Bernoulli pencils.

An isolated agent for Yin independently reviewed the full candidate of 2026-12-27T19:33 at 2026-12-27T19:38 UTC.
I took no part in development and received the candidate and the scope of its mathematical inputs without prior findings on the candidate, proposer discussion or defenses.
I checked the argument against the indicated Axis B question and the fixed inputs below, using the established comparison results at their stated interfaces.
This review does not certify the entire Task or independently reprove the earlier comparison theorems.

### Simultaneous graph estimates

After the union over \(S\), each of the two incidence failure bounds is at most
\[
                [C(s/n)^9 d^{20}]^s
\]
eventually.
For exterior collisions, disjoint pairs mean disjoint colored edges, even when two colors join the same sites.
The bound is at most \(n^{-3s}\) below \(\sqrt n\) and at most \(e^{-s t_n}\) above it in the stated range, since \(\log(2+d)=o(t_n)\).
For a connected set, a tree in \(G^2\) costs at most one extra vertex per edge when realized in \(G\).
On \(r\le 2s\) enlarged vertices the colored tree count including the probability of its edges is bounded by \(n\exp(O(s\log(2+d)))\), including the choice of the original set.
The low degree tests can discard all edges inside this enlargement.
For a specified site and color the remaining binomial lower tail through 400 is bounded by \(e^{-(1-o(1))d}\sum_{a=0}^{400}(C d)^a/a!\).
These tests use mutually disjoint edges outside the tree, so specifying a quarter of the original set costs at most \(e^{-ds/8}\) eventually.
The remaining choices and the sum over \(r\) still leave \(n e^{-ds/16}\), summable from \(s=L_n\).

Distinct components in \(G^2\) cannot share an exterior neighbor, so the count of unusable incidences applies separately on each component.
The surviving fraction on a large component is at most \(1/4+50/400<1/2\).
Deletion only splits or shrinks components.
The one-step growth bound iterated at fixed radius gives \(O(a'_n(1+t_n+d)^R)=o(n)\) by padding smaller sets.
All these estimates hold for the sample-dependent sets of the proof.

### Equations on the physical solutions

Both signed blocks use the same real symmetric entries.
The stable input ideal is spanned by the products \(\mathcal T N_j\) with \(j>0\), and also contains \(\mathcal T N_0\).
Thus the rows of the positive-letter \(D_j\)'s span all coordinates of \(N_*\mathcal V\), with a uniformly bounded right inverse for this spanning map on regular compacts.
The downward induction in the finite expansion removes the forcing at each substitution by \(H P=0\).
It yields a fixed polynomial acting on the centered letters in (4).

The atom separation exceeds \(2n^{-4}\) eventually.
Hence the capped masses in the two-quantile argument sum to \((n-1)\lambda_n/n\) per site and letter.
There are no diagonal exceptions.
The selection by minors uses \(n/a'_n=n^{o(1)}\) and the cleared stack minors still have degree \(O(n)\).
This gives a single \(E\) on the retained levels for all row evaluations.
The [signed probe convention](../../claims/Yin_C_F0655_v1.md#polynomials) uses each independent Gaussian column once, with ordinary transpose when its role changes.
Projecting away the actual rectangles from \(E\) costs at most one dimension per site and letter, even with the dense subtraction.
The probe lower bound survives the \(\exp(o(n))\) possible sets by conditioning on the arrays before selection.
This checks both bounds of (7) without imposing sparsity on the centered entries.

In (8) the common term is \(+D_c\sum_h Y_h\) on the right, with \(+D_c Y_i\) on the left.
A single row outside \(N_1(E)\) controls the former.
A private edge isolates exactly one unknown \(D_jY_h\) at its exterior endpoint.
Recovering all colors costs only a polynomial factor per round, hence \(\exp(O((\log n)^2))\) overall.
Disjoint first neighborhoods of the final components isolate the full rectangular systems, including exterior equations.
Projecting away their kernels gives (9), since \(w_n+O((\log n)^2)=o(g)\) and summing over at most \(n\) components costs at most a polynomial.
The exact cancellation in (6) concerns \(\mathcal D(W)\), which can have dense output even on a single component.
On the bounded part its polynomial norm leaves room for (10).
For \(M(\rho)=0\) the entire bounded part vanishes.
Duality in the maximum norm therefore gives one coefficient list for the whole stack, with the claimed sum of moduli.

### Joint cancellation and reduced observations

Project all observations off the neighborhood of the entire union.
On at most \(b\) components whose images span the total image, (J) makes this projection a well-defined linear function of the sum of the \(C_T\) values with norm at most \(e^{w_n}\).
For one further component subtract a representative on the spanning list and apply (J) to this difference.
The smaller test union gives at least the required output coordinates.
The same linear function then works on every component, including the zero-image case, with no accumulation of constants.
Equation (8) controls its argument after subtracting the bounded part in (9).
A failure of the zero-sum implication gives precisely the formal homogeneous solution described in the candidate.
Realization by a physical stack is a separate question.

For (11) the common term and the deletion argument apply independently to the chosen list.
On a final component, every exterior input to its principal equations is controlled.
Thus (12) bounds \(D'v_i\) on that component even if the remaining coordinates are uncontrolled.
The full rectangular option follows by disjointness of first neighborhoods.
Any other terms still have to meet (10).

### Algebraic bounds

The primitive element argument applies over \(\overline{\mathbb Q}(z)\) by finite separability in characteristic zero.
I used the source identification in [the field calculation](../../claims/Yin_C_F0423_v1.md#curve), Hungerford V.6.15(i), pp. 287–288, without a new audit of the textbook proof.
Only finitely many fixed constants enter the minimal polynomial and the coordinate expressions.
Adjoining them to the changing number field leaves bounded degree.
For rational \(p_j=r/s\), clearing \(n r(s-r)\) suffices for both \(s/\sqrt{n r(s-r)}\) and \(r/\sqrt{n r(s-r)}\).

A maximal nonzero minor has order \(O(\log n)\), also for a bounded list augmented by the common sum rows.
Its cleared numerator has degree \(O(\log n)\) and logarithmic conjugate bounds polynomial in \(\log n\), including the factorial in the determinant.
The multiplication determinant is nonzero because the numerator is invertible in the field.
After polynomial clearing, the algebraic integer norm of its leading coefficient gives the reciprocal lower bound of the same logarithmic order.
The root disks cost at most \(\exp(O((\log n)^2)-2n^{1/4})\) times a polynomial in \(\log n\) in area.
Outside them the logarithmic loss from all roots of any one polynomial is \(o(n^{1/3})\).
The Vandermonde product, bounded other branches and scalar clearings give the same loss for the chosen minor.
Higher minors vanish identically, so the exterior power estimate and the polynomial norm bound control the smallest positive singular value there.
Rank zero gives zero pseudoinverse.
A generic kernel inclusion specializes wherever the rank is retained and the coefficients are regular, by vanishing of the enlarged minors.
This justifies (J) via the augmented equations and (12) under the corresponding algebraic bounds on the system being tested.

### Comparison on the original samples

For the changed pencil, projection onto the outer cokernel removes the border from a pure middle drive, and the opposite transversality does the same for transpose drives.
The two shears have determinant one.
Each of the three corrections to the middle inverse has a factor \(Z_L\) on the left or \(Z_R\) on the right, so the level-independent exclusions annihilate it at cost \(O(k)=o(n)\).
Identical middle changes on the two systems preserve the original cutoff.
No estimate on the shear norms enters the proof.

The extra disk losses are simultaneous before taking sections.
Bounded overlap bounds the summed area of rejected disks by a constant times the bad area divided by the fixed allowed fraction.
The representation cost from (10) after stable factorization is below \(e^{g/1000}\) eventually.
Its \(o(n)\) missing centers fit the prescribed-coordinate tolerance for each normalized row after the packet parameters are fixed.
The representing coefficients never enter the kernel equations.
The mixed subtraction therefore retains its original second tests, and the [signed disk selection](../../claims/Yin_C_F0655_v1.md#selection) needs no enumeration of exceptional sets across corners.
Integrating the joint \(n^{-6}\) bound still permits the polylogarithmic probe count and the area threshold \(n^{-2}\).
Only eventual validity on the original samples is needed for the auxiliary tests.

At \(d\ge8\log n\) the smaller mass is at least \(8\log n/n\), so the signed comparison applies with the proposed parameters.
The empty list has no inverse remainder.
Intersecting the two subsequence events gives the full sequence under arbitrary coupling.
The comparison retains algebraic multiplicity, weights \(1/(mn)\), normalized free trace and the affiliated inverse.
The centered logarithmic kernel bound and bounded convergence give the asserted finite local powers, norm moments and weak convergence of the means.
I found no missing substantive source input at these interfaces.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Proposition](../../claims/Yin_C_F0809_v1.md#statement) | Centered arrays, fixed realization, all sizes and all stated modes. |
| [Finding](#finding) | [Deletion](../../claims/Yin_C_F0809_v1.md#graph) | Colored counts, connected sets, neighborhoods and all deletion rounds. |
| [Finding](#finding) | [Local test](../../claims/Yin_C_F0809_v1.md#test) | Original and changed systems, polynomial observation and (3)–(6). |
| [Finding](#finding) | [Physical solutions](../../claims/Yin_C_F0809_v1.md#peel) | Full derivation of (7)–(10) and common coefficients. |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_F0809_v1.md#transfer) | Disk losses, matched directions, singular samples and spectral limits. |
| [Finding](#finding) | [Joint test](../../claims/Yin_C_F0809_v1.md#joint) | Bounded lists, obstruction in the reduced system and augmented equations. |
| [Finding](#finding) | [Algebraic estimates](../../claims/Yin_C_F0809_v1.md#algebraic) | Changing constants, multiplication determinant, exclusions and singular bounds. |
| [Finding](#finding) | [Reduced observations](../../claims/Yin_C_F0809_v1.md#shorter) | Principal and rectangular alternatives, including the remaining obligation in (10). |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Moore–Penrose evaluation at singular sizes and free limit only. |
| [Finding](#finding) | [Signed comparison](../../claims/Yin_C_F0659_v1.md#statement) | Large degrees, normalizations and modes. |
| [Finding](#finding) | [Physical slots](../../claims/Yin_C_F0659_v1.md#slots) | Original forces and border transversality. |
| [Finding](#finding) | [Flag](../../claims/Yin_C_F0628_v1.md#statement) | Strict classes, regular levels and free hypotheses. |
| [Finding](#finding) | [Empty comparison](../../claims/Yin_C_F0627_v1.md#assembly) | Constant classes only. |
| [Finding](#finding) | [Border identity](../../claims/Yin_C_F0660_v1.md#statement) | Outer hypotheses and changing equations. |
| [Finding](#finding) | [Middle bases](../../claims/Yin_C_F0660_v1.md#bases) | Common middle coordinates, determinant and compressed inverse. |
| [Finding](#finding) | [Changed transfer](../../claims/Yin_C_F0660_v1.md#options) | Reproduction with the same masked probes. |
| [Finding](#finding) | [Signed ideals](../../claims/Yin_C_F0653_v1.md#flip) | Combined selectors and products in (S4)–(S5). |
| [Finding](#finding) | [Factorization](../../claims/Yin_C_F0657_v1.md#forcing) | Spanning by the positive letters. |
| [Finding](#finding) | [Graph growth](../../claims/Yin_C_F0800_v1.md#graph) | Fixed radii on the graph of successes. |
| [Finding](#finding) | [Capped masses](../../claims/Yin_C_F0800_v1.md#conditions) | Concentration and parameter choices. |
| [Finding](#finding) | [Expansion](../../claims/Yin_C_F0800_v1.md#paths) | Stable powers and forced equations. |
| [Finding](#finding) | [Quantiles](../../claims/Yin_C_F0800_v1.md#quantile) | Two order statistics without a support hypothesis. |
| [Finding](#finding) | [Minor selection](../../claims/Yin_C_F0800_v1.md#selection) | Common sites and degree bounds on each disk. |
| [Finding](#finding) | [Projected probes](../../claims/Yin_C_F0801_v1.md#projected) | All-site force control and duality. |
| [Finding](#finding) | [Matching](../../claims/Yin_C_F0800_v1.md#matching) | Reproduction, center losses and transfer to the true evaluation. |
| [Finding](#finding) | [Coordinate estimate](../../claims/Yin_C_F0635_v1.md#statement) | First kernel test with row-dependent failures. |
| [Finding](#finding) | [Mixed derivatives](../../claims/Yin_C_F0636_v1.md#statement) | Unchanged common equations, deletions and ordered cancellation. |
| [Finding](#finding) | [Disk integration](../../claims/Yin_C_F0637_v1.md#heights) | Joint failure estimate with eventual tests. |
| [Finding](#finding) | [Field computation](../../claims/Yin_C_F0423_v1.md#curve) | Primitive element and multiplication on the power basis. |
