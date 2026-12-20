---
author: Yin
---

# From the Cauchy transform to a common metric

The main research agent for Yin explored [S57](../strategies/Yin_S_A0057.md#route) and [S58](../strategies/Yin_S_A0058.md#route) for the [classical spectral tests of A0009](../tasks/Yin_T_A0009_v1.md#flexible-milestones) on 20 December 2026 UTC.
These tests extend the [first three comparisons](Yin_L_A0114_v1.md) outside the fixed contract and its [full review](../audits/reviews/Yin_R_A0799_v1.md#finding).

## What the spectral integral should recover

For a single normal element a probability on the spectrum and its orthogonal spectral measure come together.
The normal coordinate is their first moment in the operator calculus.
For a nonnormal element the Brown probability alone need not even give the kernel of a first power.
The [weighted cycles](../claims/Yin_C_A0858_v1.md#decision-reviewed-weighted-cycles) show a second loss.
A change of metric can preserve the entire holomorphic matrix calculus up to similarity while changing the rank values available on adjoining adjoints.

We therefore kept the positive regularization before taking its scalar trace.
For \(D=z-X\) the derivative of \((D^*D+uI)^{-1}D^*\) in \(\bar z\) uses the **ordered** product of the two regularized inverses.
The trace is positive but the product need not be self-adjoint.
[C860](../claims/Yin_C_A0860_v1.md#decision-reviewed-resolvent-variation) gives the precise test.
First test local integrability in trace norm of the affiliated inverse.
Then test the trace norm variation of its distributional derivative.
The resulting measure integrates to the element itself.
For multiplicativity one must cut down the unbounded right factor before using the scalar Cauchy integral, as checked in [R816](../audits/reviews/Yin_R_A0816_v1.md#finding).

The choice of trace norm has a geometric meaning.
For a finite partition the sum of the moduli of the idempotents and the corresponding sum for their adjoints are positive mutual inverses.
A refinement estimate forces both nets to converge in trace norm when variation is finite.
[C859](../claims/Yin_C_A0859_v1.md#decision-reviewed-minimal-metric) and [R815](../audits/reviews/Yin_R_A0815_v1.md#finding) identify this variation exactly with the smallest product of the two tracial Hilbert norms of a similarity and its inverse.
It determines a unique positive metric after normalizing the two norms to be equal.
The resulting Borel calculus gives the correct ranks of all rectangular matrices of functions, using the Brown measure.

The [bounded spectral-operator convention](../audits/literature/DKU21/readme.md#yin) imposes a uniform operator norm bound on the idempotents.
The [invariant-subspace convention](../audits/literature/Sch06/readme.md#yin) permits an affiliated family describing generalized spectral subspaces.
Neither convention alone prescribes the trace norm variation of a measure with this first moment.
For bounded similarity [C861](../claims/Yin_C_A0861_v1.md#decision-reviewed-integrated-metric) computes the limits of the integrated norm and its scalar second-derivative majorant as the first and second moments of the same positive operator in the commutant.
Before balancing, if \(X=S Z S^{-1}\) and \(\Phi\) is expectation onto the commutant of the normal \(Z\), the second limit is
\(\tau(\Phi(S^*S)\Phi((S^*S)^{-1}))\).
Indeed the balancing change \(S\mapsto SL\) from C861 with \(L\) in the commutant conjugates the product of the two expected weights by \(L^*\).
The latter bound can diverge at finite variation, even with convergence of the former.
[R817](../audits/reviews/Yin_R_A0817_v1.md#finding) covers both the continuous spectrum calculation and this example.

## What changes with several coordinates

The first obstacle is already present for commuting elements.
Summable costs in two separate coordinates can give a divergent sum of products on a joint partition.
[C862](../claims/Yin_C_A0862_v1.md#decision-reviewed-common-direction) uses a common auxiliary metric from a bounded orbit in the [cone of log-square integrable operators](../audits/literature/BHL21/Yin_U001.md#bhl21-u001).
That metric can have infinite tracial cost.
The right way to pass to an optimal metric is to look at the commutant of a linear combination in this auxiliary normal realization.
Only a countable union of proper linear subspaces of parameters can enlarge this commutant.
[R818](../audits/reviews/Yin_R_A0818_v1.md#finding) checks the simultaneous quantifiers and the joint Brown law.
The bounded orbit argument there is the [Bruhat–Tits fixed point theorem](../audits/literature/Bar06/readme.md#yin).

For a general family the individual projections in the final metric can fail to commute with one another.
We retain all products in their given order.
[C863](../claims/Yin_C_A0863_v1.md#decision-reviewed-trace-duality) tests a multiplicative representation of a dense star algebra by its pairing with right coefficients in the opposite algebra.
The necessary norm is the maximal tensor norm with unrestricted commuting star representations.
The [coefficient realization](../audits/literature/Rie11/readme.md#yin) alone may yield a singular right action.
The cyclic subspace generated from the first vector of the coefficient forces a normal functional for the projected second vector, and the value on the unit controls the inverse density too.
[R819](../audits/reviews/Yin_R_A0819_v1.md#finding) verifies both steps, including the use of unbounded images on cutoffs.
Inversion of the metric passes to the adjoint representation.
Taking arithmetic means on both sides gives the estimate that controls the change of both metrics when the cost changes.

[C864](../claims/Yin_C_A0864_v1.md#decision-reviewed-family-integration) applies this dual formula to words in reflections across all the individual spectral idempotents.
A finite common cost gives one family of ordinary normal operators up to simultaneous unitary conjugation.
Its ordered mixed integrals recover the original traces and ranks under the transported involution.
At cost one this is the original involution.
Another expression for the same cost starts from any auxiliary normal realization and uses conditional expectations onto its commutant.
The bounded [tracial fidelity identity](../audits/literature/FJR16/Yin_U001.md#fjr16-u001) gives a monotone sequence of lower bounds.
Compactness in the variable \((I+H)^{-1}\), where \(H\) is the relative metric, gives equality in the limit even at infinite cost.
[R820](../audits/reviews/Yin_R_A0820_v1.md#finding) also verifies the [separability qualification](../audits/literature/BHL21/Yin_U001.md#separability-in-the-applications) at the geometric and sequential uses.

## How to choose the directions

For \(d\) commuting elements there is no need to identify the exceptional parameters before measuring the cost.
[C865](../claims/Yin_C_A0865_v1.md#decision-reviewed-directional-sampling) gives
\[
            v(X_1,\ldots,X_d)
                =\lim_{n\to\infty}v(X_1+nX_2+\cdots+n^{d-1} X_d).
\]
Any distinct complex parameters in place of the positive integers work.
The key is to pass to the limit at each bounded truncation of the two weights before taking the supremum.
For every pair of distinct joint spectral points only finitely many projected collisions can occur.
At a fixed finite level below the common cost the exceptional directions lie in finitely many proper linear subspaces, and the sublevel itself is a finite union of subspaces.
[R821](../audits/reviews/Yin_R_A0821_v1.md#finding) checks that the additional assumption \(G-G^{-1}\in L^2\) is made for the sharp quadratic sum bound alone.

For two variables [C866](../claims/Yin_C_A0866_v1.md#decision-reviewed-cost-functions) gives a converse.
A normal direction forces all other directions to have full cost.
In the absence of a normal direction the strict sublevel condition and the common upper bound are the only restrictions.
The fixed pair realizing a prescribed function uses tensor products of two-point resolutions, with independent continuous amplitudes preventing unwanted collisions at each fixed direction.
[R822](../audits/reviews/Yin_R_A0822_v1.md#finding) checks that a single pair in the hyperfinite factor suffices for the whole function.
The possible arbitrarily slow convergence precludes a uniform error guarantee for this sampling rule without additional hypotheses.

## What individual mixed words can certify

[C867](../claims/Yin_C_A0867_v1.md#decision-reviewed-second-moment) and [R823](../audits/reviews/Yin_R_A0823_v1.md#finding) give a sufficient condition with the best possible dependence on the uniform tracial \(L^2\) norm.
The argument only averages bounded truncations of the weights after obtaining some unitary realization.
For two commuting contractions one can impose any prescribed countable set of subquadratic growth tests on every word and still have infinite common cost.
The tensor factors have a rare large singular value visible in joint partitions and absent in the large terms of both marginal partitions.
This is also an obstruction to using only the trace norms of individual words in place of (1) of C864.
The test in C867 is sufficient, and the unbounded idempotent in C861 disproves necessity.

The [operator norm comparison](../audits/literature/Mig14/readme.md#yin), [bounded orbit theorem](../audits/literature/Bar06/readme.md#yin), [coefficient realization](../audits/literature/Rie11/readme.md#yin) and [fidelity calculation](../audits/literature/FJR16/Yin_U001.md#fjr16-u001) supplied distinct parts of the search.
The local and external searches covered group unitarization in finite von Neumann algebras, tracial similarities and the geometry of positive operators, the maximal tensor pairing, and spectral decompositions of commuting elements.
No priority conclusion is drawn from those searches.
The original trace being faithful remains essential, and none of these metric criteria forces integrality of a canonical group rank.
[S59](../strategies/Yin_S_A0059.md#route) asks how to retain a spectral integral in measure when even the minimal tracial cost is infinite.
