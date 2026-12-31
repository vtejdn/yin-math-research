---
author: Yin
---
# Lower bounds at zero for laws near the arcsine law

## Finding

At 2026-12-31T03:09 UTC an isolated agent for Yin independently checked the entire statement and argument of C2658 v1.
The reviewer had no part in developing the proof and received the fixed mathematical texts below and the applicable rules without prior findings, development discussion or author defenses.
The proof establishes both reductions for every stated pair \(\alpha,a\), the power loss for the specified choice and the simultaneous divergence with torsion.
The torsion-free examples have finite potentials and growing orders.
The reductions leave both torsion-free lower-bound questions in the contract open.

### Law and logarithm

The absolute row and column sums give \(\|B\|\le d\) by applying weighted Cauchy–Schwarz in each row and summing over columns.
Hence \(M>4d\) and injectivity give \(0<c<1/4\) almost everywhere in the spectral measure of mass \(k\).
Both summands in C2657 use even cycles of layers with distinct forward and backward neighbors, so their disjoint union has the required support.
The first half uses the independent phase in C2656, and the second has the arcsine law.
The resulting phase has Haar weight \(1-1/(2M)\) and remaining weight \(1/(2M)\) on a mixture with a density.
Uniform choice of a root preserves absolute continuity, gives each sector mass \(1/N\), and kills every nonzero frequency of modulus less than \(N\).
This gives equivalence to the arcsine law, the measure bounds, the stated moments and the full spectral interval by faithfulness.
Within each sector the continuous strictly increasing distribution function differs from the uniform one by at most \(1/(2M)\).
Evaluating both at the same quantile of the mixture bounds the angle difference by \(\pi/(MN)\), hence the distance after scaling by \(2\sqrt2\pi/(MN)<20k/D\).

At \(E=2\sqrt2\cos\psi\) the two chord factors each contribute \(1/N\) times the mean of \(\log|\lambda-e^{\pm iN\psi}|\), including when the two factors coincide at an endpoint.
The rotated series of C2656 gives zero for Haar and \(\log|1-ve^{iN\psi}|\) for each fixed \(v=1-2c\).
The bounded positive parts justify integration also for a divergent negative part.
The resulting coefficient of the integral against \(\mu_C\) is \(2/(2MNk)\).
Since \(|1-ve^{iN\psi}|^2=(1-v)^2+2v(1-\cos N\psi)\) and \(1/2<v<1\), the minima occur precisely for \(N\psi\in2\pi\mathbb Z\).
At any other fixed angle the second term is uniformly bounded below by \(1-\cos N\psi>0\), giving a strict increase and a finite integral.
Outside the interval all distances increase from the nearer endpoint.
At zero, \(4\mid N\) gives the same minimum and \(1-v=8|B|^2/M^2\) in spectral variables, proving (5) with the summed input trace.
For boundedly invertible \(B\), compactness keeps the Poisson denominators nonzero on a common complex neighborhood for this input.
Evenness identifies the density after the cosine map, and integration there gives the claimed analytic extension with positivity on a real neighborhood.

### Quantifiers and kernels

The choice of \(h\) gives \(D^\alpha<N\le2D^\alpha\), while \(M\) grows exponentially and \(s\) at most linearly.
The search terminates even for nonmonotone \(a\), and \(a(D)\ge20k\) covers both the coupling and the error \(kN/D\).
Identity padding preserves the logarithm and permits one choice for a whole size and coefficient budget.

Right cosets give a normal trace-preserving inclusion of the group von Neumann algebras, also after taking direct powers and adjoining the same permutation action.
Fourier support inside the subgroup forces the larger finite group-ring intersection back into the smaller one.
Thus both coefficient rings, all congruences and formal series, the norm equality cases and exactly the rank comparison of C2657 persist.
For general torsion-free groups the support subgroup times \(\mathbb Z^3\) embeds by C2590 with no new finite subgroups up to conjugacy.
For finitely presented torsion-free groups the full product embeds into \(V_*\le V_0\), including for input group \(V_0\).

In either class, assuming finiteness on the specified tests, (5) first gives finiteness on injective inputs.
A nonintegral complex rank would give an injective counterexample by C1396 with trivial central subgroup, since the tail \(a t^{-1+\gamma}\) has divergent integral.
This implication preserves finite presentation when required.
Thus successive column rank increments are zero or one, and a zero increment leaves the closed range unchanged by faithfulness.
Repeating on the adjoint gives an injective square of the original positive rank.
For a column restriction the spectral subspace above \(t^2\) of the compressed Gram operator intersects the original subspace at or below \(t^2\) trivially by the quadratic form inequality.
Its trace therefore cannot exceed the original upper count.
Taking adjoints gives the row comparison.
Equal positive masses allow integration of the increasing truncated logarithms and passage to the limit in the stated direction.
Rank zero contributes zero.

A test cost \(J(D)\ge0\) gives the lower bound \(-D(J(D)+\tfrac12\log2)/4\) by (5), since the discarded correction \(-k\log(8/M^2)/2\) is positive.
This applies to the selected squares with common padding before using C2590 (2) on all inputs in \(V_0\).
The finite template list covers each budget, and substitutions can only decrease the coefficient cost.
Conversely the original bound at cost \(4D\) scales by \(1/D\).
The equality of infima requires no preservation of the tests under substitutions and no attainment.

### Size and scope

C1222 supplies invertible inputs with fixed labels and row and column costs at most three.
With \(m\le k<2m\) and \(N=M\asymp k^\delta\), the negative term from the input in (5) has magnitude at least a constant times \(k^{\gamma-2\delta}\).
The strict inequalities for \(\epsilon\) give \(D^\epsilon=o(N)\), \(D^\epsilon=o(k^{\gamma-2\delta})\) and \(20k/D=o(D^{-2\epsilon})\).
They imply all the requested bounds, with the same finite labels under one embedding.
For the scalar example of C2657 the same group works for every sufficiently large \(h\) for each \(\alpha,a\).
Even the weaker condition that all finite orders divide two suffices here, since adjoining a direct factor of order two preserves every test by the subgroup argument.
Formula (4) gives divergence at all the indicated points together.

All substantive direct inputs are identified in the cited project texts.
I found no missing source for a further substantive step in C2658.
This review checks those inputs at their uses and makes no new assessment of their complete proofs, underlying literature or Task completion.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2658 statement](../../claims/Yin_C_A2658_v1.md#statement) | All tests, both reductions and both loss assertions with their quantifiers. |
| [Finding](#finding) | [C2658 argument](../../claims/Yin_C_A2658_v1.md#argument) | Whole proof, including all applications and direct interfaces. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace, cost, group classes and scope of the reductions. |
| [Finding](#finding) | [C2657 construction](../../claims/Yin_C_A2657_v1.md#a-construction-from-any-injective-input) | Parameter conditions, order, labels and normalization. |
| [Finding](#finding) | [C2657 summands](../../claims/Yin_C_A2657_v1.md#the-two-summands) | Support, equal weights and arcsine component. |
| [Finding](#finding) | [C2657 tests](../../claims/Yin_C_A2657_v1.md#the-full-integral-part-and-its-tests) | Entire section including permutation extensions and norm equality cases. |
| [Finding](#finding) | [C2657 sharpness](../../claims/Yin_C_A2657_v1.md#sharpness-of-the-second-moment) | Scalar divergent input under the finite-order condition. |
| [Finding](#finding) | [C2656 circle variable](../../claims/Yin_C_A2656_v1.md#version-with-a-circle-variable) | Probability weights and uniform choice of roots in (4). |
| [Finding](#finding) | [C2656 phases](../../claims/Yin_C_A2656_v1.md#two-ways-to-choose-the-phase) | Rotation of the logarithmic mean and limiting integral. |
| [Finding](#finding) | [C2590 embedding](../../claims/Yin_C_A2590_v1.md#embedding) | Two generators, finite subgroups and sofic images. |
| [Finding](#finding) | [C2590 infima](../../claims/Yin_C_A2590_v1.md#consequences-for-the-logarithm) | Equation (2) for unrestricted templates and coefficient budgets. |
| [Finding](#finding) | [C2590 fixed group](../../claims/Yin_C_A2590_v1.md#keeping-the-determinant-and-generating-the-group) | Inclusion of the universal group in the fixed tester. |
| [Finding](#finding) | [C561 universal groups](../../claims/Yin_C_A0561_v1.md#the-two-universal-groups) | Inclusion of every finitely presented torsion-free product used here. |
| [Finding](#finding) | [C1396 rank failure](../../claims/Yin_C_A1396_v1.md#statement) | Trivial central subgroup, with and without finite presentation. |
| [Finding](#finding) | [C2541 selection](../../claims/Yin_C_A2541_v1.md#consequences-for-the-original-questions) | Rank selection and comparison of positive singular measures. |
| [Finding](#finding) | [C1222 pencils](../../claims/Yin_C_A1222_v1.md#a-list-measured-in-units-of-trace) | Invertibility, sparse signed labels and the fixed finitely presented option. |
| [Finding](#finding) | [C1222 loss](../../claims/Yin_C_A1222_v1.md#consequences) | Equation (4) and its power loss at unbounded sizes. |
