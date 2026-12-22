---
author: Yin
---
# Independent review of the scalar minimum and finite corners for infinite weights

## Finding

At 2026-12-22T09:46 UTC I found that the [argument of C1267 v1](../../claims/Yin_C_A1267_v1.md#argument) establishes its full [statement](../../claims/Yin_C_A1267_v1.md#statement).
I inspected Git blob `7fcb42ba8f24829b0f2df611198493b8e952d1f7` for Yin as an isolated agent who took no part in developing the proof.
I formed my initial findings from the statement, argument and necessary inputs before reading the assessment rows and the earlier reviews of the inputs.
This finding concerns the Claim alone.

### The two correction masses

Semifiniteness of \(\psi\) allows the minimizing trace in C1265 to be chosen semifinite when \(D\) is finite.
By C1256 its bounded coordinate is a scalar \(s\) with \(0\le s<1\), so its density is the finite scalar \(t=s/(1-s)\).
The choice \(s=0\) gives the zero trace even when \(\tau(1)=\infty\).

For any such \(t\), a finite correction on the first side must dominate \(\varphi(p)-t\tau(p)\) on each finite-trace subprojection \(p\) of the upper cut.
On the lower cut the other correction must dominate \(t\tau(q)-\psi(q)\) for such \(q\), where \(\psi(q)\le t\tau(q)<\infty\).
These differences are the values of the respective positive parts on the subprojections by the support calculation in C1265 (6).
The subprojections need not commute with the densities.
Normality and exhaustion of each cut give the two lower bounds separately.
Each finite tail mass gives a bounded normal positive functional attaining its bound by the corresponding scalar inequality.
This proves the minimum formula, since any finite total would also force finite \(D\).

With \(B=LA\), zero gives the total mass and \(t>0\) gives the two tails at \(b=t\) and \(a=t/L\), the latter multiplied by \(L\).
The inverse choice \(L=b/a\) is finite and at least one.
Thus C1265 gives exactly the four equivalent conditions of C1264, with monotonicity on positive elements reserved for the trace criterion.

### Factor examples

Every nonzero spectral projection has usual trace at least one.
This forces the upper excess of finite integral to be bounded, and the lower excess bounds the rank below \(a/2\) by twice its integral divided by \(a\).
Conversely one can take \(a=\epsilon\) and \(b\ge\max(\epsilon,\|A\|)\).
For the diagonal \(j\), finite mass of a projection forces finite rank, and the basis formula for the truncated densities gives precisely the form domain condition.
Finite sums and intersections of these finite-dimensional subspaces remain in the domain, although the upper bound on the density fails.

In the paired example each tilted line contributes \(2^{1-j}/(1+2^{-2j})\), and together with the first coordinate line it spans the block.
The increasing exhaustion has finite costs at each step and eventually contains each block.
At each odd step the compression of \(p\) on the new line is half the line projection, whose weight is \((2^{-j}+2^j)/2\).
This gives denominator four for the compressed positive element and eight for the squared mark.
Both odd subsequences diverge while the even values tend to one.

In type \(\mathrm{II}_\infty\) the trace is infinite on the unit and faithful on every nonzero piece.
Semifiniteness and repeated splitting of a finite-trace projection give arbitrarily small positive traces because no nonzero projection is minimal.
The summable bounds on the selected pieces leave infinite trace on the complement.
Positive values on all pieces and the absence of an infinite spectral part give faithfulness and semifiniteness in both examples.
The two unbounded sequences of values for the first density and its inverse occur on nonzero projections, while the sum of the two tail integrals at one is finite.
For the second density the upper contribution on \(e_j\) is eventually \(j+(1-b)\tau(e_j)\ge j/2\) for each fixed \(b\).

In type III the isometry with proper range gives infinitely many orthogonal translates of its nonzero defect.
Choosing one vector state in each translate ensures infinite mass before maximal extension.
Maximality forces the supports to sum to one, and vanishing of a positive element under every state in the family forces its square root to vanish on every support.
The sum is normal by taking suprema over finite sets and increasing positive nets in either order.
The weight of a finite sum of supports equals their number, so C1264 gives semifiniteness even for an uncountable family.
Semifiniteness gives \(z=1\) in C1265 (3), excluding every infinite-mass weight from the test.
For a normal semifinite trace the comparison error against itself is zero, so its mass and hence the trace vanish.

### Projection data

The counting integral and each perturbation are normal by finite partial sums and semifinite by the same initial intervals.
Counting measure gives monotone recovery by traciality.
The perturbation disappears eventually on each finite set and leaves every infinite set at infinite mass, yet adds one on the specified summable sequence.
For the last example the kernel of a sum of positives is the intersection of their kernels, so finite rank of the sum is equivalent to finite rank of both terms.
This verifies additivity of the modified weight, including infinite values.
All projection values agree with the trace, while the finite truncations of the diagonal increase to an operator of infinite modified weight with truncation values tending to one.

### Inputs and attribution

I checked the cited interfaces and arguments of C1256, C1264 and C1265 against the independent coverage of [R1207](Yin_R_A1207_v1.md#finding), [R1215](Yin_R_A1215_v1.md#finding) and [R1216](Yin_R_A1216_v1.md#finding).
For each input, restoring the initial selector and excluding the later decision reproduced the reviewed blob hash.
I found no unresolved attribution in the uses here.
I checked the external statements and applicability without re-auditing the original proofs.

Hiai's lectures, arXiv v1, [p. 5](../../literature/pdf/Hia20--arxiv-v1.pdf#page=5) and [pp. 63–64](../../literature/pdf/Hia20--arxiv-v1.pdf#page=63), give the type and trace conventions, normality, integration and the usual trace.
For comparison, [Theorem 9.7 and the following discussion](../../literature/pdf/Hia20--arxiv-v1.pdf#page=87) give the unique affiliated density for a faithful normal semifinite weight relative to a faithful normal semifinite trace, with the convention for \(P(M)\) on [p. 71](../../literature/pdf/Hia20--arxiv-v1.pdf#page=71).
The scalar reduction here uses C1256, which also handles the zero trace.

In Blackadar's author revision of 8 February 2017, [III.2.2.25–28, pp. 272–273](../../literature/pdf/Bla06--author-2017-02-08.pdf#page=280), the orthogonal support construction applies to the normal states chosen here.
The opening sentence of III.2.2.28 says “normal linear functionals”, a term encompassing the entire predual on [p. 261](../../literature/pdf/Bla06--author-2017-02-08.pdf#page=269).
The construction uses positivity as in the preceding support discussion, and the proof in C1267 explicitly ensures it.
[Halpern, Kaftal and Zsidó, pp. 81–82](../../literature/pdf/HKZ91.pdf#page=2) and [Theorem 1, p. 120](../../literature/pdf/HKZ91.pdf#page=41) concern the lattice of finite-weight projections for a faithful semifinite normal weight on a \(\sigma\)-finite algebra.
The diagonal example lies in that setting and supplies the separation directly.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1267_v1.md#statement) | Scalar minimum and tail criterion, all three infinite types, counting measure and both limitations of projection data. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1267_v1.md#argument) | Whole argument including the two correction bounds, endpoint cases, spectral constructions, support family and compression costs. |
| [Finding](#finding) | [C1265](../../claims/Yin_C_A1265_v1.md#decision-reviewed-trace-comparison) | Semifinite optimizer, cut estimates, finite ideal criterion, defect translates and type III error. |
| [Finding](#finding) | [C1256](../../claims/Yin_C_A1256_v1.md#decision-reviewed-bounded-densities) | Densities, scaling, endpoint tests and centrality for traces. |
| [Finding](#finding) | [C1264](../../claims/Yin_C_A1264_v1.md#decision-reviewed-corner-convergence) | Four equivalent conditions, unscaled mark costs, supports, finite exhaustions and monotone trace test. |
| [Finding](#finding) | [Hia20 U001](../literature/Hia20/Yin_U001.md#examples-and-types) | Infinite types, faithful normal semifinite reference trace, usual trace and integration. |
| [Finding](#finding) | [Blackadar III.2.2.28](../../literature/pdf/Bla06--author-2017-02-08.pdf#page=281) | Mutually orthogonal supports of positive normal functionals, specialized to states. |
| [Finding](#finding) | [Halpern, Kaftal and Zsidó](../literature/HKZ91/readme.md#unaudited-discovery-overview) | Attribution of the projection lattice question only. |
