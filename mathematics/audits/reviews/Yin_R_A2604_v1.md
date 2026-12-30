---
author: Yin
---
# Independent review of the clock equations and determinant bounds

## Finding

On 2026-12-30T22:30 UTC an isolated agent outside proof development reviewed the complete [statement](../../claims/Yin_C_A2623_v1.md#statement) and [argument](../../claims/Yin_C_A2623_v1.md#argument) of C2623 v1.
The initial review used the fixed mathematics, the direct inputs identified below, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and applicable rules, without prior findings or development discussion.
I find the three alternatives, the clock application and the reduction to smaller integral squares proved at the stated scope.
The estimates concern the stack with the matching equations on every original input.
They leave the general lower bounds in the contract open.

### Kernel dimensions and logarithms

For each test, affiliated row and column shears reduce \(C_i\) to its scaled scalar Schur complement and \(K_i\).
These invertible operations preserve rank over the affiliated algebra, so \(\nu(C_i)=\nu(D_i)\) even for unbounded \(D_i\).
This uses only the elimination behind [C448](../../claims/Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold), whose small singular value comparison there assumes a bounded complement.
If no test is injective, a nonzero test has both kernel and support of positive trace in a scalar corner of trace one.
The resulting nonintegral rank contradicts complex strong Atiyah when \(G\) is torsion-free.
The conditional conclusion of [C1114](../../claims/Yin_C_A1114_v1.md#statement) then gives an injective integral matrix on a torsion-free group, possibly different, with divergent negative logarithm since the tail \(a t^{-1+10^{-10}}\) has divergent integral at infinity.
This one witness defeats both torsion-free bounds.

Write \(k_j\) for the order of \(K_j\).
There are \(d=n+k_0+n\sum_{j=1}^r k_j\) input columns and \(d+nr\) rows.
Keeping all copies of a single injective test and just the other auxiliary equations yields \(d\) rows.
The shared coordinates occur in the first \(n\) diagonal blocks \(C_i\), and all remaining diagonal blocks are precisely \(K_0\) and \(n\) copies of each \(K_j\) for \(j\ne i\).
This works separately for each eligible \(i\).
With those auxiliaries disjoint, the selected matrix \(B_0\) is triangular in blocks and injective.
If the right side of (3) is finite, the [logarithmic ring identities of C513](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) sum the diagonal logarithms exactly.
If a term is \(-\infty\), injectivity still holds and the lower bound is automatic.
Empty pivots contribute zero.

For either choice of rows the difference \(B^*B-B_0^*B_0\) is a Gram matrix.
After adding \(\epsilon I\), the logarithm preserves this order by the resolvent integral and order reversal for positive inverses.
The traced logarithms decrease to their limits by monotone convergence after subtracting from a common upper bound for \(0<\epsilon\le1\).
Injectivity excludes a kernel atom, so the limits give twice the omitted-zero logarithms.
Bounded shears reduce \(Y\) to \(I\) and \(-B^*B\), proving the same factor of two for \(Y\) with the summed trace, even at \(-\infty\).

### The case of vanishing tests

Both \(V\) and \(V^m\) have Haar spectral law, so \(L(V)\) and its inverse are logarithmic units of logarithm zero.
Right multiplication by this inverse forces each \(F_i=L(V)^{-1}\) in the actual affiliated algebra.
In particular no assumption on the initial logarithmic integrability of \(F_i\) is needed.
The ordered call equation \(L(V)w=L(Va)v\) has only nonnegative degrees because \(a\in J\) and conjugation by \(V\) preserves \(\mathscr L_J\).
This also covers the separate label \(a^{-1}\).
The new auxiliary pivot is triangular with diagonal entries \(1\) or \(L(V)\), and at height zero each call simply copies its argument.
Consequently the constant matrix has logarithm \(\ell(T_*)\) and is a logarithmic unit by (2).
The polynomial estimate (2) of C513 applies on \(J\rtimes\langle V\rangle\) without any division ring assumption.
Eliminating the actual new pivot costs zero, and right cosets preserve the resulting bound \(\ell(T)\ge\ell(T_*)\) in \(G\).

Now keeping \(M\) and every test's auxiliary equations gives another injective square on all \(d\) columns.
For finite right side in (4), elimination of the original pivots adds \(\ell(K_0)+n\sum_{j=1}^r\ell(K_j)\) to the logarithm of the scaled \(T\).
Scaling \(T\) by a nonzero integer \(b\) adds \(n\log|b|\ge0\).
The same row comparison proves (4), with the infinite negative case again automatic.

### Clock and bounded complexity

In the [time lists of C2619](../../claims/Yin_C_A2619_v1.md#group-labels-at-the-different-times), setting all calls to one gives \(hbh^{-1}b^{-1}=g_0\).
The Boolean selector becomes exactly zero or one since \(z-1\) is an affiliated unit.
The inserted identity type therefore gives \(R_\nu=I_3\) and \(P_*=Q_*=I\) in the [stack](../../claims/Yin_C_A2619_v1.md#the-ordered-product-and-its-actual-positive-trace).
The fifteen lower coordinates have identity pivot and each color contributes \(S^{1-m}\) to the product subtracted at the upper left.
Thus the sixteen-coordinate matrix has logarithm \(\log 5\), including for changes of the data operations preserving this evaluation.

The small-space counts refer to the original measured construction.
Inserting the identity preserves the ordered product and changes the length by one, so the [starting trace](../../claims/Yin_C_A2619_v1.md#reading-the-position-by-two-finite-sums) is still of order \(m^{-3}\) at the new length.
Repeated tests vanish on the lifted inputs, with their own solves copied when necessary.
The retained original coordinates preserve dimension and the extra residuals vanish, so the lift and the bounded norm estimate for a fixed number of repetitions still give the stated counts.
This reasoning makes no small-space assertion for arbitrary substituted marks.

The clock projects onto \(\mathbb Z^2\) with free abelian kernel, and the lamps together with \(V^m,S^m\) form a normal free abelian subgroup of finite index.
Thus the clock is torsion-free and [C1393 (2)](../../claims/Yin_C_A1393_v1.md#the-integral-range) applies since Laurent polynomials belong to its coefficient field.
Integral rank excludes the third alternative for clock tests.
Using every coset in [C134](../../claims/Yin_C_A0134_v1.md#finite-coset-matrices) multiplies the spectral trace by the index and preserves integral coefficients.
An injective square has nonzero Laurent determinant, and one-variable factorization gives a mean logarithm at least that of the leading coefficient, each root \(\alpha\) contributing \(\log^+|\alpha|\).
The exceptional leading-coefficient zeros are null by induction.
The bounded positive part permits integration of the negative part by Tonelli, and iterating ends with a nonzero integer.
Division by the index preserves the sign, which therefore applies to the \(K_i\) and injective \(C_i\) over the clock.
Together with the separate hypothesis on \(K_0\), this proves nonnegativity without a rank assumption on the data.

The [linear systems of C347 v3](../../claims/Yin_C_A0347_v3.md#an-actual-linear-system-and-its-spectral-comparison) use only algebraic elimination here.
At inversion the enlarged pivot has the old invertible pivot and the actual invertible output as its Schur complement.
For rational coefficients, clearing denominators in auxiliary rows preserves the solve and clearing the output row gives the allowed scaling.
Clock pivots have the sign just proved, and \(1-Va\) and \(z-1\) have logarithm zero by infinite order.
The separate copies compose triangularly, so the stipulated signs on the other integral pivots suffice.
Fixed formulas and bounded coefficient sizes, including denominators, give bounded systems since long group powers are single labels.

Finally \(Y\) has order \(2d+nr\), strictly larger than each integral \(C_i\) and \(K_j\).
Bounded sizes bound all multiplicities, and (5) fixes the remaining scalar contribution in (4).
Thus without a rank failure, unbounded loss forces unbounded loss on the indicated smaller squares, with a fixed coefficient pattern along a subsequence by integrality and bounded coefficient sum.

The cited project inputs support their stated uses.
I found no missing substantive source for these deductions.
The review checks those interfaces and the entire local argument, without reauditing the underlying external sources or the full proofs of the input claims.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2623_v1.md#statement) | All hypotheses and alternatives, integer scalings, clock consequences and bounded-complexity implication. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2623_v1.md#argument) | Whole proof, including both row selections, height estimate, clock counts and substitutions, pivot signs, rank consequence and all direct input uses. |
