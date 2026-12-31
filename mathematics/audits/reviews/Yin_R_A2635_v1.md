---
author: Yin
---
# Removing one abelian coset of columns in a group cover

## Finding

At 2026-12-31T02:11 UTC an isolated agent for Yin independently checked the entire statement and argument of [C2653 v1](../../claims/Yin_C_A2653_v1.md#statement) and found them valid, including the conditional nature of (5).
The agent had no role in the proof development and saw no earlier finding on this claim or discussion of its proof.
The [prescriptions in C1965 v1](../../claims/Yin_C_A1965_v1.md#simultaneous-prescriptions) and the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) supplied context for the comparison and the logarithm convention.
The Task extract also displayed unrelated progress summaries, which supplied no input to this finding.

For any \(g\in G\), a lifted path between coordinates \(1\) and \(g\) of the fixed row type gives a base loop of product \(g\).
Two such loops give the same class in \(\Lambda/M\) by reversal and concatenation.
The order of the products disappears in this additive quotient.
Closing a prescribed passage along the connected base rows away from \(j_0\) realizes every coordinate difference, so \(G_{\rm ab}\) surjects onto \(\Lambda/M\).

In the translate by \(a^{-1}\), precisely the passages at coordinates in \(Ha\) are cut.
Each incoming incidence ends one segment and each outgoing incidence begins one, even when two cuts share a row.
Thus the sum of the directed boundaries is \(\rho(W)\), while the product of the labels \(h'h^{-1}\) in each translate is trivial by cyclic cancellation in \(H\).
A proper nonempty component on the incidence set would therefore give a coordinate sum vanishing on \(M\) and mapping \(\Lambda\) onto \(\mathbb Z\), impossible for finite \(G_{\rm ab}\).
Every remaining component meets a neighbor of a deleted column by stopping before the first deletion on a path to such a column.
The incidence connectivity joins all these components into one \(H\)-orbit, with common stabilizer \(K\) by commutativity.
The equality \(a_e+hK=a_f+h'K\) sends the directed boundary of a segment to the negative of its label in \(H/K\).
Hence the map on differences kills \(M\), and paths in the full lift realize all component differences as sums of changes at deleted columns.
This proves (1).
Right translation transports the deletion to \(Ha\), with acting subgroup \(a^{-1}Ha\), and \(aH=(aHa^{-1})a\) handles the other coset convention.

For perfect \(G\), the integral generation \(M=\Lambda\) gives a single closed walk for each required difference since transporting a loop to a common base point adds opposite vectors.
These finitely many walks fix \(L\) before \(H\) is chosen.
Their combined segments connect the incidence set by the same coordinate sum argument.
The selected walk contributes at most \(L\) translates of length at most \(L\).
Doubling a spanning tree with opposite orientations costs at most \(2(d-1)L\) and preserves both the boundary and the label product.
Closing the list by \(f\to e\) balances the degrees, so splicing closed trails and removing that extra edge orders the original list from \(e\) to \(f\).
The successive starting coordinates change by left multiplication by the segment labels and return to \(1\) since \(H\) is abelian.
Translation by \(H\) preserves the avoidance property.
Coincident neighbors and \(d=1\) allow empty walks.
For \(1\le m\le D\) turns, Cauchy–Schwarz costs \(m\), and each fixed turn uses distinct retained columns over all translates by \(H\).
This gives \(m^2\mathcal E(u)\) in (3), with a turn back along the same edge contributing zero and nonnegative sums allowing infinite energy.

For the scalar marking, the identity edge and generation by \(x,y\) ensure connectivity of the lift.
The component differences generate \(A\), so under the stated assumptions \(b(y)\) generates it and \(\chi(b(y))\ne1\).
On a basis vector at \(g\), only \(g\in H\) and the \(y\)-term contribute to the commutator, with factor \(\beta(\chi(b(y))-1)\gamma(g)\).
The two compressed terms each have norm at most \(t\).
Both positive contractions on \(\ell^2(H)\) commute with right translations, hence act by multiplication on the dual with normalized Haar measure.
Their means are the diagonal entries of \(P_t\) at \(1\) and \(Q_t\) at \(y\), equal by right invariance and polar decomposition, including equality of the kernel traces.
Under the stated Fourier convention \(U_H\) sends \(F(z)\) to \(F(z\gamma)\).
Taking the squared norm first with \(WW^*\) and then with \(VV^*\) gives exactly \(\|k_t(z)f_t(z\gamma)\|_\infty\), proving (4).

The assumed overlap for every \(0<t\le1\) gives \(p(t)\le C t^{2/a}\) with \(C=(4/(c|1-\chi(b(y))|^2))^{1/a}\).
The kernel projection has trace zero and vanishes by faithfulness.
Integrating \(C e^{-2v/a}\) for \(v\ge0\) gives \(aC/2\) for the upper bound on the negative part, as required in (5).
Disjoint rotated arcs verify the limitation of equal means alone.
With a connected remaining graph, the distinct labels and nonzero coefficients force a common diagonal value \(s\) on all retained vertices, so the difference equals \(T(sI-D_c)\) and its low compression has norm at most \(t\|sI-D_c\|\).
This excludes a nontrivial component character for perfect groups.
The unweighted estimate (3) supplies no comparison of the products of low vector coordinates defining the capacities in C1965.
The general lower bounds in A0006 remain unresolved by this argument.

For source completeness, the graph construction and the estimates are proved locally using standard facts about Hilbert spaces, spectral projections, tracial polar decomposition and Fourier analysis on discrete abelian groups.
I found no missing substantive external input.
This finding covers neither the proof of C1965 nor completion of the Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2653_v1.md#statement) | All graph and scalar hypotheses, coset and subgroup quantifiers, conclusions (1) through (5) and limitations. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2653_v1.md#argument) | Entire proof including the quotient maps, translated cuts, uniform walks, energy, spectral compression, logarithmic implication and scope of the component test. |
