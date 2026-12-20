---
author: Yin
---

# Independent review of the two uniform integral tests for complex parameters

## Finding

At 2026-12-20T18:06 UTC I reviewed the full statement and argument of [C1001 v1, registered at 2026-12-20T18:02 UTC](../../claims/Yin_C_A1001_v1.md#decision-initial) for Yin.
I was the separate agent conducting the initial review and had no role in developing the proof.
I received the fixed claim, the applicable rules, its mathematical inputs and the specified Task contracts for scope.
I examined the argument and its dependencies without proposer discussion, defenses or prior findings on C1001.
I found (1)–(4) and the accompanying construction and limitations valid.
I use faithful normal tracial states on the coefficient algebras and sum the matrix diagonals throughout, as in [A0009](../../tasks/Yin_T_A0009_v1.md#contract).

### Linearization and the independent variable

For a current \(u\times v\) matrix the pencil has \(u+(d-1)v\) rows and \(dv\) columns, each count at most \(dn_j\).
Writing it as \(A-zB\) places \(-W_d\) in the final block of \(B\), separate from \(W_{d-1}\) in \(A\), even at \(d=1\).
The auxiliary equations force every column after the first to be its successive scalar multiples, and the last equation is precisely the original kernel condition.
For \(Z\) the successive maps are \(I_v\otimes Z^i\), and the last equation uses \(\sum_i W_i\otimes Z^i\) because the two tensor factors commute.
The coordinate projection and its inverse act on the affiliated solution modules of [C837](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns).
The polar part of this isomorphism identifies the kernel projections on every central cut, preserving the pairing with a bounded complex central weight.
This avoids any assumption that a Hilbert space vector belongs to the successive domains of unbounded products.

In [C1000, (1)–(3)](../../claims/Yin_C_A1000_v1.md#all-independent-pairs) the upper estimate with first arrow \(I_q\) allows arbitrary central contractions, including nonzero trace.
The second arrow here is \(Z\), and the scalar case takes \(q=1\) and second arrow \(z\).
The first size parameter in that estimate is the sum of the two pencil dimensions before amplification, at most \(2dn_j\).
The division by \(q\) occurs only in the initial independent test.
In particular the auxiliary algebra, its weight and the value of \(Z\) never enter either output matrix.
For weighted rank the omitted source term after division by \(q\) is \(b\tau_M(h)\tau_N(k)\), zero under the stated hypothesis.

### Entries, signs and constants

For a pencil of size \(a'\times b'\), the vertex arrays in [C997, (1)–(3)](../../claims/Yin_C_A0997_v1.md#two-representations) have \((a')^2+(b')^2\) coordinates and the arrow arrays have \(2a'b'\).
In each intertwiner equation the two vertex inputs are disjoint, and the relation terms for different arrows use different input arrays.
The additional identity block occupies separate slots.
Thus each test has size \((a'+b')^2\) and each entry uses at most one signed input entry or identity.
The right action transposes the matrix indices and applies the complex linear opposite map to the entry.
It reverses products without conjugating a surviving scalar variable.
Coefficient extraction, the pencil construction and direct sums therefore preserve the individual degree bounds and the single-factor description, including the case of absent leading coefficients.
Taking the opposite of a tensor product reverses multiplication in each leg while leaving the leg order fixed.
Iteration gives exactly \(2^s\) legs with the asserted conventions.

At each step \(h[j]\) is a central contraction.
The explicit adjoint of the weight gives the conjugate multiplicity in C1000, so each output difference is a sum of squared moduli.
Adding the plus blocks together and the minus blocks together sums these nonnegative differences even for a member previously carrying a minus sign.
Both matrices have the same size, at most \(2(2dn_j)^2=8d^2n_j^2\).
Each individual difference is at most \(D_{j+1}\).
The triangle inequality for at most two members and the constant \(3\) in C1000 give \(6(2dn_jD_{j+1})^{1/3}\), also valid at the one-member first step.
After normalization the coefficient is \(6\sqrt[3]{16}\,d\le16d\).
Iteration gives exponent \(3^{-s}\) on \(D_s/n_s\) and \(\sum_{i=0}^{s-1}3^{-i}<3/2\) on \(16d\).
The bounds remain valid for a zero difference, and the final two matrices are independent of all specializations, justifying the joint supremum.

### Mixed tests and the pure assignments

The half-trace direct sum with weight \((I,-I)\) gives half the input difference.
Each tensor summand has trace factor \(2^{-m}\) and weight \((-1)^{\sum_i\omega_i}\), since both signs survive adjunction and passage to the opposite.
This verifies the alternating sum in (2), its nonnegativity, and the factor \(2\) in (3).
The equal widths cancel in the rank difference, including the amplified width \(bq\) for the common independent substitution.
Only the combined error in (2) affects that bound.
At a real transcendental scalar all pure copies and their adjoints coincide, and an integral polynomial minor vanishes exactly when it is the zero polynomial.
Hence every pure test agrees at the two transcendental scalars, while \(x-z\) at \(z=\alpha\) has nullities one and zero.
This obstruction concerns general tuples.

### The group coefficient

For a finite class the inverse-class average pairs with the kernel diagonal to give \(a_g\) by [C995](../../claims/Yin_C_A0995_v1.md#from-tensor-weights-to-group-words) and the [trace characterization of the center expectation](../../claims/Yin_C_A0839_v1.md#gluing-the-tracial-data).
At \(g=1\) the weight is the identity and the uncentered upper estimate applies.
In the opposite algebra the product \(u^{\rm op}v^{\rm op}=(vu)^{\rm op}\) maps to \(u^{-1}v^{-1}\).
The linear map permutes the trace orthonormal basis, intertwines multiplication and preserves the involution.
It sends the adjoint class average back to the inverse-class average.
Since classes in a direct product are products of classes, doubling thus gives \((g,\ldots,g)\) at every level, with no inverse coordinates.
Infinite classes and their diagonal product classes have zero central coefficients by square summability.
The matrices are independent of the weight, so (4) holds simultaneously for every \(g\).

Inverting words and placing them in a single factor preserves their lengths in the copied generators and their absolute coefficient sums.
Integral convolution commutes with coordinate conjugation, which therefore preserves the kernel and its orthogonal complement.
The projection has real Fourier entries, and averaging over the class preserves reality.
A positive difference consequently detects a nonzero real coefficient in at least one test.
Copied presentations with the cross commutators suffice for the finite power, independently of torsion.

### Inputs and limits

I used [R958](Yin_R_A0958_v1.md#finding) for C1000 at its reviewed scope, checking in particular the independent upper bound, the [opposite systems](Yin_R_A0955_v1.md#finding) and the normalization of the multiplicities.
I used [R791](Yin_R_A0791_v1.md#finding) for affiliated graphs and [R953](Yin_R_A0953_v1.md#finding) for class pairing and products, checking the changed diagonal convention above.
I found no missing source input at these uses.
I accepted the recorded checks of [AP18, Theorem 7.2.8](../literature/Miy26/Yin_U004.md#miy26-u004), [JZ19, Proposition 3.2](../literature/JZ19/Yin_U001.md#regular-closure-definitions) and [FK86, Sections 1.2 and 1.4–1.5](../literature/FK86/Yin_U001.md#measure-topology-interface) for affiliated operations, support inverses and measure continuity in finite trace.
I did not re-audit the external proofs.

The comparisons match [C450, (1)](../../claims/Yin_C_A0450_v1.md#statement) for central elements with \(N\) additional samples and [C453, (7)](../../claims/Yin_C_A0453_v1.md#a-central-pairing-under-extension-of-the-coefficient-field) for qualitative transfer with ordinary tensor copies.
Neither comparison is needed to deduce the quantitative iteration.
This review makes no Task completion judgment and gives no general vanishing, integrality, denominator or division-closure conclusion.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1001_v1.md#statement) | All of (1)–(4), sizes and entries, arbitrary central contractions, scalar and independent last substitutions, rank, mixed comparisons, pure tests and all discrete groups. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1001_v1.md#argument) | Whole proof including the graph and pencil, the two systems, opposite coefficients, signs and exponents, the direct sum, the transcendental example, the exact diagonal and the scope of the comparisons. |
| [Finding](#finding) | [C1000](../../claims/Yin_C_A1000_v1.md#decision-reviewed-independent-tests) | The two matrices and nonnegative difference, the scalar upper estimate and its extension with first arrow the identity, including nonzero weight mass. |
| [Finding](#finding) | [C837](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Affiliated solutions, support projections and dimension under the graph isomorphism. |
| [Finding](#finding) | [C995](../../claims/Yin_C_A0995_v1.md#decision-reviewed-weighted-class) | Class averages, the summed trace convention, reality and finite products, with the opposite operation checked separately. |
| [Finding](#finding) | [C450](../../claims/Yin_C_A0450_v1.md#decision-reviewed-trace-pairing) | Comparison with the central diagonal estimate and its sample list. |
| [Finding](#finding) | [C453](../../claims/Yin_C_A0453_v1.md#decision-reviewed-tensor-differences) | Tensor inclusion and comparison with qualitative scalar transfer on ordinary copies. |
