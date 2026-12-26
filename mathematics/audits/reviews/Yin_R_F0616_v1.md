---
author: Yin
---

# Independent review of disk moments under diagonal truncation

## Finding

At 2026-12-26T13:55 UTC I found the full [statement](../../claims/Yin_C_F0613_v1.md#statement) and [argument](../../claims/Yin_C_F0613_v1.md#argument) of Yin_C_F0613_v1 mathematically sound, including the three growth bounds, their stated sharpness and the Gaussian assertion.
I found no gap requiring repair.
I reviewed the candidate of 2026-12-26T13:51 UTC as an isolated agent outside proof development.
I received the fixed candidate, its prescribed inputs and the review scope before examining the argument.
I used no development discussion, author defense or earlier review findings.

The equivalence concerns universal positive moments of the ordinary disk error, separately for each prescription.
The pathwise conclusions under the spectral bound hold per fixed realization and coupling.
Sharpness of the growth table ranges over realizations with a given positive exponent in the unrestricted commuting case with at least two colors.
This review makes no completion judgment for the wider Task.

### The spectral test and the probability conventions

Free injectivity gives exact substitutions at every sufficiently large size, as needed both for the finite test and for padding.
The commuting test allows the full semialgebraic set containing zero, with strict perturbation cutoff, an attained least rational exponent when finite, and a fixed witness size in the infinite case.
Simultaneous conjugation of the commuting part preserves exactness and conjugates the output by the same site unitary in every channel.
Thus one can take the commuting matrices diagonal before reading off strict upper entries.
The deterministic estimate counts all output roots with multiplicity and uses only the singular values of the perturbations.

Taking the commuting part zero gives the bounded-input assumption used to obtain compact free support from auxiliary bounded laws.
It also bounds the nearby exact spectra for each fixed input.
For almost every Gaussian direction the analytic denominator is nonzero for all sufficiently small positive parameters, since a fixed positive parameter gives a density at each admissible size.
Keeping the chosen commuting part fixed on this path gives the limiting radius bound \(C(1+\|Y\|)^\gamma\) independent of the direction.
Consequently no root escapes, and the continuous cutoff in (2) passes to the Taylor limit with the unperturbed singular list.
Averaging at rational thresholds and passing to all thresholds gives (4) also for the conditional mean.
Assigning the free probability on exact failures makes the left side zero after the stated enlargement of \(C_1\).
None of these operations divides by a success probability.

### Sufficiency and the three growth bounds

The countable choice of an approximant at a site is measurable even for a nonclosed set, since the distance function is continuous and each first-index event is Borel.
Its error gives
\[
  \sum_i\mathbb E|Y_{j,ii}|^2
  \le 2\sum_i\mathbb E\operatorname{dist}(y_i,\mathcal A)^2+2/n=o(n).
\]
For uniformly bounded distances the truncated condition suffices by using zero as a comparison whenever all coordinates have modulus at most one.
The residual entries at distinct sites depend on disjoint families of diagonals, independent of all strict uppers.
Each color retains the independence required for the singular list estimates.
The weak theorem is applied to the original arrays, where independence across colors is intact.

In the mean estimate the whole residual diagonal contributes \(o(1)\) to the normalized expected squared Hilbert–Schmidt remainder.
The centered truncation of the strict uppers has the same fourth moment bound as before.
For the almost-sure estimate the weighted total of entry second moments is \(O(n)\), with \(o(n)\) above modulus one.
These suffice for the bounded-entry concentration, the \(O(n2^{-2j})\) expected counts in the large dyadic bins and the fourth moment estimate after capping the envelope at \(n\).
The summable bounds need no independence across sizes.

For \(\gamma>0\), taking \(u=e^t\) in (4) compares the positive parts above \(t\) of \(\gamma^{-1}\log^+(|z|/C_1)\) and \(\log^+s_l(Y_j)\), with factor \(C_2/(m\gamma n)\) on the sum.
Convex interpolation therefore transfers the mean second-power tails to mean tails of order \(2/\gamma\).
The first row gives \(\int_1^\infty b(C_1u^\gamma)^2u^{-3}\,du<\infty\), as required to construct the dyadic majorant \(A\).
Its two scaling bounds give \(G(y)\le 2A(e^y)\) for \(G(y)=\int_0^y A(e^v)\,dv\), and \(G(y)-G(t)\ge e^{-3/2}A(e^y)\) for \(y\ge t+1\) by integrating over the last unit interval.
These estimates transfer the vanishing tails from the singular lists to the test envelope almost surely.
Cutoffs and weak convergence now give a common event for each fixed envelope.
Jensen's inequality on probability tails for \(r\ge1\) requires the mean bound for \(b^r\), while absolute mean convergence suffices for \(0<r<1\).
For \(\gamma=0\) the common compact disk suffices directly.
The bounded centered kernels and the scalar positive log moment give the ordinary norms, including powers below one by subadditivity.
Integer log powers and integer disk radii and norm exponents give the simultaneous assertions by domination, restriction and Hölder's inequality.

### Necessity and positive Gaussian parameters

After diagonalization the witness strict uppers have modulus below \(T\).
The denominator determinant is a nonzero polynomial in every sufficiently large padding size, so there is an exact padding tuple in the ball of radius \(1/n\).
Direct sums retain the witness eigenvalue.
The strict eigenvalue inequalities persist on raw coordinate products by continuity of the root multiset on the exact locus.

The common upper law can mix over all colors because there are at most \(gn^2\) components per pair \(n,l\) before reflection and their moduli are at most \(T\sqrt n+2\).
The weighted sums for every positive upper moment converge.
Reflection and the remaining centered disk give mean zero and second absolute moment one.
The separate fixed diagonal density needs only bounded convergence for (D-trunc).
It need not meet the finite-variance baseline.
At fixed \(n\), the logarithm of the product probability lower bound decreases at most linearly in \(l\), whereas the logarithms of the positive moment lower bounds grow quadratically in \(l\).
For the disk error this uses the reverse triangle inequality with the uniformly bounded centered kernels and finite free positive log moment.
Overlapping products cause no loss.
The laws may depend on \(b\) and work simultaneously for all the indicated parameter choices.
The assertion involving \(b\) concerns the uncentered test integral and requires no finite target integral.

With deterministic diagonals, the \(d\) witness sites have distances bounded by \(\sqrt g\,T\), and the rest have distances at most \(\sqrt g/n\).
Both diagonal conditions follow.
The exact witness makes the determinant polynomial in the remaining upper coordinates nontrivial, hence exactness holds almost surely.
The product probability costs \(O(n^3)\) in its negative logarithm, dominated by every fixed positive multiple of \(n^5\).
For unrestricted diagonals the independent signs and small continuous errors give centered densities, preserve truncation and cost at most an additional \(gn\log 2\) at the original signs.
These examples give divergence through the sizes, whereas the fixed diagonal density construction gives infinite moments at each sufficiently large size.

For any deterministic positive Gaussian sequence the two normalized coefficients preserve the strict upper variance and the two truncation estimates.
Conversely, on the deterministic-diagonal witness event, continuity gives persistence of the strict spectral inequality as the parameter decreases to zero on each sample path.
Fatou's lemma for the indicators gives a deterministic choice below \(1/n\) retaining at least half the probability lower bound.
This single sequence defeats every disk moment.
The argument leaves a prescribed fixed noise level undecided.

### The rational witnesses and the almost-sure threshold

For the proposed \(H\), applying the normal-part estimate to \((I+Z^*Z)^{-1}v\) gives the claimed linear bound.
The lower right inverse block of the affine pencil is \((I+Z^*Z)^{-1}\), with \(Z^*\) attached on the left for \(H\) and \(Z\) on the right for \(H^*\).
The triangular product pencil has upper right inverse block \(Q_1^{-1}B_1C_2Q_2^{-1}\), so all powers preserve affine entries and invertible denominators also at the free tuple.
In the two-site basis \(Z=2T E_{12}\), one obtains \(H=2T E_{21}\) and \(R_0^2=8\mathrm i T^2 I\).
The cyclic power identity gives all \(2d\) moduli \((2\sqrt2\,T)^\gamma\), proving the lower exponent bound and the contribution of at least \(2B(T)/n\) per isolated edge.

Both exceptional edge laws have second absolute moment \(1/n\) in normalized units.
Their fraction is \(O(l/n)\), the diagonal truncation cost is at most \(2l/n\), and the probability that any auxiliary edge is nonzero is \(O(n^{-5})\).
With mean \(\lambda=l^2/(nT^2)\), the expected nonisolated count is at most \(2\lambda l/(nT^2)\).
The many-edge choice therefore gives a lower bound asymptotic to \(\delta_h^2 B(T_h)/T_h^2\) with probability tending to one.
The one-edge choice for \(r>1\) gives absolute error at least \(B(T)/n\) with probability at least \(1/(2nT^2)\), yielding the stated divergence.

In the remaining almost-sure case, monotonicity and continuity give \(T_n\le T\) exactly when \(K_0n\le B(T)\), including on plateaus.
Summing \(n\) over these indices gives order \(B(T)^2\) at infinity.
Integration against \(T^{-3}\,dT\) gives \(\sum_n n/(2T_n^2)=\infty\), while \(B(T)=O(T^2)\) bounds each \(n/T_n^2\).
The block choice and upward rounding of \(l\) keep \(\sum_n\lambda_n=\infty\) and \(\lambda_n\to0\).
The probability of exactly one selected edge is at least \(\lambda_n(1-\lambda_n)\).
Requiring all auxiliary edges zero retains the eventual lower bound \(\lambda_n/3\).
Independent sizes are an admissible coupling, and the second Borel–Cantelli lemma gives infinitely many errors bounded away from zero.

### Source scope

The local references below supply the stated interfaces.
I checked the use of their hypotheses and the estimates extended to residual diagonals.
I found no missing substantive source for the new argument.
This review takes the fixed input theorems as given at those interfaces and does not re-audit their full chains or the original proofs of external sources.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0613_v1.md#statement) | Full criterion, hypotheses, probability conventions and conclusions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0613_v1.md#argument) | Whole proof including all sections below. |
| [Finding](#finding) | [Growth bounds](../../claims/Yin_C_F0613_v1.md#growth) | All three rows and scope of sharpness. |
| [Finding](#finding) | [Residual transfer](../../claims/Yin_C_F0613_v1.md#transfer) | Measurability, dependence, tails and simultaneous limits. |
| [Finding](#finding) | [Necessity](../../claims/Yin_C_F0613_v1.md#necessity) | Fixed common densities, deterministic diagonals, centered variant and divergence rates. |
| [Finding](#finding) | [Gaussian sequences](../../claims/Yin_C_F0613_v1.md#gaussian) | Both implications for unrestricted diagonals. |
| [Finding](#finding) | [Rational examples](../../claims/Yin_C_F0613_v1.md#sharpness) | Affine realization, exactness and least exponent. |
| [Finding](#finding) | [Sparse edges](../../claims/Yin_C_F0613_v1.md#many) | Input laws, isolated blocks and sharpness in probability and moments. |
| [Finding](#finding) | [Pathwise example](../../claims/Yin_C_F0613_v1.md#paths) | Integral threshold, divergent series and independent sizes. |
| [Finding](#finding) | [Axis C](../../tasks/Yin_T_F0012_v4.md#axis-c-modes) | Comparison with the ordinary disk and growth questions only. |
| [Finding](#finding) | [Commuting test](../../claims/Yin_C_F0611_v1.md#statement) | Finite witness size, exponent and inequality (2). |
| [Finding](#finding) | [Generic exactness](../../claims/Yin_C_F0418_v6.md#generic) | Sufficiently large exact dimensions from free injectivity. |
| [Finding](#finding) | [Array definition](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence, scaling, (L-off), (D-trunc) and coupling. |
| [Finding](#finding) | [Weak limits](../../claims/Yin_C_F0592_v1.md#statement) | Original success events, Taylor roots and conditional mean. |
| [Finding](#finding) | [Compact support](../../claims/Yin_C_F0593_v1.md#argument) | Auxiliary bounded inputs and no Taylor mass at infinity. |
| [Finding](#finding) | [Gaussian paths](../../claims/Yin_C_F0592_v1.md#regularization) | Truncation estimates, exactness and conditional prescriptions. |
| [Finding](#finding) | [Convex comparison](../../claims/Yin_C_F0593_v1.md#transfer) | Transfer to power and envelope tails and to all test modes. |
| [Finding](#finding) | [Mean tails](../../claims/Yin_C_F0393_v1.md#mean) | Second-power estimate with negligible squared diagonal remainder. |
| [Finding](#finding) | [Independent entries](../../claims/Yin_C_F0581_v1.md#entries) | Dyadic estimates and singular lists with the residual diagonal. |
| [Finding](#finding) | [Centered limits](../../claims/Yin_C_F0592_v1.md#modes) | Common disk event and moments of centered norm errors. |
| [Finding](#finding) | [Finite-variance assumptions](../../claims/Yin_C_F0593_v1.md#statement) | Comparison of raw diagonal hypotheses. |
| [Finding](#finding) | [Density mixtures](../../claims/Yin_C_F0593_v1.md#mixture) | Padding and product construction adapted to unrestricted diagonal magnitudes. |
| [Finding](#finding) | [Centered kernel](../../claims/Yin_C_F0393_v1.md#kernel) | Uniform disk norm bound and scalar lower estimate. |
| [Finding](#finding) | [Fixed-law theorem](../../claims/Yin_C_F0394_v3.md#statement) | Finite free positive log moment and auxiliary compactness argument. |
