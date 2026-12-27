---
author: Yin
---

# Exterior tests for weighted triangular products

## Finding

On 2026-12-27T12:32 UTC an isolated Codex reviewer for Yin checked the full statement and argument of [the candidate](../../claims/Yin_C_F0748_v1.md#statement) dated 2026-12-27T12:26.
I had no role in developing the argument.
I received the fixed candidate, the specified inputs and the review questions, and checked the relevant linked facts without consulting development discussions or earlier review conclusions.

**Verdict.** I find (3) proved with the common omission for a fixed finite collection and sufficiently small fixed \(\theta>0\).
The probability tends to one, with no assertion of a summable failure rate or a solution of the singular evaluation problem.
I found no mathematical gap requiring a repair.
I give the source locator for the final measurability step below.

### The rank estimate

The profile normalization is \(\|b\|^2=n^{-1}\sum_{i\in A}|b(i)|^2\), the squared Euclidean norm of the coefficients in the stated normalized basis.
In particular a unit profile is bounded pointwise and has a component of fixed positive size on a positive fraction of rows.
This proves the direct test.

A path beginning with the colored, oriented edge \((j,\sigma)\) and continuing along \(w\) determines the \(d\) index uniquely.
The only other contribution for a nonempty path can be the sum of the \(h\) profiles for that whole path when it is a permitted word in direction \(o\).
By (2) these are bounded by the \(d\) profiles for paths one step longer.
Descending from length \(g+1\) thus controls every \(d\) and finally \(r\) by the collected profiles, with a fixed constant even for any fixed enlargement in (2).

The averaged [Lindeberg condition](../../tasks/Yin_T_F0013_v2.md#input-model) permits a cutoff \(\epsilon_n\downarrow0\) with discarded expected square sum \(o(n\epsilon_n^2)\).
This gives \(o(n)\) discarded entries in probability, a centering matrix of squared Hilbert–Schmidt norm \(o(n)\) and total variance loss \(o(n)\), also upon restriction and reflection.
For the centered truncation every distinct colored unordered edge occurring at least twice costs \(O(1/n)\) in a fixed moment.
A single occurrence kills the expectation.
A trace walk with \(b\) distinct edges has at most \(b+1\) vertices, as does a pair contributing to a covariance with \(b\) edges in its union, since the walks must share an edge.
This gives bounded normalized moments and \(O(1/n)\) variance for the normalized second and fourth product traces.
Deterministic bounded multipliers, reversed edges and length zero respect these counts.
The finitely many basis tests give uniform estimates even for subsequently chosen coefficients.
An extra term contributes vanishing normalized mean square by its small diagonal factor.

Along a putative violating subsequence use a longest surviving collected profile of length \(a\).
Longer profiles tend uniformly to zero and their terms vanish in normalized mean square.
For \(a=0\) the diagonal gives the lower bound.
Otherwise a positive fraction of rows with the selected component bounded below remain a fixed fraction away from both ends.
For a monotone path choose \(a\) successive intervals on the side of the first edge.
For opposite initial and subsequent directions use the same side, visiting the farthest interval first and proceeding back toward the row, stopping strictly before it.
Both constructions give \(\gtrsim n^a\) simple paths per row for either initial direction.
To pair with such a path at length at most \(a\), every colored unordered edge must be reused.
The two fixed endpoints then force the same order, even when the first color recurs.
Thus the collected simple paths contribute orthogonally.
The variance replacement costs \(o(n)\) before normalization since each edge has \(O(n^{a-1})\) completions and the other variances cost at most \(n^{1-a}\).

The positive second moment and bounded fourth moment give the linear singular count by Cauchy–Schwarz.
Splitting each centered triangle at a large fixed singular threshold removes an arbitrarily small rank fraction.
For the centering matrices a slowly decreasing threshold removes rank \(o(n)\).
In the product expansion every term containing a removed factor has at most its rank, and the remaining perturbations vanish in norm.
The fixed number of terms allows the total rank loss to be smaller than half the count.

### One direction and the parameter count

Fix the sets before exposing the complement of the fresh rectangle.
The internal triangles and \(\mathcal D_{A,F_0}\) are then available, and the fresh rows are independent.
The union over choices permits selection on the sample without conditioning on its success.
In the [two counts](../../claims/Yin_C_F0726_v1.md#interpolation), deleting sites for failed nonzero counts reduces the span dimension each time.
On the remaining sites the diagonally dominant minor argument uses one designated vector per site and tests all colors.
For the selected vector \(a\) the second threshold \(c_1|\ell a|\) is at least \(c_1 c'|\ell u|\) for \(u=a/|a|_*\).
This normalization preserves (2) and requires no bound on undesignated vectors.

Let \(s\) be the dimension of that span and \(p\) the number of other exterior and additive parameters.
Adding \(t_i u\) at each row changes the output by precisely \(\mathcal P_A(u)t\).
For \(k\gtrsim n\) singular values bounded below, a maximum-volume choice of \(k\) rows of the left frame has inverse norm \(O(n)\) since all frame rows expand in these rows with coefficients bounded by one.
Hence the selected equations are independent on the \(s|A|\) coordinates and correction costs \(O(n)e^{-60H}<e^{-40H}\).
Solving a pivot minor leaves
\[
 s|A|+p-k\le s|A|-\gamma n
\]
free parameters for some \(\gamma>0\), since \(p=O(m)+o(n)\).
The pivot has degree \(O(n)\) in the bounded number of common lift parameters.
No singular frame entries are needed as interpolation variables.

I checked the [fresh row tests](../../claims/Yin_C_F0626_v1.md#fresh), [weights](../../claims/Yin_C_F0626_v1.md#weights), [uniformity](../../claims/Yin_C_F0626_v1.md#adaptive) and [rank comparison](../../claims/Yin_C_F0696_v1.md#interpolation) at this interface.
The inputs are the [linear estimate (6)](../../claims/Yin_C_F0398_v1.md#proof) off \(o(n)\) rows and the [Boolean derivative bound](../../claims/Yin_C_F0570_v1.md#statement) with no quadratic forms.
With exponent \(8H\), even the half-exponent test has ratio \(O(e^{-4H}/(c_1 c'))=o(1)\) of the small radius to the coefficient threshold.
The correction fits \(e^{-32H}\), and separation yields \(e^{-\Omega(nH)}\) against fixed exponential counts.
The old variables occur without conjugation to degree at most \(2Ln\).
Taking the lost row fraction small compared with \(\gamma/s\), then the degree \(L\) large, leaves a strict logarithmic rank gap.
The fresh list fraction can then be reduced before fixing the common positive fraction in the two counts.
This permits any required fixed exponential rate for the union over supports and pivots.

### Simultaneous omission and source scope

Crossing \(m\) added sites costs at most \((K+2)m\) sites including the initial omission.
One of \(t\) tests accounts for at least \(m/(Kt)\) distinct picked sites, since zero padding precludes a violation at order statistic zero.
Nesting allows all its additive terms in the final space.

At each picked site the combined \((r,d)\) block of its chosen color has expected squared norm at least one.
For any controlling block of dimension at most \(q\) and root mean square norm \(b>0\), one circular Gaussian coordinate has variance at least \(b^2/q\).
The probability of norm below \(\eta b\) is at most \(q\eta^2\).
Independence of the scalar weights gives the corresponding root mean square upper controls from (2) separately for each pair of \(d\) blocks and for all extras.
Zero controlling blocks force zero dependents.
Markov's inequality and a finite union bound give the claimed probability \(3/4\) with fixed enlarged constants, using the factor \(\sqrt2\) between the joint and maximum norms.
No independence between sites is needed to retain half with probability at least \(1/2\).
The probability that the output exceeds \(e^{-60H}\) is at most \((K+2)m e^{-20H}=o(1)\).
This contradicts the simultaneous interpolation estimate, which allows the other vectors to be arbitrary.

The measurability sentence uses [Cos00, Theorem 2.6, printed p. 28](../literature/Cos00/readme.md#ordered-real-field), as in the [real quantifier elimination convention](../../claims/Yin_C_F0583_v1.md#convention).
For fixed size, the spaces can be encoded by bases and all norm, order and membership tests are finite real polynomial conditions with quantifiers and real parameters.
Their semialgebraic truth sets allow the first successful omission to be chosen measurably from exactly the stated data.
I relied on the recorded source statement without re-auditing its proof.
The candidate leaves this direct locator implicit, and it should be cited at that sentence in the accepted record.
The review covers the application of the cited inputs and does not re-audit their unrelated conclusions.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0748_v1.md#statement) | All hypotheses and the simultaneous estimate (3), including the direct test and the finite collection. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0748_v1.md#argument) | Whole proof for the stated fixed collection and sufficiently small fixed omission fraction. |
| [Finding](#finding) | [Rank](../../claims/Yin_C_F0748_v1.md#rank) | Profile normalization, path collection, both orders with possible reversal, truncation, moments and rank recovery. |
| [Finding](#finding) | [Interpolation](../../claims/Yin_C_F0748_v1.md#interpolation) | One designated direction, fresh independence, exact correction, pivot count and simultaneous probability bound. |
| [Finding](#finding) | [Omission](../../claims/Yin_C_F0748_v1.md#omission) | Nested spaces, joint Gaussian combination, separate controls, contradiction and measurability. |
| [Finding](#finding) | [Singular setting](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Finite sample convention only. |
| [Finding](#finding) | [Ordered equations](../../claims/Yin_C_F0744_v1.md#statement) | Scalar independence, variance, symmetry and averaged Lindeberg assumption only. |
| [Finding](#finding) | [Triangle products](../../claims/Yin_C_F0726_v1.md#polynomial) | Truncation, trace counts and perturbation back to the original letters. |
| [Finding](#finding) | [Row interpolation](../../claims/Yin_C_F0726_v1.md#interpolation) | Two counts, direction selection, precision, projected coordinates and rank correction. |
| [Finding](#finding) | [Common omission](../../claims/Yin_C_F0726_v1.md#omission) | Accumulation of disjoint violations, padding and nesting. |
| [Finding](#finding) | [Real formulas](../literature/Cos00/readme.md#ordered-real-field) | Semialgebraicity of fixed-size feasibility tests for the measurable choice. |
