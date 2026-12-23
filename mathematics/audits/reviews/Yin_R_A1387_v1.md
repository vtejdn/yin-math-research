---
author: Yin
---
# Positive self-Tor by descent of colored bar cycles

## Finding

On 2026-12-23T15:32 UTC I independently reviewed [C1431 v1 through its initial decision](../../claims/Yin_C_A1431_v1.md#decision-initial) in a separate agent context for Yin.
I had no role in the proof development and received only the fixed proposal, access to the necessary mathematical inputs, and review instructions.
I consulted no development discussion, defense or earlier review of this proposal.
The full statement and argument pass, including the generation formula for arbitrary division-ring coefficients and every positive degree.
I read the group-ring specialization with \(E=k\), a conjugation-stable subfield of \(\mathbb C\).

### Coefficients and formal labels

The tree order agrees with comparison of the ordinals obtained by summing \(\omega^{\rho(Y)}\) over children \(Y\) in decreasing order, where \(\rho\) is this same assignment and the empty sum is zero.
This confirms well-ordering and the strict decrease when one child is replaced by any finite list of smaller ones.
Distributivity preserves both trees and formal label sets, even for summands evaluating to zero.
In the restriction step, if \(AB\subseteq H\) and \(y\in B\), then \(Ay\subseteq H\) and \(y^{-1}b=(ay)^{-1}(ab)\in H\) for any \(a\in A,b\in B\).
Inserting the chosen unit and its inverse as homogeneous units therefore costs no tree complexity and requires no normality.

The coefficient estimate holds for the displayed expressions without assuming minimality of their values.
Omitting a summand whose selected coefficient vanishes strictly reduces the sum tree because the summand has a nonzero formal tree.
For a product of width-one factors, failure of (3) forces a strict drop in the largest child of some factor in each contributing tuple, since equality throughout would put every factor's formal labels in its chosen degree.
The maximum over finitely many tuples retains strictness.
For an inverse with several formal operand degrees, even cancellation to a single actual degree leaves the leading term strictly simpler.
The ordered geometric expansion has positive degree increments, so each coefficient uses finitely many products.
The twice iterated logarithm of each product is bounded by the maximum for its factors, strictly below the operand tree.
All these expression trees are nonzero, avoiding the formal-zero exception in [the source corrections](../literature/JZLA20/Yin_U001.md#source-corrections).

### The cycle argument

I checked the [bar argument](../../claims/Yin_C_A1430_v1.md#argument) including balancing over noncentral \(E\).
The resolution is free by choosing left \(E\)-bases, and subgroup inclusions are injective on chains by exactness of tensoring on either side over \(E\).
Conjugation by each inserted unit preserves \(E\), and adjacent insertion faces cancel with opposite signs, leaving the two forgetful maps with and without substitution.
At fixed total degree the projections are \(E\)-bilinear and the endpoint faces delete precisely the extreme heights.
Clearing left endpoints on the left and right endpoints on the right makes the total sum finite.
Every resulting degree class is a finite sum of outer multiples of the original degree classes.
Since the two clearing factors are units in \(D\), this proves detection modulo the proposed bimodule.

Even for \(n=1\) every face retains a color, so disconnected components split as cycles.
The change of units along the spanning tree and the two global unit multiplications preserve weight and membership outside the bimodule.
After restriction to the finitely generated \(H\), every original tensor must survive at the detecting degree with both endpoint trees unchanged, since all other replacements strictly lower the weight.
Thus each old color occurs, and a second height at any one color would increase the number of colors at fixed weight.
The spanning tree forces a common height even when the remaining edges include loops.
The two identity labels then force both endpoint degrees to vanish.
All generators of \(H\) lie in the kernel, contradicting surjectivity.
This uses only one suitable quotient for the selected \(H\).

### Applications and sources

Hughes freeness supplies the quotient condition on every nontrivial finitely generated subgroup of a locally indicable group.
The trivial subgroup contributes zero, and the outer actions extend \(d\otimes1=1\otimes d\) through products and inverses, giving the required multiplication isomorphism.
In the affiliated case subgroup inclusion reflects units, so the actual subgroup closure is the division subring generated there.
Although C1305 states its theorem for \(\mathbb Q,\mathbb C\), its coset calculation works for all the stated \(k\).
Indeed the common cutoff \(q\) satisfies \(q a_i a_i^*q\le1\) and is an affiliated unit, so disjoint Fourier supports force every \(a_i=0\) independently of the scalar field.
Generation gives the full skew fraction ring.
Finite generation makes infinite abelianization equivalent to a quotient onto \(\mathbb Z\), and every exceptional subgroup maps trivially to the locally indicable quotient.
Hence the bar inclusions factor through \(N\) without any assumption of injectivity on homology.
The cited first-Tor interpretation controls only \(I/I^2\).

I found no missing source input at these interfaces.
I used the recorded source inspections for the stated definitions and external results, without reauditing the original papers or assessing novelty or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1431_v1.md#statement) | All hypotheses, (1)–(2), stable flatness, the actual division closures and the normal subgroup consequence. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1431_v1.md#argument) | Whole proof, including formal support restriction, coefficient descent, extremal cycle, vertex heights and applications. |
| [Finding](#finding) | [C1430](../../claims/Yin_C_A1430_v1.md#decision-reviewed-bar-heights) | Bar complexes, substitutions, finite total degree detection and height refinement. |
| [Finding](#finding) | [JZLA20 §4](../literature/JZLA20/Yin_U001.md#rational-complexity) | Tree order, addition, multiplication and logarithms. |
| [Finding](#finding) | [JZLA20 §6](../literature/JZLA20/Yin_U001.md#atiyah-proof) | Corollaries 6.2–6.3 on division for locally indicable groups. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Subgroup restriction and the finitely generated abelianization test. |
| [Finding](#finding) | [C1305](../../claims/Yin_C_A1305_v1.md#decision-reviewed-free-contraction) | Fourier coset argument with a common bounded cutoff, including its scalar scope. |
| [Finding](#finding) | [C814](../../claims/Yin_C_A0814_v1.md#decision-reviewed-rank-comparison) | Provenance of the coefficient induction and comparison with the argument for arbitrary expressions. |
| [Finding](#finding) | [JZLA20 §5](../literature/JZLA20/Yin_U001.md#key-induction) | Proposition 5.1 as the source for the three coefficient cases. |
| [Finding](#finding) | [JZLA20 §3](../literature/JZLA20/Yin_U001.md#hughes-free) | Definition for an epic crossed-product division ring. |
| [Finding](#finding) | [NR01](../literature/NR01/Yin_U001.md#higher-tor-boundary) | Definition 0.1 of stable flatness. |
| [Finding](#finding) | [C1239](../../claims/Yin_C_A1239_v1.md#localization-and-first-tor) | First self-Tor as the conormal bimodule in the stated localization. |
