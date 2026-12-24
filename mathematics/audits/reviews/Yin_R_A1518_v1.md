---
author: Yin
---
# Independent review of the algebra of one ordered multiplier

## Finding

At 2026-12-24T03:07 UTC I reviewed the complete [C1559 proposal](../../claims/Yin_C_A1559_v1.md#decision-initial) for Yin as an isolated agent outside proof development.
I received the fixed mathematics and its prerequisites, with C1558 limited to its [initial decision](../../claims/Yin_C_A1558_v1.md#decision-initial), and saw no proposer discussion, defense or earlier review.
All three conclusions follow at the stated scope.
Adoption requires resolved support for the unchanged C1558 input, whose supplied decision is open.

### Shifted powers

The marked quotient, ordered rational coefficients and size meet the hypotheses of C1558.
The leading coefficient \((-1)^n\) rules out an identically zero determinant.
Using \(w_{k-1}\) and the differences \(Aw_j-w_{j-1}\) as new variables is invertible over \(\mathscr R\).
Subtracting multiples of the differences from \(Aw_0\) leaves \(A^kw_{k-1}\), including \(k=1\).
By C1558 the kernel increments \(d_j\) are positive integers for \(1\le j\le s\) and zero thereafter, with \(s\le\sum_{j=1}^s d_j\le h_\lambda\).
At \(h_\lambda=0\) stabilization holds from power zero.
Kernel equality on columns also gives equality on \(U_n\) by applying it to every column.
The inner inverse identity passes to the diagonal power block.
On the stabilized kernel the inverse of \(A-tI\) is \(-\sum_{j=0}^{s-1}A^jt^{-j-1}\) for stabilization time \(s\).
On the stabilized image the constant coefficient is the inverse of the restriction of \(A\).
Uniqueness of the formal inverse identifies the combined constant term with \(D_\lambda\) over \(\mathscr R\), without analytic convergence.

### Rectangular matrices

Only scalar roots of the commuting characteristic polynomial can contribute nonzero kernel summands.
Bézout's identity gives trivial intersections, so the commuting idempotents have pairwise zero products.
The addition map from the external direct sum has inverse given by the idempotents.
Hence projection comparison gives additive dimensions even for these oblique splittings.

On a nonzero generalized kernel let \(N\) be the nilpotent restriction of \(A\), of index \(r\).
All other shifts are units there by finite geometric expansion.
In \(\mathbb C[t]/(t^r)\) a pivot of least order divides every entry, so successive row and column eliminations work for either rectangular shape.
The rank of \(N^k\) for \(k>0\) is the summand dimension minus the full nullity of \(A^k\).
Commutation of \(e_\lambda\) with \(A\) gives the inner inverse identity for \(e_\lambda J_k e_\lambda\) without any commutation assumption on \(J_k\).
Power zero acts as the identity.
On a nonzero remaining summand every nonzero scalar polynomial is a unit by factorization, giving the asserted field action.
Zero summands contribute nothing.

The restricted inverses recombine over \(\mathscr R\) because each is compressed on both sides.
For a rectangular \(T\) with inner inverse \(J\), the idempotents \(TJ\) and \(I-JT\) have images equal to the range and kernel, respectively.
The C1558 projection formula applies separately in their two sizes, giving orthogonal projections \(p,q\) and \(T^\dagger=(I-q)Jp\).
Padding by zero blocks preserves positive singular values, so the two integrable positive logarithms for \(T,T^\dagger\) control both signs off zero.

### Second equalizer

Strict increases of shifted nullity for \(Y\) cost at least one unit of summed trace each, and equality persists by C1537.
Thus stabilization occurs by \(ln\).
For \(B=Z^{2m+1}\) and \(x\) in the stabilized image, \(BB^\dagger Z^mx=Z^mx\).
This gives \(Zy=x\) after cancellation on that image for \(y=Z^mB^\dagger Z^mx\).
The rightmost factor annihilates the stabilized kernel, and \(m=0\) gives ordinary inversion.
Part 2 supplies every factor over \(\mathscr R\).
C1537 applies to the amplified finite algebra, with normalized trace for the unit vector and exactly the displayed right multiplication commutator when \(Y\) is bounded.
The specialization \(l=1,\ Y=X\) holds since \(X\in E_X\).

### Sources and limits

The cited interfaces suffice.
The logarithmic ring and projection steps in C1558 use [C513](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) and [C1538](../../claims/Yin_C_A1538_v1.md#rationality-at-a-stabilized-shift) in the required matrix sizes.
I found no missing source for a substantive invocation.
This finding covers C1559 with one common \(X\) and leaves separate assessments of its prerequisites and any broader Task to their own reviews.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1559 statement](../../claims/Yin_C_A1559_v1.md#statement) | All three parts, including the bounded specialization and common multiplier restriction. |
| [Finding](#finding) | [C1559 argument](../../claims/Yin_C_A1559_v1.md#argument) | Entire proof from truncation through the second equalizer and commutator. |
| [Finding](#finding) | [C1558 statement](../../claims/Yin_C_A1558_v1.md#statement) | Ordered pencil hypotheses, kernel increments, diagonal equivalence and Laurent inverse. |
| [Finding](#finding) | [C1558 inverse calculation](../../claims/Yin_C_A1558_v1.md#constant-vectors-and-inverses) | Transport of inverses, orthogonal projections and logarithms, including rectangular use. |
| [Finding](#finding) | [C1537 statement](../../claims/Yin_C_A1537_v1.md#statement) | Equalizer generators and bounded finite-rank criterion for both amplifications. |
| [Finding](#finding) | [C1537 splitting](../../claims/Yin_C_A1537_v1.md#splitting-and-balancing) | Stabilization, commuting inverses and invariant summands. |
| [Finding](#finding) | [C143 expansions](../../claims/Yin_C_A0143_v1.md#resolvent-poles-and-strict-inclusion) | Algebraic expansions on the two summands with the resolvent sign reversed. |
| [Finding](#finding) | [C1548 comparison](../../claims/Yin_C_A1548_v1.md#eliminating-a-column-and-a-row) | Trace dimensions under module isomorphism. |
| [Finding](#finding) | [C1556 setting](../../claims/Yin_C_A1556_v1.md#statement) | Marking of the quotient and trace convention. |
