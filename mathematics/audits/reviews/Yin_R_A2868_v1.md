---
author: Yin
---

# Review of sampling lifts by absolute minors

## Finding

At 2027-01-01T05:31 UTC an isolated agent for Yin independently checked the full statement and argument of C2879 v1.
The reviewer had no part in proof development and received only the fixed claim, the contract and the mathematical inputs specified below, with the applicable instructions.
No prior verdict on the claim, development discussion or author defense was consulted.

**Mathematical conclusion.**
The argument establishes (1)–(3) and the list estimate with the stated order of quantifiers.
The hypothesis on \(L\) is the left inverse condition on the entire finite restriction of convolution in C2875.
The weaker identity \(LS=D\) suffices for (1) but would not supply the equations on balls.

For each positive input weight, Cauchy–Binet expresses \(d_I\) as a signed sum of nonzero output minors, so \(a_I\ge |d_I|>0\).
The column condition on \(L\) determines the input set from every usable output set.
Consequently \(a_I^2q_I\) sums the squared minors in one fiber without overlap between fibers.
The lower bound \(q_I\ge 1/c_I\) follows by Cauchy–Schwarz and the normalization is \(\det(D^*D)=1\).
All estimates involving division by \(a_I\) may be restricted to this positive support.

For the tree operator the parent map toward an end repeats each value 31 times, giving norm \(\sqrt{31}\).
The independent construction rooted at a vertex needs at most \(29+1+1=31\) child slots at each nonroot vertex.
Its assignments give a right inverse with at most one signed input per row, whose transpose on the incident sets gives the required left inverse by symmetry.
This works separately in all 128 types.
In particular \(S^*S\ge (29-2\sqrt{31})^2I_m\), while \(\|S\|\le61\).

The square of the doubled skew matrix has diagonal blocks \(2A^2-I\) and vanishing off-diagonal blocks.
After normalization the first block forbids immediate reversal within each half by \(C_{s,h}=B_{s,h^{-1}}\), and \(B_{s_t,h_t}\) forbids cancellation at the join.
Each length \(2t\) label fixes both paths, giving exactly two endpoint factors of magnitude \(128^{-1/2}\) and \(2t-1\) factors of magnitude \(31^{-1/2}\).
The second block is paired with an idle block and the fourth is idle, so these terms miss all three outer layers for \(t>2\).

For the perturbation, prescribing two distinct slots at each time still permits either determinant on the unused directions.
At zero skew matrix the derivative in the joining entry gives the difference of the two inverse labels with coefficients of magnitude \(\delta/2\) in the selected diagonal entry.
They are distinct for a nonidentity free word, and the identity coefficient is one at zero.
This verifies the nontriviality of every analytic condition on the chosen connected components, so their finite intersection is dense.
The rotation argument of C2870 v2 applies in dimension 128.
The two reflection normals have inner product \(1/4\), giving the irrational angle by the rational algebraic integer test, and averaging the conjugated generators against the two signs isolates a coordinate plane.
Plane rotations and signs thus approximate the perturbed ordinary factors.
At each fixed \(R\) the finitely many nonzero entries can be preserved with total error from \(Q_0\) below \(\gamma/2\).
The exact adjoint preserves orthogonality and the two walks still use at most \(2t\) shifts.
Since \(\gamma<\delta\), this gives the required norm and layer bounds before \(E,L\) are chosen.

Full diagonal support permits the row equation through distance \(R\).
At a nonzero vertex off the center, one predecessor accounts for at most one of the 29 units, forcing at least 28 successors.
The hull has at most \(m/26\) vertices of degree at least 28, including the trivial case of a one-vertex hull.
At most 128 rows can use any one such position, so the exceptional fraction is at most \(128/(28\cdot26)<1/2\).
After separation, one outward step from distance two followed by \(R-2\) branching steps gives \(b\) distinct choices per retained site.
The path through \(v\) places every contributing center within two of \(v\) and at distance at least \(R-1\) from the chosen output.
Thus all contributing coefficients have lengths at least \(R-2\), and column \(i\) at its chosen output \(j_i\) has just one inward contribution at length \(R\).
The normalized row bound is \(61(2\gamma)/(\gamma/2)=244\).
The radius four support bounds every column norm by \(C_0\), and separation makes the selected columns of \(V\) coordinate vectors.

In the low degrees at least \(|G_0|-h+1\ge\eta m/2\) columns come from the small selected columns of \(D-V\), also when \(h=1\).
The volume bound followed by the triangle inequality over at most \(2^m\) terms gives (5) with \(C_1=2(1+C_0)\).
For a fixed replacement set of size \(l\), a nonzero output minor fixes the ordered assignment of all its rows by the column condition on \(L\).
It requires \(l\) independent specified choices and the normalization costs at most \((2/\gamma)^l\).
Taking absolute values before averaging therefore costs at most \((2/(b\gamma))^l a_I\).
The sum of absolute binomial coefficients and the number of replacement sets each cost at most \(2^m\).
The positive limit of \(R^{-1}\log(b\gamma)\) makes \(2/(b\gamma)<1\) eventually, so \(l\ge h\) gives the claimed uniform bound.

Multiplying the two parts of (5) by \(\sqrt{q_I}\) uses \(\|(a_I\sqrt{q_I})_I\|_2\le61^m\).
Multiplying instead by \(|d_I|/a_I\) uses \(\|d\|_2=1\) and pairing once more with \(|d|\) gives (3).
For any \(0<\alpha<\log 28-\tfrac12\log31-\tfrac12\) one eventually has \(2/(b\gamma)\le e^{-\alpha R}\).
Thus \(h\ge\eta m/2\) and \(\delta=e^{-R/2}\) give decay at least as fast as \(e^{-\eta Rm\min(1/4,\alpha/2)}\) before the factors \(C_1^m\) and \(244^m\).
Increasing the threshold on \(R\) absorbs both factors and the sum of the two terms uniformly for \(m\ge1\).
For lists of size at most \(N\) the mean mass is at most \(\sqrt{N M_*}\), giving the stated exponent even for lists chosen after the minors are known.

**Sources and scope.**
The cited C2875 constructions and the ordinary rotation argument of C2870 v2 supply their stated uses.
The remaining steps are direct calculations and elementary linear algebra and analysis.
I found no missing substantive source for these steps.
C2874 enters only to distinguish the full exterior norm comparison from the fiber averages.
This review neither settles that comparison nor certifies either lower-bound question of A0006 v2.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2879 v1 statement](../../claims/Yin_C_A2879_v1.md#statement) | Full hypotheses, bounds, quantifiers and list conclusion. |
| [Finding](#finding) | [C2879 v1 argument](../../claims/Yin_C_A2879_v1.md#argument) | Whole proof including construction, approximation, branching and both weighted estimates. |
| [Finding](#finding) | [C2875 v1 statement](../../claims/Yin_C_A2875_v1.md#statement) | Arrays, incident rows, signed inverse hypothesis and counting comparison. |
| [Finding](#finding) | [C2875 v1 argument](../../claims/Yin_C_A2875_v1.md#argument) | Tree inverse, spectral bound, two paths, branching and polynomial expansion as used in C2879. |
| [Finding](#finding) | [C2870 v2 statement](../../claims/Yin_C_A2870_v2.md#statement) | Group choice and permitted orthogonal words. |
| [Finding](#finding) | [C2870 v2 rotations](../../claims/Yin_C_A2870_v2.md#realizing-plane-rotations-with-the-fixed-four-coordinate-operation) | Density for ordinary rotations on the original coordinates. |
| [Finding](#finding) | [C2874 v1 finite selections](../../claims/Yin_C_A2874_v1.md#finite-selections) | Scope of comparison only. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Distinction between the failed finite estimate and the Task questions. |
