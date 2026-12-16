---
author: Yin
---

# Independent review of first returns and singular value thresholds in torsion-free groups

## Finding

At 2026-12-16T02:22 UTC I concluded for Yin that the full [C735 v1 candidate](../../claims/Yin_C_A0735_v1.md#decision-initial) of 2026-12-16T02:19 UTC, Git blob `fbc77fa23d5f2e6de5ae1df3c5c1087011f789c8`, proves its [statement](../../claims/Yin_C_A0735_v1.md#statement).
I was a separate reviewing agent with no role in development or repair.
I received the fixed input and scope without the development discussion, drafts, defenses or a prior review of this candidate.
I formed and reported my initial findings from the candidate, the two contracts and the supporting mathematics before consulting the independent findings linked below for unchanged inputs.

The assumption throughout is failure of [complex strong Atiyah](../../tasks/Yin_T_A0001_v1.md#contract) for torsion-free groups.
It permits one to fix the group \(P\) and a rational expression for a half-trace projection before any choices of circuit, period or threshold.
Indeed [C414 (4)](../../claims/Yin_C_A0414_v1.md#a-computable-list-of-expressions-for-projections) has a selected index in this case, including for a rectangular complex witness of irrational nullity, as checked in [R356](Yin_R_A0356_v1.md#fixed-word-problem).
The conclusion gives the conditional comparisons and equivalences for torsion-free groups with the summed trace and zero omitted.
It decides neither the failure hypothesis nor the existence of the bounds in [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract).

### First returns and the row

On each joint pattern the successive tests by \(p_0\) along the positive \(V\)-orbit run through all \(m\) coordinates, in reverse cyclic order and with multiplicity.
The number \(k\) of ones is invariant.
On \(k=0\) compression by \(p_0\) kills the return, regardless of the inverse on that sector.
On \(k>0\) the product of \(m\) successive failed tests vanishes, so the inverse is the finite geometric sum.
Starting at a one, its first surviving return advances by some \(j\) between one and \(m\), acting exactly by \(V^j\).
There are precisely \(k\) positive returns up to and including step \(m\), even if the pattern repeats earlier.
Thus \(R^k=V^m\) on this marked subspace.
Since \(V^m\) commutes with the tests and the shift, a solution of \(R\xi=V^m\xi\) there is fixed by \(V^{m(1-k)}\).
For \(k>1\) square summability on infinite orbits forces \(\xi=0\).
For \(k=1\) the whole marked subspace solves the equation.
This proves (5), including \(m=1\).
The difference \(H=R-V^m p_0\) satisfies \(H=Hp_0\), so the meet in (4) equals \(p_0-H^\dagger H\) and costs a fixed expression.

Both rotations have infinite order by projection onto \(\mathbb Z^2\), and their commuting permutation actions preserve the product trace of the sites.
The first use of (5) has probability \(\delta=2^{-m}\) on each independent row.
For \(b\ge1\) this lies in \([1/(2b),1/b]\), including \(\delta=1/2\) for \(b=1\).
Monotonicity up to \(1/b\) and \((1-1/(2b))^{b-1}\ge1-(b-1)/(2b)\) give (6).
The second use selects one row and its distinct translates are orthogonal.

On their sum the backward shift cut at \(E_{b-1}=S^{-1}E_0 S\) has zero \(b\)-th power even with weight \(f\).
The endpoint \(E_0\) keeps precisely paths starting at \(E_j\) of length \(j\) for \(0\le j<b\).
In the product with the adjoint, \(E_0 S^{i-j} E_0=0\) for distinct indices in this range, leaving
\[
 E_0\sum_{j=0}^{b-1}f^j Q Q^*(f^*)^j.
\]
This is the product of \(E_0\) with the output Gram operator of the row in (3).
Polar decomposition gives the same positive spectral counts for the two Gram operators of the row, using summed traces.
The independent factor contributes exactly \(\tau(E_0)\), and the complement contributes only zero.
There is no commutation assumption on the two bounded inputs, and all added scalar coefficients lie in every conjugation-stable subfield of \(\mathbb C\).

### Ordered products and group labels

For (7) let \(N=(1-E_0)S W\).
On the indicated sector \(N^b=0\), since \(W\) preserves the positions.
This is multiplication in the affiliated ring, where the geometric sum is an actual inverse of \(1-N\) on that sector.
For \(0\le j<b\), the transported instructions give \(N^j E_0=S^j E_0 W_{j-1}\cdots W_0\), with empty product at zero.
After the final instruction only \(j=a-1\) reaches the endpoint, proving (7) also when \(a=b=1\).
The return shift undoes the entire transport, including any action on another coordinate.

With shift \(ST^{-1}\), the outer position starting at \(j\) is \(j-i\) modulo \(t\) at step \(i\).
Of the first \(t\le M\) instructions only step \(j\) applies \(sv\).
Thus left multiplication by \(s^{-t}\) gives \(s^{-t}s^{t-j}v s^j=s^{-j}v s^j\) with no interchange of \(s\) and \(v\).
Each of the lists \(a_j\) and \(u_j a_j\) projects onto the given free basis of the new free factor, so projection restricts to an isomorphism on each generated subgroup.
The two cyclic permutations can therefore use successive HNN extensions even when the subgroups overlap.
The second computed label times the adjoint of the first gives \(u_j\) on \(E_0F_j\).
This use of the product calculation of C599 requires neither finite-order shifts nor a divisibility condition on the two periods.

### Weighted layers and the threshold

Alternation of the centered symmetries in the free product gives \(\tau((rs)^j)=0\) for every nonzero integer \(j\).
Thus \(rs\) has Haar distribution and \(B^2=(2-(rs)^2-(rs)^{-2})/4\) has the distribution of \(\sin^2\theta\) for a uniform angle, with support projection one and norm at most one.
Conjugation by \(r\) negates \(B\), so \(U\) interchanges the bits and \(|B|\) preserves them.
The conjugate \(D_0UD_0^{-1}\) acts by \(B\) on \(p\) and \(B^{-1}\) on \(1-p\), verifying (9) with an affiliated inverse.
In distinct bit coordinates all these operations commute.
Thus \(D_*\) is an injective positive contraction on the whole space.
The middle product \(p_* U^x U^y p_*\) vanishes for \(x\ne y\) and equals \(p_*\) otherwise.
The diagonal units partition the identity and have trace \(1/D\) by the independent half projections.
The direct product with \(G\) gives the claimed factor \(1/D\) for the summed matrix trace.

The successive conjugates in \((V\sigma)^d\sigma^{-d}\) spell \(w_y\) in order on \(e_y\) with \(p_i\) denoting bit one.
Distinct words leave nonidentity separators between successive runs of \(x\) in a reduced product of the \(w_y x w_y^{-1}\).
Projection to the free factor therefore detects freeness also after left multiplication by the specified \(g_y\).
Both subgroups intersect \(K\times\langle z\rangle\) trivially and centralize it, so their isomorphism extends by the identity there.
Conjugation by \(h\) fixes all \(e_y\), giving exactly the desired list after multiplication by \(C^*\).
The difference of the two lists on a site is \((z-1)\epsilon_y g'_y\).
The element \(z-1\) is invertible in the affiliated ring since \(z\) has infinite order.
These identities persist under the later list extensions by base injection.
Cyclic reduction and the growing lengths of the positive powers exclude torsion outside conjugates of the base in every HNN step.
Direct products, free products and the indicated extensions by free abelian groups preserve torsion-freeness as well.

Applying (7) for \(d\le M\) computes both the common word operator and, with the squared instruction in (9), \(D_*^2\).
Reading \(\sigma^i\) implements the conjugated flip at the required bit.
Both diagonal terms commute with \(D_*\), so their combination with the flip represents \(D_*\Phi(L_{l,j})D_*^{-1}\) even when both terms occur on one input.
Once the marks are constructed, the position tests, the two shifts \(S,T\) and the data labels commute with the projection onto the joint sum of the allowed positions.
Relative inverses restrict to reducing summands by uniqueness on the supports.
The inner endpoint factors ensure that \(E_0\) reduces the completed instructions, which on \(E_0F_j\) have exactly the prescribed data entries.
The outer use of (7) multiplies them in order and the intermediate similarities cancel.
Right multiplication by \(D_*^2\) changes the final inverse to \(D_*\).
Compression to \(E_0F_0\) therefore gives the bounded expression (10), with no estimate of the inverse norm needed.

Left multiplication by \(D_*\) preserves the kernel and cannot increase the squared norm of any output.
The subspace comparison on \([0,u]\) thus survives subtraction of the full zero mass even at an atom at \(u\).
Applying this to the adjoint gives the right multiplication inequality by polar decomposition.
The independent positions have joint trace at least \(1/(16Mt)\), giving exactly the asserted comparison after the factor \(1/D\).

There are five colors, two diagonals per color, two group lists per diagonal and one bit choice per color.
Every varying power used as a label is a group element.
The finite graph construction of C516 thus has fixed syntax.
For a relative inverse on input \(v\), the equations \(y=a^*w\) and \(a^*(ay-v)=0\) impose the initial support and the required image, with an auxiliary witness throughout that support.
Clearing denominators in the equations preserves their kernel and leaves the appended output selector unchanged.
Restriction to the equation kernel retains the full kernel of the stacked matrix, even with nonunique witnesses.
C516 (1) gives the comparison at \(u/\sqrt{1+u^2}\le u\).
Padding by zeros and taking the subgroup generated by the marking preserve all positive counts.
Thus one square integral template and one marking for each input work simultaneously for all \(u>0\).

### Circuits and determinant class

Each gate or output use has its own copy, at most \(2s+k\) in total.
The triangular definitions give size at most \(2k+3s\), at most three terms at either end and a graph retaining the entire kernel while only increasing input norms.
This covers repeated outputs, zero gates and unused inputs.
The sparse convention needs only identity padding.
At most four conflicts per edge suffice for five matchings, completed by zero weights.
Alternating around each even cycle of paired input and output vertices, including parallel edges, splits the problem into two permutations on \(d-1\) bits.
The outside layers and the one-bit base case give \(2d-1\) layers, with input weights in the rightmost layer.

Nonnegative integration applies at infinite loss too.
From \(D\le2n\) the multiplier is at most \(32nt\max(d,t)\), hence at most \(128nd^2\) for general circuits and \(32nd\) for one layer, including \(n=1\).
Unbounded ratios therefore force unbounded loss on the same integral template.
If all these losses are finite one can select evaluations with loss at least \(4^j\).
The weights \(2^{-j-2}\) in C448 (7) then force divergence on one finitely generated torsion-free group despite the fixed finite subtraction.
An infinite evaluation already suffices.
For a divergent matrix with \(N\) inputs and nullity \(\alpha\), C461 supplies a supplement of nullity \(N-\alpha\).
The \(N\) fresh rows remove exactly that combined nullity \(N\), retaining at least the original punctured mass through \(u\) in the injective Gram matrix for \(0<u\le1\) since \(u^2\le u\).
Taking the support subgroup preserves the conclusion.
The positive logarithmic part is finite for every bounded matrix considered here.
Conversely every integral matrix has a finite circuit by expanding signed coefficients, so even the sparse uniform bound implies individual finiteness via the same reduction.

### Source coverage

I found no unresolved substantive dependency or attribution issue for these uses.
I checked [Diekert and Weiß, arXiv v3, pp. 22–25](../../literature/pdf/DW13--arxiv-v3.pdf#page=22), especially Corollary 3.9, Example 3.12 and Remark 3.13 for base injection and reduced words.
In the source relation \(y^{-1}ay\), take \(y=h^{-1}\) for the diagonal lists and \(y=s\) for the cyclic permutations.
I checked [Jaikin-Zapirain, pp. 476–479](../literature/JZ19/Yin_U001.md#regular-closure-definitions), especially Propositions 3.2 and 3.4 for relative inverses in the proper regular ring and their finite iteration.
The finite labels allow restriction to a countable subgroup for these operations, since right cosets give copies of each operator and its supports.
I accept these established inputs at the indicated statements and applications without a full review of the original proofs.

For attribution I checked [Leiserson, Lecture 17, §3, Theorem 4, pp. 17-3 to 17-4](../../literature/pdf/Lei03.pdf#page=3) for permutation routing and [Lück, 2002 manuscript, pp. 73–74](../../literature/pdf/Luc02--book-manuscript.pdf#page=86), Definition 2.1 and Lemmas 2.2–2.3 for the group variational comparison at nonnegative parameters.
C482 and C448 give the exact layer count and finite tracial comparison locally.
I checked [Lück, arXiv v2, pp. 22–23](../literature/Luc22/Yin_U001.md#luc22-kernel-removed-determinant), using Definition 14.11 on nonnegative parameters and \(0+\) in Definition 14.14.
The review concerns these uses and the fixed proof of C735 only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0735_v1.md#decision-initial) | Fixed candidate of 2026-12-16T02:19 UTC and the selected inputs at their actual uses. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0735_v1.md#statement) | All hypotheses and conclusions (1)–(3), both size conventions, arbitrary permitted layer lengths, uniformity, coefficients and logarithmic consequences. |
| [Finding](#finding) | [Returns](../../claims/Yin_C_A0735_v1.md#one-position-per-period) | Equations (4)–(6), both uses of first return, the scalar row in (3) and torsion-freeness. |
| [Finding](#finding) | [Products](../../claims/Yin_C_A0735_v1.md#ordered-products-and-varying-lists) | Affiliated transport, simultaneous shifts, free lists and all cases of (7)–(8). |
| [Finding](#finding) | [Contractions](../../claims/Yin_C_A0735_v1.md#a-contraction-on-each-side) | Equations (9)–(10), full support, both list constructions, reducing sectors, trace, thresholds and integral graph. |
| [Finding](#finding) | [Circuits](../../claims/Yin_C_A0735_v1.md#general-circuits) | Routing, estimates, both directions of the equivalences and the injective Gram implication. |
| [Finding](#finding) | [C491](../../claims/Yin_C_A0491_v1.md#argument) | Half projection, bit similarity, HNN normal forms and diagonal lists as in [R433](Yin_R_A0433_v1.md#finding), with removal of the cutoff checked here. |
| [Finding](#finding) | [C599](../../claims/Yin_C_A0599_v1.md#two-cyclic-coordinates-and-the-product-formula) | Cut product, free bases and weighted layers as in [R547](Yin_R_A0547_v1.md#finding), with new shifts and affiliated entries checked here. |
| [Finding](#finding) | [C482](../../claims/Yin_C_A0482_v1.md#reduction-to-three-terms-in-each-row-and-column) | Circuit elimination, five matchings and binary routing as in [R424](Yin_R_A0424_v1.md#fixed-word-matrix-finding). |
| [Finding](#finding) | [C516](../../claims/Yin_C_A0516_v1.md#regular-closure-and-scalar-extension) | First bound in (1), graph equations and rational clearing as in [R459](Yin_R_A0459_v1.md#finding). |
| [Finding](#finding) | [C448](../../claims/Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold) | Dimension comparison and fixed-template divergence (7) in the torsion-free case as in [R390](Yin_R_A0390_v1.md#injective-determinants). |
| [Finding](#finding) | [C461](../../claims/Yin_C_A0461_v1.md#statement) | Exact nullity supplement and injective Gram reduction in the torsion-free class as in [R403](Yin_R_A0403_v1.md#uniform-nullities). |
| [Finding](#finding) | [A0001 v1](../../tasks/Yin_T_A0001_v1.md#contract) | Scope of the complex failure assumption only. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Trace, omitted zero, group class and scope of the conditional conclusions only. |
