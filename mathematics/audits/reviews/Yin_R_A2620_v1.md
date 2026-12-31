---
author: Yin
---
# Independent review of spectral comparisons and the right orbit in C2638 v1

## Finding

At 2026-12-31T00:28 UTC I found the full statement and argument of C2638 v1 valid for all sufficiently large odd primes with the indicated limit.
I reviewed the fixed mathematics as an isolated agent outside proof development, starting with the contract and the claim and then checking the direct inputs below.
I received no earlier review findings, development discussion or author defense.

### The permutation and polynomial actions

For length \(l\) the six marks at \(N=p\) satisfy the test of C2179 once \(p>2l+2\).
In each extra extension in C2636 the lamp indices after substituting the automorphisms, taking inverses and moving rotations lie in \([-2l-1,2l+1]\).
For \(p>4l+4\) this leaves an unused residue, so equality modulo the constant vector forces actual equality there, and the rotation exponent of modulus at most \(l\) cannot wrap.
Neither shift construction increases the word length tested in a single coordinate.
Thus one may take \(c_0=1/8\) eventually.
Comparing two radius-\(r\) representatives costs at most \(2r\) letters.
Outside the balls both countably infinite groups consist of inverse pairs since the primes are odd and the limit is ordered.
The extension by pairs preserves the identity tests at both ends of a reduced word, which suffices for both actions of \(\Lambda\) and leaves the \(w\)-exponent unchanged.

The scalar input is injective, and the independent factor \(1-w\) has zero kernel.
C2601 therefore applies at size two without further padding to \((1-w)(P_p\oplus I)\).
The fixed words give eventual equality of the collected coefficient sums.
Squaring the coefficient bound \(6K(N+K)\) for \(Z_p\) gives the common bound for every absolute row and column sum of \(M_p\).
The permutation preserves these bounds, integrality, positivity and injectivity.
For a bounded real Borel function, selfadjointness followed by right translation on the original group gives the conjugate column identity, which survives transport by inversion preservation.

For \(2m_p\) factors the product uses at most \(2l_0m_p\) original letters.
After whole syllables cancel at the junction with an input, the only possible final merge costs at most another \(m_p\) on \(D_p\), regardless of the number of cancelled syllables.
On \(H_p\) there is no such merge even for arbitrarily long inputs.
Every surviving coefficient syllable has suffix of free degree one, so every nonidentity product ends in the free factor.
Right equivariance extends the resulting equality to each \(H_\infty a\) in (1).

### Uniformity in the function and input

The scalar compression in C2628 v2 uses all matrix types and the trace divided by \(K\).
Equality of continuous spectral integrals determines the measures on each unit vector, hence also the bounded Borel integrals.
Right translation and transport give these laws on each entire indicated coset and separately at every site.
The polynomial equality gives matching moments through \(2m_p\).

Removing \(U\) gives the independent product law in the claim.
The circle bound and C2636 (1) give the exponent \(\alpha/4\) at zero for \(D\), including the identity padding.
Writing \(q=\alpha/8\), the split at \(\sqrt u\) gives \(s\le C u^q\).
The positive shift relation of C2628 v2 covers all \(b>0\) and yields \(s^{1+q}\le C(b/(3K))^q\).
Thus the mass through \(b\) is at most \(2s=O(b^{q/(1+q)})\).
For \(x\ge\sqrt y\), C2629 (4) gives \(|zm|\le4\) at \(z=-x+iy\), so the interval mass is at most \(8\sqrt y\).
The estimate through \(2\sqrt y\) covers all smaller centers and gives (5).

The binomial variance bound gives uniform ramp error \(O(m^{-1/4})\).
The two ramps bracket both cuts even at an atom.
Subtracting the open lower cut from the closed upper cut therefore controls the full closed interval for \(\mu_p\) by \(O(m^{-\eta/4})\).
This bounds the squared approximation error in either law, giving \(\beta=\eta/8\) in norm because the same polynomial acts identically on the inputs.
Finite level steps for the two increasing variations have total weight at most one and converge uniformly, allowing arbitrary values at jumps consistent with the variation bound.
Right translation within \(H_\infty\) costs two applications of (2).
The single-site bounds suffice for each fixed finite support by summation, and subtracting the constant gives a common difference bound of two for the density argument.

### The orbit test and scope

For every even \(n\ge4\) unitary transport takes both blocks of C2629 (9) at the identity to the prescribed blocks with the same rounding and scale.
Each orbit has exactly one representative of exponent zero because \(g\) has exponent one.
The permutation matches these representatives and every signed coefficient at every frequency, simultaneously for all the columns.
This preserves the weighted sum and the stated permutation-invariant tests without a degree restriction.
C2636 (1) gives a divergent logarithmic tail for each finite stage and an integrable one at the limit.
The equivalence of C2629 applies to the original convolutions in both cases.
Full right equivariance after transport would force equality with \(M_\infty\) by the degree-one identity columns, contradicting (4).
Thus the example leaves the torsion-free convolution questions of A0006 v2 open.

The fixed inputs below supply the substantive results used in this argument.
I found no missing direct source for these steps.
The binomial estimate and variation decomposition follow from the calculations given.
This review covers the applications of the input claims, without a new audit of their earlier dependencies or a completion review of A0006.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2638 v1 statement](../../claims/Yin_C_A2638_v1.md#statement) | All quantifiers, operator properties, comparisons, orbit tests and limitations. |
| [Finding](#finding) | [C2638 v1 argument](../../claims/Yin_C_A2638_v1.md#argument) | Whole proof including the linear scale, subgroup action, interval estimates, variation, commutators and failure of convolution. |
| [Finding](#finding) | [C2636 v1 statement](../../claims/Yin_C_A2636_v1.md#statement) | Fixed positive scalar, injectivity, torsion, order and both tails in (1). |
| [Finding](#finding) | [C2636 v1 argument](../../claims/Yin_C_A2636_v1.md#argument) | Extension automorphisms, product markings and the two successive shifts used to obtain a linear comparison radius. |
| [Finding](#finding) | [C2179 v1 statement](../../claims/Yin_C_A2179_v1.md#statement) | Six-letter word tests with distance equal to the prime. |
| [Finding](#finding) | [C2179 v1 argument](../../claims/Yin_C_A2179_v1.md#argument) | Lamp positions, rotation and disjoint sites in the two wreath products. |
| [Finding](#finding) | [C2601 v1 statement](../../claims/Yin_C_A2601_v1.md#statement) | Input size, mixing, free letters, integrality and coefficient bound. |
| [Finding](#finding) | [C2601 v1 argument](../../claims/Yin_C_A2601_v1.md#equal-diagonal-measures-and-the-forest) | Injectivity in (1) and the equal diagonal setup. |
| [Finding](#finding) | [C2628 v2 argument](../../claims/Yin_C_A2628_v2.md#argument) | Positive shift parametrization, all-type compression on the subgroup, (7) and the transform bound (8). |
| [Finding](#finding) | [C2629 v1 statement](../../claims/Yin_C_A2629_v1.md#statement) | Padding, common scale, right orbit and individual boundedness equivalence. |
| [Finding](#finding) | [C2629 v1 argument](../../claims/Yin_C_A2629_v1.md#argument) | Product law, (4), rounded columns (9), frequency convention and application of (2) to the original convolutions. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace convention and distinction between transported operators and actual group-ring matrices. |
