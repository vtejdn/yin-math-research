---
author: Yin
---

# Realizing the two signed coefficient tables with uniform kernel bounds

## Finding

At 2026-12-24T22:10 UTC an independent agent for Yin inspected [C1783 v1 through its initial decision](../../claims/Yin_C_A1783_v1.md#decision-initial).
The agent took no part in development and received the fixed proposal and its mathematical inputs in isolation, without development dialogue, defenses or prior findings on the proposal.
The inspection covered the whole construction and both estimates, taking only the statement of C1782 as a conditional input.

**The argument passes at that scope.**
Acceptance of the conclusion requires C1782 at the stated scope.
The logarithms are understood in the extended sense, so negative divergence of either entails negative divergence of both.
This proves no existence assertion about a divergent example.
The norm estimate in (1) is an upper bound with its displayed height dependence.

### Factors, signs and sizes

The two blocks of C1779 have determinant moduli \(2,3\) and terminal cofactors of modulus one.
For instance the six-vertex block in layer order has rows \((1,1,0),(1,0,1),(1,-1,-1)\).
The terminal degrees are two before extension and the intermediate degrees are at most three.
The square has a positive definite two-by-two reduced form in the scaled ray test, and the six-vertex block passes the last test with \(6/7<1\).
In the series construction the perturbations from joining paths act on disjoint pairs of terminals.
The two fixed lengths therefore give a uniform gap for arbitrary orders and side choices.
The optional end edges merely extend the rays.

An odd path from a marked port deletes the far terminal exactly when its first edge is used.
The side counts then force the other terminal state.
The block assignments can switch independently at the joins because the odd and even paths respectively preserve and reverse the status.
The first extra edge can reverse the starting assignment, and the last can change the final side.
Coprimality recovers the individual moduli from their ratio.
For two unit factors the single edge and the two-edge path have both state determinants of modulus one for opposite and equal terminal sides, respectively.

In the same-side pairing each attachment consumes one port, leaving one entry of \(H\).
In the opposite-side pairing each consumes both ports or neither, leaving the central determinants \(-2,1,-1,1\) in order \(1,y,x,xy\).
Moving the mark of the second diagonal pair to its column incidence preserves the selected terms since both incidences occur together.
The permutation signs separate as in C1777.
Thus every monomial survives and the ratios of the actual signs to the desired ones have equal diagonal and off-diagonal products.
An overall sign and the two independent marked-edge flips suffice, including when the second table has a common divisor.
These choices use no group data.

The two side imbalances cancel and the initial size is \(O(\log L)\), since the total multiplicity of the prime factors is bounded by \(\log_2|p_0p_1q_0q_1|\le 2\log_2 L\) and \(L\ge2\).
Each extra pair of vertices adds exactly one to the square size while preserving simplicity, connectedness and the degree bound.
Writing \(k=N-N_0\) gives \(l=2\lfloor k/4\rfloor+1\) for every residue class.
Increasing the absolute threshold ensures \(l-1\ge N/6\) and \(l-1\ge2\).

### Norm and kernels

Eliminating the rays leaves \(\sqrt2 I\) minus the square adjacency at the center, positive semidefinite since \(HH^{\mathsf T}=2I\).
At each attachment the minimized form dominates \(\epsilon I\) on the retained coordinates.
For a path of length \(h\) the change in \(\lambda I-A\) has diagonal \(s^{2h+1}/(1-s^{2h})\) and off-diagonal norm \(s^{h+1}/(1-s^{2h})\) by C1775 (4).
A unitary at the end preserves these bounds on any representation space.
The lower estimate after completing the square loses at most the squared coupling norm divided by \(\epsilon\), and minimization gives the same lower estimate on the full space.
Spectral symmetry then gives the claimed upper bound since \(s^{2l}\le 2^{1+N_0/2}2^{-N/2}\).

The block inverse propagates the incident column norm by \(1/d\) from a left row to a right column and by \(d\) in the reverse orientation.
There is only one incoming forcing row in the first orientation, and the terminal cofactor is nonzero.
Thus zero on either side forces zero throughout the block.
The two fixed inverse norms control every other coordinate.
Path equations preserve the incident norms and the adjoint exchanges the two multipliers.
The parity rule for orientation is the same as for determinant assignment, so the logarithmic increments agree with those of (2) up to a common sign.
Choosing a step toward zero of size at most \(\log 3\) preserves the interval \([-\log 3,\log 3]\) until a single sign remains.
The monotone tail then gives (2), and exponentiating either choice of sign bounds the partial products by \(3\max(1,P)\) for the corresponding final multiplier \(P\).
The starting and final norms in this comparison are exactly among the end norms in C1782, including at a port whose central coordinate itself supplies the value.
This proves the required absolute \(D\) also for empty block sequences.
The disjoint stretches have \(m=l-1\), so C1782 gives the stated nullity and logarithms with additive errors bounded by a constant times \(\nu(T)\), including equality at zero nullity.

The cited local inputs account for the substantive steps at this scope.
C1781 identifies the normalized tables being realized and supplies no hypothesis about the constructed matrix.
I found no missing source for the construction.
This review covers neither the proof of C1782 nor Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1783_v1.md#statement) | Both signed tables, every allowed size, graph and label conditions, full norm, regular nullity and logarithms. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1783_v1.md#argument) | Whole proof conditional on the stated C1782 input, including both kernels and degenerate choices. |
| [Finding](#finding) | [C1782](../../claims/Yin_C_A1782_v1.md#statement) | Port order, attachment factors, disjoint stretches, end norms and conclusions (1) and (2) as hypotheses for this review. |
| [Finding](#finding) | [C1779](../../claims/Yin_C_A1779_v1.md#realizing-all-powers-at-bounded-cost-per-factor) | Two block models, terminal choices, arbitrary order, parity and uniform gap. |
| [Finding](#finding) | [C1777](../../claims/Yin_C_A1777_v1.md#two-matching-tables-on-the-negative-square) | Matching factors and permutation signs in the convention used by C1782. |
| [Finding](#finding) | [C1775](../../claims/Yin_C_A1775_v1.md#the-length-needed-for-one-connection) | Endpoint interpolation (4) and its use for unitary edge labels. |
| [Finding](#finding) | [C1774 v2](../../claims/Yin_C_A1774_v2.md#all-additions-to-the-square) | Reduced form of the square with four rays. |
| [Finding](#finding) | [C1781](../../claims/Yin_C_A1781_v1.md#statement) | Comparison with the tables in (2) after removing the outside multiplier. |
