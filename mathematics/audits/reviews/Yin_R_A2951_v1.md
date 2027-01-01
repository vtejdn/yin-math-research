---
author: Yin
---

# Independent review of the error for tensor averages in C2961 v1

## Finding

At 2027-01-01T21:20 UTC I found the full [statement](../../claims/Yin_C_A2961_v1.md#statement) supported by the [argument](../../claims/Yin_C_A2961_v1.md#argument), including the two different limit arguments.
I was the isolated reviewing agent for Yin and took no part in developing the proof.
I received the fixed claim, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), the mathematical inputs and the specified source passages for this initial review.
I used no earlier findings, assessments or development discussion.
I checked the new reasoning throughout and the applicability of the upstream results at the uses below.

### Arithmetic estimate

In the example with two constant strings, tensoring the two integral basis changes leaves one diagonal lattice calculation.
At each prime the positive part is taken **after** adding the independent log moduli, since the denominator belongs to the product entry.
The determinant has modulus one, so the second moment of this sum is \(N\) times the one-factor second moment.
There are finitely many relevant primes for each finite table, allowing \(N\) to be chosen last.
The two-string width is half the mean absolute sign sum divided by \(N\), whereas the full cube selects every positive sign.

For (5) infinite index needs no estimate.
At finite index the path matrices are rational in the chosen lattice basis and commute, with the identity present.
By the [denominator bound](../../claims/Yin_C_A2959_v1.md#denominators-of-minors) and [factorization at each prime](../../claims/Yin_C_A2959_v1.md#the-arithmetic-of-the-commuting-lists), the cost on the chosen lattice is at least the right side of [C2960 (1)](../../claims/Yin_C_A2960_v1.md#lattices-on-the-full-product).
No minimizing or decomposable lattice is needed.
The [ratio of path eigenvalues](../../claims/Yin_C_A2960_v1.md#diagonalizing-the-choices) makes the active eigenvalues algebraic with all conjugates on the circle.

Fix a prime and a field automorphism before conditioning.
The events \(\alpha_i^2\ne1\) retain the same product law at every such choice.
On each nonempty conditional event, inversion preserves multiplicities and reverses the log modulus.
Thus independent signs can be used even if a conditional magnitude vanishes.
Jensen's inequality over the magnitudes, then convexity in the automorphism average and subadditivity over primes, all at fixed indicators, give (6).
The conditional mean magnitudes sum after averaging to \(b_i/r_i'\) on an occupied coordinate.
Coordinates of zero probability and inactive coordinates contribute nothing.

In the [product estimate](../../claims/Yin_C_A2960_v1.md#a-product-at-each-position) squaring costs twice the positive part at finite places, exactly the absolute first moment by symmetry.
The product of conjugates and the arithmetic-geometric mean bound on the \(D_i r_i'\) nonzero squared distances give
\[
   b_i/r_i'\ \ge\ -\tfrac12\log(8\bar d_i/r_i')
   \qquad(r_i'>0).
\]
Here the [path trace identities](../../claims/Yin_C_A2960_v1.md#the-real-conjugates) ensure nonzero conjugate means and preserve every path sum of \(d\) under averaging.
The displayed inequality is (7).
The entropy term costs at most \(1/(2e)\) after expectation.
For the missing eigenvalue \(-1\), the mass is at most \((1-m_i)/2\le d_i/2\).
Splitting at \(d_i=\epsilon\) costs at most \(3\epsilon/2\) in width, with the two kinds of indicators coupled by sampling the same eigenvalue in each position.
The combined additive constant is at most \(1/(2e)+(\log8)/4+1/2+3/(2e)<5\).

### Ordinary volumes and transport

For a single changed position put \(F=I\otimes Q^{1/2}\).
The inequality \(C\ge tF^2\) gives \(\|C^{-1/2}F\|^2\le1/t\), even for singular \(Q\).
In the trace derivative the normalized Hilbert–Schmidt norm of \((B_i-B_i^0)\otimes I\) equals that of \(B_i-B_i^0\) in size \(D_i\).
Expansion between the two isometries bounds the latter by \(2R\xi_i\), giving (8) and (9) with no factor from the other dimensions or path weights.

The tensor congruence removes exactly the sum of the individual shifted base volumes.
The relative eigenvalues are between \(t/(R+t)\) and its reciprocal, and orthogonal conjugacy of the two shifted factors makes the mean log of the relative eigenvalues zero.
Conditioning on nonzero logs preserves both independence and centering.
Randomizing to the two endpoints with the given conditional means thus produces fair independent signs on the occupied coordinates and bounds the gain by \(H_tW(q)\).
The rank of the relative matrix minus identity is the rank of the conjugation difference.
It is at most twice the rank of \(\phi_i(s)-I\).
The [fixed supports of C2484](../../claims/Yin_C_A2484_v1.md#statement) at the small ratio required by [C2485 (1)](../../claims/Yin_C_A2485_v1.md#a-finite-rank-inequality) work over the reals for each separate invertible assignment with identity fixed.
Left multiplication by \(\phi_i(uv)^{-1}\) preserves the defect ranks, giving \(q_i\le12\Delta_i\).
The interval cover needs independence across positions only within each fixed pair and interval number.
Subadditivity handles their dependence on one another.
This also gives zero width for exact active products, including the family with no active position.

### Removing the shifts and taking limits

The [balanced selections](../../claims/Yin_C_A2919_v1.md#finite-selections) give [C2933 (7)](../../claims/Yin_C_A2933_v1.md#what-the-full-translation-equations-supply) separately on each array.
Traciality removes the conjugation by \(s\) on the regular side.
Thus the [reciprocal estimate of C2951 (9)](../../claims/Yin_C_A2951_v1.md#controlling-the-change-under-regularization) bounds both individual increments by \(\delta_i(t)\).
Monotonicity of the whole tensor sum gives the required upper bound, while the unshifted log sum gives the weighted lower bound by Jensen with each inclusion probability in \([0,1]\).
All finite-precision factors are strictly positive.
This verifies (3) also for zero weights.
Uniform averaging subtracts \(\log|\Omega|/(2N)\), and on the full cube the factorization cancels the same half-logarithm of two on both sides of [C2951 (6)](../../claims/Yin_C_A2951_v1.md#comparing-the-volumes).

At fixed \(t>0\) the shifted ordinary gain tends to zero because \(H_t\) is fixed, \(\bar\xi\to0\) and \((\mathcal L+5J)/\log(1/\epsilon)\to0\) on the fixed table.
The shifted regular volumes have a finite limit by bounded continuous functional calculus.
The regular volumes of the two-term averages decrease to their limit by taking the infimum over positive scalar shifts, and the hypothesis on \(X+s^{-1}Xs\) bounds them below by \(-(\log2)/2\).
Each regular volume sequence with a finite limit is bounded, so the vanishing fraction of low precisions suffices for convergence of its averages.
For finite loss the remaining upper bound on the absolute gain is \(v(K+tI)-v(K)\) in the limit superior.
For infinite loss the initial volumes cancel **before** passage to the limit, giving \(\liminf d_\Omega\ge-(\log2)/2-v(K+tI)\).
Letting \(t\) decrease to zero proves (4) in both cases without an assertion that the unshifted gain vanishes in the divergent case.

For the [shear of C2951](../../claims/Yin_C_A2951_v1.md#preserving-the-size-dependence-by-a-shear) the two lower row blocks give pivots \(I_k\) and \((su-us)I_k\).
The latter reduces by a unitary to a binomial in an infinite-order element, so the [circle integral](../../claims/Yin_C_A2426_v1.md#logarithms-on-the-translates) and [determinant multiplication](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) give zero logarithm for the selected square.
Gram domination gives the required nonnegative regular sum.
The shear and its inverse have norm at most two, so comparison on the common support of the two output Grams changes the omitted-zero logarithm by at most \(2k\log2\) in the finite case and preserves divergence.
With \(m=2k\) this gives exactly the stated lower bound from \(E\).
The reverse bound uses \(R\le1+(\|B_0\|_{\ell^1}+2k)^2\).
The trivial table and shifted word \(W_s=s^{-1}W\) realize admissible data with zero cost and exact transport.
The extension is fixed for fixed \(G\) and preserves torsion-freeness.
Uniformity concerns a common bound after separate limits for each input.
This comparison supplies no such bound and does not settle the contract.

### Source scope

I checked [Ope26k, pp. 27–31](../../literature/pdf/Ope26k.pdf#page=27) and [pp. 39–40](../../literature/pdf/Ope26k.pdf#page=39) in the supplied copy of *Adelic comparison for tensors and Hodge filtrations*.
The one-point volume with the source's scalar factor, the switch and directed gap, and the centering in Theorem B.12 support the stated motivation.
The proof uses its own finite Gram normalization and requires no limiting valuation theorem.
[C2952](../../claims/Yin_C_A2952_v1.md#separate-input-spaces) illustrates distinct selections and supplies no required representation of the fixed table.
I found no missing source input in the new argument.
This review accepts the fixed upstream results at the indicated interfaces without a separate audit of their entire dependency chains or the source paper.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2961 v1 statement](../../claims/Yin_C_A2961_v1.md#statement) | All hypotheses, normalizations, error and limit assertions, and scope of the upper-bound test. |
| [Finding](#finding) | [C2961 v1 argument](../../claims/Yin_C_A2961_v1.md#argument) | Whole proof including the example, conditional width, transport, shifts, both limits, cited interfaces and transfer to the two questions. |
