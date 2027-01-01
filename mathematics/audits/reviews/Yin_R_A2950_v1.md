---
author: Yin
---

# Independent review of the width bounds for tensor products in C2960 v1

## Finding

At 2027-01-01T21:12 UTC an isolated agent for Yin reviewed the complete statement and argument of C2960 v1, including its source uses.
The reviewer took no part in development and received the fixed mathematics, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), the specified supporting passages and the governing rules without prior verdicts or development discussions.
The proof establishes (1)–(3) and the asserted optimal leading coefficients for every nontrivial choice family in the identical case.
This finding covers the lattice estimates only and leaves the group determinant questions of the contract open to separate examination.

### The minimum and the conjugates

The path matrices form a commuting list of real orthogonals containing the identity.
Thus [C2959 v1 (1)–(2)](../../claims/Yin_C_A2959_v1.md#commuting-lists) applies on the full product space.
I checked the [argument](../../claims/Yin_C_A2959_v1.md#argument) for the distinction between arbitrary lattices in the denominator obstruction and a single attaining lattice in the rational form.
The product eigenbasis counts joint eigenvalues with multiplicity and imposes no restriction on the minimizing lattice.
Switching a single eigenvalue to its inverse on a path through that position expresses its square as a ratio of roots of rational path characteristic polynomials.
Extending embeddings to a splitting field shows that every conjugate of the original eigenvalue has modulus one.

Applying one common automorphism to the normalized linear factors of the rational determinant keeps their product fixed.
At each prime the product of their coefficient norms is therefore unchanged, by the [multiplicativity argument](../../claims/Yin_C_A2959_v1.md#the-arithmetic-of-the-commuting-lists).
If any active log modulus is nonzero with positive probability, a path through it has positive probability of one strictly positive contribution and all others nonnegative.
This proves finite prime support even after conjugation.
For each fixed automorphism and prime the signs can be chosen independently of the magnitudes, including at zero.
Jensen's inequality applies first to the magnitudes, then to the average over automorphisms, with subadditivity combining the primes.
This proves (4) without assuming independence after averaging over a shared automorphism.

### The rank estimates

Rationality fixes each path product of means.
Under the hypotheses of (2) the real conjugate means are nonzero on active positions, and the indicator of their negative signs annihilates the binary span of the paths.
Taking absolute values fixes every path sum of the logarithmic losses, including after averaging.
The distance to the common sign selected by the conjugate mean gives (6) since squaring costs at most a factor four in squared distance.
The count of nonzero factors in \(c_i\) is invariant under embeddings.
Inversion symmetry contributes the factor \(j_i/2=1/a_i\) at finite places, and rational prime factorization of the field norm gives exactly the minus sign and averaging in (7).

For \(u_i>0\) the mean squared distance on the nonzero factors is at most \(8d_i^\gamma/u_i\).
The empty product gives zero logarithm directly.
The arithmetic-geometric mean estimate costs at most \(1/e+\log 8<3\) in the constant term after multiplication by \(a_i\).
Only the mass at \(-1\) is lost on squaring, bounded by \(d_i/2\).
Since \(w_0\le 1/2\) by comparison with all strings and \(w(\bar d),w(d)\le\epsilon^2\), coordinatewise monotonicity on the nonnegative orthant and subadditivity bound the total loss by \(3w_0+1+\epsilon^2\log(1/\epsilon)<5\).
The sufficient condition on the individual distances follows from \(-\log(1-u/2)\le u\) on \([0,1]\).
Inactive positions have no effect, the zero path alone gives zero cost, and infinite index on every lattice makes the lower bounds automatic.

### Parity and sharpness

For identical factors a single odd weight fixes the common conjugate mean even when the binary span contains no coordinate vector.
Thus the first power is admissible throughout in (7), with mean squared distance \(\eta^2\).
When all weights are even, the trace equations determine the absolute value of the mean and the bound \(4\eta^2\) for the second power works for either sign.
These yield (3), including \(r'=0\), and the loss on replacing \(r'\) by \(r\) in the leading term is at most \(1/(8e)\) before multiplication by \(w_0\).
The other losses are at most \(\log 2+1/(2e)\).

For even \(n\), the first columns of \(A\) and \(A^2\) are primitive, so integral row operations reduce each to the first coordinate vector and column operations give the indicated diagonal forms.
The left changes work simultaneously on all paths because they preserve the coordinate lattice wherever a path selects the identity.
In the half-power example each signed sum has the parity of the path weight, so all exponents are integral.
Nested coordinate subgroups give exponent \(-b h(\sigma)\) for their sum, hence cost \(b w_0\log Q\).
Both rotations have full rank difference and distances asymptotic to \(1/n\) and \(2/n\), respectively.
Since \(w_0>0\) for every nontrivial family, these costs certify both leading coefficients without requiring exact minimization by the coordinate lattice.

### Source scope

I found no missing source input in the argument.
I used the [The26b valuation interface](../literature/The26b/Yin_U001.md#finite-extension-valuation) for existence with base normalization only, without re-auditing the underlying external proofs.
The [C2951 v1 product table](../../claims/Yin_C_A2951_v1.md#a-fixed-table-of-products) supplies motivation.
In [Ope26k, B1–B2, pp. 27–31](../../literature/pdf/Ope26k.pdf#page=27), the single-point formula at unit scale gives half the log determinant of the row Gram matrix per row, and the switch and directed gap compare alternatives on the same register.
The [B5 passage after Theorem B.12, pp. 39–40](../../literature/pdf/Ope26k.pdf#page=39) describes the scaled logarithms of singular values of tensor powers as sums of independent centered variables when the determinant has modulus one.
These comparisons require no transfer of the preprint's limiting metric or moment conclusions.
Upstream results were checked for applicability at the cited interfaces only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2960 v1 statement](../../claims/Yin_C_A2960_v1.md#statement) | All hypotheses and conclusions, including arbitrary full lattices, (1)–(3), the weakening and optimality. |
| [Finding](#finding) | [C2960 v1 argument](../../claims/Yin_C_A2960_v1.md#argument) | Entire proof, conjugate and prime averages, rank estimates, both sharpness constructions and the stated input interfaces. |
