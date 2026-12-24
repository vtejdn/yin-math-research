---
author: Yin
---

# An integral family on which a gap and determinant class are equivalent tests for strong Atiyah

For the family with two added columns in [C1759](Yin_C_A1759_v1.md#statement), requiring a spectral gap on injective tests has exactly the same strength as requiring a finite logarithmic integral on those tests.
The first requirement can use one fixed cyclic weight.
The second allows variable integral Gram weights.
Both assertions are equivalent to complex strong Atiyah in the specified class.
Uniform estimates in the first input also detect continuity of ranks, even when the sizes and coefficients of the weights are unrestricted.

I derived these equivalences on 24 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract), [A0004](../tasks/Yin_T_A0004_v2.md#contract) and [A0003](../tasks/Yin_T_A0003_v3.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions) and [S3](../strategies/Yin_S_A0003.md#route).
They use the divergent matrices of [C1396](Yin_C_A1396_v1.md#statement) and the uniform quantile obstruction of [C1398](Yin_C_A1398_v1.md#statement).

## Statement

Fix a finitely presented torsion-free group \(U\) containing all countably generated recursively presented torsion-free groups as in [C413](Yin_C_A0413_v1.md#two-elements-of-a-finitely-presented-group).
Use either row.

| Scope of complex strong Atiyah | Groups \(G,H\) used as inputs |
| --- | --- |
| All finitely presented torsion-free groups | \(G=H=U\) |
| All torsion-free groups | All finitely generated torsion-free \(G,H\) |

Take any integral Gram matrix \(A\) of identity augmentation over \(G\), of size \(m\ge1\) a power of two.
Use exactly the two columns, \(G_1,G_2\) and \(K(A,T)\) of [C1759](Yin_C_A1759_v1.md#two-integral-columns).
Let \(T\) vary over all integral Gram matrices of positive size \(l\) over \(H\), including zero.
The matrices \(K\) are integral Gram matrices of identity augmentation.
For the cyclic test take \(T_*=2-z-z^{-1}\), \(z\) a fixed infinite cyclic generator, inside \(U\) in the first row and using \(H=\mathbb Z\) in the second.
The output group \((U*\mathbb F_2)\times U\) embeds in \(U\), so all tests in the first row can be made in one group.
Use the summed group trace and \(b_X(t)\) for singular mass on \((0,t]\).

### Individual tests

Fix \(p>1-10^{-9}\).
The following assertions are equivalent.

1. In the indicated scope every complex group-ring matrix has integral regular rank.
2. Whenever \(K(A,T)\) is injective, \(G_1\) is boundedly invertible, giving a gap for \(K(A,T)\) depending only on \(A\).
3. For each injective \(K(A,T_*)\) the positive spectrum has a gap above zero.
4. For each injective \(K(A,T_*)\) one has \(b_{K(A,T_*)}(t)=o(\sqrt t)\).
5. For each injective \(K(A,T)\),
   \[
                   \int_{(0,1]}|\log t|^p\,d\mu_K(t)<\infty .           \tag{1}
   \]

Thus one may take \(p=1\) to test individual determinant class.
One can also replace condition 4 by finiteness of the integral of \(t^{-1/2}\) on \((0,1]\) for each injective cyclic test.

If condition 1 fails, a single \(A\) works for the following two conclusions, with any prescribed \(0<\gamma<10^{-9}\).

* \(K(A,T_*)\) is injective with \(b_{K(A,T_*)}(t)\sim c\sqrt t\) for some \(c>0\).
* For a suitable injective \(T\), \(K(A,T)\) is injective with \(b_{K(A,T)}(e^{-v})\ge c'v^{-1+\gamma}\) for all sufficiently large \(v\), where \(c'>0\).
  The ratio of the two divergent truncated logarithmic integrals for \(K(A,T)\) and \(T\) tends to \(4\nu(A)-1\), where \(\nu\) is summed nullity.
  This multiplier can be placed in any prescribed nonempty open subinterval of \((0,1)\).

### Uniform tests

Write \(\mathsf C\) for continuity of ranks of every fixed complex word matrix on torsion-free marked groups of each finite marking length, with convergence by eventual agreement on each word equality.
At each bound on \(m\) and on the total absolute coefficient sum of \(A\), require constants uniform over the indicated input groups and their markings.
With \(p\) as above, the following are equivalent.

1. Complex strong Atiyah in the indicated scope and \(\mathsf C\).
2. A common positive gap at zero on all injective \(K(A,T)\), independently of \(T\) and \(l\).
3. Uniform convergence of \(b_{K(A,T_*)}(t)/\sqrt t\) to zero on the injective cyclic tests.
4. A common finite bound on the integral in (1) **divided by \(l\)** for all injective \(K(A,T)\).

In particular, at \(p=1\) condition 4 can be replaced by a common finite lower bound on \(\mathcal P(K(A,T))/l\).
All these uniform conditions imply complex strong Atiyah for every torsion-free group and equality of the complex division and regular closures, hence the deletion in A0003.
The equivalences concern the stated family of matrices and leave open the lower bounds for the whole integral group ring.

## Argument

### Placing the original nullity

Assume complex strong Atiyah fails in the indicated scope.
By [C1603 (2)](Yin_C_A1603_v1.md#statement) there are integral square matrices in the indicated class of first inputs whose positive nullities tend to zero.
For an arbitrary open subinterval of \((1/4,1/2)\), choose a nullity smaller than its length.
Taking a suitable number of direct summands gives nullity in that subinterval.
This choice only needs existence.

Apply [C560 (1)](Yin_C_A0560_v1.md#statement) at size multiplier two to make the augmentation the identity without changing nullity.
The resulting matrix is an integral Gram by the two summands in [C560 (4)](Yin_C_A0560_v1.md#the-reducing-summands), since the second is a square of an integral selfadjoint matrix.
The enlargement is by a finitely presented torsion-free direct factor.
For the first row embed the product in \(U\).
For both rows one may pad the matrix by an identity to reach a power of two.
This produces \(A\) with the required nullity.
Throughout, passing to an overgroup preserves the Gram laws and regular spectral bounds by the orthogonal sum on right cosets.
The output group in the first row is finitely presented by the free product presentation followed by adding finitely many cross commutations.
It is torsion-free by cyclic reduction in the free product and the coordinate test in the direct product.
Thus the same embedding argument applies to the output.

### The two alternatives

If condition 1 of the individual tests holds, \(\nu(A)\) is an integer.
By [C1759 (1)](Yin_C_A1759_v1.md#statement) injectivity of \(K\) implies \(\nu(A)=0\), so \(G_1\) gives the asserted gap.
This implies every other individual condition.

At failure choose \(A\) as above so that \(4\nu(A)-1\) lies in the prescribed subinterval.
The law of \(T_*\) is that of \(4\sin^2(u/2)\) for uniform \(u\) on \([-\pi,\pi]\).
It is injective with \(b_{T_*}(t)\sim\sqrt t/\pi\).
Thus [C1759 (3)](Yin_C_A1759_v1.md#transferring-a-singular-distribution) gives the positive limiting constant for the cyclic test.
The integral of \(t^{-1/2}\) at zero diverges, by integrating the mass through \(t\) against \(t^{-3/2}/2\).

Take \(T\) given by [C1396 (1)](Yin_C_A1396_v1.md#statement) with central order one, using a finitely generated support subgroup for an original failure if necessary.
In the first row the output for \(T\) is finitely presented and embeds in \(U\).
The resulting \(K\) is injective by C1759 and its lower bound (2) transfers the stated tail after a constant translation of \(v\).
Equation (4) there at order one gives the ratio assertion.
For (1) choose \(\gamma\) sufficiently close to \(10^{-9}\) that \(p>1-\gamma\).
Integrating the transferred lower bound against \(p v^{p-1}\) gives divergence.
This proves all individual equivalences.

### Uniformity at fixed first complexity

Assume the first uniform condition.
All \(A\)'s with injective \(K\) are injective.
For fixed sizes and coefficient sum bounds their singular counts through \(s>0\) tend uniformly to zero as \(s\downarrow0\).
Indeed pass in any contrary sequence to a common formal pattern with separate labels for its boundedly many occurrences.
Take the subgroup generated by these labels and a further subsequence converging on all word equalities by diagonal selection.
The limiting relations give a torsion-free marked group, since each implication from a power to its root passes to the limit.
The limiting \(A\) is injective by \(\mathsf C\).
The Gram laws converge weakly by expansion of moments and the common norm bound.
A fixed positive mass approaching zero would give an atom there in the limit by continuous upper approximations of closed intervals, a contradiction.

Consequently one cutoff gives full low mass below \(1/2\) for the four copies of all such \(A\), after scaling by a common bound on their norms at least one.
Apply [C1699 (2)](Yin_C_A1699_v1.md#statement) with one free column and margin \(1/2\).
The comparison with \(F_1\) in [C1759](Yin_C_A1759_v1.md#fixed-columns-and-their-supports) gives a common gap for \(G_1\).
It is a gap for every tested \(K\).
The total trace mass divided by \(l\) is \(4m\), so this gives both remaining uniform conditions and the logarithmic lower bound.

Conversely every proposed uniform test implies the individual rank assertion by the preceding argument.
For the logarithmic lower bound use finiteness of the positive logarithm of each bounded matrix.
If \(\mathsf C\) fails, [C1398](Yin_C_A1398_v1.md#statement) gives a sequence of injective integral Gram matrices of identity augmentation on \(U\), at bounded size and coefficient sum, with at least \(7/8\) of their normalized spectra through \(s_i\downarrow0\).
Pad by identities as needed and write \(A_i\) for the resulting matrices.
Then \(b_{A_i}(s_i)\ge7/8\) in summed trace.
Use the fixed cyclic weight.
The \(K_i=K(A_i,T_*)\) are injective, since \(G_1\) already has a gap for each \(i\).
The two added columns have combined range of trace at most two.
Intersect the low spectral space for \(B_i B_i^*\otimes I_1\) through \(s_i^2\) with the orthogonal complement of this range.
The dimension is at least \(4(7/8)-2=3/2\) and on it the form of \(K_i\) is bounded by \(s_i^2\) times squared norm.
Thus \(b_{K_i}(s_i^2)\ge3/2\).
This contradicts both uniform low-spectrum conditions.
It also contradicts the logarithmic lower bound, since the norms of these \(K_i\) are bounded by the fixed complexity and fixed cyclic weight and hence the positive logarithms are uniformly bounded in integral.
Finally [C1604](Yin_C_A1604_v1.md#all-coordinates-and-all-actions) gives the assertion for all torsion-free groups and [C131](Yin_C_A0131_v1.md#statement) gives equality of the closures and the finite-rank assertion.

## Current assessment

[Selected decision](#decision-reviewed-gap-equivalence)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T19:57 |
| status | open |
| reason | The equivalences and all restrictions of the tests await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Individual and uniform equivalences, cyclic test, identity augmentation and prescribed divergent tails. |
| argument | [Argument](#argument) | Placement of nonintegral nullity, two choices of the second weight, gap from continuity and obstruction by interlacing. |
| dependency | [C1759](Yin_C_A1759_v1.md#decision-initial) | Two-column transfer, gap, cyclic and logarithmic asymptotics. |
| dependency | [C1603](Yin_C_A1603_v1.md#decision-reviewed-single-moving-power) | Integral matrices of arbitrarily small positive nullity at failure. |
| dependency | [C560](Yin_C_A0560_v1.md#decision-reviewed-identity-augmentation) | Identity augmentation and integral Gram at unchanged nullity. |
| dependency | [C1396](Yin_C_A1396_v1.md#decision-reviewed-endpoint-circuits) | Heavy tail of an injective integral Gram matrix at failure of integer ranks. |
| dependency | [C1699](Yin_C_A1699_v1.md#decision-reviewed-free-columns) | Uniform gap from a common margin at one positive threshold. |
| dependency | [C1398](Yin_C_A1398_v1.md#decision-reviewed-quantile) | Almost full small mass in a bounded family of injective Gram matrices at discontinuity. |
| dependency | [C413](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | Fixed universal finitely presented torsion-free group. |
| dependency | [C1604](Yin_C_A1604_v1.md#decision-reviewed-two-coordinate-tests) | Extension from finite presentations in the presence of continuity. |
| dependency | [C131](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Closure equality and finite-rank criterion at integer ranks. |

### Decision reviewed-gap-equivalence

| Field | Value |
| --- | --- |
| date | 2026-12-24T20:01 |
| status | proved |
| reason | I accept the proof in R1720 at the now proved interface of C1759. R1719 verified its formulas and column construction, which are unchanged. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Individual and uniform equivalences, cyclic test, identity augmentation and prescribed divergent tails. |
| argument | [Argument](#argument) | Placement of nonintegral nullity, two choices of the second weight, gap from continuity and obstruction by interlacing. |
| dependency | [C1759](Yin_C_A1759_v1.md#decision-reviewed-two-columns) | Two-column transfer, gap, cyclic and logarithmic asymptotics. |
| dependency | [C1603](Yin_C_A1603_v1.md#decision-reviewed-single-moving-power) | Integral matrices of arbitrarily small positive nullity at failure. |
| dependency | [C560](Yin_C_A0560_v1.md#decision-reviewed-identity-augmentation) | Identity augmentation and integral Gram at unchanged nullity. |
| dependency | [C1396](Yin_C_A1396_v1.md#decision-reviewed-endpoint-circuits) | Heavy tail of an injective integral Gram matrix at failure of integer ranks. |
| dependency | [C1699](Yin_C_A1699_v1.md#decision-reviewed-free-columns) | Uniform gap from a common margin at one positive threshold. |
| dependency | [C1398](Yin_C_A1398_v1.md#decision-reviewed-quantile) | Almost full small mass in a bounded family of injective Gram matrices at discontinuity. |
| dependency | [C413](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | Fixed universal finitely presented torsion-free group. |
| dependency | [C1604](Yin_C_A1604_v1.md#decision-reviewed-two-coordinate-tests) | Extension from finite presentations in the presence of continuity. |
| dependency | [C131](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Closure equality and finite-rank criterion at integer ranks. |
| review | [R1720](../audits/reviews/Yin_R_A1720_v1.md#finding) | Independent check of both scopes and all equivalences given the separately reviewed two-column transfer. |
