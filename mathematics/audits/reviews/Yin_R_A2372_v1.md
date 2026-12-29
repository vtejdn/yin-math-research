---
author: Yin
---

# Factorial traces realizing the two-letter ranks

## Finding

On 2026-12-29T18:07 UTC an isolated agent outside proof development independently reviewed the entire statement, model and argument of [C2402 v1](../../claims/Yin_C_A2402_v1.md#statement) for Yin.
The initial review used the fixed Claim, the Task contract and the mathematical inputs below, without development discussions, author defenses or prior verdicts on the Claim.
The reviewed working copies of C2402 and C2400 had Git blob identifiers `e4890cc9f9bbdbe5695721c7f2faec533fda8256` and `38a2cfd028f36b28b2ddadd4cbed22cd1e68604c` respectively.
The other bound project inputs agree with commit `b6ac50434cfc3e08bc58926f0ba6396efabd246f`.

**The proof establishes all three assertions.**
The review covers the earlier Claims at the uses specified below and leaves their other conclusions and the full reconstruction problem of A0009 v6 outside its scope.

### Models and continuity

The Haar coordinate embeddings are normal and preserve the probability trace.
Taking just the positive masses gives a faithful normal tracial state on the bounded product, with the same trace on the diagonal circle algebra.
Each graph to which the proof applies C839 or C981 has finitely many edges, even when the vertex of the outer loop is this countable product.
The reduced law on the stable letters alone agrees with the free group trace.
The cancellation parts of their left translations have orthogonal initial spaces and the other parts have orthogonal ranges, giving the two bounds \(\sqrt j\).
Faithfulness transfers the norm by moments.
At infinity the normalized complex combination has one creation and one annihilation of norm one before scaling by \(1/4\).
Thus all pairs define states on the same universal algebra.

In the conditional moment calculation a surviving label word must reduce to the identity.
At length \(2b>0\) the terms with fewer than \(b\) labels have total norm \(O_b(j^{-1})\) after normalization.
With \(b\) labels each opposite pair is forced and the matching is noncrossing.
The two orientations require separate checks.
A nonconstant \(U^n\) between \(s_a\) and \(s_a^*\) is centered over \(V_a\), while the reverse order produces \(V_a^n\).
No other pair of that label remains to remove this power, so the first enclosing edge or the final expectation kills it.
This yields the region rule with weight \(1/16\) per pair, since the ratio of distinct assignments to \(j^b\) tends to one.
Odd lengths vanish and the empty pairing leaves the exterior monomial.

In the scalar rule, removing an internally paired block preserves the total exponent in its surrounding region.
Centering therefore cancels all pairings with such a block.
In any remaining pairing a shortest chord joining different blocks has only within-block chords inside it.
Its inner region contains just one centered Laurent power, giving zero.
This verifies the alternating moment test with the Fock marginal of C844, and Fourier testing recovers the conditional law.
The uniform degree bound makes the conditional expectations continuous in a fixed finite-dimensional space, so averaging uses only weak convergence of the probabilities.
At the last loop the all-centered reduced terms vanish and every cancellation shortens the word.
Induction gives continuous polynomial moments, and uniform norm approximation gives weak star continuity.

At a finite point mass a positive-length reduced old segment is centered over the vertex and hence over \(C\).
This verifies the simultaneous graph rule in the iterated model.
After replacing \(s_a\) by \(Ws_a\), the only additional reversals requiring expansion are \(W^*fW\) between a negative and a positive step.
For equal labels \(f\) is already centered over \(C\).
For different labels the expectation term exposes two distinct old labels and cannot create an inverse pair.
Thus the old law survives the substitution.
Taking the limit of both moment families along \(\delta_j\) gives the asserted free Haar and scaled circular law at \(\delta_\infty\).

### Rank comparison and equality

The elimination of C983 uses pivots \(1,W\) for the two directions of crossing, so it has the same rank shift in the product and every coordinate model.
Filling a leaf trial of projection \(e\) adds at most the trace of \(1-e\) to the range join, since the added image comes from the complementary domain.
This dimension argument also works at the noncommutative product vertex.
For a fixed loop projection over \(C\), the remaining joins are coordinatewise and the defect is the weighted mean of the individual defects.
Maximizing with a common projection gives at most the mean of the individual maxima.
Subtracting from the common width gives (2) in the stated direction for all star matrices.

For finite \(j\), independent Haar slots meet the polynomial null-set and product-law hypotheses of C2400.
Rescaling the stable letters is an automorphism of the algebraic graph ring fixing the vertex, so the greatest rank still restricts to \(g_j\).
At infinity C977 allows arbitrary Sylvester competitors with the coefficient rank fixed.
The invertible change to the circular letter and its formal adjoint, followed by extension of competitors by zero on the extra letter, gives greatest rank on one polynomial letter.
Evaluation at one ensures fullness of that letter in the greatest rank.
Localization then permits comparison in both directions with the free Haar rank.
This works over all of \(C\) for the measurable border and over Laurent polynomials for the unstarred marginal, since \(g\) extends across \(u^{-1}\) with the fraction field rank there.
All the \(X_j\) have full rank, so \(X\) has both supports equal to one and admits the affiliated inverse used in (3).

After right multiplication by \(X^{-1}\) the outgoing and incoming coefficients are \(Q\) and \(P(U)X^{-1}\).
The loop uses the same projection at both ends with independent image columns.
Eliminating \(X_j I_d\) in (4) gives exactly this join in (3) and a rank shift of \(d\).
The border uses only positive powers of \(X_j\), allowing the Haar substitution at infinity even for measurable \(F\).
In (5) the extra constraints contribute \(ld\) pivots, and the full leaf of width \(3d\) cancels from the rank formula.
The single input \(y\) supplies the simultaneous column \((0,-P(U)y,-y,\ldots,-y)\), while the two occurrences of \(V(U)\) use independent inputs.
These checks give the displayed signs and the remaining subtraction of \(d\).

For finite support, negating the combined objective gives C2400 with coefficient one on the common trial dimension and weight \(\mu_j\) on the inner dimensions and corresponding cost.
Repeated uses of \(U\) share a slot, the other Haar slots are independent, and the scalar edge uses empty tuples.
Both infima over \(V\), measurable and rational, change by at most \(p\sum_j|\mu_j-\nu_j|\) when the masses change from \(\mu\) to \(\nu\), by the bound on the optimized \(L_j\).
Finite support approximation thus transfers equality of values without any assertion of a common rational minimizer for infinitely many costs.
For a rational trial the cleared basis \(D(U)\) and \(F\) have the same affiliated image.
The identity \(X_j^{-1}D(U)=D(X_j^{-1}UX_j)X_j^{-1}\), with diagonal factors of the appropriate sizes, gives exactly C2398 (9).
The pencil shifts cancel for rectangular matrices, with zero widths giving zero rank directly.

Faithfulness and extremality of the unstarred ranks now follow from C2398.
Successive Hankel increments recover all tails and hence also the atom at infinity.
For each \(N\ge1\), the ranks for \(\delta_\infty\) and \((\delta_N+\delta_{N+1})/2\) agree through level \(N\) on the unstarred algebra, but the latter gives \(N+1/2\) on \(H_{N+1}\).
Equal traces would give equal kernel dimensions by the bounded Gram spectral measures.
Thus the map of the compact parameter space into the Hausdorff trace space is an embedding.

### The ambient estimate and extremality

Phase symmetry centers the polar unitary on each summand.
Fix \(n\ne0\).
For finite \(j\), distinct reduced group words in the two approximants give a nontrivial group label around \(U^n\).
For equal words the first inverse letter gives a centered reversal, and a first positive letter produces \(V_a^n\), centered at the next permitted reversal or killed by projection onto \(C\).
The products pass from \(L^2\) approximation to \(L^1\) by Cauchy–Schwarz.
At infinity freeness applies to the centered polar unitary and \(U^n\).
This proves both orientations of (6), including after taking the diagonal expectation.

By the reduced rule, any nonempty product of \(C\)-centered letters from consecutively distinct \(B_i\) has trace zero even after a terminal shift by \(W^k\).
It gives the orthogonal summands and the first-index decomposition used for \(P_i\).
Conjugation by \(v\) gives \(S'=vW\), and commuting \(W\) through \(U\) gives \(h_{-1}=W^*v^*UvW\).
Right multiplication by \(h_i^{\pm1}\) acts at index \(i+k\) on a coefficient of \(W^k\).
For \(k\ne0\) this permits the empty word, and for \(k=0\) no allowed word can cancel completely.
Thus the projections reduce this right action.
Every nonzero power of \(h_i\) prepends a centered letter at \(i\) on the projected space, giving orthogonal translates by taking differences of powers.
The mean of the norms of the projections of \(z'\) onto the first \(m\) translates is at most \(\|z'\|_2/\sqrt m\).
The conjugation errors are bounded using \(a\) and \(a+4b\) for the two commutators.

For the trace-subtracted vector, (6) gives \(\|[c,v]\|_2=\sqrt2\|c\|_2\) on the remaining centered circle component.
At \(m=144\) the resulting bound is
\[
 \left(1-\frac{1+\sqrt2}{6}\right)\|z'\|_2
 \le 144(1+\sqrt2)(2a+4b)+b/\sqrt2 .
\]
The positive left coefficient gives a uniform constant in the whole ambient algebra.
The polar unitary \(S\) belongs to the generated von Neumann algebra, so (1) controls its bounded central sequences and forces its center to be scalar.
The Haar algebra excludes the matrix case of the tracial factor dichotomy.
The tracial \(L^2\) space of the generated algebra embeds in the ambient one.
For a dominated tracial state its representing vector is central by the trace identity and normality of both actions, the right action being obtained from the left by the adjoint isometry.
The same estimate applies by density and forces this vector to be scalar.
Normalization proves extremality.
I checked the applicable statements and conventions in the Anantharaman–Popa draft at the passages below, without a separate audit of their proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2402 statement](../../claims/Yin_C_A2402_v1.md#statement) | All three assertions and the specified model for every probability on the compactified positive integers. |
| [Finding](#finding) | [C2402 argument](../../claims/Yin_C_A2402_v1.md#argument) | Entire proof from conditional moments through the common and inner trials to the ambient estimate and extremality. |
| [Finding](#finding) | [A0009 v6 contract](../../tasks/Yin_T_A0009_v6.md#contract) | Tracial specialization and restriction to scalar matrix ranks on this two-letter example only. |
| [Finding](#finding) | [C839](../../claims/Yin_C_A0839_v1.md#decision-reviewed-reduced-graph-law) | Faithful reduced graph law, orientation of reversals, conditional expectations and scalar free products. |
| [Finding](#finding) | [C844](../../claims/Yin_C_A0844_v1.md#decision-reviewed-spectral-model) | Tracial representations and the Fock pairing and normalization for the two semicirculars. |
| [Finding](#finding) | [C977](../../claims/Yin_C_A0977_v1.md#decision-reviewed-internal-free-ranks) | Greatest free polynomial and free group ranks over the two fixed star coefficient algebras. |
| [Finding](#finding) | [C981](../../claims/Yin_C_A0981_v1.md#decision-reviewed-incidence) | Affiliated incidence formula, independent range contributions on loops and summed dimensions. |
| [Finding](#finding) | [C983](../../claims/Yin_C_A0983_v1.md#decision-reviewed-graph-maximum) | Algebraic elimination with an identity leaf and common rank shifts. |
| [Finding](#finding) | [C2398](../../claims/Yin_C_A2398_v1.md#decision-reviewed-unbounded-matrix-tests) | Localization, finite and infinite marginal ranks, pencil formula (9), faithfulness, extremality, Hankel recovery and the unstarred cutoff. |
| [Finding](#finding) | [C2400](../../claims/Yin_C_A2400_v1.md#decision-reviewed-rational-optimizers) | Common choices in the finite problem, rational descent and the graph consequence at finite Haar vertices. |
| [Finding](#finding) | [AP18, §2.6](../../literature/pdf/AP18.pdf#page=51) | Printed pp. 45–47, GNS construction, Theorem 2.6.1 and the two actions on the trace Hilbert space. |
| [Finding](#finding) | [AP18, Corollary 2.4.14](../../literature/pdf/AP18.pdf#page=46) | Printed p. 40, tracial factors with and without minimal projections. |
