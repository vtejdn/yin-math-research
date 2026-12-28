---
author: Yin
---

# Orthogonal rows, a commutator and a geometric sum

## Finding

At 2026-12-28T14:42 UTC I independently checked the entire statement and argument in the [initial decision of C2206 v1](../../claims/Yin_C_A2206_v1.md#decision-initial) for Yin.
I was an isolated reviewing agent with no role in developing the proof.
I read the fixed proposal and the necessary mathematical inputs without proposer discussion, author defenses or prior review findings.
The argument establishes all three tests with the stated scopes, constants and nullities.

### Spectral calculation and row counts

The two lists of even deficits have the same total, so the cancelling pairs preserve every entry of the doubled matrix.
Each label occurs eight times, giving two isometries with overlap \(2A/8\).
The row and column estimates give \(\|B\|\le3/4\), so the second isometry in the orthogonal coordinates is defined on the whole input space.
The polar identification preserves the trace on the two positive supports.
There \(T_c\) has determinant \(c(1-c)s^2\) and \(X^2=s^2 I\).
The two defect spaces each have trace \(k-r\), with values \(0,1\) for \(T_c\) and both zero for \(X\).
The other \(N-2k\) dimensions contribute \(1-c\) and \(-1\), respectively.
This gives (4), including \(r=0\) and divergent negative integrals.

After Walsh mixing, each output row meets one selected position from the first block and seven from the second.
Each remaining column meets eight positions in each of the \(m\) output blocks.
Adjunction and the column heights therefore give the claimed counts and \(LL^*=8mI\), including singular value four for \(m=2\).
Height zero retains \(m\) blocks of rank \(N-k+r\).
Scaling \(T_{1/2}\) in each block adds \((N-k+r)\log(2/m)\), giving (3) and nullity \(m(k-r)\).
Conversely the diagonal of \(I-L^*L/(8m)\) is \(1/m\), and clearing \(8m\) after expectation yields an integral matrix with bounded coefficient sum by the same counts.

### Conjugation and the geometric sum

The two conjugations of the block projection give the asserted involution, with diagonal zero and row bound \(8(2+3)=40\) after clearing denominators.
The Heisenberg normal forms verify finite presentation and torsion freeness.
In the commutator the unitary \(h\) drops out of absolute values, leaving two copies of \(|X||1-d|\).
The central phase is Haar and independent of \(|X|\) by the product trace.
For \(1/2\le b<1\), the logarithm of \(|1-bd|\) lies between \(\log|1-d|-\tfrac12\log 2\) and \(\log 2\) almost everywhere.
This justifies the zero circle mean and leaves the negative divergence of \(\log|X|\) on its support unchanged.
The two copies give \(4\mathcal P(B)\) and nullity \(4(k-r)\).

The norm-convergent geometric series multiplies the lower off-diagonal block by \(f(d)\).
After removal of the phase, the Walsh sum and difference yield the two complementary parameters in (4).
Only \(d=1\), a null set, gives an endpoint.
Adding the two traces gives the coefficient \(2r+N-2k\) on \(\log(c(1-c))\), whose circle mean is \(\log(a/4)\) by the same estimate.
The two kernels contribute \(2(k-r)\).
Both summands are positive contractions, so integration of their negative logarithms on positive spectrum also applies at infinite loss.

### Lower bounds and sources

The [occurrence construction](../../claims/Yin_C_A1603_v1.md#fixing-every-other-entry) uses at most two equality rows per occurrence and one use in a sum or final row.
The new triangular system has unit pivots and bounded length in terms of the initial size and coefficient sum.
Its elimination and inverse have computable norm bounds even with unused inputs or empty rows.
The contraction comparison in both directions controls the logarithms on equal positive mass, and adjoining an identity preserves both the integral and injectivity.

With the trivial finite subgroup, [C1396](../../claims/Yin_C_A1396_v1.md#statement) gives a divergent injective Gram matrix in the same class in each of the two rank-failure cases.
Once ranks are integral, adjoining one column or row increases rank by at most one, and equality of nested range projections in trace implies equality of the projections.
The selected square compression therefore has the same positive mass and no larger singular values.
Rank zero contributes zero, and taking the worst bound over the finitely many possible sizes avoids any need to compute ranks.

Unitary multiplication identifies the two commutators up to the factor eight, with integral coefficient sum at most \(80n\) after scaling.
For the geometric test, an equality of consecutive joins forces stability under forward translation, while \(n\) strict increases exhaust the dimension.
The first \(n\) translates of \(16P\) thus sum to an integral matrix of coefficient sum at most \(48n^2\) with the same support as \(S\).
The stated positive comparison gives an effective bound for fixed rational \(a\).
In the other direction the exact formulas preserve injectivity on sparse injective inputs, and the direct product preserves both group classes.

I found no missing substantive source at the checked interfaces.
[C1079](../../claims/Yin_C_A1079_v1.md#statement), the conditional case of [C2204](../../claims/Yin_C_A2204_v1.md#simultaneous-failures) and the [geometric sum in C2205](../../claims/Yin_C_A2205_v1.md#taking-the-support-adds-another-jump) supply the stated comparisons only.
This review accepts the declared inputs at their cited scopes and does not re-audit their proofs, external sources or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2206_v1.md#statement) | Both lower-bound questions, injectivity, the group classes, all parameters and the three exact identities and nullities. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2206_v1.md#argument) | Whole proof including both directions, rank and support comparisons, spectral integrals and effective bounds. |
| [Finding](#finding) | [C1603](../../claims/Yin_C_A1603_v1.md#decision-reviewed-single-moving-power) | Occurrence and partial sum construction only. |
| [Finding](#finding) | [C1396](../../claims/Yin_C_A1396_v1.md#decision-reviewed-endpoint-circuits) | Trivial subgroup and the two output presentation scopes for the divergent injective witness. |
| [Finding](#finding) | [C1079](../../claims/Yin_C_A1079_v1.md#decision-reviewed-logarithm-after-averaging) | Comparison with divergence after expectation on a group with torsion. |
| [Finding](#finding) | [C2204](../../claims/Yin_C_A2204_v1.md#decision-reviewed-averaged-scalar) | Conditional comparison on an amenable torsion-free group. |
| [Finding](#finding) | [C2205](../../claims/Yin_C_A2205_v1.md#decision-reviewed-solvable-descent) | Comparison with the geometric sum in the support argument. |
