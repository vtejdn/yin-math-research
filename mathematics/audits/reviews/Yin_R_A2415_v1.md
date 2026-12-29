---
author: Yin
---

# Spectral laws and recovery of cosets under permutation actions

## Finding

At 2026-12-29T20:27 UTC I independently reviewed for Yin the entire statement and argument of [C2443 v1 at its initial decision](../../claims/Yin_C_A2443_v1.md#decision-initial).
I found the proof valid under the stated determinant sign, including for actions on uncountable sets.
I worked in a separate context outside proof development, with the fixed proposal and its necessary inputs, without prior findings, development discussion or author defenses.

### Spectral measures

Coefficient conjugation fixes the expressions and their limits, so the trace moments are real.
For a nontorsion atom, a collision of subset sums at step one would imply algebraic integrality.
In the integral case the unit disk argument in C2401 gives a conjugate outside the disk, and taking a power of modulus greater than two makes the highest differing term dominate.
The packing bound gives a logarithm at most \(-n(\log 2)/2+O(\log n)\) at the fixed positive atom, against a total contribution at most \(k\log n\) elsewhere even with zeros omitted.

The atomless part gives zero mass to polynomial zeros, and the sign for \(f(V)\) bounds its negative logarithmic integral since the positive part is bounded.
In both isolations (3) and (4), fix \(n\) before sending \(r\) to infinity.
The auxiliary factor then costs at most a constant independent of \(r\) in the upper bound.
Outside the desired part the only surviving contribution after division by \(r\) is bounded above by \(\delta_n\log^+\|f\|_\infty\).
In (3) the two signs in C2401 (9) force the real parts of all positive Fourier moments to vanish, and conjugation handles the imaginary parts.
The Haar mean of \(\log|z-\zeta|\) for \(|\zeta|=1\) is zero by radial approximation with an integrable logarithmic bound.

For the kernel limit the approximants in C2423 (10) have converging zero masses as well as weakly converging singular laws, with traces divided by the copy number.
The regularized kernel functions therefore have uniformly small error in measure for each fixed target as the regularization tends to zero.
The projections are bounded, so the differences converge also for the logarithmic error in (10).
Formula (8) gives \(2(2(a+\mathcal P)+a)=6a+4\mathcal P\) for the kernel expression, since a minus sign can be absorbed in the integral leaves without increasing cost.
The upper limit in (11) thus suffices for the diagonal choice, even without equality of logarithmic limits.
The factorial powers first give the full torsion projection since the remaining cost in logarithmic determinant is at most \(\delta_n\log 2\).

In (4) the real determinant of the scaling counts each complex pair twice.
The constant covolume gives the required lattice difference, which cannot vanish at even one primitive root by cyclotomic irreducibility and the strict degree bound.
Testing both \(x\) and \(-x\) forces the conjugation-symmetric weight vector to be constant, including when some weights were initially allowed to vanish.
For distinct orders, reduction modulo a prime dividing the resultant forces equality of the prime-to-\(p\) parts by separability and the displayed cyclotomic quotient.
Hence cross-component means vanish.
At each order outside the factorial divisors, nonnegativity of the individual means bounds the partial product by the full product in logarithmic mean, uniformly by \(\log 2\).
This justifies the second kernel limit even for an infinite component.

For the joint law, Boolean operations and bounded limits of commuting projections give the exact subgroup events.
On each event one can subtract the complementary mass at \(1\) from the law of the extended monomial.
Off the subgroup the remainder has no torsion mass, and on it the laws determine all Fourier coefficients of the character distribution, including after simultaneous cyclotomic conjugation.
Saturation makes the subgroup a direct summand, so every outside monomial is Haar on each translate.
Countability makes the exact subgroup and character recoverable almost everywhere.
For torsion-free \(J\), C2423 part 4 applies to each of the asserted projections since its nonzero singular spectrum is contained in \(\{1\}\).

### Permutation actions

The sign forces contractions to be partial isometries, so positive contractions are projections.
This proves diagonality by the projection equation and commutation by applying it to \(pqp\).
In (5) the multiplier leaves a constant character on the left exactly when \(gx=y\).
On the right the exponent at \(x\) in \(u^2/(u_yu_{gx})\) is positive for \(y\ne x\).
Summability of the squared coefficient norms justifies the limit.
The infinite-order coefficient estimate of C2423 only uses infinite order of the tested label until its final torsion-free deduction.
Applying it in \(J\) leaves only finite-order labels in the direct product of lamps with \(K\), which have trivial lamp component.

For (6), the subgroup generated by the Fourier support is countable and acts transitively on the chosen orbit.
Only the first two block rows involve the lamp, each with exponent range at most one per row.
The singular value truncation estimate follows from the trace pairing with the contraction \(U\), and the polynomial replacements preserve a common norm bound and use only group terms.
Thus C468 (1) passes to both trace logarithms at fixed positive regularization with loss at most \(2k\log 2\).
The specialized Schur complement \((1-\lambda)U\) is invertible for \(\lambda\ne1\), so a positive kernel mass upstairs would contradict the uniform lower bound as the regularization decreases.
The unspecialized complement is \((V-\lambda I)uU\).

In (7) only equal group labels stabilizing \(x\) survive the trace.
The projection \(P\) commutes with the lamp by its support, and \(VP=P\) puts \(U^*P\) in the stabilizer algebra.
The squared norm of this right compression exhausts that of \(E_{G_x}(U^*)\), forcing the complementary compression to vanish.
Right multiplication by the commuting projections over \(K\) preserves the successive coset restrictions.
One point per unwanted label of the countable Fourier support suffices, and orthogonality in trace gives orthogonality of the commuting projections by faithfulness.
In the rectangular dilation each upper left restriction has initial projection dominated by the corresponding diagonal domain block.
Applying the same argument to the adjoint gives final orthogonality because inversion preserves the coset partition.
For torsion-free \(K\) the scalar support projections are trivial, and for trivial \(K\) reality gives the sign of the single coefficient.
The converse signed matrices are contractions by the row and column restrictions.

### Sources and limits

I checked the cited project inputs at their uses and found no missing substantive source input.
C2416 supplies a comparison only.
I used elementary cyclotomic algebra and Fourier uniqueness as background and did not re-audit the underlying literature, the complete dependency proofs or any Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2443_v1.md#statement) | All spectral laws, projections, support and coset conclusions under the specified signs. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2443_v1.md#argument) | Whole proof, including both kernel limits, the joint law, lamp comparison and rectangular dilation. |
| [Finding](#finding) | [C2423](../../claims/Yin_C_A2423_v1.md#decision-reviewed-fourier-restriction) | Ring definition, sign, limits, (6) and (8)–(11), subgroup inclusion, coordinate projections and the infinite-order coefficient estimate. |
| [Finding](#finding) | [C2401](../../claims/Yin_C_A2401_v1.md#decision-reviewed-two-nullities) | Unit disk argument and the two polynomial bounds in (9). |
| [Finding](#finding) | [C468](../../claims/Yin_C_A0468_v1.md#decision-reviewed-lamp-comparison) | Regularized comparison (1) on the countable orbit at the constant specialization. |
| [Finding](#finding) | [C2416](../../claims/Yin_C_A2416_v1.md#decision-reviewed-gram-area) | Comparison with the Gram estimate and its free extension hypothesis. |
