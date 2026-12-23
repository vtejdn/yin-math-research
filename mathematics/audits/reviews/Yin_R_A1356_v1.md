---
author: Yin
---
# Independent review of scalar ranks and logarithmic tests

## Finding

At 2026-12-23T11:00 UTC I found the full statement and argument of [C1400 v1 through its initial decision](../../claims/Yin_C_A1400_v1.md#decision-initial) valid.
I performed this initial review for Yin as an isolated agent with no role in developing the proof.
I read the fixed proposal dated 2026-12-23T10:57 UTC, then its mathematical prerequisites at the invoked scopes, including the applicable findings on those prerequisites.
I received no development discussion, author defenses or prior findings on the proposal.

### The two compression estimates

The alternating tensor annihilates a projection of trace \(\tau(e)^s>0\), while its distinct signed terms give a nonzero operator with zero augmentation since \(s\ge2\).
Tensor powers give positive ranks tending to zero.
For sums on free factors and for the conjugates in \(Y^*Y\), reduced words give freeness and successive intersections of the kernel projections give the asserted truncated sums.
Once a sum has full support, further positive summands preserve it.

For \(n\rho\le1\) the trace of \(P^{\oplus n}-Q\) vanishes, including at equality.
The projection onto the closure of the range of \(TQ\) is \(P\) tensored with the range projection of \(T\), proving (3) with the unnormalized matrix trace.
For \(n\rho>1\), the map from the \(i\)-th copy of \(P\) into \(P^{\oplus n}-Q\) has rank at most \(\delta\).
Intersecting the \(n\) kernels inside \(P\) gives
\[
                    n\tau(P')\ge 1-(n^2-1)\delta .
\]
For \(n>1\), one choice of \(\rho\) just above \(1/n\) therefore works for every input of the prescribed size at the given tolerance.
At size one the attainable value \(\rho=1\) gives \(Q=P'=1\).

Since \(E\le Q\), projecting the dense range of \(Y\) in \(Q\) by \(1-E\) gives a dense subspace of \(Q-E\).
Rank-nullity for \((1-E)Y\) therefore gives preimage dimension \(1-\operatorname{Tr}(Q-E)=\operatorname{Tr}E\).
The strict upper spectral space of \(|TY|\) above \(u\|Y\|\) intersects this preimage trivially.
Injectivity excludes a zero atom, and \(B=|TY|^4\) gives (4) with the indicated fourth power in the threshold.
The fixed column also gives \(\|B\|_1\le\|Y\|_1^4\|T\|_1^4\) for total absolute coefficient sums.

### Realizations

The initial rank is strictly between zero and one, so C248 v2 supplies the fixed matrix in the unrestricted torsion-free class.
Padding keeps its nullities unchanged.
For the chosen \(\rho\),
\[
       \frac1{n\rho}\ge\frac{(n-1)^2}{n\epsilon}>n-2 .
\]
Hence \(M\ge n-1\), the first interval starts at most at \(\epsilon\), successive intervals overlap, and the last reaches one.
The cyclic factor preserves rank in an active slot because \(1-z\) and its adjoint have zero kernel.
An inactive slot vanishes, including in the all-off evaluation.
C561 allows redundant letters and supplies the same two-letter substitutions for all markings of the fixed length.
The norm estimate gives the reciprocal support bound for every nonzero evaluation, and support size cannot increase under substitution.

The HNN lists in C124 v2 are written for a finite generating set.
Their countable use here is justified explicitly in [C561](../../claims/Yin_C_A0561_v1.md#the-two-universal-groups).
Every possible relation uses only finitely many indices, and the recovery formulas and finite-order conjugacy argument apply to the whole extension.
This handles the countable free product.
The density assertion uses only finite products and free products before the final embedding, retaining the original finitely presented group when available.
In the absence of defects the two endpoints are realized by zero and the identity.

### Logarithms and continuity

At \(k=1\) C1396 applies to the scalar rank failure with either presentation hypothesis.
In (4) the logarithmic parameter for that input is \(t/4+\log\|Y\|\), comparable to \(t\) for large \(t\).
The moment integral then dominates a positive multiple of the integral of \(t^{p+\gamma-2}\) near infinity, which diverges for the stated choice of \(\gamma\), including at \(p=1\).
Every admissible \(U\) contains the finitely presented universal group of C413.
The recursive torsion-free quotient on the finite equality table maps onto the marked support subgroup, preserving all required inequalities.
Keeping the two support tables and the product table thus preserves both nonzero factors and their zero product, yielding a nonzero regular kernel vector in \(U\).

For a fixed coefficient bound there are finitely many signed patterns.
After passage to one pattern, compactness of the marked space gives a torsion-free limit, since a torsion violation has a finite witness.
Moments converge on a common compact spectral interval.
Persistent positive mass below shrinking thresholds forces at least that mass in every closed interval \([0,v]\), \(v>0\), in the limit and hence at zero.
This contradicts scalar rank continuity from injective evaluations.

With a finitely presented defect and matrix discontinuity, choose \(\beta<1\) and \(\eta>0\) with \((1-\eta)\beta>\alpha\) and \(\beta>0\).
C1398 gives one matrix template for \(\beta\), so the column in (4) can be fixed and its auxiliary group times \(U\) embeds in \(U\).
Conversely matrix continuity includes scalar continuity.
Without a finitely presented defect, a defect elsewhere gives a nonzero tensor power of nullity \(1-r_0^l>\alpha\).
Finite patterns in \(U\) preserve nonvanishing eventually, hence injectivity, and weak convergence gives mass greater than \(\alpha\) in every fixed open neighborhood of zero eventually.
These two constructions have bounded coefficient sums for each prescribed fraction.
With no defects anywhere, the finite support table determines rank locally.
This proves the quantile alternatives and the joint implication with (2).

### Determinant tests and sources

In each individual class a defect already violates the restricted test by (1).
Without a defect, one can retain the whole finitely presented input or use the finitely generated support subgroup in the unrestricted class.
For the uniform test a finitely presented defect gives a witness in \(U\).
Otherwise all nonzero scalars on \(U\) are injective, so after treating zero separately one can use the unrestricted template infimum of C561.
Indeed every finite pattern occurs in \(U\), and upper semicontinuity of the omitted-zero logarithm transfers each strict upper test.
Finitely many signed templates suffice at each bound.
In both reductions the cyclic product has no zero atom for an injective input.
The product law and \(|1-z|\le2\) give the asserted upper estimate \(2\mathcal P(x)+2\log 2\) even when \(\mathcal P(x)=-\infty\), while the resulting coefficient sum is at most \(4\|x\|_1^2\).
The square has zero augmentation and \(U\times\mathbb Z\) is finitely presented and torsion-free.

I found no missing substantive source at the invoked interfaces.
I used the recorded [free projection law](../literature/CK14/Yin_U001.md#ck14-u001), [normal form and tree checks](Yin_R_A0506_v1.md#sources-and-limits) and [Chiodo universality](../literature/Chi14/readme.md#yin) at their accepted scopes.
I did not re-audit the underlying external proofs or the entire proof chains of the established project inputs.
This finding leaves existence of a scalar defect and the implication from a general matrix failure open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1400_v1.md#statement) | All rank alternatives, fixed and countable realizations, heavy tails, moment and quantile tests, zero products and both determinant questions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1400_v1.md#argument) | Whole proof including (1)–(4), threshold cases, word evaluations, both presentation classes, limiting measures and uniform bounds. |
| [Finding](#finding) | [C96](../../claims/Yin_C_A0096_v1.md#decision-alternating-coefficients) | Alternation on bounded group elements and the tensor of the regular kernel projection. |
| [Finding](#finding) | [C124 v1](../../claims/Yin_C_A0124_v1.md#free-conjugates-and-sums-of-positive-operators) | Free kernel intersections, subgroup traces and positive sums. |
| [Finding](#finding) | [C124 v2](../../claims/Yin_C_A0124_v2.md#two-generators-for-the-supplementary-group) | HNN lists and torsion preservation, with the countable application checked in C561. |
| [Finding](#finding) | [C248 v2](../../claims/Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) | Fixed integral square matrix giving all nullities from zero to one. |
| [Finding](#finding) | [C413](../../claims/Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | Recursive torsion-free quotients and finitely presented universal group. |
| [Finding](#finding) | [C561](../../claims/Yin_C_A0561_v1.md#decision-reviewed-linear-representations) | Two-generator embedding, fixed words, finite presentation, linear images, countable lists, finite patterns and unrestricted template infimum. |
| [Finding](#finding) | [C1396](../../claims/Yin_C_A1396_v1.md#decision-reviewed-endpoint-circuits) | Injective integral Gram matrices at \(k=1\), all stated exponents and both presentation cases. |
| [Finding](#finding) | [C1398](../../claims/Yin_C_A1398_v1.md#decision-reviewed-quantile) | Matrix discontinuity supplies one injective integral template per prescribed fraction on the specified universal group. |
