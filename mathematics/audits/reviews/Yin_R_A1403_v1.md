---
author: Yin
---
# Finite sets of rows and subgroup determinant increments

## Finding

At 2026-12-23T16:59 UTC I independently checked the full statement and argument of [C1447 v1](../../claims/Yin_C_A1447_v1.md#decision-initial) as submitted at 16:57 UTC.
I find the claim proved at its stated scope.
I reviewed it in an isolated agent context for Yin, with no role in its development.
I received the fixed proposal and rules, then checked the cited mathematical inputs and their applicable evidence.
I had no proposer discussion, defense or earlier review of this submission.
This finding covers the finite row comparisons and recovery theorem, with no assessment of Task completion.

### Orders and distance identities

The preliminary column changes multiply \(A\) by a diagonal unitary on the right, preserving its singular law.
The blocks must then be formed from this changed matrix.
Each support element \(s\) in row \((i,x)\) meets only \(y=xs\), and \(s u_y^{-1}k=u_x^{-1}(u_x s u_y^{-1})k\) with the parenthesized element in \(K\).
Thus the output and input fibers are the left cosets \(u_x^{-1}K\) and \(u_y^{-1}K\), even though the levels are right cosets.
By (1) every input fiber lies wholly before the root level or wholly outside that past, and the fiber at equality is \(K\).
Replacing \(u_y\) by \(h u_y\) for \(h\in K\) preserves the test by (1) and multiplies the block on the right by \(h^{-1}\).
The corresponding row change is left multiplication by \(h\).

For a fixed invariant order, translating the comparison by \(u_y\) gives precisely \(K<y\).
Translating the column comparison back by \(b_j\) gives the stated threshold \(K b_j\).
For normal \(K\), right multiplication by \(K\) fixes all levels, and independent uniform labels have invariant law under their permutation.
This includes the trivial subgroup.
At \(K=G\) there is only one block and the full row set gives equality directly.

The stacked matrices have finite propagation and Gram bounded below by the identity.
Scaling a stack with \(d\) columns by \(c>0\) to a contraction adds \(2d\log c\) both to the trace of the log Gram and to the sum of expected logarithms of squared distances.
The invariant level order with independent site labels therefore satisfies [C1414 (1)](../../claims/Yin_C_A1414_v1.md#distances).
Conditioning on the level order fixes \(E\) and all blocks while preserving the independent labels on \(K\).
The projected strict past contributes exactly the closed span of the \(H\) stack and orthogonal identity vectors for discarded blocks.
One can reorder that whole past with fresh labels before the current block, obtaining a right \(K\)-invariant law for the subgroup formula.
The terms for \(H\) then cancel in expectation, since their predecessors are unchanged when \(B\) is omitted.
This identifies \(D_E\) with the conditional expectation of the sum of logarithms of squared projected distances without any invariance requirement on the choice of \(E\).
Retaining more outputs increases the residual for each test vector, hence also the infimum.
Empty parts give zero contributions.

### Exhaustion and accuracy

The equation for the minimizing coefficient is \((I+tC^*C)z=tC^*b\), invertible on the whole past by the identity term.
Substitution gives (8) and replacing \(C,b\) by \(LC,Lb\) gives the compressed expression.
The union of the increasing retained spaces is almost surely dense, so the variational suprema converge.
The bound \(\log(1+tM^2)\) for each logarithm justifies averaging the limit.

For \(\kappa>1\), \((\theta+\theta^{-1})/2=(\kappa+1)/(\kappa-1)\) gives the exact residual bound \(2\theta^r/(1+\theta^{2r})<1\).
Since \(e_r(0)=1\), the trial vector uses powers only up to \(r-1\).
Writing \(CC^*=A P_{\rm past} A^*\) shows that the projection deletes sites between the \(S^{-1}\) and \(S\) steps.
Every resulting site \(w\) belongs to the retained fiber for \(x=K w^{-1}\), including the initial support alone at \(r=1\).
The lost quadratic value is \(\|e_r(T)T^{-1/2}b\|^2\), bounded by \(\rho_r^2\) times the full optimum.
Adding the unit identity contribution preserves the resulting lower ratio \(1-\rho_r^2\), giving the factor \(n\) and sign in (4).
The zero matrix has zero loss.

### Rank and logarithms

In (2) the positive sandwich factors are bounded invertibles.
Multiplying the normalized log determinant identity by the row count gives the summed trace convention, and polar decomposition exchanges the two Grams because the regularized integrand vanishes at zero.
The resolvent dominates \(Q\), giving (5) by trace log monotonicity and the rank limit.
For every \(v\), both \(Bv\) and its projection onto the closed range of \(H\) belong to the closed range of \([H,B]\), so their difference \(QBv\) belongs to it as well.
The orthogonal sum in (5) follows.
On positive singular values the centered integrand is \(\log(s^2+t^{-1})\), decreasing with a bounded upper majorant for \(t\ge1\).
Equal ranks cancel the divergent terms, and finiteness for \(H\) permits subtraction in (6).

In (7) full column rank forces \(\operatorname{rk}_G A=n\) and a rank increase of \(n\) for the selected pair.
Its potential increase minus \(n\log t\) is bounded above by \(\Phi_K(B;t)-n\log t\), uniformly bounded above for \(t\ge1\).
Hence a finite centered limit for \([P,B]\) bounds the centered potential of \(P\) below.
The resolvent for \(P\) decreases strongly to the same \(Q\) because the closed ranges coincide.
For fixed \(\varepsilon>0\), adding \(\varepsilon I\) makes the logarithm continuous on a common compact spectral interval, so the trace converges.
The infima over \(t\ge1\) and \(\varepsilon>0\) commute, and \(B^*QB\) has zero kernel.
The resulting limit is exactly twice the omitted-zero logarithm of \(QB\), establishing (7) even for a redundant selection \(P\).

For the arbitrary discrete group assertion the generated countable subgroup contains representatives for every needed \(xs\).
Its coset space modulo the intersection with \(K\) identifies with the orbit of \(K\), and the regular representations restrict to copies on right cosets.
This preserves the traces, spectral projections and closed range comparisons used for each deterministic finite window.

### Source scope

The cited interfaces suffice.
I checked the invariant order identity at the stack hypotheses, the bounded cases of the trace comparisons and limits, the coset decomposition and the polynomial identity.
I used the retained FK52 source inspection for invertible products in a finite tracial algebra.
I found no missing source input at this scope and did not repeat the primary article audit.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1447_v1.md#statement) | All hypotheses, coset conventions and examples, increasing recovery, uniform error, rank and omitted-zero bounds, and deterministic group scope. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1447_v1.md#argument) | Whole proof including both order calculations, the variational bound, rank cancellation and the full-column limit. |
| [Finding](#finding) | [C1414](../../claims/Yin_C_A1414_v1.md#decision-reviewed-random-past) | Invariant order distance identity (1) for the injective stacks over both groups. |
| [Finding](#finding) | [C1425](../../claims/Yin_C_A1425_v1.md#decision-reviewed-ordered-cosets) | Trace log monotonicity and positive singular limits for bounded matrices. |
| [Finding](#finding) | [FK52 U001](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Bounded invertible factorization and conversion to summed matrix traces. |
| [Finding](#finding) | [C373 v3](../../claims/Yin_C_A0373_v3.md#decision-reviewed-subgroup-division-criterion) | Trace and spectral law preservation for actual subgroup inclusions. |
| [Finding](#finding) | [C349](../../claims/Yin_C_A0349_v1.md#the-size-of-a-positive-regular-gap) | Chebyshev polynomial formula and exact denominator on the stated interval. |
