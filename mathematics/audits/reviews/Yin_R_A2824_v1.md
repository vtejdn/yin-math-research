---
author: Yin
---

# Independent review of the one-sided rank tests in C2835

## Finding

At 2026-12-31T22:40 UTC I independently checked both parts of the statement and the entire argument of C2835 v1 for Yin.
I worked in a separate context without participating in the proof development or consulting prior findings, assessments or development discussions.
I find the conclusions valid on the supplied mathematical inputs.

**Ordered ranks.**
The unit tests embed the rationals, and orthogonal complements of kernels of rational matrices have rational bases, so the kernel expressions stay rational.
The label comparisons and separation give the same embedded group algebra at both quotient stages.
The convex subspace \(P_e=\{x:|x|\le ne\text{ for some }n\ge1\}\) consists of infinitesimals since \(me<1\) for every positive integer \(m\).
Thus the real standard part of a bounded rank is unchanged after factoring out \(P_e\).
In the standard part quotient the single kernel block has weight one, so the division rank is integral.
The only integer in \([j-1/4,j]\) is \(j\).
The fixed lower tolerance thus identifies \(j\), while the upper bound gives \(\bar\rho(Y)\le j\) in the first quotient.
Clearing scalar denominators preserves this comparison.

**Transfer and inversion.**
For a rational expression successful in both rings, addition and multiplication preserve simultaneous invertibility of the presentation pivots by block triangularity.
At an inverse the previous border is an invertible pivot in both rings by its Schur complement, with inverse corner equal to the inverse being represented.
For a value zero in \(D\), the rank of the final border in \(D\) equals the pivot size.
The upper comparison and elimination in \(V\) therefore force the residual rank to vanish.
This transfers equality of any two successful expressions, including the inputs already computed at each step of the calculation in C1586.
After translation the formal labels include the identity and generate the restricted subgroup, so a nonzero tuple map gives at least two degrees.
The smaller representatives and the final center then give units by induction, with the trivial subgroup handled over the rationals.
The first inequality of C1587 (7) descends to \(V\) and gives full boundary rank, hence both support complements vanish.
This constructs the section without a hierarchy hypothesis.
Elimination over its image gives integral ordered ranks on the group algebra, so the original error lies in \(P_e\), including when \(e=0\).

**Finite data.**
The increasing clopen bounds admit a common integer multiplier and then a finite subsystem by compactness.
All added tests have finite sign or equality descriptions, so the finite truth table search terminates.
Only finitely many tuple characters need realization, and a failed strict bound \(ne<1\) gives \(ne\ge1\), enough for distance to the integers.
A nontrivial tuple subgroup of a power has a nontrivial coordinate image generated at the same or smaller radius.
Consequently C2829 applies with \(\alpha\le Me\), preserving its exponent and simultaneous parameter and depth bounds.
At zero error monotone convergence applies to the two nonnegative integrals off zero.
The separate selection in C1588 uses \(C_0q<1/4\) at zero kernel error.
Its integer output is exact by integrality on the tested group and by C1436 on the model.
With trivial kernel all valid rank comparisons reduce to scalar minors.

**Model comparison.**
The support count and coefficient sum after specialization are bounded by the formal ones.
C1271 (3) at index one bounds the negative integral on the model power after adding \(p\log B\) to the determinant loss.
The trace polynomial vanishes at zero and takes values in \([0,1]\) on the spectral interval.
For integer \(B\ge1\) and threshold \(2^{-a}\), its deficit from rank is at most \(2H_0/a+p(1-4^{-a}/B^2)^k\), using \(\log 2>1/2\).
A computable integer majorant for \(H_0\) thus suffices for choosing \(a,k\).
Equality of the finitely many coordinate word answers transfers the trace, giving the required lower bound even without a group map.

I checked the cited internal inputs at the scopes below and took their underlying results as given.
External source completeness and the full lower-bound questions in A0006 v2 are outside this finding.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2835 statement](../../claims/Yin_C_A2835_v1.md#statement) | Both alternatives, constants, quantifiers and zero error conclusions. |
| [Finding](#finding) | [C2835 argument](../../claims/Yin_C_A2835_v1.md#argument) | Entire proof including the ordered comparison, section, effective extraction, rank rule and model. |
| [Finding](#finding) | [C1587 statement](../../claims/Yin_C_A1587_v1.md#statement) | Table parameters, ranks and kernel hypotheses. |
| [Finding](#finding) | [C1587 argument](../../claims/Yin_C_A1587_v1.md#argument) | Quotients, independence, circle inequality and compact extraction at the stages used. |
| [Finding](#finding) | [C1588 statement](../../claims/Yin_C_A1588_v1.md#statement) | Finite accuracy and integer selection. |
| [Finding](#finding) | [C1588 argument](../../claims/Yin_C_A1588_v1.md#argument) | Standard part division ring and finite selection without a family restriction. |
| [Finding](#finding) | [C814 presentations](../../claims/Yin_C_A0814_v1.md#realizing-full-matrices-by-units) | Block presentations and elimination. |
| [Finding](#finding) | [C1586 statement](../../claims/Yin_C_A1586_v1.md#statement) | Degree independence and strict tree bounds in (1). |
| [Finding](#finding) | [C1586 induction](../../claims/Yin_C_A1586_v1.md#obtaining-inverses) | Translation, restriction and use of equality transfer. |
| [Finding](#finding) | [C2830 statement](../../claims/Yin_C_A2830_v1.md#statement) | Finite tuple condition and scope of the comparison. |
| [Finding](#finding) | [C2830 realization](../../claims/Yin_C_A2830_v1.md#realizing-only-the-required-degrees) | Realization of finite conditions and accuracy selection only. |
| [Finding](#finding) | [C2829 statement](../../claims/Yin_C_A2829_v1.md#statement) | Formula (1), powers and scalar bound under the tuple condition. |
| [Finding](#finding) | [C1436 statement](../../claims/Yin_C_A1436_v1.md#statement) | Trivial kernel and complex coefficients on locally indicable groups. |
| [Finding](#finding) | [C1271 statement](../../claims/Yin_C_A1271_v1.md#statement) | Formula (3) for the integral tests on the model power. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace convention and distinction between this conditional estimate and Task completion. |
