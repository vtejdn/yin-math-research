---
author: Yin
---

# Independent review of reachable poles of matrix rational functions of an affine form

## Finding

At 2026-12-15T22:36 UTC I independently checked the full statement and proof of the [F0466 v1 candidate dated 2026-12-15T22:34 UTC](../../claims/Yin_C_F0466_v1.md#decision-reachable-candidate) for Yin.
I worked in an isolated Codex context outside proof development, with no strategy notes, development dialogue or proposer defenses.
I formed my initial findings from the candidate, Task scope, applicable rules and necessary mathematical inputs before comparing the earlier reviews of those inputs.

The argument establishes all three assertions and the fixed-law example.
Exactness concerns the chosen denominator, including redundant factors.
The negative results concern guarantees over laws, and both density examples may depend on the prescribed function \(f\).
For a general \(f\) the free integral could itself be infinite, whereas the free log powers are all finite.
This finding covers one affine letter and gives no completion verdict for F0012.

### Exact evaluation and bounded tests

The nonzero coefficient vector allows normalization by its Euclidean norm, followed by dilation and translation of the affine weak limit in each coupling.
For a unit right eigenvector the input eigenvalue is its quadratic form, hence belongs to \(E\).
Conversely every \(t\in E\) occurs as \(tI\) by scalar Hermitian substitutions.
Triangularization tests \(d\) on these eigenvalues, and the zero-diagonal path construction with the identity polynomial forces singularity eventually whenever a root belongs to \(E\).
The latter construction is needed for the assertion about random arrays.

The free input measure is carried by the same closed affine space by weak convergence.
Suppose every finite coefficient pole lies off that space.
For each such pole both distance tests are bounded and continuous on \(E\), so their errors tend to zero pathwise and in all positive finite absolute means.
If infinity is also regular, the characteristic coefficients extend across the remaining denominator zeros on \(E\) and are bounded there and at infinity.
The root bound gives a common compact disk for all outputs, including the zero blocks from Drazin inversion.
The weak limit is carried by this disk too, so cutting off any continuous test gives the asserted convergence on the original event and bounded convergence of each error power.
All terms in the ordinary potential correction tend to zero in the stated modes.

### Divergence with densities

A pole of order \(d_{aj}>0\) of a coefficient gives a uniform lower bound on the largest root modulus on a punctured disk, with exponent \(d_{aj}/j>0\).
The disk can exclude every other denominator zero.
At each size the scalar substitution outside \(D\) witnesses nonvanishing of the determinant polynomial.
Its zero set has Lebesgue measure zero by induction in the real coordinates and one-variable factorization, so joint densities give exact evaluation simultaneously at all sizes.

In the continuous path construction the smallest eigenvalue distance to \(a\) is at most the geometric mean, hence at most \(e^{-b_n}\) eventually on one event.
There is no restriction on how fast \(b_n\) grows.
One output eigenvalue of weight \(1/(mn)\) therefore gives lower bounds \(n/m\) for the \(f\) integral and \((\kappa b_n+\log c)^\alpha/(mn)\) for the log power, eventually for every \(\alpha>0\).
The latter diverges even at arbitrarily small fixed exponents since \(b_n\ge e^n\).

Write \(\ell(\rho)=\int\log^+|y|\,d\rho(y)\).
On each disk \(H\) of finite positive radius the centered kernel has bounded \(L^q(H)\) norm uniformly in \(y\), by restriction from a larger centered disk.
Thus for both examples
\[
  \|U_{\mu_n}-U_\mu\|_{L^q(H)}
    \ge |H|^{1/q}\ell(\mu_n)-C_{\mu,H,q},
    \qquad 1\le q<\infty.
\]
Here the free positive log integral is finite.
This deterministic estimate gives simultaneous divergence in the triangular example from the first log power.
For any fixed threshold the probability of exceeding it tends to one, proving divergence of every positive finite moment of each quantity.

### Fixed raw distributions

Padding the path adds only copies of \(b\) to the input spectrum.
The diagonal translation by \(u\) in an active color moves every eigenvalue by \(c_j u\), so arbitrarily small nonzero real shifts avoid the finitely many forbidden values, even with multiple eigenvalues.
Continuity of the rational evaluation and of the multiset of roots gives product neighborhoods with the strict bounds in the candidate.
After scaling back to raw coordinates their radii may shrink arbitrarily, while their centers remain \(O(\sqrt n)\) uniformly in \(l\).

Counting the reflected masses as well, the contribution to any moment of order \(r\ge0\) in each law is bounded by a constant times
\[
       \epsilon\sum_{n,l\ge1} 2^{-n-l} n^{-2}(1+\sqrt n)^r .
\]
For \(r=0,2\) a single small \(\epsilon>0\) leaves positive mass and second moment to fill.
A centered disk of radius \(R\) has second absolute moment \(R^2/2\), so the upper laws attain the required unit value.
Reflection ensures centering even for overlapping components, and the diagonal fill preserves finite moments and a density.
These fixed laws satisfy both array truncation hypotheses as well.

Each of the \(g n(n+1)/2\) independent coordinates has probability at least \(w_{nl}\) of meeting its prescription.
At any fixed size \(n\) at least as large as the path, the probability lower bound \(w_{nl}^{g n^2}\) decays only exponentially in \(l\).
On that single event the \(f\) integral, the log-power integral and the potential error norm are bounded below by positive multiples of \(e^{l^2},e^{\alpha l^2},e^{l^2}\), respectively, for fixed \(n,H,q,\alpha\) and large \(l\).
Multiplying the probability bound by any positive power of one of these lower bounds yields a quantity tending to infinity.
This proves infinite expectations of all the asserted powers without summing over overlapping events.
In particular the mean measures have infinite positive log powers by nonnegativity.

For each finite pole \(a'\), use \(D=0,\ C=-1,\ B=1,\ Q=X-a'\) in the affine realization of the fixed-law inverse theorem.
Finiteness of the free scalar logarithm implies injectivity by faithfulness of the trace.
Exactness at every size excludes the odd obstruction, so the inverse tests converge almost surely through all sizes.
The finite and free spectral formulas identify these tests with the corresponding distance tests, since the pole has zero mass in either input law almost surely.
The fixed-law degree-one estimate covers infinity.
Intersect the events for the finite set of poles and integer log powers.
On this event higher integer powers bound the tails for each smaller exponent, and the single-letter criteria yield all the claimed pathwise limits.
The argument uses no independence across dimensions.

### Source and review scope

I checked the unchanged inputs at the scopes of the earlier findings on [affine convergence](Yin_R_F0459_v1.md#finding) and its [first singular direction](Yin_R_F0458_v1.md#finding), [paths and both array constructions](Yin_R_F0469_v1.md#finding), [single-letter substitution and root bounds](Yin_R_F0467_v1.md#finding), [fixed laws](Yin_R_F0190_v46.md#all-supports-completion), [scalar free logs](Yin_R_F0389_v15.md#all-affine-scalar-contracts), [inverse tests](Yin_R_F0398_v3.md#finding) and [polynomial tests and centered kernels](Yin_R_F0397_v1.md#power-tests).
I checked their applications here and relied on those results for the underlying theorems.
The new probability and mixture estimates are elementary.
I found no unresolved source or attribution issue in the new argument.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0466_v1.md#statement) | All three assertions, chosen denominator, weak and centered limits, test and moment quantifiers. |
| [Finding](#finding) | [Fixed-law assertion](../../claims/Yin_C_F0466_v1.md#fixed) | All positive raw moments, exactness, almost-sure limits, infinite moments and target restrictions. |
| [Finding](#finding) | [Finite poles](../../claims/Yin_C_F0466_v1.md#proof) | Entire argument for exactness, bounded spectra, triangular examples, disk norms and expectations. |
| [Finding](#finding) | [Fixed mixtures](../../claims/Yin_C_F0466_v1.md#mixtures) | Entire construction, admissibility, product probabilities, infinite moments and simultaneous almost-sure conclusions. |
| [Finding](#finding) | [Single-letter evaluation](../../claims/Yin_C_F0463_v1.md#statement) | Free and finite kernels, multiplicity, zero shift, Drazin failures and weak convergence. |
| [Finding](#finding) | [Potential correction](../../claims/Yin_C_F0463_v1.md#offset) | Pole set, normalized correction, disk exponents and moment modes. |
| [Finding](#finding) | [Array model](../../tasks/Yin_T_F0013_v2.md#input-model) | Within-size independence, normalization, truncations and coupling. |
| [Finding](#finding) | [Affine limit](../../claims/Yin_C_F0455_v1.md#statement) | Nonconstant affine weak limit under the specified array conditions. |
| [Finding](#finding) | [F0012 modes](../../tasks/Yin_T_F0012_v4.md#axis-c-modes) | Disk errors, test classes and mean measures at the claimed scope. |
| [Finding](#finding) | [Growth criteria](../../claims/Yin_C_F0463_v1.md#growth) | Log and power tests at finite poles and infinity, with simultaneous pathwise tests. |
| [Finding](#finding) | [Fixed-law model](../../claims/Yin_C_F0186_v47.md#statement) | Raw moments, centering, independence, scaling and coupling. |
| [Finding](#finding) | [Free pole integrals](../../claims/Yin_C_F0463_v1.md#proof) | Free log-power finiteness, absence of atoms and reciprocal spectral formulas. |
| [Finding](#finding) | [Paths](../../claims/Yin_C_F0465_v1.md#statement) | Spectral reach, zero-diagonal singularity and arbitrary determinant decay with densities. |
| [Finding](#finding) | [Root bounds](../../claims/Yin_C_F0463_v1.md#tests) | Uniform spectral bound and positive exponent near a pole. |
| [Finding](#finding) | [Centered kernel](../../claims/Yin_C_F0393_v1.md#kernel) | Deterministic uniform bound on every indicated disk and norm. |
| [Finding](#finding) | [Fixed-law inverse](../../claims/Yin_C_F0394_v3.md#statement) | Affine realization, injectivity, exclusion of odd obstruction and exact log-power tests. |
| [Finding](#finding) | [Free scalar log](../../claims/Yin_C_F0385_v15.md#scalar) | Finiteness for nonconstant affine forms at each prescribed pole. |
| [Finding](#finding) | [Fixed-law polynomial tests](../../claims/Yin_C_F0393_v1.md#statement) | Degree-one input with compact Brown limit and all positive log powers at infinity. |
