---
author: Yin
---

# Independent review of the continuous choice of bases in C1691

## Finding

At 2026-12-24T14:45 UTC I found the full [initial proposal](../../claims/Yin_C_A1691_v1.md#decision-initial) of 2026-12-24T14:44 valid.
I reviewed it for Yin as a separate agent in an isolated context, with no role in developing the proof.
I read the fixed statement and argument, then the mathematical inputs at their uses, without proposer discussions, defenses or prior findings on this proposal.
The conclusion covers the uniform formula with the stated scalar trace inputs and the real form.

### Positive scores and the pivot estimate

The summed spectral measure has mass \(N\), so over the \(8N\) families of disjoint strips the smallest loss is at most \(1/8\), including atoms on the cuts.
For the floor choice, \(0\le a_i-s_i<2+\gamma\) gives \(r<1/8+2p+p\gamma=2p+1/4\).
If any entry is positive it leaves more than one trace unit, and taking all entries zero would contradict this upper bound since \(N>2p+1\).
Thus the finite list includes a score at least \(\gamma\), which bounds the normalization denominator away from zero.

For any positive score, \(f_i\le\mathbf1_{\{1\}}(h_i)\) and the earlier columns from other intervals are orthogonal to this projection.
Even at the last selection the available trace exceeds \(s_i+1-(s_i-1)=2\).
This gives both polar gaps of C1684 at \(\beta=\sigma=1\) throughout the induction in C1689.
The fresh letters can be fixed in advance by the distinct conjugates of C1685, with trace and reduced norm preserved by restriction to the subgroup.
Assigning each cut to either neighboring interval leaves the support inclusions and the two factors \(e^\eta\) in the comparison with the actual last corner intact.

Since \((N-r)/p\ge(m-1)r\), the repeated entries exist for every enumerated list.
In C1690 the geometric weights give leading determinant ratios \(cx\), also for \(t=c\).
Grouping the \(j\)-th blocks of the \(m\) copies together with the unused scalar entries of copy \(j\) leaves precisely the earlier blocks of each copy to minimize over once the independent scalar entries are dropped.
Thus the logarithmic costs add to at most \(2\eta+2T/m+\eta\le5\eta\) by order preservation of the successive minima.
For the actual conjugated input \(B\) of size \(q\), apply C1681 with \(X=B^{1/2}\) and \(Y=D_l\) from C1687.
Both are bounded invertibles for each finite \(l\).
The normalized trace of the relative logarithm is \(\tfrac12\log g\), and its norm limit at fixed \(q\) has trace \((2q)^{-1}\sum_j\tau(\log S_j)\).
This checks the normalization and gives the second \(5\eta\) in the comparison to \(g\).

### Continuity and effectiveness

All the cuts and transition widths admit rational choices by the strict length slack.
The equal-pivot basis of C1690 lies in an open set defined by strict inequalities since every leading compression of \(\Delta\) is bounded below by \(bI\).
Rational arithmetic detects linear independence of rational columns, and orthonormalization is continuous on the independent tuples, so the search with progressively refined enclosures terminates.
These decisions involve only the fixed lists.

At zero score the intermediate congruences still preserve positivity even when the factors cease to be unitary.
The lower clips of the two inverse square roots therefore work on computably bounded intervals, and clipping the last corner keeps \(b\le t,c\le1\).
Then \(b\le x\le b^{-1}\), each reflection weight is at least \(b^{2(m-1)}/m\), and the stated bound on the normal is positive since \(m\ge2\).
Together with the score denominator this gives effective scalar Lipschitz bounds, including across all clipping points.
For a binomial variable of parameters \(s,u\) the mean absolute deviation of its ratio to \(s\) from \(u\) is at most \(\sqrt{u(1-u)/s}\).
This verifies the claimed polynomial error, with rational rounding controlled on the bounded interval.
The finitely many trace functions are the cutoffs composed with the negative logarithm.
The construction needs no decision about equality of input traces and preserves real coefficients.

### Paths and final elimination

The reversed pair rotation starts at the identity for unitary \(V_i\) and ends at the two blocks \(V_i,V_i^*\).
The common last copy then carries \((V_i^*)^{D-1}\).
At zero parameter the subtraction in \(Q_i\) gives the identity for every \(V_i\), and a positive parameter requires strict interior membership in a positive-length interval.
This handles coincident endpoints and zero scores.
Each endpoint meets at most two midpoints at distance at most \(1/(2L)\), so the exceptional fraction is at most \(1/D+2(h_0+1)/L\).

Before the final rotations the good copies and the exceptional space split at every group minimum, even if exceptional copies interact.
For a rotated coordinate the squared norm in the exceptional space is \(\rho\) times the original squared norm.
The diagonal bounds for \(A\) and \(A^{-1}\) follow respectively from
\((1-\rho)e^{\delta/2}g+\rho\) and \((1-\rho)e^{\delta/2}/g+\rho/b\), using \(b\le g\le1\).
Minimizing over the entire complement gives the inverse of the corresponding diagonal block of \(A^{-1}\), a lower bound for minimizing over just the preceding coordinates.
The upper bound uses zero earlier variables.
Since \(\rho/b<\delta/4<e^\delta-e^{\delta/2}\), these bounds prove both sides of (1) at all \(qDL=kmnDL\) coordinates.

### Sources and limits

The six project inputs below supply the claimed interfaces.
The remaining orthonormalization, binomial estimate and rotation identities are direct calculations.
I found no missing substantive source or unresolved mathematical premise.
This inspection covers the proof of computability with the stated trace inputs, without a numerical implementation or a Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1691_v1.md#statement) | All groups and admissible inputs, two-sided single-coordinate pivot bounds, computability, trace inputs and real form. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1691_v1.md#argument) | Entire proof from finite partitions through the final minimization, including the trace-limit and reflection estimates. |
| [Finding](#finding) | [C1681](../../claims/Yin_C_A1681_v1.md#decision-reviewed-relative-logarithm) | Bounded trace identity (2) for the square root input and geometric diagonal. |
| [Finding](#finding) | [C1684](../../claims/Yin_C_A1684_v1.md#decision-reviewed-free-column) | Free columns and both uniform inverse square root bounds in each remaining corner. |
| [Finding](#finding) | [C1685](../../claims/Yin_C_A1685_v1.md#decision-reviewed-ordered-spectra) | Embedding the required fresh letters with two generators. |
| [Finding](#finding) | [C1687](../../claims/Yin_C_A1687_v1.md#decision-reviewed-block-pivots) | Schur minima and norm limit in (3) at fixed size. |
| [Finding](#finding) | [C1689](../../claims/Yin_C_A1689_v1.md#decision-reviewed-bounded-remainder) | Selection with the new cutoffs and the two-step relative estimate, including atoms at cuts. |
| [Finding](#finding) | [C1690](../../claims/Yin_C_A1690_v1.md#decision-reviewed-norm-approximation) | Reflection, grouping, scalar equalization and estimate (2) before geometric scaling. |
