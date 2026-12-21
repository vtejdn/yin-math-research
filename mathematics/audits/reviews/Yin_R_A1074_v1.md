---
author: Yin
---

# Independent review of optimal projections for a unitary twist

## Finding

At 2026-12-21T17:07 UTC I found the full [statement of C1120 v1](../../claims/Yin_C_A1120_v1.md#statement) proved by its [argument](../../claims/Yin_C_A1120_v1.md#argument) in the working file with Git blob hash `e550c366a93f29a1ed5e989ea21c62eece165970`.
I reviewed the proof for Yin in a separate agent context and took no part in developing or repairing it.
I received the fixed input, scope and human objective without development dialogue or author defenses.
I formed my initial findings from the mathematics and necessary inputs before consulting assessment decisions or prior project reviews.
The conclusion covers both extreme cuts in the stated algebras, the product bounds and the substitution formula.
It gives no Task completion verdict.

### Matrix substitutions

Relative inverses identify the algebraic image on affiliated columns with the entire range summand, even for an operator with nonclosed Hilbert space image.
Restriction to \(W^l\) gives nullity at least \(l(\dim W-\dim BW)\).
In the enlarged substitution the lower triangular map between the \(j+1\) copies of the initial and final supports of \(A\) is invertible.
Eliminating it propagates an input in the first kernel by successive factors \(-A^\dagger L_{i_h}\), followed by \(Q_0L_{i_j}\).
The rank of this last block of the remainder cannot exceed the gain over \((j+1)\operatorname{rk} A\), proving (3).

On the filtration by vanishing initial coordinates, each successive output contains the sum of the \(B_i\)-images of the corresponding input.
Hence the dimension loss on \(U\) is at most \(ld\).
In the recursion the loss on applying \(A^\dagger\) is \(\dim(R_j\wedge Q_0)\), bounded by the dimension of the projection of \(R_j\) onto \(Q_0\).
Summing (3) over words of lengths up to \(j+1\) bounds this by \(l\epsilon\sum_{n=1}^{j+1}(n+1)s^n\).
For fixed \(J\), division of the summed recursion by \(Jl\) thus bounds \(\dim P/l\) by \(d+\dim E/J+O_{s,J}(\epsilon)\).
This permits \(l\) to vary with \(\epsilon\) and gives (2) in the stated order of limits.
In (4) independent coordinate maps give all of \(L^m\), and each positive compression \(L Z_i L\) is the identity on the common intersection.

### Tensor powers

The intersection of two subspaces defined over \(D\) is again defined over \(D\).
Among the projections over \(D\) containing \(p\), one of least integer dimension therefore lies under every other one.
If \(pv=0\) for a nonzero column in it, removing the line of \(v\) contradicts minimality.
For a sequence of ranks tending to zero, the stabilized tail span has a basis from each sufficiently late tail.
The rank on this fixed nonzero span would be bounded by \(a\) times the supremum of the ranks in that tail, contradicting the preceding observation.

Unitarity makes the successive orthogonal increments invariant, each of dimension at most the monomial count \(M_k\).
For a summand of dimension \(b\), write a component of \(x\) in the left scalar basis as \(\sum_j\Phi_{U_0}(d_j)e_j\).
Twisting by the dual and evaluating sends it to the row \((d_j)_j\) by equivariance.
Thus at least one contracted column is nonzero, and intertwining puts each in \(H\) and sends the projected columns to their images under \(p\).
The dual twist multiplies rank by \(b\), while contraction can only decrease it.
Dividing the resulting lower bound \(\lambda_0/b\) by the ambient dimension bound \(ab\) gives (5) on that summand.
The coordinate filtration applies to arbitrary subspaces across summands and copies because the action preserves the blocks.
The constant is uniform in the number of copies.

For (6), the centered Fourier block pairs to zero with \(\rho_V(g)^*\).
In any contributing group word the other matrices at a singleton position multiply in cyclic order to \(\rho_V(g^{-1})\).
This cancels the trace on every outer coordinate path.
Centering is continuous in trace \(L^2\), and replacing one factor at a time requires only boundedness of the remaining fixed factors.
Every surviving word uses at most \(s\) indices.
The centered factors are differences of positive contractions, so each normalized trace has absolute value at most \(a\).
This proves the uniform moment bound even when the rescaling depends on \(k\).

### Transfer and extreme cuts

A violation forces \(H\ne0\) and \(0<t\le r\) by (7) at \(H\).
Choosing \(c<t\) with positive maximal loss fixes \(p\ne0\) independently of \(k\).
Maximality against \(p-e\) bounds the intersection of \(Z^0\) with \(\Phi(e)\) by \(c\,\mathrm t(e)\), so the upper endpoint of its optimal law is at most \(c\).
Dividing both corner traces by \(\mathrm t(p)\) leaves the adjoint unchanged, since positivity and pairing with \(1-p\) give support under \(p\).
The convex test in (8) therefore has infimum zero, allowing the prescribed error after restoring the trace and dividing by \(r\).

Trace scaling gives \(\mathrm t_k((\Phi_U(z)-c/r)_+)\le k^{-s}\).
The moment estimate gives \(\mathrm t_k((D_k-\eta)_+)\le C_{a,s}\eta^{1-2s}k^{-s}\).
Testing both inequalities against the same projection and multiplying by \(k\) gives (9).
The positive gap between \(c/r\) and \(t/r\) permits the integer choice of \(m\) for all large \(k\).
The extra \(1\) in (10) allows approximation of the infimum.

Each \(Y_i\) has normalized trace \(\mathrm t(Y)/r\), while the output of each block row lies under the full twist of \(H_0\) with normalized trace \(h\) per copy.
The kernel \(W\) is defined over \(D\) by elimination.
The same twisted multiplier acts on every input and output coordinate, commutes with the scalar matrix and maps \(Y_i\) onto \(Z_i\) on affiliated columns.
Its rank on \(W\) equals that of the twisted projection because it is invertible in the twisted corner.
The factor \(r^{-k}\) scales both sides of (5).
Combining the two kernel estimates would give \(\lambda\eta h\, k^s\le (C_{a,s,\eta}+1)M_k^2\), impossible for the chosen \(s\).

For an optimizer \(e\) over \(D\), adding rows tests the image on the kernel of projection onto \(\Phi(e)\).
Removing rows tests the complement of the projected image at price \(r-t\), since its rank on \(q\) is \(r\,\mathrm t(q)-u(e)+u(e-q)\).
Both new spaces are over \(D\).
Supermodularity extends these two comparisons to arbitrary projections by meet and join.
Where the finite envelope \(b\) is differentiable, every optimizing line has slope \(b'(t)\) because it touches \(b\) from below.
The nested extreme cuts thus coincide by faithfulness and equal the optimizer over \(D\).
On each open interval between crossings the constant slope forces a constant cut by nesting.
Its two one-sided values give the required extremes at a crossing, including endpoint atoms.
The zero corner is immediate, and the coordinatewise twist and adjoint on each tracial ultrapower preserve the original pair as required by C1106.

### Products

For scalar rows the only tests over \(D\) are zero and one, giving (1) at \(t=\mathrm t(X)\).
A nonzero column has rank one, forcing \(c_F=1\) and \(\delta_F=0\) even with the ultrapower tests.
For \(r\ge2\) the exchange obstruction would require \(1+4/(r-1)\le1\).
For \(r=1\) the unital twist of the division ring is injective.

In dimensions five and six, (1) makes the optimal law of a \(j\)-dimensional space \(U_1\) over \(D\) constant at its mean \(j\).
The symmetric extension estimate gives the required intersection bound because \(f_0\) increases and \(f_0(r-2)=r/2-1/(2(r-2))\).
The zero space contributes zero, and at \(j=r-1\) the full space gives equality.
Complementing inside \(B_1\) and transferring gives the constant law \(r/2\) for \(B_2\).
Applying the same estimate to \(B_3=Y(B_2)\) and subtracting \(d_3-d_2=\binom{r+1}{3}\) gives bounds \(10/11\) and \(10/7\) before integrality.
The unitary twist is compatible in C1116, so its domain assertion applies through dimension four.
Reversal preserves degrees and exchanges right and left dimensions through the involution of \(D\).
The argument leaves general higher-degree products in five variables undecided.

### Inputs and sources

I checked the cited arguments at these uses against [R791](Yin_R_A0791_v1.md#finding), [R1060](Yin_R_A1060_v1.md#finding), [R1063](Yin_R_A1063_v1.md#finding), [R1066](Yin_R_A1066_v1.md#finding) and [R1071](Yin_R_A1071_v1.md#finding).
For the last four, restoring the initial selectors and omitting later assessment additions in memory reproduced the reviewed hashes.
I reused their coverage of the unchanged inputs, including the tracial foundations and the domain theorem through four variables, without re-auditing the external proofs.
As in R1066, the exchange estimate uses the infimum over invertible multipliers without requiring attainment.

I found the source evidence adequate.
The GGOW20 unit checks the full-rank criterion for square complex tuples in Theorem 1.4, published p. 227.
I checked [IKQS13, arXiv v2, Definition 4, p. 6](../../literature/pdf/IKQS13--arxiv-v2.pdf#page=6) against C993 and [R951](Yin_R_A0951_v1.md#finding).
The second Wong sequence iterates image after inverse image starting at zero.
Both references give comparisons only.
The relative inverse recursion with a controlled cokernel loss and the approximation over finite tracial algebras are proved in C1120 itself.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1120_v1.md#statement) | All prices and corners, ultrapowers, scalar rank, both sides of the product bounds and the finite tracial substitution formula. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1120_v1.md#argument) | Whole argument through (1)–(10), the two extremizers and the linear and quadratic consequences. |
| [Finding](#finding) | [C837](../../claims/Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Relative inverses, algebraic images, sums and kernels on affiliated columns. |
| [Finding](#finding) | [C1102](../../claims/Yin_C_A1102_v1.md#decision-reviewed-alternating-chains) | Normal twists on matrices and affiliated columns, tensor identities, Fourier adjoint, exchange obstruction and reversal. |
| [Finding](#finding) | [C1106](../../claims/Yin_C_A1106_v1.md#decision-reviewed-optimal-law) | Extreme spectral cuts, convex rescaling infimum on corners and iterated ultrapower invariance. |
| [Finding](#finding) | [C1109](../../claims/Yin_C_A1109_v1.md#decision-reviewed-quadratic) | Projections over the division ring, intersection bound for the upper endpoint, symmetric extensions and exchange estimate (6). |
| [Finding](#finding) | [C1116](../../claims/Yin_C_A1116_v1.md#decision-reviewed-equivariant-tables) | Orbit dimensions, bases on both sides and the compatible domain theorem through dimension four. |
| [Finding](#finding) | [GGOW20](../literature/GGOW20/Yin_U001.md#exact-interface-and-definitions) | Theorem 1.4 for complex matrices as a comparison. |
| [Finding](#finding) | [C993](../../claims/Yin_C_A0993_v1.md#the-increasing-sequence) | Second Wong sequence for the two coefficient spaces and attribution to IKQS13. |
