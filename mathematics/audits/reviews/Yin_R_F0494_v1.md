---
author: Yin
---

# Independent review of simultaneous recovery from adaptive channel observations

## Finding

At 2026-12-16T00:35 UTC an isolated Codex reviewer for Yin, outside proof development, checked the full argument of [C0490 v1](../../claims/Yin_C_F0490_v1.md#statement) dated 2026-12-16.
The reviewer used the candidate, applicable rules, Task scope and mathematical inputs below without earlier findings, strategy notes, development dialogue or author defenses.
The argument is valid at the stated interfaces.
The [classification in C0489 v1](../../claims/Yin_C_F0489_v1.md#statement) is taken as a premise and its proof is outside this finding.
This review concerns the recovery estimates only and does not assess Task completion.

### Interpolation and source scope

The common algebra, active noise and expansion hypotheses match both row quotient results, including when some letters are absent from particular pencils.
For a nonzero quotient, the identity spans its one-dimensional endomorphism space over the central field \(F\).
Between different nonzero quotients a nonzero map would give a forbidden equivalence.
The simultaneous orbit is a submodule because it is the image of the left regular module.
At each induction step it projects onto the earlier product, and its kernel in the last simple factor is either full or zero.
A zero kernel would give a graph whose map is a sum of scalar maps on previous copies of that factor.
The orbit point for \(1\) would then contradict independence of its coordinate classes over \(F\).
This proves the simultaneous prescription and hence (4) with the row multiplier on the left of \(M_b\).
For a zero quotient every row is in the row span, giving (5) and permitting \(r=0\) when that quotient is the target.
This includes repeated constant classes and the case of no nonzero quotients.

For attribution I checked [Hungerford, IX.1.12 and the following remark, pp. 420–421](../../literature/pdf/Hun74.pdf#page=446), identified through C0423.
These give density on one simple module, passing to the image of the action if necessary.
The simultaneous assertion for different modules is proved locally.
I found no missing external premise in the new argument.

### Uniform rank and norm estimates

In each expanded identity the independent functions in a complex basis separate the coefficients in the algebraic tensor product.
The differences in these zero identities and the matrices to be clipped are fixed expressions of the type in C0477.
Under the stated array conditions and any coupling across sizes, C0477 gives the rank conclusion for the differences and tightness for the matrices on one event for the finite list.
Zeroing deleted sites changes each input by rank at most \(2|O_n^c|\).
The four Penrose equations and uniqueness in the quotient by ranks \(o(n)\) propagate this comparison through every inverse.
Intersecting a singular subspace with the kernel of a difference loses at most its rank, uniformly in the threshold.
The padded expressions split as direct sums and the discarded domain has dimension \(o(n)\) for every fixed channel size.
These pathwise comparisons allow arbitrary choices of the deleted sites.

For each diverging cutoff the clipped tail count is \(o(n)\) by comparison with every fixed large threshold.
Products preserve the rank bound on each changed term without requiring any bound on the inputs.
Summing the individual channel ranges of the finitely many coefficient errors therefore costs \(o(n)\) independently of the sheet, corrections and observations.
The finitely many scalar factors are bounded on all sheets above the chosen compact set after the indicated finite exclusions.
Thus each clipped sum has norm at most \(C h_n\), with no uniform rate of decay required over different cutoff sequences.

### Recovery and conditioning

The fixed error and correction spaces together with the finitely many linear images of \(U\) give (1), additivity and the increment bound.
In (4) the same \(r\) serves all \(b,j\), so summation gives \(\widehat r w\).
The terms from \(K_{bn}x_{bd}\) lie in the prescribed images of \(J_{bn}\) and \(\widehat r\pi_U w\) lies in \(V_n(U)\).
The remaining terms give (2) by the triangle inequality with a factor at most \(\sqrt{q_a}\) for stacking channels, independent of the counts.
For (3) every channel of \(\widehat Q_a J_{an}\) lies in \(V_n(0)\), leaving only \(\widehat Q_a e_{ad}\) to bound in (5).
Taking a largest coefficient for a unit observation costs at most \(\sqrt{q_1}\) on division.
For several observations the columns of \(YB^{\mathsf T}\) have distances bounded by \(\epsilon_t\) repeated \(q_a\) times per \(t\).
The transpose preserves positive singular values, so a unit vector in its range has a preimage of norm at most \(1/\sigma\).
Cauchy–Schwarz gives the stated cost even with deficient rank, with no assertion outside that range.

Transposition sends each coefficient change \(C'=TCS^{-1}\) to \(C'^{\mathsf T}=S^{-\mathsf T}C^{\mathsf T}T^{\mathsf T}\) and preserves strict expansion by duality.
Transposed arrays have conjugated upper entries with the same independence and absolute moments, so the two events may be intersected.
Conjugation transfers the transpose estimate to adjoints.
Each application uses its own point-independent range spaces for the corrections.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C0490 statement](../../claims/Yin_C_F0490_v1.md#statement) | Full family, pathwise quantifiers, dimension, recovery, transpose and adjoint assertions. |
| [Finding](#finding) | [C0490 interpolation](../../claims/Yin_C_F0490_v1.md#density) | Full orbit induction and identities (4) and (5), including zero quotients. |
| [Finding](#finding) | [C0490 transfer](../../claims/Yin_C_F0490_v1.md#rank) | All fixed expressions, deletions, clipping, joint error ranges and uniform bounds. |
| [Finding](#finding) | [C0490 estimates](../../claims/Yin_C_F0490_v1.md#estimate) | Construction of the spaces, estimates (1)–(3), dual families and conditioning. |
| [Finding](#finding) | [C0488 row quotient](../../claims/Yin_C_F0488_v1.md#statement) | Simplicity and independence of the generators in each nonzero quotient. |
| [Finding](#finding) | [C0489 classification](../../claims/Yin_C_F0489_v1.md#statement) | Hypotheses and use of the assumed map and zero quotient classification only. |
| [Finding](#finding) | [F0013 arrays](../../tasks/Yin_T_F0013_v2.md#input-model) | Within-size independence, (L-off), (D-trunc) and unrestricted cross-size coupling. |
| [Finding](#finding) | [F0012 Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Scope of the intermediate matrix and rational problem only. |
| [Finding](#finding) | [C0423 density reference](../../claims/Yin_C_F0423_v1.md#flag) | Attribution of the one-module density theorem. |
| [Finding](#finding) | [C0477 identities](../../claims/Yin_C_F0477_v1.md#statement) | Rectangular expressions with finite Moore–Penrose evaluation. |
| [Finding](#finding) | [C0477 array estimates](../../claims/Yin_C_F0477_v1.md#arrays) | Tightness and vanishing rank fraction for the full inputs. |
| [Finding](#finding) | [C0477 rank ideal](../../claims/Yin_C_F0477_v1.md#relations) | Stability of inverse operations under small rank changes. |
| [Finding](#finding) | [C0423 sheets](../../claims/Yin_C_F0423_v1.md#curve) | Compact inverse images and finite exceptional sets. |
| [Finding](#finding) | [C0424 duality](../../claims/Yin_C_F0424_v1.md#pairs) | Transpose expansion for all channel sizes. |
