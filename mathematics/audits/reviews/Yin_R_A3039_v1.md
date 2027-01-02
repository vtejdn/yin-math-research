---
author: Yin
---
# Rank and logarithmic estimates for a polynomial in the six lamps

## Finding

At 2027-01-02T07:23 UTC, an isolated agent who had no part in developing the proof independently checked the full statement and argument of C3045 v1 for Yin.
The agent read the A0006 v2 contract and the fixed claim, then checked the cited mathematical inputs at their points of use.
The agent received and consulted no prior findings, assessments, development discussion or author defenses concerning C3045.

**Mathematical conclusion.**
The stated bounds, exact cases and two limitations follow under the stated hypotheses.
I found no missing implication.
The review takes the cited results as inputs and checks their applicability, without recertifying their proofs.
The smooth coefficient has infinite support, so the divergence example does not settle the integral group-ring questions of A0006 v2.

### The two rank comparisons

The pullback in C3033 applies because every nontrivial finitely generated subgroup of \(N\) is free abelian of positive rank.
This supplies the length hypothesis on both groups in C3043.
For \(K=[A\ B]\), we have \(K(I-K^\dagger K)=0\), hence \(KH^*=0\).
In the stack with \(E\), eliminating \(B\) gives rank \(s+f\), whereas removing \(EK^\dagger K\) gives \(l+r(H)\).
Thus \(b=s+f-l\), and C3043 supplies the isometries even though integrality of a projection trace alone would not ensure their existence.
For the stack with \(J_\Lambda E\), the same orthogonality and elimination of the identity corner give
\[
 s+r(A+B\Lambda C)=l+r(J_\Lambda H)=l+r(J_\Lambda U).
\]
The last equality uses the two factorizations through the common range projection.
Both shears exist for arbitrary affiliated \(\Lambda\).
Factoring through \([A\ B]\) and separately through \(\binom A C\) gives both upper bounds.

Fix the output of C3043 for \(H\) before choosing any test.
The Gram formula puts \(P^0\) in the fraction field, and a nonzero coefficient of a maximal minor gives generic rank \(a_*\) on almost every fiber.
Nonzero denominators and coefficients survive almost everywhere by the scalar test of C2709 at degree zero.
For each fixed measurable \(\Lambda\), positivity of every row degree keeps the top determinant coefficient of \(\Phi(t)-\Lambda\) equal to the determinant of the leading rows.
On the \(b\)-dimensional range the two restricted kernels consequently have zero intersection.
Integration and C3043 (1) give \(b-a_*\le r(J_\Lambda U^0)\le r(J_\Lambda U)\).
This argument needs no common exceptional set for all \(\Lambda\), and no logarithmic estimate for these tests.
Using two indeterminates instead gives \(2a_*\ge b\), since scalar extension preserves both ranks.
Hence the integer \(l-s+a_*\) dominates \(M/2\) and every \(M-r(A+B\Lambda C)\).
Taking the supremum and rounding gives \(M-\lfloor e\rfloor\) without assuming attainment of the infimum.

### The estimate on positive singular values

For the finitely many outputs and rational coefficients, C3044's elimination by possible maximal minors includes all rank drops and the zero branch.
Clearing a common nonzero denominator \(q\) and collecting coincident words at each power leaves bounded term counts and degrees.
The resulting finite lists and all length thresholds therefore depend only on the fixed data.
For \(a_*>0\), let \(p\) be a nonzero cleared minor of order \(a_*\) and \(c\) its largest coefficient modulus.
C2709 (1) bounds the integral of \(\log^-(|p(D)|/c)\) by the integral of \(C e^{-\gamma v}\) on \(v\ge0\).
One nonzero collected coefficient controls \(\log^- c\), and restoring the denominator costs at most \(a_*\log^+\|q\|_\infty\).
Higher minors vanish identically.
The product of all positive singular values dominates \(|p(D)/q^{a_*}|\), so the sum of the negative parts of their logarithms is bounded by \(\log^-|p(D)/q^{a_*}|\) plus the sum of the positive parts.
The latter are controlled by C1311 (4) and C3033 (2), since \(D\) and the isometries are uniformly bounded.
Equality of the output Grams gives \(r(W_0)=a_*\) and the asserted cost for \(L_-(W_0)\).
For \(a_*=0\) the specialized matrix vanishes.

The test \(J\) and its augmentation by \(e^{-v}I_{2s}\) have finite positive logarithmic parts, and the same output and loss in C3043 work for every \(v>0\).
The first test gives \(r(W)\ge a_*\).
The augmented Gram adds \(e^{-2v}I_b\), so the specialized kernel contributes exactly \(-(b-a_*)v\) to the half trace logarithm.
On the other side the half trace logarithm is at most
\[
 L_+(W)-bv+\int_0^v\Delta_{e^{-x}}(W)\,dx+\tfrac b2\log 2 .
\]
This follows by integrating the truncated logarithm on all \(b\) inputs, including zero.
The deficit is nonincreasing, so the supremum over upper endpoints integrates its positive part.
The argument also gives zero cost for the empty range \(b=0\).

### Transfer and sharpness

The three thresholds in (7) multiply to \(e^{-v/3}\).
Taking the positive part after rearrangement and changing variables to \(v/3\) costs a factor of three for each term.
In \(W=(JH)(H^\dagger U)\) the outside factor needs only its positive logarithmic part.
Since \(K(JH)^*=0\), the stack adds the two positive singular counts, giving the stated bound at \(l+a_*\).
Multiplication of the diagonal matrix by the two displayed shears gives upper left entry \(T-B\Phi(D)C=A\), and the subsequent elimination yields the stack just estimated.
Thus (7) applies in the required direction, from the stack to the diagonal matrix.
The identity contributes \(s\) for \(v>0\), leaving the bound at \(\max(0,l-s+a_*)\) and hence at \(j\).
At \(j=r(T)\), integration counts each strictly positive singular value below one for exactly its negative logarithm, with zero omitted.

The integer difference \(|l-f|\) is at most \(s\), so the last two possible differences \(s-1,s\) both give \(\lceil M/2\rceil=\min(l,f)\).
This includes \(s=1\).
The strict specialization threshold gives \(\lfloor e\rfloor\le\max(l,f)-s\), also forcing equality.
In C3042 each exchange block has determinant zero after conjugation and rank one by injectivity of \(D\).
The odd extra coordinate adds one, giving \(\lceil s/2\rceil\) while both border ranks equal \(s\).
For the other example C3035 supplies an injective \(Y\) with nonintegrable lower tail at its own fixed size.
The two actions preserve the required normal subgroup and quotient length conditions, with zero lengths for the exchange letters and bounded lengths admissible for \(Y\) once \(2^{j_0}\) is large enough.

**Source coverage.**
The fixed inputs below cover the non-elementary steps and the comparisons.
C1376 and C1627 provide related formulas under their respective hypotheses and supply no premise of the proof.
I found no outstanding source identification in the new argument.
This review covers neither the underlying external proofs nor completion of the Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C3045 statement](../../claims/Yin_C_A3045_v1.md#statement) | All hypotheses, uniform data, specialization quantifiers, both bounds and their limitations. |
| [Finding](#finding) | [C3045 argument](../../claims/Yin_C_A3045_v1.md#argument) | Entire proof including (3)–(7), equality cases, examples and comparisons. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace, omission of zero and distinction from the integral group-ring questions. |
| [Finding](#finding) | [C3033](../../claims/Yin_C_A3033_v1.md#a-condition-on-finite-sets) | Pullback of (1), integrality and costs in (2). |
| [Finding](#finding) | [C3043](../../claims/Yin_C_A3043_v1.md#statement) | Full column outputs, simultaneous affiliated rank tests and uniform logarithmic comparison under the length cut. |
| [Finding](#finding) | [C3044 conventions](../../claims/Yin_C_A3044_v1.md#integrated-estimates) | Smooth coefficient, six lamps, traces and parameter costs. |
| [Finding](#finding) | [C3044 argument](../../claims/Yin_C_A3044_v1.md#argument) | Projection over the field, finite fraction formulas, collection of coefficients and truncation. |
| [Finding](#finding) | [C2709](../../claims/Yin_C_A2709_v1.md#scalar-tests) | Uniform small-value estimate (1) for the nonzero cleared minor and degree-zero tests. |
| [Finding](#finding) | [C1311](../../claims/Yin_C_A1311_v1.md#elementary-comparisons-and-minimality) | Rectangular affiliated product tails and positive logarithmic costs in (4). |
| [Finding](#finding) | [C3042](../../claims/Yin_C_A3042_v1.md#equality) | Exchange blocks, odd size and length-zero letters. |
| [Finding](#finding) | [C3035 system](../../claims/Yin_C_A3035_v1.md#statement) | Injectivity, divergent negative logarithm, both actions and allowed lengths. |
| [Finding](#finding) | [C3035 group operations](../../claims/Yin_C_A3035_v1.md#smooth-input-and-remaining-group-operations) | Dyadic kernel, acting group and bounded ordinary labels. |
| [Finding](#finding) | [C1376](../../claims/Yin_C_A1376_v1.md#a-single-column-and-row-for-each-function) | Comparison with (1) for independent lamps and the one-column case. |
| [Finding](#finding) | [C1627](../../claims/Yin_C_A1627_v1.md#statement) | Comparison with the exposed border hypothesis and logarithmic estimates. |
