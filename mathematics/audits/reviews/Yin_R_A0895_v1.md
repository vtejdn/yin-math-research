---
author: Yin
---

# Planar rank and trace bounds for the derivative of an affiliated resolvent

## Finding

At 2026-12-20T11:56 UTC an isolated agent working for Yin independently reviewed the full [statement](../../claims/Yin_C_A0937_v1.md#statement) and [argument](../../claims/Yin_C_A0937_v1.md#argument) of the [initial revision](../../claims/Yin_C_A0937_v1.md#decision-initial) dated 2026-12-20T11:53 UTC.
The reviewer had no role in proof development and first read the fixed claim, then checked its inputs and the relevant Task scopes.
Only the dependencies' own reviews were consulted after the initial mathematical assessment.
No proposer discussion, defense or earlier finding on this claim was supplied.

The argument proves the statement in both multiplication orders.
The constancy conclusion concerns the holomorphic representative obtained under the preceding local vanishing hypothesis.
This estimate alone gives no group rank quantization or Task completion conclusion for [A0009](../../tasks/Yin_T_A0009_v1.md#contract), [A0004](../../tasks/Yin_T_A0004_v2.md#contract) or [A0005](../../tasks/Yin_T_A0005_v1.md#contract).

### Moments and dimension

The complement of the meet of the finitely many right spectral cuts has trace at most the sum of their trace deficits, by taking the range of the row of complementary projections.
Normality makes that sum tend to zero.
Both \(Te_j\) and each cut coefficient of \(P\) are bounded, so the cut equation can be paired with \(\bar\partial\phi\) in Bochner \(L^1\).
Integration by parts kills each polynomial term and \(\bar\partial z=0\) gives the asserted sign and right multiplication.
The difference \(\Lambda(z\phi)-\Lambda(\phi)T\) annihilates every \(e_j\), hence has zero rank.
Iteration uses the same identity on \(z^k\phi\) without moving any unbounded power through an integral.

For the row \(a=(a_i)\), the boundedness of \((I+aa^*)^{-1}a\) follows from \(s/(1+s^2)\le 1/2\), and the multiplier is invertible in \(U\).
A row relation therefore gives a bounded-coefficient relation whose products on the right by \(T^k\) are precisely the moments in the Laurent expansion.
Compact support gives absolute convergence in trace norm near infinity and local power series throughout the complement of the disks.
The connected complement and scalar identity theorem give zero there after every continuous functional.
A circle isolating one disk has positive distance from all supports, justifying the integral interchange.
The integral of \((\zeta-z)^{-1}\) divided by \(2\pi i\) selects exactly that disk, so every \(a_iX_i\) vanishes separately after cancellation of the multiplier.

The [relative inverse identities](../literature/JZ19/Yin_U001.md#regular-closure-definitions) give \(UX_i=Us_r(X_i)\) and \(a_iX_i=0\) exactly when \(a_i s_l(X_i)=0\).
Thus the kernel of row multiplication by the column \(X=(X_i)\) has complementary projection \(\operatorname{diag}(s_l(X_i))=XX^\dagger\).
Its summed trace equals \(\tau(X^\dagger X)\le 1\) by polar decomposition, with no orthogonality assumption on the individual input supports.
This checks the [C837 column argument](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) on rows as well, consistently with [R791](Yin_R_A0791_v1.md#finding).
The opposite algebra reverses products without conjugating the scalar variable and interchanges the supports, preserving rank, trace norm and positive singular tails.

### The two inequalities

The translated derivative kernels vary uniformly with the center on a common compact set, giving trace norm continuity.
For a difference \(D\) tending to zero in trace norm, its part above \(h>0\) has rank at most \(\|D\|_1/h\).
By the [C766 truncation argument](../../claims/Yin_C_A0766_v1.md#families-of-affiliated-matrices), the limit's singular tail above \(h\) is bounded by the approximant's rank plus this discarded rank.
Indeed the tail on any bounded spectral interval above \(h\) meets the common kernel of the approximant and discarded part trivially, as in [C698](../../claims/Yin_C_A0698_v1.md#cost-of-a-single-approximation-in-rank) and [R718](Yin_R_A0718_v1.md#finding).
Normality and then \(h\downarrow0\) give lower semicontinuity.
Integrating the rank sum over one half-open lattice square counts each center once and gives \(9\delta^2\).

For \(A=v|A|\), clipping at \(t\) leaves a bounded part of norm at most \(t\) and remainder of trace norm \(\tau((|A|-tI)_+)\).
The dual bounds in (6) use \(\|U_w^*\|_1=r_w\) and \(\|U_w^*\|\le1\).
The variational formula is attained by \(1_{(t,\infty)}(|A|)v^*\), and its supremum is Lipschitz in trace norm.
Pairing first at each \(w\) gives \(\tau(U_w^*L_\delta(w))=\|L_\delta(w)\|_1\) without a measurable choice of polar factors.
The absolute derivative kernel divided by \(\pi\) has integral \(C_\chi/\delta\) in either variable.
The rank integral therefore contributes \(9C_\chi\delta t\), while the scalar remainder is supported in \(K_\delta\) and contributes at most \(C_\chi B_{K_\delta}(t)/\delta\).

### Limit and source checks

Along the single sequence realizing (4), set \(q=tB_V(t)+t^{-1}\).
Then \(\delta=\sqrt q/(3t)\to0\), so eventually \(K_\delta\subset V\) and
\[
  9\delta t+B_{K_\delta}(t)/\delta
  \le 3\sqrt q+3tB_V(t)/\sqrt q\le 6\sqrt q .
\]
This covers \(b_V=0\), including zero tails.
For nonempty compact \(K\), bounded positive functionals on \(C(K)\) with a common norm bound are the products of states by scalars in a compact interval starting at zero.
The state space is weak-star compact by [Blackadar, 2017 author revision, II.6.2.7, p. 112](../../literature/pdf/Bla06--author-2017-02-08.pdf#page=120).
Since \(C_c(K)=C(K)\), [Bekka, de la Harpe and Valette, 2007 draft, §A.3, p. 316](../../literature/pdf/BHV08--draft-2007.pdf#page=322) represents the positive limit by a regular Borel measure.
Testing on the constant function gives the asserted mass bound.
For empty \(K\) the zero measure suffices.

The test after interchanging the integrals is \(z\mapsto\int\chi_\delta(u)\phi(z+u)\,dA(u)\), since \(\phi\) vanishes off the interior of \(K\).
Compact support and local integrability justify the interchange and uniform convergence through first derivatives suffices for convergence under \(\Lambda\).
Thus one limit measure works for every test by weak-star convergence against \(|\phi|\), with no symmetry requirement on \(\chi\).
Every compact test support lies inside a compact neighborhood in some relatively compact open \(V\).
Local zero mass therefore kills \(\bar\partial Z\).
The disk mean bound with fixed radius on smaller compact sets makes the local smoothings uniformly Cauchy there from their planar \(L^1\) convergence.
The circle formula passes to the limit and the continuous local representatives agree on overlaps by almost everywhere agreement.
Essential boundedness on the plane then gives scalar Liouville after each continuous functional.
The square integrability test uses the integrable majorant \(\tau(|Z|^2)\) for the scaled tail.
For the locally integrable scalar pole with \(T=0\) and \(P=1\), the radial integral is \(2\pi[ r-tr^2/2]_0^{1/t}=\pi/t\).
Any continuous representative must agree with the pole off zero and could not extend continuously there.

The cited project arguments and the two external passages cover the substantive inputs used here.
The external statements and their applicability were checked in the linked editions, without re-auditing their original proofs.
The two measure results labeled support in the initial decision function as proof dependencies.
The reference to C931 is a comparison only.
The scalar complex analysis, trace pairing and Bochner integral steps were checked as elementary background at their uses.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0937_v1.md#statement) | Both affiliated equations, all moment and rank conclusions, constants in (3) and (5), local removability, conditional constancy, square integrability and the scalar pole. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0937_v1.md#argument) | Full proof from cut equations through disjoint disks, rank integration, trace pairing, the common measure and the holomorphic representative, including the stated inputs at their uses. |
