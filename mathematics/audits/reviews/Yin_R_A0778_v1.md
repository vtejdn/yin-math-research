---
author: Yin
---

# Logarithms of the full Schur matrix and its pivot in a graded algebra

## Finding

At 2026-12-16T19:16 UTC an isolated agent for Yin independently checked the entire [statement](../../claims/Yin_C_A0824_v1.md#statement) and [argument](../../claims/Yin_C_A0824_v1.md#argument) of C824 v1 at [the initial decision](../../claims/Yin_C_A0824_v1.md#decision-initial), Git blob `7671847a16a2a532a427bc45a7aeb8df149ce328`.
The reviewer took no part in development and received the fixed target without development discussions or prior verdicts.
The first findings were formed and reported from the proof and the cited mathematical passages before consulting the assessment and dependency decisions.
No previous proof review was used to establish the conclusion.

The proof establishes both lines of (1) and both effective bounds under the stated hypotheses.
In particular it allows an unbounded nonunitary generator, with its powers accounted for in the prescribed bounds on leaves and leading terms.
This finding concerns the scalar expression estimate alone.

For (2), on the low spectral projection \(p\) of \(Y\) the map \((1-q)Yp\) is bounded, where \(q\) is the low projection of \(X\).
Its initial support has trace at most the trace of \(1-q\) by polar decomposition, even for different input and output sizes.
Removing that support from \(p\) gives the asserted product restriction inside the domain of the unclosed product.
The high spectral projection of the closure has zero intersection with this restriction, so its trace is at most the lost dimension.
The intersection argument for the sum gives the same comparison at \(2t\).
Integration contributes a factor two for \(t^2\) and at most \(n\log 2\) below two for the sum.

Distinct degrees separate under successive powers of one irrational rotation.
For two nonzero skew polynomials of maximum degree \(m\), right multiplication by each maps the left \(E\)-space of polynomials of degree at most \(m\) injectively into the space of degree at most \(2m\).
The two images intersect nontrivially since \(2(m+1)>2m+1\).
Thus the fraction realization and the formal expansion use the same equalities, and rational scaling is invertible since the prime field is central.
In (4) the factor \(\alpha(y_0)\) is on the right because \(u y_0=\alpha(y_0)u\).
After the finitely many cancellations the constant is \(d=(\operatorname{in}a)u^{-v(a)}\), with \(d^{-1}=u^{v(a)}(\operatorname{in}a)^{-1}\) in \(R\).
This verifies the induction even when an intermediate sum vanishes, since only actual inverse inputs and the nonzero root require normalization.

Writing \(Q=\sum_jY_jY_j^*\), each positive summand after conjugation by \(C\) is bounded above by \(CQC=I-C^2\).
Hence all the coefficients of \(CY\) are bounded, and the logarithmic estimate on \((I+Q)^{1/2}\) makes the invariant multiplier cancellable with finite logarithm.
For the regularized trace the resolvent derivative and cyclicity give the displayed mixed derivative, with middle factor \(\epsilon(AA^*+\epsilon I)^{-1}\).
The radial Laplacian gives convexity in log radius, and in the polynomial case smoothness at zero gives the minimum there.
Spectral integration permits decreasing the regularization at each radius.
At an invertible constant over the logarithmic ring the lower estimate is finite, and upper semicontinuity of \(\ell(CY(z))\) gives the matching upper limit.
Applying this first to polynomial pivots proves integrability for \(S\) without assuming integrability of the rational expression in advance.
For an invertible constant Schur complement, subtraction of the two finite limits and restoration of \(u^{v(a)}\) include \(v(a)\ell(u)\) with its sign.

In the product recursion the off-diagonal inverse block is \(-P_1^{-1}C_1B_2P_2^{-1}\), giving the cross term in the correct order.
Each inversion moves exactly one preceding full matrix into the pivot.
The shears and their inverses have finite logarithms and conjugation by a diagonal sign exchanges them, so their logarithms vanish.
Thus the original pivot counts exactly the inverse inputs with multiplicity, including the empty list, and the full matrix adds precisely the root.
After subtracting the corresponding affine sum, the weight of the value at \(r\) in the chord bound is \(\log s/\log r\).
It vanishes for fixed \(s\) as \(r\downarrow0\), and the subsequent limit at \(s\downarrow0\) gives each lower bound separately.
The entry and Schur formulas then require only (2), (3) and integer arithmetic with \(\log 2\le1\).
One can take the maximum with zero at each inverse bound.

The cited source support is sufficient.
I checked Definition 2.1, Lemmas 2.3–2.4 and Propositions 2.5–2.6 and their relevant arguments in the [50-page author edition of Haagerup and Schultz](../literature/HS07/readme.md#yin-author-edition), pp. 3–7.
I accept the affiliated ring, reciprocal spectral law and product formula with the corrections already recorded in [HS07-U001](../literature/HS07/Yin_U001.md#affiliated-logarithms).
The denominator estimate on p. 6 uses \(-2\log\Delta(B)\), and Lemma 2.4 supplies the fractions on p. 7 for all \(S,T\in M^\Delta\).
The [finite tracial version of bounded multiplicativity](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) suffices for the fraction argument.
I checked that adaptation in the source unit without reopening the 1952 original.
Multiplying the normalized matrix logarithm by the matrix size gives the summed trace used throughout, and a kernel still forces logarithm \(-\infty\).
The three project dependencies below were checked at the indicated interfaces only.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0824_v1.md#statement) | All hypotheses, list multiplicities, logarithmic units, both inequalities and both computable bounds with the specified inputs. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0824_v1.md#argument) | Entire proof including domain estimates, Schur recursions, cancellation, bounded regularization, rational limits and quantitative recovery. |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Affiliated logarithmic ring, inverse criterion and determinant products for finite tracial matrix algebras. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Common left multiples, skew division after cancellation and the constant pivot recursion over a subring. |
| [Finding](#finding) | [C816](../../claims/Yin_C_A0816_v1.md#decision-reviewed-finite-logarithmic-tests) | Schur calculations for normalized leading terms and the original expression, with the separate pivot inequality checked here. |
| [Finding](#finding) | [C468](../../claims/Yin_C_A0468_v1.md#decision-reviewed-lamp-comparison) | Mixed derivative of the regularized trace logarithm for bounded holomorphic matrices. |
