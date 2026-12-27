---
author: Yin
---

# Complementary ranks, finite attainment and the binary lamplighter

## Finding

At 2026-12-27T11:10 UTC an isolated agent independent of proof development reviewed the full [statement](../../claims/Yin_C_A2071_v1.md#statement) and [argument](../../claims/Yin_C_A2071_v1.md#argument) of [C2071 v1](../../claims/Yin_C_A2071_v1.md#decision-initial), dated 2026-12-27T11:06 UTC.
I first checked the fixed mathematics, the [A0003 v3 contract](../../tasks/Yin_T_A0003_v3.md#contract) and the pertinent source arguments without development discussion or prior verdicts.
I then checked the selected dependency decisions and the scope of their findings.
The argument establishes the stated conclusions.
It leaves open both finite attainment from the boundary condition and complete deletion for torsion-free groups.

### Compression and rationality

For equal-trace projections \(p,q\), the kernel of \(p-q\) is the orthogonal sum of their common range and their common kernel.
Its complementary trace is \(2(\tau(p\vee q)-\tau(p))\).
Multiplication by \(s^*\) gives this formula for the commutator with \(s\) at \(p=e,\ q=ses^*\).
Inverting \(s\) preserves the rank, and the product rule bounds it for words.
Since each added translate costs at most its increase over \(e\), any finite enlargement of the marking changes the bound by at most a fixed factor.
Replacing \(e\) by \(1-e\) preserves every individual commutator rank, giving \(b(1-e)\le |S|b(e)\).

For a rectangular \(X\) the commutator of \(X^\dagger\) between its two supports factors through \([e,X]\).
Each of its two other nonzero corners has rank at most that of \([e,X]\) by the support identities in C540.
Thus the bound propagates through a finite expression over \(R_G\) even at \(b(e)=0\).
The rank losses in compressing \(Xe\) and in replacing \(eXYe\) by \(eXeYe\) are bounded by the ranks of \((1-e)Xe\) and \((1-e)Ye\), respectively.
Applying the product estimate in both directions gives invariance under invertible changes and \(f_X\sim f_{X^\dagger X}\).
For \(H=X^\dagger X\), the trace of the spectral projection of \(eHe\) on \((0,1)\) bounds its rank minus its trace and equals the rank of \(eH(1-e)He\).
This gives (2) with the summed diagonal trace and shows that \(f_X(e)+f_X(1-e)=\operatorname{rk}X+O(b(e))\).

The pencil realization of \(P=\pi_{\ker A}\) gives Schur complement \(+\alpha L^{-1}\beta=P\) in the proposed border.
Hence \(f_B\sim l\tau+f_P\), giving \(m=l+n\).
At \(e=1\) every candidate must have \(m=\operatorname{rk}A+\operatorname{rk}B\).
Failure for all candidates puts at least one entry of \(P\) in \(R_G\setminus D_G\).
C131 v1 applies to that very entry with a common choice of left and right fractions and the commutator sign of the contract.

### The two quantifiers in (3)

C1120 (2) applies to these maps between projection modules over any finite tracial von Neumann algebra.
No division ring hypothesis from the twist application enters that formula.
The independent \(d\)-by-\(d\) scalar coefficients of \(TE_{ih}s\) give exactly all the entries permitted in \(V\).
If \(eU\) is the sum of the coordinate images of \(W\), summing over \(h,s\) in any one output position before \(T\) gives \(\sum_s seU=e_SU\).
The separate choices of \(i\) give the full direct sum over positions.
Replacing \(W\) by \((eU)^k\) therefore preserves the summed image and can only increase the input dimension.
The supremum is nonnegative by \(W=0\), so its vanishing is exactly (4).

Write \(\Delta(e)=m\tau(e)-f_A(e)-f_B(e)\).
Monotonicity gives (4) from \(\Delta(e)\le Cb(e)\) with one integer \(j\ge C\) for all cuts.
Conversely the extra input from \(e_S-e\) costs at most \(w b(e)\), including the \(j\) identity coordinates.
This proves \(\Delta(e)\le w b(e)\).
The same bound at \(1-e\), together with \(\Delta(e)+\Delta(1-e)=O(b(e))\), proves the reverse estimate.
When \(k=0\) both matrices have rank zero and one can add an identity.

At a finite zero of (3) the nested image projections of \(Z\) and \(T^{\oplus d}\) have the same trace \(dk\), hence coincide.
Every initial column submatrix of \(Z\) is injective, so scalar Gram elimination puts the range projection in the rational matrix ring.
Its first block is the left support \(Q\) of \(A\), and \(AA^*+I-Q\) is invertible on the two complementary supports, giving the stated rational recovery.
Conversely the constant map has \(n+l\) inputs and \(2n+l\) outputs.
The border equations imply \(z=-L^{-1}\beta x\) and \(Px=0\), while \(Ax=0\) forces \(Px=x\).
This proves attainment with \(d=1\) for the constructed border, without requiring that a prescribed numerical opposite work.

### The integer-rank obstruction

With vanishing marked endpoints, constant signed current \(c\) gives total increment \((n-q)c\).
The kernel line for \(n=q\) contributes one after summing the projection diagonal over all positions in a cell.
A prescribed start with these lengths fixes the preceding zero, the two runs and the following one.
Thus \(\nu h=\sum_{n\ge1}2^{-2n-2}=1/12\) and the twelve copies have rank \(11\).
The same endpoint equations over \(\mathbb C(z)\) give exactly the jump of \(12\) required of the complementary rank in (6).

The extra marker makes all translated cylinder projections from \(-R\) to \(N+R\) orthogonal.
The shift adds just one level to the input tower and the lamp fixes it.
Each height identification by \(u^ic\) has initial projection \(c\), so the scalar column matrix with all output heights kept has rank weighted by \(\tau(c)\).
For fixed period \(a\), wrapping changes only a bounded number of columns.
Writing \(D=N/a\), a nonzero seam multiplier outside the finite set of \(D\)-th powers of exceptional evaluations gives \(D\) distinct good roots simultaneously for both matrices.
Zero Laurent rank needs no exclusion.
The rank error after division by \(N\tau(c)\) is \(O(1/N)\), proving the implication to (5) despite the shrinking cylinder.

In the bordered family the two run pivots can be selected independently.
Eliminating them adds only separate corrections to the common corner because the original run blocks do not interact off the border.
Each residual run has all its rows supported on the border columns and all its columns supported on the border rows.
Selecting bases separately therefore leaves a matrix of at most \(3b_0\) rows and columns whose entries are finite sums of separated products, including after zero padding.
This works for rectangular and deficient run blocks.
Fixing the other length bounds each integer pivot rank minus its linear term by (6).
On an infinite set with both offsets fixed, the residual rank must rise by \(12\) on the diagonal.
Some fixed minor one order above the off-diagonal rank is nonzero on infinitely many diagonal pairs and zero elsewhere off the diagonal.
Its finite square subarrays on those indices have unbounded rank, impossible for a finite sum of separated products.

For each proposed opposite of the correct total rank some fixed period consequently violates (5).
Along its towers \(|\Delta(e)|/b(e)\) grows linearly in \(N\) up to bounded error, while \(N\tau(c)\to0\) by the marker length.
Equation (2) transfers the failure to the complements, where the normalized states converge to the group trace.
This is compatible with uniqueness of the graph law.
For infinite cyclic lamps the difference of distinct lamp generators is injective, so the exact repeated-coordinate cut cannot be used there.

### Spectral gap and sources

The squared norm of \(e-\tau(e)\) in the trace Hilbert space is \(t(1-t)\) for \(t=\tau(e)\).
Each difference of conjugate projections is a contraction of rank at most \(2b(e)\) for the enlarged marking.
Thus \(\gamma^2t(1-t)\le2b(e)\).
Splitting the inputs at \(e\) bounds the absolute rank deviation by \(n\min(t,1-t)\le 4nb(e)/\gamma^2\), including both endpoints.
Adding this estimate for the two matrices proves sufficiency of the numerical condition in this case.
The free letters in C2009 and C2032 serve only for comparison.

The source interfaces suffice.
For precision, [C1985's linear operations](../../claims/Yin_C_A1985_v1.md#linear-operations-and-rank-arithmetic) give the rational matrix calculus.
The explicit source for matrix regularity is [JZ19, Sections 3–4](../literature/JZ19/Yin_U001.md#regular-closure-definitions).
The involution of \(R_G\) inherits positive definiteness from \(U\), so the matrix rings are star-regular and a rectangular corner has its actual relative inverse by uniqueness.
I used [JZ19, Propositions 4.2 and 6.1](../literature/JZ19/Yin_U001.md#epic-rank-linearization) at the recorded scope of the C131 equalizer.
Both C131 findings are self-reviews.
I checked the interfaces used here, including the scalar Gram pivots and the sign obtained from the balanced tensor identity.
I did not re-audit the original external proofs or unrelated parts of the supporting claims.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2071 v1 statement](../../claims/Yin_C_A2071_v1.md#statement) | All projections, a fixed stabilization before the infimum, attainment for some opposite, binary example and gap case. |
| [Finding](#finding) | [C2071 v1 argument](../../claims/Yin_C_A2071_v1.md#argument) | Whole argument through (1)–(6), including singular rectangular blocks, complementary cuts and the limits of the deletion inference. |
| [Finding](#finding) | [C1985 v1](../../claims/Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Rational borders, support recovery, matrix operations and the negative residue condition. |
| [Finding](#finding) | [C131 v1](../../claims/Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Unrestricted equation for the regular closure with both fractions. |
| [Finding](#finding) | [C540 v1](../../claims/Yin_C_A0540_v1.md#decision-reviewed-kernel-characters) | Three commutator corners for relative inversion. |
| [Finding](#finding) | [C1384 v1](../../claims/Yin_C_A1384_v1.md#decision-reviewed-compressions) | Compression before normalization, limiting graph laws and binary wreath products. |
| [Finding](#finding) | [C131 v2](../../claims/Yin_C_A0131_v2.md#decision-division-closure-criterion) | Pencil construction and inversion by scalar Gram pivots. |
| [Finding](#finding) | [C1120 v1](../../claims/Yin_C_A1120_v1.md#decision-reviewed-twist-descent) | Formula (2) for the finite list of maps between projection modules, with no finite attainment assumption. |
| [Finding](#finding) | [C173 v1](../../claims/Yin_C_A0173_v1.md#decision-two-run-kernel) | Signed operator, periodic two-run nullity and the determinant comparison. |
| [Finding](#finding) | [C177 v2](../../claims/Yin_C_A0177_v2.md#decision-reviewed-decorated-lamps) | Cell intervals, Bernoulli representation and kernel dimension. |
| [Finding](#finding) | [C138 v1](../../claims/Yin_C_A0138_v1.md#decision-periodic-scalar-test) | Lamp coordinates, infinite-order period variable and the infinite cyclic lamp obstruction. |
| [Finding](#finding) | [C2009 v1](../../claims/Yin_C_A2009_v1.md#a-finite-set-of-translations) | Gap hypothesis (2) on the group itself and comparison with (1) for a direct product. |
| [Finding](#finding) | [C2032 v1](../../claims/Yin_C_A2032_v1.md#argument) | Comparison with (6) in an amalgam and the separate scalar coverage hypothesis. |
