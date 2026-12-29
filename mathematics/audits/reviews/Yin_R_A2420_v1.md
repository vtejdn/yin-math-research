---
author: Yin
---

# Finite matched restrictions and kernel vectors for a proper regular cocycle

## Finding

At 2026-12-29T20:46 UTC an isolated agent outside proof development independently checked [C2450 through its initial decision](../../claims/Yin_C_A2450_v1.md#decision-initial), Git blob `a18e6644b8f0e0d53e57f03ea5200d12469e4d74`.
The reviewer read the proposal, then the indicated mathematical inputs and the [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract) for scope, without proposer dialogue or previous review findings.
The full argument is valid.
One law works for all tests, with the almost sure kernel assertion for each fixed test.
This comparison leaves the general lower bounds in the contract open.

**Minimization.**
Each additional trace constraint is closed since the group-ring lists upstairs are finite, with uniformly bounded norm for a fixed test and quotient-local diagonal moments.
Phase cancellation holds even when distinct scalar terms project onto the same edge, since every Gram walk projects to a closed walk with the same traversal signs.
Phase cancellation gives constancy on vertical lines, and subharmonicity gives convexity in the real direction.
The uniform norm bound supplies an upper bound, so the trace logarithm is nonincreasing there.
Its endpoint limits compare the original retained operator with its zero-slack restriction.
The forbidden walks have finite witnesses.
A newly forbidden walk would either already violate the old condition or have strictly positive signed slack on an old closed walk.
This checks both extra requirements at deletion and in the limiting fractional matching laws.
In particular the dual slack in C2447 still deletes only a vanishing expected count as the matching deficit tends to zero.
Its Gaussian argument still applies on the original marked space.
The finite-boundary estimate controls the clipped potential tails with weights \(P_{ee}\), and the conditional fourth moment \(12P_{ee}^2\) makes the lost squared differences vanish in the stated order of limits.
The short augmenting path limit preserves the graph marginal.

**Finite parts.**
The edge coordinate at \(y\) is \(b_{q^{-1}}(yx^{-1})\), unchanged under \((y,x)\mapsto(ys,xs)\).
For fixed \(y\) its squared sum is bounded by the sum in the proof, and its cycle sums vanish.
The regularized difference operator on these lists is \(dd^*(dd^*+\epsilon I)^{-1}\), converging strongly to the identity on the orthogonal complement of the cycles by (4).
Summing over sites at coordinate \(1\) and translating each site to the root gives exactly the sum over coordinates at the root, for potentials and errors alike.
The fixed-\(\epsilon\) norm bound and the uniform error bound thus give Hilbert-valued fields and (5).

In (7) the smaller weight cancels the normalization loss at a small nonzero norm.
The second denominator is at least one whenever used, and the union of two supports has size at most \(2N_R\).
The total edge variation is therefore bounded by \(6\langle\|dz\|\rangle_E/R+4N_R\langle\|h-dz\|\rangle_E\), including zero weights.
Choosing \(R\) before the error suffices.
Conditioning on one clock gives the displayed joint winning probability even on countable support, by decreasing limits of the survival events.
The disagreement bound is \(2d_0/(1+d_0)\).
Mass transport gives finite label classes almost surely, and copying row labels changes only columns on disagreeing matched edges.
Bounded degree then controls the new crossings.
Splitting by connected components preserves each pair and inducedness.

**Traces and kernels.**
Left multiplication in the coordinates \(\sigma(x)n\) gives (2) in the kernel group ring and preserves integrality.
Right translation upstairs identifies translated parts, and right \(N\)-invariance makes the diagonal constant within each coset.
Redistributing each column diagonal over its part therefore gives the stated \(1/m_S\) average with root normalization \(1/k\), also for range dimensions.
The part law is independent of coefficients, so a weighted sum uses a single part.
Subtracting \(l\log t\) per normalized test gives decreasing integrands \(\log(s^2+1/t)\).
Each finite-part sum is already bounded below by the infimum of the limiting sums, even with singular parts.
No interchange of infimum and limit is needed.

Crossing rows bound the rank of the operator difference and hence, by the uniform norm bound, its squared \(L^2(\mathrm t)\)-norm.
Vanishing crossing-column dimension separately controls the cost of imposing zero inputs on those columns in \(\ker B_j\).
The remaining subspace splits over finite parts and lies in \(\ker A_D\).
The stationary closed span of the indicated kernels on finite quotient supports thus has the whole kernel dimension, giving equality by faithfulness.
Any original output of such a vector lies in strict successors by inducedness and acyclicity.
For integral data the positive-spectrum estimate passes through the rank limit and then through subtraction of the common rank times \(\log t\) when the ranks agree.
Full rank of all parts gives the full sign, with the scalar integral obstruction following by determinant expansion.
For a check on rank loss, take the identity quotient of \(\mathbb Z\) with one type and two shifts \(0,1\).
Keeping only shift \(0\) minimizes edge count and satisfies the constraints by assigning slack one to shift \(1\) on this line.
Coefficients \(0,1\) then give \(A_D=0\) while \(A\) is unitary.
The free-group paths concatenate in the required inverse order and have squared norm equal to word length.

**Sources.**
The argument uses the internal results at the scopes below and gives its own proof of the shared exponential coupling.
Bibliographic attribution of that coupling was outside the supplied mathematical inputs and remains unchecked here.
No unverified external coupling theorem is needed for the estimate.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2450_v1.md#statement) | All hypotheses and comparisons, common parts, integral consequences, exact kernels and free-group example. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2450_v1.md#argument) | Whole proof from the strengthened minimization through the spectral limits and example. |
| [Finding](#finding) | [C2447](../../claims/Yin_C_A2447_v1.md#decision-reviewed-finite-cycles) | Graph conventions, law minimization, phase deletion, finite-cycle closure and stationary perfect matching under the two added constraints. |
| [Finding](#finding) | [C512](../../claims/Yin_C_A0512_v1.md#decision-reviewed-matching-bounds) | Stationary fractional duality, augmenting paths, covariant trace and half-plane calculation used in C2447. |
| [Finding](#finding) | [C468 trace](../../claims/Yin_C_A0468_v1.md#trace-on-the-changed-orbits) | Covariant orbit trace and rectangular products used in C512. |
| [Finding](#finding) | [C468 logarithm](../../claims/Yin_C_A0468_v1.md#a-local-logarithmic-comparison) | Trace differentiation and positivity underlying the phase comparison. |
