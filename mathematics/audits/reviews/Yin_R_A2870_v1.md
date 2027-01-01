---
author: Yin
---

# Independent review of translated minors and the two real means

## Finding

On 2027-01-01T05:48 UTC an isolated agent for Yin reviewed the complete statement and argument of C2881 v1.
The reviewer had no part in developing the proof and received the fixed mathematics and the inputs identified below, without the development discussion or prior review findings.
The argument establishes (2)–(4) and the growing range at two with the stated quantifiers, taking the specified results of C1222 and C2880 as inputs.

### Simultaneous tests

The skew matrix \(B_0\) has orthogonal rows of squared length six, giving \(D_0^2=-15I_8\) and \(W^{-1}=W^{\mathsf T}\).
The two eigenvalues have sum \(1/2\), excluding finite order, and \(2(1+x^2)\) contracts \(2\mathbb Z_2\) into the elements of valuation one.
The four plane reversals together have determinant one, so conjugation to the inverse stays in \(SO(N)\).
The denominator reduction works because each signed quartet sums to two modulo four, making all four numerators even after reflection.
Subsequent column reductions preserve the cleared axes.
With \(N\ge9\) each eight-coordinate sign change can reverse exactly one axis of the prescribed rotation plane.
At the target factors the two signs at \(t=1\) thus give the identity and the desired rotation, respectively.

Fixed shifts give finitely many possible group labels even after expansion of the products and adjoints.
Every site entry uses one of finitely many polynomials, so this also holds for all translated minors of bounded order.
Fixing either variable on the unit circle leaves one \(X_i\) of the other variable in each matrix argument of \(F\), up to ordinary left and right factors and conjugation.
Any forbidden coefficient vanishes on the whole circle and hence identically, so both exponents are at least \(d_F\).
At \(H_i=U_i\) the substitution uses \(X_i(t^2)U_i\), so the coefficient at \(2d_F\) survives for some outer factors.
The finitely many nonvanishing conditions on these factors, including the base values, have dense open intersection by analyticity and connectedness.

After fixing dyadic outer factors one can choose the odd moduli using the valuations of the nonzero base values and the rational polynomial denominators.
The comparison is uniform in \(n\) since all specialized matrices and their inverses in (5) are integral at odd primes.
Some positive power of the irrational rotation in C2870 v2 reduces to the identity modulo the product of these moduli and still generates a dense subgroup of its circle.
Sign conjugation preserves the kernel, so the averaging and exponential product argument there still supplies every coordinate rotation in the closure.
This permits the final choice of the \(H_i\) in the required open sets.
At two the leading terms coincide because \(2d_F\) is even, and the valuation gap to every higher term tends to infinity.
The positive powers returning near one at the complex place are unbounded, as required for simultaneous specialization.

### Growing orders and real separation

The product of the cleared row sums bounds the sum of absolute values in the determinant expansion, including convolution of Laurent coefficients.
The quadratic norm thus bounds the valuation of each nonzero cleared coefficient by \(2j\log_2 D_1<n\) in the stated range.
This gives a unique dominant power at both signs, irrespective of parity.
Zero polynomials remain zero.
Order one in (3) fixes the common least clearing exponent of the words, and each slot contributes at most \(4n\) plus a fixed cost.

For the indicator in C1222 the integrated negative part divided by \(k\) is \((1+o(1))L_0D'/k\), at least a positive multiple of \(L_0^\eta\).
The positive part per coordinate is at most \(\log 3\), and bounded sizes would leave only finitely many pencils for the fixed generating list.
Bounded invertibility permits \(p=1,s=0\) in C2880.
Since each input column has Hilbert norm one, \(B(Q)+L(Q)\) averages \(\log(\|T_d Qe_i\|_1/\|Qe_i\|_1)\).
The column sum bound also holds on the extension and direct copies, so this average is at most \(\log K_1(T)\).
Choosing \(B(Q_0)\) within one of its supremum therefore gives \(L(Q_0)\le\mathcal P(T)/k+1\) on the same word.
At the monomial target the output norms are at least one.
Fixed finite support makes both comparisons continuous for each target independently of the subsequent tests.
Any common estimate for either mean incurs at least half the separation on one word.
This rules out a bounded error controlled by the three-term restriction on \(T\), leaving the A0006 v2 questions with varying size and total coefficient sum undecided.

### Sources and limits

I checked [Ope26j, p. 97, Theorem B.1, (B.1)](../../literature/pdf/Ope26j.pdf#page=97) directly.
Taking each list in its rational column span, the matched minors determine its rank and all indexed bases, including the empty basis at rank zero.
The maxima agree pointwise for the same scores, placements and random vector.
Only the right-hand expression is used.
This supplies no finite tensor length equality.
I did not audit the source proof, the proofs of the two supplied input results or the full Task chain.

One attribution question concerns exact synthesis of orthogonal matrices over \(\mathbb Z[1/2]\).
Negating the last three rows and columns of the reflection and swapping rows two and three gives the normalized Walsh matrix of order four.
Bibliographic attribution for the generation step remains to be checked against the synthesis literature outside the supplied inputs.
The local denominator argument establishes the step independently.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2881 v1 statement](../../claims/Yin_C_A2881_v1.md#statement) | Full translated tests, order range, real means and scored bases. |
| [Finding](#finding) | [C2881 v1 argument](../../claims/Yin_C_A2881_v1.md#argument) | Whole construction, estimates and applications with the specified inputs. |
| [Finding](#finding) | [C2870 v2 statement](../../claims/Yin_C_A2870_v2.md#statement) | Word generators, dimensions, extension and direct copies. |
| [Finding](#finding) | [C2870 v2 rotation argument](../../claims/Yin_C_A2870_v2.md#realizing-plane-rotations-with-the-fixed-four-coordinate-operation) | Ordinary density and its application in the odd congruence kernel. |
| [Finding](#finding) | [C1222 v1 statement](../../claims/Yin_C_A1222_v1.md#statement) | Sparse invertible pencils and trace units in (1)–(3). |
| [Finding](#finding) | [C2880 v1 statement](../../claims/Yin_C_A2880_v1.md#statement) | Application of (1) at \(p=1,s=0\). |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Comparison of scopes only. |
