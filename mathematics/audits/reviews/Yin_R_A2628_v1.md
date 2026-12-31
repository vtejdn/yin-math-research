---
author: Yin
---
# Independent review of the determinant bound for an exposed set of coefficients

## Finding

On 2026-12-31T01:30 UTC I found the full [statement](../../claims/Yin_C_A2646_v1.md#statement) of C2646 v1 proved by its [argument](../../claims/Yin_C_A2646_v1.md#argument) at the stated scope.
I reviewed it as a separate agent who took no part in developing the proof.
I used the original Task contract, the fixed mathematical text and the four direct inputs bound below, without prior findings, development discussion or author responses.

The regular trace summed over coordinates agrees on the support subgroup by the right coset decomposition.
Eliminating the diagonal of group units in \(L\) preserves nullity and the full logarithm by the shear and product identities of C513.
Every static coordinate matrix in C2641 is numerical here, so the integer rank and finite logarithm hypotheses hold.
The determinant of \(L\) with scalar labels is \(x^{-\mathbf 1}f(x)\).
The diagonal occurrences have distinct positions and independent variables even for repeated group labels.
Each choice \(M\) therefore gives exactly one complementary static determinant at exponent \(a=\mathbf 1-\mathbf 1_M\) of \(f\).
If all vanish, every candidate for the rank maximum in C2641 is at most \(n+m-1\), and eliminating the \(m\) pivots gives the claimed rank loss.

Otherwise the height of \(M\) differs from that of \(a\) by the same constant for every choice.
In the second linearization the added bottom rows are \(q_i+x_i p_i\).
Scaling just those outside \(M\) by \(x_i^{-1}\) multiplies the determinant by \(x^{-a^0}\) and gives the replacement variables \(x_i^{1-2a_i^0}\).
The identity rows after multiplication by \(L_M^{-1}\) leave a principal block with positive expansion sign.
Only the empty toggle contributes to its constant term, so \(\det L_M=c\) with its sign and C2641 (2) gives (5) of C2646.

Replacing rows at \(W\) in order by the alternative rows at \(U\) gives the same identity-row expansion with remaining minor \(C_{U,W}\).
Thus \(c\det C_{U,W}\) is integral even for mixed minors.
For a supported permutation in this minor the adjusted total is
\[
  \sum_{i\in U}\bigl(d_i-b\chi(k_i)\bigr)-\sum_{j\in W}d_j .
\]
All summands along individual arrows are nonnegative, so discarding positive arrows retains either all supported products or none, including when products cancel.
For \(W=U\) the total is \(b\) times the height drop from \(a^0\) to the toggled exponent.
This proves (6) before collecting any group images and supplies the common denominator \(|c|\) for C2645.

The toggle vectors are \(\operatorname{diag}(\epsilon_i)(a-a^0)\).
Hence the restriction from C2645 is also an isomorphism on \(V\), and it separates all the supported toggles.
Applying the character formula there cancels the two signs on the original labels and gives (3).
Surjectivity of restriction forces each retained word to have height zero.
An integer character separating distinct support images exists by avoiding finitely many proper hyperplanes in the dual of the free quotient, with zero allowed for a singleton image.
Then \(V\) lies in the kernel of the surjection onto \(\Lambda\otimes\mathbb R\), giving the dimension bound, and (3) forces each word image in the torsion-free quotient to vanish.

The principal minors are bounded by \(B/|c|\le B\).
For \(d>0\), C2645 (4) with \(D=|c|\) gives integral \(cS\) and bounds each of its entries in modulus by \(K_d|c|^d\), which yields (2) even after collection.
Scaling the compressed square adds \(d\log|c|\) to its full logarithm, so the initial \(\log|c|\) gives precisely the correction in (1), also for a negative \(c\).
For \(d=0\) the empty factor gives \(\log|c|\ge0\), including the case of no variables.

At zero character the discarded arrows run exactly between strongly connected components.
Triangular factorization preserves the full logarithm and simultaneous injectivity.
Each final block of \(S\) comes from a single original component.
Thus a unit of nullity there gives a unit in that component by C2645 and then in the original triangular matrix by restricting the input to the prefix ending at that component.
This argument needs no additivity of nullities across triangular blocks.

Under the kernel hypothesis on \(V\), (3) identifies the word map with the original restricted map through an invertible signed coordinate change.
Each block sublist still has at most one independent relation, since relations in the abelianization of its own subgroup give relations in \(\Lambda\otimes\mathbb R\) for \(H\) and extend by zero.
Inversion preserves this rank condition.
The linearization of each nonempty block has numerical static entries, one inverse label occurrence per index and unitary pivots, so the square alternative of C2642 applies in the torsion-free group.
Inverting variables and shifting all exponents by a fixed monomial preserve coefficients after the same variables have been set to one.
For injective \(J\) the resulting nonzero block coefficients multiply to a single nonzero coefficient of the specialized normalized determinant because the variable sets are disjoint.
Its denominator divides \(|c|\) by (1), even if some original terms cancel upon specialization.
This gives the lower bound \(-\log|c|\) for the unscaled sum and hence the asserted sign.
For the full support take zero character, so a singular \(J\) instead has a singular block with at least one unit of nullity, which passes to \(T\).

The weaker assertion for a selected face genuinely needs care about injectivity.
Take \(A=(1)\), \(P=(-1,1)\) and \(Q=(1,1)^{\mathsf T}\), so \(f=1-x_1+x_2\).
Assign both labels the same infinite cyclic generator of height one.
Then \(T=1\), but the maximal face gives \(d=1\), normalized determinant \(1-y\) and a trivial word since the height has trivial kernel.
Thus \(J=0\).
The comparison concerns the full logarithm and supplies no omitted-zero estimate for a singular \(T\) in general.
It leaves the unrestricted Task open.

For source coverage I found the four cited internal inputs sufficient for the uses above.
I checked their relevant mathematical passages and hypothesis matches, taking their underlying results as inputs.
I did not re-audit their external sources or review the full Task for completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2646 v1 statement](../../claims/Yin_C_A2646_v1.md#statement) | All hypotheses, choices of height and coefficient, bounds, identities and sign alternatives. |
| [Finding](#finding) | [C2646 v1 argument](../../claims/Yin_C_A2646_v1.md#argument) | Whole proof, including both linearizations, mixed minors, compression, rank transfer and specialization. |
| [Finding](#finding) | [C2641 v1 statement](../../claims/Yin_C_A2641_v1.md#statement) | Numerical static data, maximum rank and tied matching comparison. |
| [Finding](#finding) | [C2641 v1 argument](../../claims/Yin_C_A2641_v1.md#argument) | Coordinate pivots, row scaling, exact identity and nonnegative adjusted exponents. |
| [Finding](#finding) | [C2645 v1 statement](../../claims/Yin_C_A2645_v1.md#statement) | Restriction, word identities, logarithm, rank and effective bounds with common denominator. |
| [Finding](#finding) | [C2645 v1 argument](../../claims/Yin_C_A2645_v1.md#argument) | Componentwise elimination, triangular comparison, minor preservation and entry estimate. |
| [Finding](#finding) | [C2642 v1 statement](../../claims/Yin_C_A2642_v1.md#statement) | Square alternative for numerical data and possibly specialized coefficients. |
| [Finding](#finding) | [C2642 v1 argument](../../claims/Yin_C_A2642_v1.md#argument) | Subgroup relation bound and coefficient comparison for the square case. |
| [Finding](#finding) | [C513 v1 logarithmic ring](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) | Summed trace, full logarithm, multiplicativity and block shears. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace normalization, omitted-zero convention and limits of this partial result. |
