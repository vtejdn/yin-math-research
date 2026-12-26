---
author: Yin
---

# Two-sided formal inverses at a prescribed regular rank

## Finding

At 2026-12-26T18:58 UTC I independently checked the full statement and argument of [C1992 v1](../../claims/Yin_C_A1992_v1.md#decision-initial) for Yin.
I find the proof correct, including the claim for arbitrary commutative unital coefficient rings and the simultaneous choice of the matrix for both localizations and both norms.
I took no part in developing the proof.
In an isolated context I used only the fixed mathematics, the [A0001 contract](../../tasks/Yin_T_A0001_v1.md#contract), the review instructions and the applicable rules.
I received no development dialogue, drafts, strategy records or previous verdicts on this claim.
I formed my mathematical judgment before checking the selected decisions and review coverage of the cited inputs.

### The trace test and the rank

Pairing with \(E_{ij}g^{-1}\) reads entry \(ji\) at \(g\).
In (2) cyclic permutation gives \(t((BZ)X)-t((ZB)Y)\), with finite sums at each test.
This proves both directions, and over a field vanishing of the trace difference on the kernel of the difference map permits linear extension from its image.
For (3), the invariances give \(X_0 B=BY_0=XB\).
The two regularized support factors have norm at most one, so their strong limits give the complementary traces by evaluation at the finitely many identity columns.
The off-diagonal compressions have trace zero by cyclicity.

After primitive normalization, the two disjoint alphabets on either side of the original group element identify the chosen input row and column even when that element is the identity.
Each output entry therefore contains every nonzero coefficient of the primitive matrix, which proves (7) also when \(n=1\).
The triangular factors are units.
For each signed sum a nonbacktracking cycle would give a reduced relation in distinct free generators.
The \(k-1\) or more forward outputs of an input have disjoint sets of children, each set carrying at least \(1/(k-1)\) of the parent's squared mass in a kernel vector.
Iteration rules out any nonzero square-summable kernel vector, also for the adjoint.
Consequently the right factor has dense range and the left factor preserves the kernel.
Right coset decomposition preserves the canonical trace under inclusion, giving (4), while the balanced signs give zero augmentation.

### Splitting the difference map

The uncancelled prefix uniquely recovers \(b,g,r,s\) and the remaining word in (9).
Thus (7) and the two squared signs give \(D_L L_0=I\), and reading the suffix gives \(D_R R_0=I\).
For (10) the potential overlap at degree one fails because the second letter would be a \(u\) instead of a \(v\).
At higher degrees deletion leaves the suffix restriction unchanged even with empty remainder, since the prefix ends in a \(v\).
Appending a suffix starting in a \(u\) cannot change the allowed prefix indices for a remainder in \(H\).
This checks the choice of the first \(M\) admissible indices on both sides.
It follows that \((I-L_0D_L)\partial_0(X,Y)=R_0(X-L_0D_LX)\) in positive degrees, and the second component of \(h\partial_0\) is \(Y-R_0D_LX\).

In degree zero the suffix term of (11) requires \(b=j,y=e\), and the prefix term requires \(a=i,x=e\).
At their intersection the correction in \(Y'\) adds \(X_{11}(e)-Y_{11}(e)\) on the identity diagonal, leaving precisely the same scalar subtraction as in \(X'\).
This proves (8) in all degrees.
Every cancellation costs at least two letters and \(J-J_0\) kills the scalar component of \(s\).
Hence \(K\) lowers degree by at least two and preserves \(\operatorname{im}J\) since \(T_*J=JsJ\).
The finite inverse series preserves this image as well, so \(T_*^{-1}Js\) acts as the identity on \(\ker\partial\).
The highest component of \(BT+cI=0\) forces \(T=0\) by \(D_LL_0=I\), then \(c=0\).
With \(M=1\) no division is needed, even in the presence of zero divisors.
On the kernel and cokernel the terms \(TB\) and \(BT\) respectively induce zero.
The scalars therefore agree also for products, and the two defect projections have equal trace by polar decomposition.

### Norms and coefficients

For either weight the length change in each sampled prefix or suffix is uniformly bounded.
Each average has \(O(M^2)\) entries and bounded reuse of any entry across outputs, so Hölder gives \(O(M^{-2/q})\) in operator norm.
The degree-zero extraction uses only one free \(H\)-argument at a time and obeys the same bound.
The factor \(L_0D_L\) is bounded uniformly for \(M\ge k/4\) by unique prefix reading and \(O(k^2)\) choices per input.
Hence \(h\) and the matrix component of \(s\) cost \(O(k^{-2/q})\).
Cancellation of the first applied letter is necessary for every lower term.
Its disjoint input restrictions give \(O(k^{1-1/q})\), and the other letter sum costs \(O(k^{1/q})\) since \(q<2\).
Thus each multiplication error is \(O(k)\) and \(\|K\|=O(k^{1-2/q})\) tends to zero.

The degree-zero projection and \(D_L\) on the first component give a lower bound for \(\|J_0(T,c)\|\) proportional to \(|c|+k^{2/q}\|T\|\).
The \(O(k)\|T\|\) perturbation is absorbed for large even \(k\), proving closed range and uniqueness for \(J\).
The inverse series now preserves this closed image, and \(I-T_*^{-1}h\partial=T_*^{-1}Js\) maps into it.
Thus the distance is at most \(2\|h\|\|\partial(X,Y)\|\) once \(\|K\|<1/2\).
For each base \(2\) and \(3\) the largest power below \(k\) is at least \((k-1)/3\ge k/4\), so one \(k\) suffices.

Since \(\phi J=0\), (12) gives both inverse equations.
Every nonzero term on a test of degree \(d\) uses at most \(\lfloor d/2\rfloor\) factors from \(h\) and subsequent applications of \(K\), each with denominator dividing \(M^4\).
The bounded extension agrees on these tests, and duality reverses the weight while inversion preserves length, proving (6) with the stated arithmetic.
Coincidence would force integer values and hence finite support by (6), contradicting augmentation.
Choosing a base coprime to a specified prime avoids denominators at that prime.

### Scope of the reduction

The contrapositive of C96 part 2 supplies a rational failure on a finite direct power, which remains torsion-free.
I checked the use of this implication against [R132](Yin_R_A0132_v1.md#whole-finding), retaining its stated division-closure criterion without re-auditing the external proof.
Minimize the sum of row and column counts among rational failures over all torsion-free groups and write the rank as \(j+\theta\), \(0<\theta<1\).
Deleting a column gives integer rank in \([j+\theta-1,j+\theta]\), hence rank \(j\).
Faithfulness allows zero increments among the first \(n-1\) columns to be discarded.
The remaining \(j\) columns together with the last one give the original fractional rank, forcing \(n=j+1\) by minimality, including \(j=0\).
The adjoint is still rational, so the same reasoning gives \(m=j+1\).
This verifies the rational adaptation of the [size argument](../../claims/Yin_C_A0892_v1.md#the-size-of-the-witness) covered by [R849](Yin_R_A0849_v1.md#finding) in the complex setting.
Restriction to the generated subgroup and free extension preserve the required trace and torsion-freeness.
The comparison with C1401 agrees with [R1357](Yin_R_A1357_v1.md#finding) for nonzero inputs in the indicated fields.

For an involution the projection \((1-h)/2\) indeed has trace \(1/2\).
At fractional rank a square-summable right inverse would give dense range by translation, while \((Q,0)\) has positive trace discrepancy and would contradict (2) by density if \(Q\) had \(\ell^q\) coefficients.
The construction allows \(B\) and the group to depend on \(p,R\) and gives no multiplication of arbitrary inverse expressions or resolution of A0001.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1992 statement](../../claims/Yin_C_A1992_v1.md#statement) | All hypotheses, trace tests, fixed size and rank, scalar actions, ring and norm quantifiers, arithmetic and decay. |
| [Finding](#finding) | [C1992 argument](../../claims/Yin_C_A1992_v1.md#argument) | Whole proof including both degree regimes, cancellation estimates, exact inverse, closed range, duality, least-size reduction and endpoint. |
| [Finding](#finding) | [C96](../../claims/Yin_C_A0096_v1.md#decision-alternating-coefficients) | Contrapositive of part 2 for rational matrices on some finite direct power of a torsion-free group. |
| [Finding](#finding) | [C892](../../claims/Yin_C_A0892_v1.md#decision-reviewed-minimal-fractional-matrix) | Column and adjoint argument through squareness and the two defect traces in \((0,1)\), rechecked under rational minimality. |
| [Finding](#finding) | [C1401](../../claims/Yin_C_A1401_v1.md#decision-reviewed-tree-injectivity) | Comparison only with the earlier injectivity conclusions on a prescribed sequence space and on finite columns. The forest argument here is independent. |
