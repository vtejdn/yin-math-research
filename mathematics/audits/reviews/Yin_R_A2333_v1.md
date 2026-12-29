---
author: Yin
---

# Independent review of weight coordinates and normality in C2365

## Finding

On 2026-12-29T15:38 UTC I independently reviewed the whole [statement](../../claims/Yin_C_A2365_v1.md#statement) and [argument](../../claims/Yin_C_A2365_v1.md#argument) of C2365 v1 for Yin.
The reviewed working file had Git blob ID `a127089f5a0321567d02b2b0cb093facd5a7fb8f` at checkout HEAD `5f1747fd7bcf4161734bdc66d09263af754c2bd6`.
I worked in an isolated agent context outside proof development, with the fixed Claim, the Task contract and the mathematical inputs below.
I formed the initial finding without development discussions, author defenses or prior review conclusions on this Claim.

**Verdict.** The proof establishes both weight correspondences, their order, topology and transport, the examples and the normality criteria.
The constructions use only the compact envelope and operations already available on its sections in the nonzero unital complex \(C^*\) specialization.
This review covers the weight calibration within the analytic module of A0009 v6.
It leaves the full Task and unrelated parts of the earlier Claims outside its scope.

### The two descriptions

C2346 uses the discrete additive group of sections, so a real-linear extension reduced modulo one gives a point of the compact group without a norm bound.
Heredity gives \(M\cap\mathcal A_+=F\) by taking Hermitian parts of finite complex combinations and grouping the positive and negative coefficients.
The real and imaginary tests in (1) therefore fix the character on all of \(M\), and closed subgroup separation recovers the entire coset.
At any one element outside \(M\) the extension can take an arbitrary real value.
Conversely, equality for every real parameter makes the nonnegative slopes additive and homogeneous, and heredity prevents a finite sum with an infinite summand.
The two extreme weights give \(\{0\}\) and \(X\).
At unit mass finiteness follows from the order bound by the unit, and the singleton is \(p(1/4)\) for the normalized state path \(p\), in agreement with the first polar level.

For (2), a positive element of finite mass above one is separated from the cut by scaling \(\operatorname{Re}\varphi_M/4\) to a value in \((1/4,1/2]\).
An element of infinite mass admits a separating character vanishing on \(M\).
Conversely the short segment in a nontrivial ray controls the first \(m\) multiples on the segment shrunk by \(m\), so the representative there has modulus at most \(1/(4m)\).
This proves continuity on that line and closes the cut on the ray.
Thus the gauge recovers the cut, including rays meeting it only at zero and rays entirely contained in it.
Convexity of the cut gives the upper sum inequality.
Convexity of its complement gives the lower inequality at every pair of strictly smaller positive radii, also when a gauge is infinite.
Monotonicity covers a zero gauge.

### Observations and transport

Both maxima in (4) are attained even though arbitrary characters need not be continuous in the real parameter.
At finite positive mass the full segment of length \(1/\varphi(a)\) bounds each polar slope by \(\varphi(a)/4\).
The extension attaining this slope can be scaled down above mass two to attain distance \(1/2\), and on the coset one can instead shorten the parameter.
At zero mass all tested slopes vanish, and at infinite mass both descriptions attain \(1/2\) by extension.
The increasing truncations over all positive rescalings separate ordered values including infinity and embed the compact extended interval into a Hausdorff product.
Larger weights have smaller cuts and larger polars.
C1253 uses finite sums of fixed positive evaluations and recovers each evaluation by a square-root mark, preserving order and pointwise convergence in both directions.
The scalar example separates observation convergence from Vietoris convergence of cosets, since the limiting group meets two disjoint open sets.

For fixed \(h\) both prescriptions represent precomposition, hence are continuous on weights and respect composition.
The annihilator calculation works even with a kernel because \(h^{-1}(M)\) contains it.
For a trace each sign projection \(p\) gives \(\varphi(pwp)=\varphi(w^{1/2}p w^{1/2})\le\varphi(w)<\infty\), so both parts of \(b\) have finite mass.
Continuous functional calculus makes \(h\) preserve positive and negative parts, giving the required span without normality.
In the product example both weights are faithful, normal and semifinite by the positive diagonal coefficients, coordinate suprema and finite-coordinate projections.
The two positive elements \(w\pm b\) have total mass \(2\sum_n n^{-2}\) each, whereas the required weighted absolute sum of the flip coefficients of \(b\) diverges.
In the state example positivity of \(\varphi\pm\ell\) forces both to be supported on the state vector by Cauchy–Schwarz.
Their restrictions thus have equal slopes on the two diagonal projections, excluding the opposite slopes of the displayed test.

### Normality and sources

In a concrete von Neumann algebra the bounded form limit gives the increasing supremum by strong convergence.
In the product of coefficient disks of radii \(\|\xi\|\|\eta\|\), sesquilinearity imposes closed conditions and every such form represents a contraction.
Weak-operator closedness of the algebra thus gives compactness of its ball.
Each normal state is uniformly approximated there by finite sums of vector functionals since the squared norms sum to one.
Conversely detection makes the sum of the cyclic representations faithful and isometric.
Unitary conjugation preserves existing suprema, and the displayed seminorm estimate extends normality to every \(\omega(v^*\,\cdot\,v)\).
Polarization and uniform approximation of vectors on the ball give continuity of every coefficient.
The compact represented ball is weak-operator closed, so strong density in the ball of the closure gives equality and hence a von Neumann algebra.

Rescaling the cut detects preservation of increasing suprema even when the supremum of the masses is zero or infinite.
In (5) downward scaling removes wraparound, and \(D(D(S)^\circ)=D(S)\) follows from the two polar inclusions.
Equality of the cuts is therefore equivalent to pointwise recovery from all dominated normal positive functionals.
C1253 obtains a single increasing net for both fits by finite subsums of a normal decomposition.
The ray and square tests recover faithfulness and traciality by scaling.
The increasing net testing semifiniteness consists of positive elements of finite mass, automatically contractions since their supremum is one.
Composition preserves normality for normal arrows, while the counting trace on constant scalars has only zero in its finite cone.

**Source assessment.** I found the source support sufficient for these uses.
I checked the cited project arguments at the interfaces below and compared the source records with the relevant passages in Hia20, AP18, Con90 and Mun00.
I accept the external results at statement and applicability depth without a new audit of their proofs.
Hia20 Theorem 7.2 applies to arbitrary weights on a concrete von Neumann algebra, including the nonsemifinite case.
No countability assumption enters either the finite subsums or the compactness argument.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2365_v1.md#statement) | All hypotheses and conclusions, (1)–(5), transport and examples. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2365_v1.md#argument) | Entire proof, both converses, endpoint cases, order, topology, restrictions and normality. |
| [Finding](#finding) | [A0009 v6](../../tasks/Yin_T_A0009_v6.md#contract) | Analytic and tracial module on the existing unital complex selfadjoint specialization only. |
| [Finding](#finding) | [C2346](../../claims/Yin_C_A2346_v1.md#decision-reviewed-pair-reconstruction) | Discrete dual, extension, annihilators and the arrow by precomposition. |
| [Finding](#finding) | [C2351](../../claims/Yin_C_A2351_v1.md#decision-reviewed-central-order-and-state-tests) | Real slopes, reconstruction of complex functionals and state paths. |
| [Finding](#finding) | [C2353](../../claims/Yin_C_A2353_v1.md#decision-reviewed-polar-balls-and-probes) | Quarter arc, polar inclusions and normalized first level. |
| [Finding](#finding) | [C2357](../../claims/Yin_C_A2357_v1.md#decision-reviewed-bloch-and-generated-cover) | Selfadjoint specialization, positive cone, states and unital star homomorphisms. |
| [Finding](#finding) | [C2361](../../claims/Yin_C_A2361_v1.md#decision-reviewed-equations-and-trace-ranks) | State identification at scale one. |
| [Finding](#finding) | [C1253](../../claims/Yin_C_A1253_v1.md#decision-reviewed-weights) | Weight convention and items 1 and 3 on both quadratic fits, order, convergence and increasing approximation. |
| [Finding](#finding) | [Hia20 U001](../literature/Hia20/Yin_U001.md#dominated-normal-functionals) | Section 1.3, Definition 7.1 and Theorem 7.2(i), (iv)–(vi), including the vector and functional sums. |
| [Finding](#finding) | [Hia20, p. 63](../../literature/pdf/Hia20--arxiv-v1.pdf#page=63) | Definition 7.1(c) on increasing approximation of the unit. |
| [Finding](#finding) | [AP18 U001](../literature/AP18/Yin_U001.md#ap18-u001) | Theorem 2.3.1 on strong density of the represented ball. |
| [Finding](#finding) | [AP18, §2.2](../../literature/pdf/AP18.pdf#page=37) | Proposition 2.2.1 on bounded Borel calculus for the sign projections. |
| [Finding](#finding) | [Con90](../literature/Con90/readme.md#yin) | VIII.3.4–6 on positivity and roots, VIII.4.8 and VIII.5.11–14 on isometry, positive functionals and cyclic representations. |
| [Finding](#finding) | [Con90, p. 13](../../literature/pdf/Con90.pdf#page=28) | I.3.4 applied to bounded forms with one vector fixed. |
| [Finding](#finding) | [Mun00](../literature/Mun00/readme.md#yin) | Theorems 26.6 and 37.3 on compact embeddings and arbitrary products. |
