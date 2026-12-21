---
author: Yin
---

# Independent review of marked observations, state recovery and the potential criterion

## Finding

At 2026-12-21T10:59 UTC I found that the [argument of C1068 v1](../../claims/Yin_C_A1068_v1.md#argument) establishes its full [statement](../../claims/Yin_C_A1068_v1.md#statement).
I checked Git blob `fd33a21618b7268897a113821a510c819282b059`.
The boundedness hypothesis matters for uniqueness of the quadratic observation given the state.
This finding concerns the Claim alone.

I reviewed the mathematics for Yin in a separate agent context and took no part in developing or repairing the proof.
I received the objective, the fixed Claim, its input scope and the applicable rules.
I formed my initial findings from the statement, argument and mathematical inputs before consulting assessment rows and prior reviews.
I received no proof-development dialogue, author defense or prior verdict.

### Substitution, splitting and exact constraints

Splitting off an empty mark forces its value to vanish.
The zero substitutions give nonnegativity and the value zero for a zero mark, including empty dimensions.
Inserting or deleting a fitting block with no marks uses inclusion or projection on its variables.
The discarded rows contribute a square witness in the quadratic comparison and a projection factor in the exact comparison.
Thus splitting the two sets of marks of a direct sum gives the two independent values, even when the first set becomes available for fitting.

In the exact case the gain for adjoining \(BX\) to \(B\) vanishes by substituting \(Xw\).
Reversing the column order proves the right product bound, while output substitution proves the left one.
The lower block projection kills the first fitting columns in the triangular test, leaving the full rank of the lower diagonal block as a lower bound for the second gain.
These are the rectangular axioms in [JZLA20, §2.4](../literature/JZLA20/Yin_U001.md#rank-and-closures).
Conversely the two invertible operations in the displayed block argument remove \(KG\) and then \(-BT\).
The alternative triangular partition bounds the gain for \(KG\) by the gain for \(G\) over \(F\).
The factorization of \([B,C]\) through \([B,KG]\) works for every compatible rectangular \(U\).

### Quadratic cost with and without bounds

Unitary rotation and splitting give additivity of the nonnegative function of squared scale, hence homogeneity without a continuity assumption.
The two columns after the second rotation differ by a sign on an independent block.
Their equal values and the squared scale \(1/2\) give exactly the stacked single-column axiom of C1060.
Its comparison uses \(U=1\), and its extension by differences on the cone of squares precedes any operator bound.
The scalar bound then controls left multiplication on the quotient.
I checked that the two affine inequalities meet at the residual \((I+BB^*)^{-1}c\Omega\) and its image under \(B^*\), with density sufficient for both approximations.

For an arbitrary state the null space is a left ideal because \(\varphi(y^*ax)=\varphi((a^*y)^*x)\) vanishes for every \(y\) when \(x\) is null.
The infimum is the squared distance to the closure of a linear subspace, so it requires no bounded operator on the completion.
Evaluating the square witness column by column permits independent choices of right fitting variables.
For the resulting projected columns \(P\), the inequality \(PUU^*P^*\le PP^*\) bounds the sum of costs after mixing, even if the number of marks increases.

The shift by an integer preserves each of the two lattices in the moment sum.
Their common moments give \(q(x^{n+1})/q(x^n)=\exp(8n+4)\), excluding a bound for multiplication by \(x\).
Each integrated cost is dominated by a polynomial in the positive scalar variable.
For \(|s^2-1|<1\) the resolvent expansion has a geometric majorant independent of that variable.
Its coefficients give successive differences of the moments of \(y\).
The total mass fixes the first term, and polynomial approximation determines the law on \([0,1]\).
The change of variable is injective on \((0,\infty)\), where the two atomic supports are disjoint.

### Symmetry, normalization and maps

With empty fitting matrix the increment determines the potential.
Simultaneously permuting the marked and corresponding fitting columns in (5) leaves this value unchanged, giving (6).
The common denominator cancels in the restricted test of C1060.
The two inverse differences there converge after normalization uniformly to \(1\) and \(xx^*\), forcing traciality by polarization.
The separate test with \(CC^*=DD^*\) gives \(i\varphi(b^*b a-a b^*b)\) with the stated sign, and the two spanning assertions hold on the original algebra.

For a trace the positive segment is bounded below by the identity.
The differentiated logarithm series of C1059 converges uniformly there and cyclicity converts the summed column values to its trace derivative.
The denominator \(\log 2\) gives the unmarked normalization, and differentiation at zero cancels it in recovery.
The rectangular polar supports identify the two trace logarithms because the logarithmic function of the square vanishes at zero.
For exact constraints the integral gives the rank increment directly and equality of right spans gives both factorizations.

Pullback restricts the bounded operators to a reducing cyclic subspace.
Common entry bounds give a common compact spectral interval for each reciprocal approximation, including for mixtures of two states.
Polarization gives continuity in the reverse direction.
For ranks both maps are finite linear combinations of evaluations.
Expansion sends the block identity to rank \(m\), while the amplified vector state gives each expanded column weight \(1/m\).
The latter calculation concerns the specified product state.

### Evidence

I checked the cited steps against the selected C1059 and C1060 arguments and their evidence in [R1018](Yin_R_A1018_v1.md#finding) and [R1019](Yin_R_A1019_v1.md#finding).
I reused the definition inspection in the JZLA20 source unit and the AP18 checks of bounded functional calculus and polar decomposition in [R1019](Yin_R_A1019_v1.md#source-checks) without reauditing the external proofs.
I checked the exact expansion in C1066 and [R1023](Yin_R_A1023_v1.md#matrix-levels).
The forward map uses only block factorizations and direct sums.
I verified the [publisher's summary of Hey63](https://academic.oup.com/jrsssb/article/25/2/392/7035281) for the classical lognormal moment problem only.
The Claim proves its discrete example and separation test directly.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1068_v1.md#statement) | Both backgrounds, recognition, unbounded states, maps, fixed-bound topology, amplification and the three potential criteria. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1068_v1.md#argument) | Whole proof including empty blocks, rectangular contractions, the lattice example, the symmetry tests and recovery. |
| [Finding](#finding) | [C1059](../../claims/Yin_C_A1059_v1.md#decision-reviewed-comparison) | Both preorders, rank axioms, bounded unmarked recognition and differentiation of the trace logarithm. |
| [Finding](#finding) | [C1060](../../claims/Yin_C_A1060_v1.md#decision-reviewed-affine-cost) | State recovery before boundedness, the bounded single-column formula, restricted square test, pullback and amplification. |
| [Finding](#finding) | [C1066](../../claims/Yin_C_A1066_v1.md#matrix-levels) | Expansion and division by the block size for exact ranks. |
| [Finding](#finding) | [Sources and scope](../../claims/Yin_C_A1068_v1.md#sources-and-scope) | Hey63 summary as background on lognormal moment indeterminacy only. |
