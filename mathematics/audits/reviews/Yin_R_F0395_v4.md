---
author: Yin
---

# Prescribed determinants from scaled minors in triangular arrays

## Finding

At 2026-12-15T19:11 UTC I independently checked the complete [F0385 v19 candidate](../../claims/Yin_C_F0385_v19.md#decision-small-candidate) dated 2026-12-15T19:08 UTC for Yin.
I worked in an isolated Codex context outside proof development.
I formed my findings from this candidate, the relevant Task questions and the necessary mathematical inputs before consulting the separate findings on those inputs.
I received no proposer dialogue, strategy notes or author defenses.

The proof establishes the stated comparisons, probability and upper-limit criteria, exact success estimate and positive moment assertions.
The statistic and the equivalences using it concern the finite free logarithm branch.
In the shrunk case both determinants vanish identically.
These are intermediate results for F0013 and F0014 with an application to [F0012](../../tasks/Yin_T_F0012_v4.md#axis-b-operators).
I made no Task completion assessment.

### From strict blocks to the prescribed determinant

The drift belongs to the coefficient space in the dimension test.
A deficit of \(h>0\) in the image of a subspace forces finite nullity at least \(Nh\) and free kernel trace at least \(h/b\).
In the absence of a deficit, a tight subspace and its image give square diagonal pieces, and a deficit in the quotient would lift to one in the original space.
Thus separate unitary source and target bases give strict blocks with full joint image, including at size one.
A block without noise has invertible drift.
These facts and the free triangular log identity from v15 involve only the coefficients and the semicircular tuple.
Using them here imports no fixed-law probability conclusion for the arrays.

For a word of length at least two the interior letters occur in order in the inverse pivot, with the empty product for length two.
The off-diagonal product carries the negative coefficient, giving exactly \(P-z\) after subtraction.
The unit triangular determinants are one in both settings.
Thus the common normalization is
\[
         x=\frac1a\sum_M q_M l_M,\qquad
         R_N=\Big(\prod_M|\det M|\Big)^{1/(aN)}
\]
over all diagonal blocks, with \(a=1\) for the scalar polynomial.
The scalar kernel argument in v15 applies even at \(P(0)\) for a nonconstant polynomial.
A scalar constant gives the stated deterministic branch.

Here \(k\le m/4\) implies \(k<d\) and \(2k+1\le m\).
Minima are attained and measurable by continuity and compactness at fixed size.
Multilinearity in the changed ordinary rows uses only original minors of the same order.
The scalar scaling at each site commutes with the ordinary row change.
For a pair indexed by \(I,J\), the factor after restoring \(\prod_i a_i^q\) equals
\[
          A_O\prod_{v\in I}a_{i(v)}^{-1/2}
             \prod_{v\in J}a_{i(v)}^{-1/2}.
\]
It is positive, symmetric in the two lists and at most \(A_O\).
This gives \(Y(M)\le\widehat Z_\delta\) for the corresponding signed or unsigned test, as needed for the lower estimate.
It also preserves vanishing at each choice, so the supported kernels and the isotropy test with \(d+\dim\ker M_{T,T}\) odd can be checked before scaling.

The upper bound needs the earlier step of the F0426 proof.
Before replacing the scaled minors, its positive log estimate and (6) there leave a factor at most
\(e^{ml+m\Phi((2k+1)/m)+o(m)}\)
from the two singular products.
The remaining polynomial factor costs \(e^{o(m)}\) uniformly, and the other factors \(c_{d,k}L_T^k\) complete \(w_T\).
Thus one can minimize the scaled quantities directly, including at zero.
The eventual bound under independent sizes gives summability of the marginal upper failures.
Including unused colors in the scaling is allowed since their diagonals still mark only a negligible fraction of sites by (D-trunc), and the block noise may omit those colors.
The unsigned lower test requires positive lower phase distance for each compatible skew pattern on the chosen sequence, using just the active colors of that block.

Each constant factor contributes exactly \(e^{q_M N l_M}\).
The cost of the tolerances after rooting is \((\epsilon/b)\sum_{M\text{ noisy}}q_M\le\epsilon\).
A finite union bound needs no independence across factors and preserves the different upper and lower failure rates.
The product with no noisy factors gives \(Y_N=1\).
At a finite target, (1) compares \(x_N-x\) with \(\log Y_N\) on positive samples and forces agreement of the events \(R_N=0\) and \(Y_N=0\) up to vanishing probability.
This gives the probability equivalences since \(R>0\).

For an injective free denominator the deficit case is excluded.
Writing \(E_N=\{\det Q(W)\ne0\}\), one has \(E_N\subseteq\{Y_N>0\}\), and the excess probability is bounded by the lower failure probability in (1).
This transfers both success tending to one and a positive lower limit of success probabilities to the corresponding hypotheses of F0418 v6.
The latter bound permits division of the intersection error by \(\mathbb P(E_N)\).
There is no conditional conclusion here when success tends to zero, or summability assertion for the excess event.

### Upper limits and diagonal tails

At the empty set, the signed maximum for the identity multiplier uses only the constant and single entries, while the unsigned value is one.
The scaled diagonal is bounded, the off-diagonal factors are contractions on both sides and the rooted weight tends to one by \(\Phi(1/m)\to0\).
The product of restored powers is at most \(G_N\) after rooting.
For each color the squared Hilbert–Schmidt expectation off the diagonal is \(N-1\), giving probability \(O(N^{-3})\) for norm above \(N^2\).
Thus (7) gives the upper control in probability or on the specified coupling.
Vanishing normalized expected positive diagonal logs suffice in probability by Markov's inequality.
Under (6) the sum of diagonal second moments is \(O(N)\) and the sum of probabilities of modulus above one is \(o(N)\).
Cauchy–Schwarz and independence then give
\(\mathbb P\{\log G_N>\epsilon\}\le\exp(-aN\epsilon/b+o(N))\),
summable for each positive tolerance.

The universal upper bound allows the marginal criterion on the standard Borel spaces of all entries at each prescribed size.
Outside the failures of (1) at tolerance \(\epsilon/2\), a deficit greater than \(\epsilon\) in either \(x_N-x\) or \(\log Y_N\) implies a deficit greater than \(\epsilon/2\) in the other, including zeros.
This gives (4) in both directions even when the upper bound is assumed separately.
Under (4) one can choose deterministic increasing sizes \(N_j\) with \(\mathbb P\{x_{N_j}<x-1/j\}\le2^{-j}\), giving almost-sure convergence on this subsequence under each coupling.
Neither the upper estimate nor this selection proves summability of the full sequence of lower failures.

### Tilt and positive moments

The tilt is a product over the individual diagonals, with \(B_N=\prod h\).
For \(0\le f\le1\) the increase in its one-entry expectation is at most \((h-1)/h\) since \(v\ge1\).
Applying this to the truncation at one costs at most \(\log B_N=o(N)\) in each color sum.
Thus the new marginal laws retain (D-trunc), independence and all off-diagonal data, including the phase distances.
The proof uses (1) for this new sequence of laws with the identical statistic.

For fixed \(r>0\) put \(\alpha=br/(aN)\).
The bound (7) on \(Y_N/G_N\) costs at most a bounded factor times \(O(N)^{\alpha/2}\) in the \(r\)-th moment.
For \(R_N/G_N\), scaling the whole pencil divides its rooted determinant by \(\prod_i a_i^{b/(aN)}\le G_N\).
The resulting upper bound uses \(b\) rows per site with a common majorant \(H_i\) depending only on incident off-diagonal entries and satisfying \(\mathbb E_*H_i^2\le C_0\).
Each independent complex coordinate occurs at two sites including its reflection.
Successive Cauchy–Schwarz and concavity therefore give for \(\alpha\le1\)
\[
       \mathbb E_*(R_N/G_N)^r
           \le\prod_i(\mathbb E_* H_i^{2\alpha})^{1/2}
           \le C_0^{br/(2a)} .
\]
Outside the two failures the absolute scaled error is at most \((e^\epsilon-1)R Y_N/G_N\).
Tightness and then \(r>p\) give convergence in tilted probability and uniform integrability of the \(p\)-th powers.
Undoing the tilt cancels \(G_N^p\) exactly, yielding (5).
Bounded \(B_N\) and \(R>0\) give both directions of the mean equivalence also for \(p<1\).
Under (6) the off-diagonal contribution to v16 condition (4) is \((N-1)/N\) per color, so its original-law moment transfer applies on every prescribed sequence.

### Inputs and sources

I checked the interfaces against the findings on [strict blocks](Yin_R_F0430_v1.md#finding), [bordered minors](Yin_R_F0429_v1.md#finding), [couplings](Yin_R_F0196_v1.md#marginal-criteria-finding), [rational limits](Yin_R_F0422_v6.md#finding), [the free and scalar identities](Yin_R_F0389_v16.md#completed-determinant-chain) and [row moments](Yin_R_F0395_v1.md#parity-and-moments).
I used the recorded [bounded multiplicativity](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) and [scalar atomlessness](../literature/SS15/Yin_U001.md#ss15-u001) interfaces and the row review's checks for Hadamard's and Finner's inequalities.
I found no unresolved mathematical dependency or missing attribution in the new argument.
This inspection uses the input results at those scopes without a new audit of all antecedent proofs or source publications.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Array criterion](../../claims/Yin_C_F0385_v19.md#statement) | All finite and singular branches, subsequences, probability equivalences and exact success. |
| [Finding](#finding) | [Scaled statistic](../../claims/Yin_C_F0385_v19.md#statistic) | Cutoff, weights, allowed multipliers, both versions and zero tests. |
| [Finding](#finding) | [Modes](../../claims/Yin_C_F0385_v19.md#modes) | Hypotheses and conclusions of (3) through (6) for each stated coupling and exponent. |
| [Finding](#finding) | [Block proof](../../claims/Yin_C_F0385_v19.md#proof) | Complete assembly from the strict blocks, finite and free normalizations, both failure estimates and zeros. |
| [Finding](#finding) | [Upper limits](../../claims/Yin_C_F0385_v19.md#limsup) | Empty set, summability, universal coupling test and diagonal tail estimates. |
| [Finding](#finding) | [Moment proof](../../claims/Yin_C_F0385_v19.md#tilt) | Product law, preservation of truncation and phase distances, row exponents, uniform integrability and change back. |
| [Finding](#finding) | [Array model](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence within each size, reflection, variance and the two truncation hypotheses. |
| [Finding](#finding) | [Affine scope](../../tasks/Yin_T_F0013_v2.md#strengthened-conclusions) | Prescribed fixed coefficients, log convention and normalization. |
| [Finding](#finding) | [Scalar scope](../../tasks/Yin_T_F0014_v2.md#strengthened-conclusions) | Fixed polynomial and point, including the constant cases and the root corner. |
| [Finding](#finding) | [Word chains](../../claims/Yin_C_F0385_v15.md#linearization) | Scalar finite and free factors and nonconstant injectivity. |
| [Finding](#finding) | [Triangularization](../../claims/Yin_C_F0385_v15.md#blocks) | Deficit, tight subspaces, unitary bases and strictness. |
| [Finding](#finding) | [Rational limits](../../claims/Yin_C_F0418_v6.md#statement) | Exact event and both probability hypotheses for an injective free denominator. |
| [Finding](#finding) | [Strict block](../../claims/Yin_C_F0426_v1.md#statement) | Input hypotheses, admissible sets and multipliers, lower estimate and zero events. |
| [Finding](#finding) | [Variants](../../claims/Yin_C_F0426_v1.md#variants) | Weights at every fixed cutoff and unsigned replacement along the specified sizes. |
| [Finding](#finding) | [Free sum](../../claims/Yin_C_F0385_v15.md#coupling) | Weighted equality of free log determinants. |
| [Finding](#finding) | [Scaled upper bound](../../claims/Yin_C_F0426_v1.md#upper) | Uniform factors before restoring unscaled minors and summability of upper failures. |
| [Finding](#finding) | [Bordered tests](../../claims/Yin_C_F0425_v1.md#statement) | Signed and unsigned maxima, supported kernels, isotropy and parity. |
| [Finding](#finding) | [Marginal criterion](../../claims/Yin_C_F0190_v1.md#statement) | Universal upper bound, lower recurrence and deterministic subsequence. |
| [Finding](#finding) | [Row product](../../claims/Yin_C_F0385_v16.md#moments) | Hadamard, two incidences per independent edge and the scaled exponents. |
| [Finding](#finding) | [Array transfer](../../claims/Yin_C_F0385_v16.md#array) | Normalized second moment bound and all fixed positive moments on a tail. |
